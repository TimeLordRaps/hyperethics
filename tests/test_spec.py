"""The L2 spec file and the code agree about what exists and what was declared.

`L2_governance.hm` is prose, and the translator leaves its axioms and derives
untranslated, so nothing mechanical ties it to the code. These tests are that tie,
and they are deliberately small: they check that the spec names things the code and
tests also name, and that the user's words are in it exactly as spoken.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "docs" / "governance-profile"
SPEC = (PROFILE / "L2_governance.hm").read_text(encoding="utf-8")
README = (PROFILE / "README.md").read_text(encoding="utf-8")

DECLARATION = (
    "Very important no power that is corrupting should be allowable in any formal "
    "governance system, this rule should allow us to formalize laws and things in "
    "hyperethics"
)
REASON = (
    "Otherwise the system is self-toppling either from inside with shadow control "
    "or from outside with explicit or implicit control"
)


def flat(text: str) -> str:
    """Collapse comment markers and whitespace so a wrapped quotation can be matched."""
    return " ".join(re.sub(r"^\s*--", " ", text, flags=re.M).split())


def declared(kind: str) -> list[str]:
    return re.findall(rf"^{kind} ([a-z0-9-]+):", SPEC, flags=re.M)


def sources() -> str:
    parts = []
    for folder in ("src", "tests"):
        for path in sorted((ROOT / folder).rglob("*.py")):
            if path.name != "test_spec.py":
                parts.append(path.read_text(encoding="utf-8"))
    return "\n".join(parts)


def test_the_spec_declares_one_axiom_and_the_derives_the_code_checks():
    assert declared("axiom") == ["ax-no-corrupting-power"]
    assert declared("derive") == [
        "d-corruption-is-exemption", "d-rule-pays-for-universal-immanence",
        "d-rule-is-satisfiable-with-l0", "d-no-apex", "d-resilience",
        "d-no-silent-spread", "d-rule-is-self-applying", "d-closure-under-enactment",
        "d-hidden-command-bound", "d-capture-laws",
    ]
    assert declared("non-derive") == [
        "nd-admissible-implies-unbreakable", "nd-declared-implies-actual",
        "nd-every-corrupting-power-topples", "nd-checks-never-hurt",
        "nd-pairwise-profit-free-implies-bundle-profit-free", "nd-disclosure-cures",
        "nd-good-from-admissibility",
    ]
    assert declared("open") == ["nd-adequacy-of-the-capture-model", "nd-implicit-control"]


def test_every_name_the_spec_declares_is_named_by_the_code_or_its_tests():
    text = sources()
    names = (declared("axiom") + declared("derive") + declared("non-derive")
             + declared("open"))
    missing = [name for name in names if name not in text]
    assert not missing, f"declared in the spec and named nowhere else: {missing}"


def test_the_spec_carries_the_declaration_and_its_reason_exactly_as_given():
    text = flat(SPEC)
    assert DECLARATION in text
    assert REASON in text
    assert "Tyler Roost, 2026-10-11" in text


def test_the_readme_carries_the_declaration_and_its_reason_exactly_as_given():
    text = " ".join(README.replace(">", " ").split())
    assert DECLARATION in text
    assert REASON in text


@pytest.mark.parametrize("gc", [f"GC-{n}" for n in range(9)])
def test_the_spec_grades_every_graduation_criterion(gc):
    assert re.search(rf"{gc}: ", SPEC)


def test_the_spec_is_honest_about_its_status():
    text = flat(SPEC)
    for admission in (
        "adopted here and not derived",
        "Model checking CONFIRMS nothing universally",
        "This layer does not graduate as a theory of governance",
        "the translator leaves axioms and derives in this dialect untranslated",
    ):
        assert admission in text, admission


def test_the_spec_declares_no_evaluative_primitive():
    primitives = re.findall(r"^(?:primitive|opaque) ([a-zA-Z0-9-]+) ::", SPEC, flags=re.M)
    assert primitives
    for banned in ("good", "ought", "prefer", "value", "harm", "choose"):
        assert banned not in [p.lower() for p in primitives]
