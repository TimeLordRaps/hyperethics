"""The pull-request gates run on triggers GitHub still starts, from the trusted side.

GitHub has refused `pull_request_target` on public repositories by default since
December 2026, so every run of the two description checks ended before its first job
and branch protection waited for `changed-since-last-push` and `describes-head`
forever. These tests hold the rewrite to what the old workflows guaranteed:

- the judging runs from the default branch, so a pull request cannot rewrite the gate
  that judges it;
- the candidate-side half is a wakeup with no authority and no verdict;
- the pull request, its head and its description are read from the API, never from
  the wakeup, and nothing from the pull request is checked out or spliced into a
  command;
- the verdicts are published on the head under the exact names branch protection
  requires.

The workflows are read as text: the suite runs without a YAML parser.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
NOTIFICATION = WORKFLOWS / "pr-policy-notification.yml"
DESCRIPTION = WORKFLOWS / "pr-description.yml"
POLICY = WORKFLOWS / "pr-policy.yml"
REQUIRED_CHECKS = ("changed-since-last-push", "describes-head")
DESCRIPTION_EVENTS = ("opened", "reopened", "synchronize", "edited", "ready_for_review")


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _code(path: Path) -> str:
    """The workflow without its comments, so prose cannot satisfy a check."""

    return "\n".join(line for line in _text(path).splitlines()
                     if not line.lstrip().startswith("#"))


def _on_block(path: Path) -> str:
    match = re.search(r"^on:\n((?:[ \t]+.*\n|\n)+)", _code(path) + "\n", re.MULTILINE)
    assert match, f"{path.name} declares no triggers"
    return match.group(1)


def _name(path: Path) -> str:
    match = re.search(r"^name:\s*(\S+)\s*$", _code(path), re.MULTILINE)
    assert match, f"{path.name} declares no name"
    return match.group(1)


def _load(script: str):
    path = ROOT / ".github" / script
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("path", sorted(WORKFLOWS.glob("*.yml")), ids=lambda path: path.name)
def test_no_workflow_listens_for_the_refused_event(path):
    assert "pull_request_target" not in _on_block(path)


def test_the_wakeup_hears_every_event_that_can_separate_a_description_from_its_head():
    triggers = _on_block(NOTIFICATION)
    match = re.search(r"^\s+pull_request:\n\s+types:\s*\[([^\]]*)\]", triggers, re.MULTILINE)
    assert match, "the notification does not listen for pull_request events"
    types = {kind.strip() for kind in match.group(1).split(",")}
    assert set(DESCRIPTION_EVENTS) <= types
    assert re.search(r"^\s+pull_request_review:", triggers, re.MULTILINE), \
        "pr-policy's review wakeup was lost"


def test_the_wakeup_has_no_authority_and_runs_nothing():
    code = _code(NOTIFICATION)
    assert re.search(r"^permissions:\s*\{\}\s*$", code, re.MULTILINE)
    assert "uses:" not in code
    assert "secrets." not in code
    assert "github.token" not in code
    runs = re.findall(r"^\s+run:\s*(.*)$", code, re.MULTILINE)
    assert runs == ['":"']


@pytest.mark.parametrize("consumer", [DESCRIPTION, POLICY], ids=lambda path: path.name)
def test_each_consumer_is_woken_by_the_notification_by_its_declared_name(consumer):
    triggers = _on_block(consumer)
    assert re.search(r"^\s+workflow_run:", triggers, re.MULTILINE)
    match = re.search(r"workflows:\s*\[([^\]]*)\]", triggers)
    assert match
    names = {name.strip() for name in match.group(1).split(",")}
    assert _name(NOTIFICATION) in names
    assert set(re.findall(r"^\s{2}(\w+):", triggers, re.MULTILINE)) == {"workflow_run"}


@pytest.mark.parametrize("consumer", [DESCRIPTION, POLICY], ids=lambda path: path.name)
def test_a_consumer_trusts_nothing_from_the_wakeup_but_its_head_commit(consumer):
    expressions = re.findall(r"\$\{\{(.*?)\}\}", _code(consumer))
    for expression in expressions:
        assert "github.event.pull_request" not in expression
        if "github.event.workflow_run" in expression:
            assert re.fullmatch(r"\s*github\.event\.workflow_run\.head_sha(\s*\|\|\s*'')?\s*",
                                expression), expression
    assert 'WAKEUP_SHA" =~ ^[0-9a-f]{40}$' in _code(consumer)
    assert "state=open" in _code(consumer)


def test_the_description_checks_check_out_only_the_default_branch():
    code = _code(DESCRIPTION)
    checkouts = re.findall(r"uses:\s*actions/checkout@[0-9a-f]{40}.*\n((?:\s{8,}.*\n)*)", code)
    assert len(checkouts) == 1
    assert "ref:" not in checkouts[0]
    assert "persist-credentials: false" in checkouts[0]
    assert "sparse-checkout: .github" in checkouts[0]


def test_the_description_reaches_the_helpers_as_a_file_read_from_the_api():
    code = _code(DESCRIPTION)
    assert "body" not in " ".join(re.findall(r"\$\{\{(.*?)\}\}", code))
    assert "jq -j '.body // \"\"'" in code
    assert '--body "$RUNNER_TEMP/description.md"' in code
    assert "--pushed \"$HEAD_SHA\"" in code
    # A head that moved on since the wakeup is not judged under the old head's name.
    assert '"$head_sha" != "$WAKEUP_SHA"' in code


def test_the_verdicts_are_published_on_the_head_under_the_required_names():
    code = _code(DESCRIPTION)
    assert re.search(r"^\s+checks:\s*write\s*$", code, re.MULTILINE)
    assert "repos/$GITHUB_REPOSITORY/check-runs" in code
    for name in REQUIRED_CHECKS:
        assert re.search(rf"^\s+publish {re.escape(name)} ", code, re.MULTILINE), name
    assert "head_sha: $sha" in code
    # Anything but a clean exit is a refusal, including a helper that never ran.
    assert 'if [ "$code" = "0" ]; then' in code
    assert "conclusion=failure" in code
    assert "!cancelled()" in code


def test_the_trusted_runs_are_grouped_by_the_head_they_judge():
    for consumer in (DESCRIPTION, POLICY):
        group = re.search(r"^concurrency:\n\s+group:\s*(.*)$", _code(consumer), re.MULTILINE)
        assert group, consumer.name
        assert group.group(1).endswith("${{ github.event.workflow_run.head_sha }}")


def test_a_trusted_judging_run_never_counts_as_a_push():
    changed = _load("check_pr_description_changed.py")
    runs = [
        {"created_at": "2026-12-13T10:00:00Z", "event": "workflow_run", "pull_requests": []},
        {"created_at": "2026-12-13T10:05:00Z", "event": "pull_request", "pull_requests": [3]},
        {"created_at": "2026-12-13T10:07:00Z", "event": "pull_request", "pull_requests": [3]},
    ]
    assert changed.pushed_at(runs, 3) == "2026-12-13T10:05:00Z"
    assert changed.pushed_at(runs[:1], 3) is None


def test_heads_pushed_under_the_old_trigger_keep_their_moments():
    changed = _load("check_pr_description_changed.py")
    branch_runs = [
        {"head_sha": "a" * 40, "created_at": "2026-12-01T09:00:00Z",
         "event": "pull_request_target", "head_repository": "o/r", "pull_requests": [3]},
        {"head_sha": "b" * 40, "created_at": "2026-12-13T09:00:00Z",
         "event": "pull_request", "head_repository": "o/r", "pull_requests": [3]},
        {"head_sha": "c" * 40, "created_at": "2026-12-13T09:30:00Z",
         "event": "workflow_run", "head_repository": "o/r", "pull_requests": []},
    ]
    assert changed.pushes(branch_runs, 3, "o/r") == {
        "a" * 40: "2026-12-01T09:00:00Z",
        "b" * 40: "2026-12-13T09:00:00Z",
    }


BOOTSTRAP = WORKFLOWS / "pr-description-bootstrap.yml"


@pytest.mark.skipif(not BOOTSTRAP.exists(), reason="the temporary bootstrap has been removed")
def test_the_temporary_bootstrap_runs_the_default_branch_helpers_under_the_required_names():
    code = _code(BOOTSTRAP)
    assert set(re.findall(r"^\s{2}(\w+):", _on_block(BOOTSTRAP), re.MULTILINE)) == {"pull_request"}
    for name in REQUIRED_CHECKS:
        assert re.search(rf"^  {re.escape(name)}:\s*$", code, re.MULTILINE), name
    checkouts = re.findall(r"uses:\s*actions/checkout@[0-9a-f]{40}.*\n((?:\s{8,}.*\n)*)", code)
    assert len(checkouts) == 2
    for checkout in checkouts:
        assert "ref: ${{ github.event.pull_request.base.sha }}" in checkout
        assert "persist-credentials: false" in checkout
    assert "body" not in " ".join(re.findall(r"\$\{\{(.*?)\}\}", code))
    assert "write" not in "".join(re.findall(r"^permissions:\n((?:\s+.*\n)+)", code + "\n",
                                             re.MULTILINE))
    assert "TEMPORARY" in _text(BOOTSTRAP)
