"""Audit mutations must fail for every native collective-consent theorem."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NAMES = (
    "bindingHasCorrectFrame",
    "distinctAgentsCannotAlias",
    "missingBindingNotAttributed",
    "frameNotEvidencedNotAttributed",
    "judgmentChangeDoesNotChangeGiven",
    "judgmentChangeDoesNotChangeMetaGiven",
    "judgmentChangeDoesNotChangeRescission",
    "nativeFrameAuthored",
    "nativeStandingRequiresResponsibility",
    "canonicalBindingValid",
    "sharedCommitmentAndMetaNotGiven",
    "collectiveAuthorshipNotStanding",
    "sharedCommitmentDoesNotSupplyAuthorship",
    "withdrawalBindingValid",
    "givenAndRescissionCanBothBeRecorded",
)


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("collective_consent_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    return {f"Hyperethics.CollectiveConsent.{n}": ("collective_consent", set()) for n in NAMES}


def test_complete_report(audit):
    audit.check_collective_consent_dependencies(dependencies())


@pytest.mark.parametrize("name", NAMES)
@pytest.mark.parametrize("mutation", ["missing", "wrong_kind", "extra", "hidden_axiom"])
def test_proof_inventory_rejects_mutation(audit, name, mutation):
    deps = dependencies()
    key = "Hyperethics.CollectiveConsent." + name
    if mutation == "missing":
        del deps[key]
    elif mutation == "wrong_kind":
        deps[key] = ("measure", set())
    elif mutation == "extra":
        deps[key + "extra"] = ("collective_consent", set())
    else:
        deps[key] = ("collective_consent", {"Hyperethics.hiddenConsentAxiom"})
    with pytest.raises(audit.AuditFailure, match="collective_consent"):
        audit.check_collective_consent_dependencies(deps)
