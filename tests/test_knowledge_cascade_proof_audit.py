"""The Lean knowledge-cascade translation must be complete, audited and labelled.

`lean4/Hyperethics/KnowledgeCascade.lean` translates the 2026-12-12 working note
"Knowledge cascades and will in hyperethics". These tests pin three things the
kernel cannot: that the audit inventories every result in the module, that the
invariance proposal the note marks as Claude's stays a definition rather than a
theorem, and that the user-declared vocabulary (the four named cases and the two
channels) is the vocabulary the module states. The three will axes moved to
`L2Will` on 2026-12-13 and are pinned in `tests/test_will_proof_audit.py`.
"""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "lean4/Hyperethics/KnowledgeCascade.lean"
PREFIX = "Hyperethics.KnowledgeCascade."
REQUIRED = {
    "knownIffAllThree",
    "admissibleStanceIsItsRow",
    "oneChannelCannotKnowFalseAndBelieve",
    "fifthCaseIsConsistentOnlyAcrossChannels",
    "ratingFaithful",
    "cascadesCanCrossLayers",
    "cascadeSound",
    "cascadeComplete",
    "crossingLayersNeedsACrossLink",
    "longerCascadeKeepsRatedIdeas",
    "conjectureIsNotForced",
}


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("knowledge_cascade_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = MODULE.read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return source, names, {PREFIX + name: ("knowledge_cascade", set()) for name in names}


def test_every_result_is_reported_by_audit_lean_and_checked(audit):
    _, names, deps = dependencies()
    assert REQUIRED <= names
    report = (ROOT / "lean4/Audit.lean").read_text(encoding="utf-8")
    reported = set(re.findall(r"HE_AXIOMS_BEGIN:knowledge_cascade:" + re.escape(PREFIX) + r"(\w+)", report))
    assert reported == names
    audit.check_knowledge_cascade_dependencies(deps)


def test_module_is_built_by_the_library():
    library = (ROOT / "lean4/Hyperethics.lean").read_text(encoding="utf-8")
    assert "import Hyperethics.KnowledgeCascade" in library


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_dependency_inventory_rejects_missing_or_misclassified_proof(audit, mutation):
    _, _, deps = dependencies()
    name = PREFIX + "fifthCaseIsConsistentOnlyAcrossChannels"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("knowledge_cascade", {"Hyperethics.axImmanence"})
    elif mutation == "wrong_kind":
        deps[name] = ("alternative", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("knowledge_cascade", set())
    with pytest.raises(audit.AuditFailure, match="knowledge_cascade"):
        audit.check_knowledge_cascade_dependencies(deps)


def test_module_declares_no_axiom_and_admits_nothing(audit):
    code = audit.strip_comments(MODULE.read_text(encoding="utf-8"))
    assert not re.search(r"(?m)^\s*axiom\s", code)
    for token in audit.ADMISSION_TOKENS:
        assert not re.search(rf"\b{token}\b", code)


def test_invariance_proposal_stays_a_conjecture():
    """The note marks the invariance link as Claude's proposal, not Tyler's claim.

    It must be a definition that results take as a named hypothesis, never a
    theorem or an axiom that something rests on without saying so.
    """
    source = MODULE.read_text(encoding="utf-8")
    assert re.search(r"(?m)^def InvariantWillsHold\b", source)
    assert not re.search(r"(?m)^(theorem|axiom) InvariantWillsHold\b", source)
    block = source.split("def InvariantWillsHold", 1)[0].rsplit("/--", 1)[1]
    assert "CONJECTURE" in block and "NOT Tyler's" in block
    for result in ("invariantWillSurvivesAnyCascade", "invariantWillLeavesDecisionToOtherInputs"):
        header = source.split(f"theorem {result}", 1)[1].split(":=", 1)[0]
        assert "InvariantWillsHold move" in header


def test_user_declared_vocabulary_is_the_stated_vocabulary():
    source = MODULE.read_text(encoding="utf-8")

    def constructors(kind):
        block = source.split(f"inductive {kind} where", 1)[1].split("deriving", 1)[0]
        return tuple(re.findall(r"(?m)^  \| ([\w«»]+)", block))

    assert constructors("Case") == (
        "known", "trueUnknownBelief", "unheldTruth", "falseBelief", "unheldFalsehood",
    )
    assert constructors("Channel") == ("experience", "reasoning")
    # Will is L2's now, used here and not redefined.
    assert "import Hyperethics.L2Will" in source
    for kind in ("TimeAxis", "Progression", "Invariance"):
        assert f"inductive {kind} where" not in source
    assert "structure WillPoint" not in source and "structure Point" not in source
    assert "will : Point Q" in source


def test_readme_separates_declarations_from_modelling_choices():
    readme = (ROOT / "lean4/README.md").read_text(encoding="utf-8")
    section = readme.split("## Knowledge cascades and will", 1)[1].split("\n## ", 1)[0]
    for heading in ("Tyler's statements", "Modelling choices", "Conjecture"):
        assert heading in section
