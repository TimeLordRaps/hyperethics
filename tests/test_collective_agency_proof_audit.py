"""Negative controls for kernel dependency accounting."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NAMES = (
    "sharedRequiresUnanimity", "patienthoodOptional", "noEmptyConsensus",
    "opposingAgentPrecludesConsensus", "disagreementPrecludesConsensus",
    "unattributedPrecludesConsensus", "missingPrecludesConsensus",
    "unqualifiedRosterPrecludesConsensus", "withheldCommitmentPrecludesShared",
    "collectiveSupportDoesNotEnact", "collectiveDissentDoesNotNegateApplicability",
    "noAuthorityNotApplicable", "observationDoesNotGrantApplicability",
)


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("collective_agency_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    return {f"Hyperethics.CollectiveAgency.{name}": ("collective_agency", set()) for name in NAMES}


def test_complete_report(audit):
    audit.check_collective_agency_dependencies(dependencies())


@pytest.mark.parametrize("name", NAMES)
@pytest.mark.parametrize("mutation", ["missing", "wrong_kind", "extra", "hidden_axiom"])
def test_proof_inventory_rejects_mutation(audit, name, mutation):
    deps = dependencies()
    key = "Hyperethics.CollectiveAgency." + name
    if mutation == "missing":
        del deps[key]
    elif mutation == "wrong_kind":
        deps[key] = ("measure", set())
    elif mutation == "extra":
        deps[key + "extra"] = ("collective_agency", set())
    else:
        deps[key] = ("collective_agency", {"Hyperethics.hiddenMoralAxiom"})
    with pytest.raises(audit.AuditFailure, match="collective_agency"):
        audit.check_collective_agency_dependencies(deps)
