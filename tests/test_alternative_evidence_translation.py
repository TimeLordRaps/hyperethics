"""The Lean four-state candidate translation must be complete and audited."""

import importlib.util
import itertools
import re
from dataclasses import replace
from pathlib import Path

import pytest

from hyperethics.authority_alternative import (
    ALTERNATIVE_FINDINGS,
    AuthorityAlternative,
    authority_alternative_report,
)
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History, _all

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Hyperethics.AlternativeEvidence."
REQUIRED = {
    "combineSupportedIff",
    "aggregateSupportedIff",
    "witnessIffAggregateSupported",
    "distinctUncertaintyStates",
}
GATES = ("chaosOccurred", "authorityContributed", "contextAlignment",
         "purposePreserved", "alternativeFeasible", "alternativeAuthorized",
         "choiceAvailableToAuthority", "chaosStrictlyLower",
         "otherBurdensNoWorse", "burdenScopeComplete", "comparisonValidity")
PYTHON_GATES = ("chaos", "authority_contribution") + ALTERNATIVE_FINDINGS


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("alternative_evidence_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = (ROOT / "lean4/Hyperethics/AlternativeEvidence.lean").read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return source, names, {PREFIX + name: ("alternative_evidence", set()) for name in names}


def test_four_results_and_exact_candidate_gate_inventory_are_checked(audit):
    source, names, deps = dependencies()
    assert names == REQUIRED
    block = source.split("structure CandidateEvidence where", 1)[1].split("\n\n", 1)[0]
    fields = tuple(re.findall(r"(?m)^  (\w+) : Status$", block))
    assert fields == GATES
    assert len(fields) == len(PYTHON_GATES)
    list_block = source.split("def gateStatuses", 1)[1].split("\n\n", 1)[0]
    frame_block = source.split("def supportedFrame", 1)[1].split("\n\n", 1)[0]
    assert tuple(re.findall(r"e\.(\w+)", list_block)) == GATES
    assert tuple(re.findall(r"e\.(\w+) = \.supported", frame_block)) == GATES
    audit.check_alternative_evidence_dependencies(deps)


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_dependency_inventory_rejects_missing_or_misclassified_proof(audit, mutation):
    _, _, deps = dependencies()
    name = PREFIX + "witnessIffAggregateSupported"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("alternative_evidence", {"Hyperethics.axImmanence"})
    elif mutation == "wrong_kind":
        deps[name] = ("alternative", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("alternative_evidence", set())
    with pytest.raises(audit.AuditFailure, match="alternative_evidence"):
        audit.check_alternative_evidence_dependencies(deps)


def test_python_conjunction_retains_all_four_states_under_independent_precedence():
    states = tuple(EvidenceState)
    precedence = (EvidenceState.REFUTED, EvidenceState.CONFLICTED,
                  EvidenceState.UNKNOWN, EvidenceState.SUPPORTED)
    assert _all(()) is EvidenceState.SUPPORTED
    for triple in itertools.product(states, repeat=3):
        expected = next(state for state in precedence if state in triple)
        assert _all(triple) is expected
        assert (_all(triple) is EvidenceState.SUPPORTED) == all(
            state is EvidenceState.SUPPORTED for state in triple
        )


def test_every_python_candidate_gate_preserves_each_state_and_support_boundary():
    def finding(state=EvidenceState.SUPPORTED):
        return Evidence(state, ("synthetic:alternative-evidence",))

    episode = Episode("closure", 1, "inherited-practice", "open-system",
                      chaos=finding(), authority_contribution=finding())
    history = History(canonical_model(), "self-modeling-mind", "declared term",
                      episodes=(episode,))
    candidate = AuthorityAlternative(
        history, "closure", "scheduled-notice", "Keep the named space safe",
        "Safety, options and disruption during the closure",
        **{name: finding() for name in ALTERNATIVE_FINDINGS},
    )
    assert tuple(authority_alternative_report(candidate)["gates"]) == PYTHON_GATES
    for gate, state in itertools.product(PYTHON_GATES, tuple(EvidenceState)):
        if gate in ("chaos", "authority_contribution"):
            changed_episode = replace(episode, **{gate: finding(state)})
            changed = replace(candidate, history=replace(history, episodes=(changed_episode,)))
        else:
            changed = replace(candidate, **{gate: finding(state)})
        report = authority_alternative_report(changed)
        assert report["gates"][gate] == state.value
        assert report["alternative_avoids_declared_chaos"] == state.value
