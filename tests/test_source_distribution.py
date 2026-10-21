"""The distribution guard must reject both missing and altered source bytes."""

import hashlib
import io
import tarfile
from pathlib import Path

import pytest


@pytest.fixture
def check(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    from check_source_distribution import check_archive

    return check_archive


def archive(tmp_path, entries):
    path = tmp_path / "source.tar.gz"
    with tarfile.open(path, "w:gz") as target:
        for name, contents in entries:
            member = tarfile.TarInfo(name)
            member.size = len(contents)
            target.addfile(member, io.BytesIO(contents))
    return path


def test_current_source_bytes_pass(check, tmp_path):
    path = archive(tmp_path, [("project/L4_consent.hm", b"ground")])
    assert check(path, {"L4_consent.hm": hashlib.sha256(b"ground").hexdigest()}) == ()


def test_source_manifest_binds_every_packaged_experiment_script(monkeypatch):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "scripts"))
    from build_manifest import collect

    bound = collect()
    scripts = sorted((root / "scripts").glob("*.py"))
    assert scripts
    for path in scripts:
        key = path.relative_to(root).as_posix()
        assert key in bound, key
        assert bound[key] == hashlib.sha256(path.read_bytes()).hexdigest(), key


def test_missing_layer_fails(check, tmp_path):
    path = archive(tmp_path, [("project/README.md", b"readme")])
    assert "missing: L4_consent.hm" in check(path, {"L4_consent.hm": "missing"})


def test_one_bit_source_change_fails(check, tmp_path):
    path = archive(tmp_path, [("project/L4_consent.hm", b"fround")])
    assert "digest mismatch: L4_consent.hm" in check(
        path, {"L4_consent.hm": hashlib.sha256(b"ground").hexdigest()},
    )


def test_duplicate_members_fail_even_with_correct_bytes(check, tmp_path):
    path = archive(tmp_path, [("project/source", b"a"), ("project/source", b"a")])
    assert "duplicate member: source" in check(path, {"source": hashlib.sha256(b"a").hexdigest()})


@pytest.mark.parametrize("name", ["../source", "/project/source", "project/../source"])
def test_ambiguous_roots_are_rejected_without_extraction(check, tmp_path, name):
    path = archive(tmp_path, [(name, b"a")])
    assert any(issue.startswith("invalid member:") for issue in check(path, {}))


@pytest.mark.parametrize("required", [
    "docs/formation_requirement_map.md", "docs/net_formation_contract.md",
    "docs/native_space_bridge_contract.md",
    "validation/formation-example.json", "validation/net-comparison-example.json",
    "validation/net-formation-countermodels.json", "validation/paired-formation-example.json",
    "validation/positive-and-adverse-example.json", "scripts/net_formation_countermodels.py",
    "validation/net-set-countermodels.json",
    "validation/effect-identity-countermodels.json",
    "docs/responsibility_principles.md", "validation/responsibility-countermodels.json",
    "LICENSE", "lean4/README.md", "TECHNICAL_DEBT.md", "lean4/lake-manifest.json",
    "docs/family/index.html", "docs/family/family.css",
    "docs/family/family.js", "docs/family/family-graph.json",
])
def test_guard_requires_interpretation_and_reproduction_artifacts(check, tmp_path, required):
    from check_source_distribution import required_inputs

    expected = required_inputs()
    assert required in expected
    path = archive(tmp_path, [("project/README.md", b"unrelated")])
    assert f"missing: {required}" in check(path, {required: expected[required]})


def test_every_literal_manifest_include_is_guarded(check):
    from check_source_distribution import ROOT, required_inputs

    literal = {line.split(maxsplit=1)[1] for line in (ROOT / "MANIFEST.in").read_text().splitlines()
               if line.startswith("include ") and not any(c in line for c in "*?[")}
    assert literal <= required_inputs().keys()


@pytest.mark.parametrize("name", ["LICENSE", "TECHNICAL_DEBT.md", "lean4/README.md", "lean4/lake-manifest.json"])
def test_changed_packaged_context_fails(check, tmp_path, name):
    from check_source_distribution import ROOT, required_inputs

    raw = (ROOT / name).read_bytes()
    altered = bytes([raw[0] ^ 1]) + raw[1:]
    path = archive(tmp_path, [(f"project/{name}", altered)])
    assert f"digest mismatch: {name}" in check(path, {name: required_inputs()[name]})
