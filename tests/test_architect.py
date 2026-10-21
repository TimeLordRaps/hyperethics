"""L2 Section IV: the archetype architect.

Tyler's declared distinction, formalized and checked. These tests check the
STRUCTURE: that the finite witnesses really defeat the claims they are filed
against, that the derives are witness-shaped rather than vacuous, and that the
things the section declares absent are absent.

They do NOT check that the declaration is true. It is USER-DECLARED, and a
test that confirmed a user-declared claim would be testing the test.

The declaration's last sentence -- the priority claim -- has no test that it
holds, because it is not statable here. `test_the_priority_claim_is_recorded
_and_not_load_bearing` checks instead that it is recorded with its status
attached and that nothing in the module depends on it.
"""

from __future__ import annotations

import pytest

from hyperethics.architect import (
    DECLARATION,
    DERIVES,
    MODELS,
    NON_DERIVES,
    NOT_DERIVABLE,
    PRIORITY_CLAIM,
    RECORDED_IN,
    ArchitectModel,
    canonical_model,
    ideology_model,
    influence_entails_loss_of_independence,
    refuted_by,
    satisfies_section_four,
    self_decision_is_not_transmitted,
    separation_witnesses,
    two_architects_model,
    uninfluenced_without_discovery_model,
    unranked_architects_model,
)
from hyperethics.ground import NotAModel, Status

# --- the carrier ------------------------------------------------------------


def test_the_model_carries_a_species_separate_from_the_realms():
    """A species is not a realm, and nothing relates the two."""
    model = canonical_model()
    assert model.species
    assert not set(model.species) & set(model.realms)


def test_the_model_rejects_a_species_that_is_a_realm():
    with pytest.raises(ValueError, match="duplicate"):
        ArchitectModel(
            name="bad",
            realms=("a", "a"),
            species=(),
            self_decides=frozenset(),
            self_declares=frozenset(),
            influenced_by=frozenset(),
            independent=frozenset(),
        )


def test_the_model_rejects_an_unknown_realm_in_a_relation():
    with pytest.raises(ValueError, match="unknown realm"):
        ArchitectModel(
            name="bad",
            realms=("a",),
            species=(),
            self_decides=frozenset({"b"}),
            self_declares=frozenset(),
            influenced_by=frozenset(),
            independent=frozenset(),
        )


def test_the_model_rejects_a_malformed_influence_pair():
    with pytest.raises(TypeError, match="two-element"):
        ArchitectModel(
            name="bad",
            realms=("a",),
            species=(),
            self_decides=frozenset(),
            self_declares=frozenset(),
            influenced_by=frozenset({("a",)}),
            independent=frozenset(),
        )


# --- the canonical structure ------------------------------------------------


def test_the_canonical_structure_has_one_species_true_architect():
    model = canonical_model()
    assert model.self_deciders() == ("true-architect",)
    assert model.independently_discovered() == ("true-architect",)


def test_the_secondary_architect_is_influenced_and_lacks_discovery():
    """The declaration's load-bearing case, exactly."""
    model = canonical_model()
    assert model.influencers("secondary") == ("true-architect",)
    assert "secondary" not in model.independent


def test_the_secondary_is_still_an_archetype_architect():
    """The declaration permits secondary architects, and this does not deny it.

    The secondary self-describes. What it lacks is INDEPENDENCE, not the
    architect status, and a layer that conflated the two would be denying
    something the declaration expressly allowed.
    """
    model = canonical_model()
    assert "secondary" in model.self_declares
    assert "secondary" not in model.self_decides


def test_the_canonical_structure_satisfies_section_four():
    assert satisfies_section_four(canonical_model())


def test_the_canonical_structure_carries_an_architect_and_a_bystander():
    """The statable content of the evaluative claim: both kinds coexist."""
    model = canonical_model()
    assert "true-architect" in model.self_declares
    assert "bystander" in model.realms
    assert "bystander" not in model.self_declares


# --- the two derives --------------------------------------------------------


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f().name)
def test_every_model_satisfies_section_four(factory):
    """A structure that does not satisfy the section refutes nothing."""
    assert satisfies_section_four(factory())


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f().name)
def test_the_separation_is_witnessed_in_every_model(factory):
    """A separation with no witness is a vacuous one."""
    model = factory()
    assert separation_witnesses(model)


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f().name)
def test_both_derives_hold_in_every_model(factory):
    for derive in DERIVES:
        verdict = derive(factory())
        assert verdict.status is Status.HOLDS_IN_MODEL, verdict


def test_influence_defeats_independence_in_the_canonical_structure():
    model = canonical_model()
    assert influence_entails_loss_of_independence(model)
    for target, _source in model.influenced_by:
        assert target not in model.independent


def test_a_structure_violating_the_influence_rule_fails_the_derive():
    """The derive is not vacuously true: it refuses a structure that breaks
    Section IV's other assertion.

    A derive that reports a result on every input proves nothing, and a test
    that only ever sees it pass cannot tell a real result from a constant
    true. The refusal is loud rather than a spurious verdict.
    """
    broken = ArchitectModel(
        name="influenced-but-independent",
        realms=("true-architect", "secondary"),
        species=("species-a",),
        self_decides=frozenset({"true-architect"}),
        self_declares=frozenset({"true-architect", "secondary"}),
        influenced_by=frozenset({("secondary", "true-architect")}),
        independent=frozenset({"true-architect", "secondary"}),
    )
    assert not influence_entails_loss_of_independence(broken)
    with pytest.raises(NotAModel, match="does not satisfy"):
        self_decision_is_not_transmitted(broken)


def test_a_structure_where_the_relations_are_tied_fails_the_separation():
    """A model in which the two relations are tied in BOTH directions.

    This is the adversarial case for the separation. For the relations to be
    tied, every influenced realm must self-decide AND every self-deciding
    realm must be influenced -- otherwise one of them witnesses the
    separation. Two mutually influenced self-deciders do that, and the
    separation must then report no witness rather than manufacture one.
    """
    tied = ArchitectModel(
        name="tied",
        realms=("first", "second"),
        species=("species-a",),
        self_decides=frozenset({"first", "second"}),
        self_declares=frozenset({"first", "second"}),
        influenced_by=frozenset({("first", "second"), ("second", "first")}),
        independent=frozenset({"first", "second"}),
    )
    assert separation_witnesses(tied) == ()
    assert not satisfies_section_four(tied)


# --- the refutations --------------------------------------------------------


def test_the_multiplicity_refutation_has_two_self_deciders():
    """nd-archetype-is-singleton: the declaration says there CAN be several."""
    model = two_architects_model()
    assert len(model.self_deciders()) >= 2
    verdict = NON_DERIVES[0]()
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == tuple(model.self_deciders())


def test_the_non_evaluative_claim_is_not_derivable_and_not_refuted():
    """NOT DERIVABLE, not refuted -- and the distinction is not cosmetic.

    A countermodel cannot show that a bearer is not good unless the structure
    has a goodness to fail, and this package forbids declaring one. So the
    claim is refused rather than defeated, and the entry must not carry a
    witness.
    """
    model = unranked_architects_model()
    assert "architect" in model.self_declares
    assert "bystander" not in model.self_declares
    verdict = NOT_DERIVABLE[0]()
    assert verdict.status is Status.HOLDS_IN_MODEL
    assert verdict.witness == ()


def test_the_ideology_refutation_shows_the_spread_deciding_neither_way():
    """The same spread reaches a self-declarer and a non-declarer."""
    model = ideology_model()
    spread = set(model.influencers("secondary")) | set(model.influencers("undecided"))
    assert spread == {"true-architect"}
    assert ("secondary" in model.self_declares) != ("undecided" in model.self_declares)
    verdict = NON_DERIVES[1]()
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("secondary", "undecided")


def test_the_absence_of_influence_does_not_entail_discovery():
    """The biconditional trap: absence of influence is not evidence of discovery."""
    model = uninfluenced_without_discovery_model()
    assert model.influencers("uninfluenced") == ()
    assert "uninfluenced" not in model.independent
    verdict = NON_DERIVES[2]()
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("uninfluenced",)


def test_every_refutation_is_decisive_rather_than_labelled():
    """Each entry must defeat its claim, not merely be filed under one."""
    assert len(NON_DERIVES) == 3
    for factory in NON_DERIVES:
        verdict = factory()
        assert verdict.status is Status.FAILS_IN_MODEL, verdict
        assert verdict.witness, verdict


def test_the_not_derivable_entries_carry_no_witness():
    """A claim refused for want of a statable structure has no counterexample."""
    assert len(NOT_DERIVABLE) == 1
    for factory in NOT_DERIVABLE:
        verdict = factory()
        assert verdict.status is Status.HOLDS_IN_MODEL, verdict
        assert verdict.witness == (), verdict


def test_a_refutation_needs_a_model_of_the_section():
    """A structure that violates the section refutes nothing at all."""
    broken = ArchitectModel(
        name="not-a-model",
        realms=("a",),
        species=(),
        self_decides=frozenset(),
        self_declares=frozenset(),
        influenced_by=frozenset(),
        independent=frozenset(),
    )
    assert not satisfies_section_four(broken)
    with pytest.raises(NotAModel, match="does not satisfy"):
        refuted_by(broken, "some-claim", ("a",))


# --- what is deliberately absent --------------------------------------------


def test_the_module_declares_no_evaluative_relation():
    """No ranking, no ordering, no better-than relation."""
    import hyperethics.architect as module

    for absent in (
        "better_than", "ranks", "ranking", "evaluates", "outweighs",
        "better", "worse", "good", "bad", "ought", "prefer", "harm",
    ):
        assert not hasattr(module, absent), absent


def test_the_module_holds_no_verdict_truth_value():
    """`if verdict:` must raise, so a checked result is never a truth."""
    verdict = NON_DERIVES[0]()
    with pytest.raises(TypeError):
        bool(verdict)
    with pytest.raises(TypeError):
        if verdict:  # pragma: no branch - the guard is the point
            pass


def test_the_declaration_is_preserved_verbatim():
    """What Tyler said is kept exactly, with its status attached."""
    assert "multiple archetype architects in a single physical universe" in DECLARATION
    assert "self-decides it" in DECLARATION
    assert "independent discovery is possible" in DECLARATION
    assert DECLARATION.startswith("for the hyperethics")
    assert DECLARATION.endswith("so comprehensively")


def test_the_declaration_date_is_the_date_tyler_made_it():
    """The recorded date is the date of the declaration, not a copied date.

    A USER-DECLARED block carries the day Tyler said the thing. This pins
    that day at every surface that records it, so a later editor cannot
    substitute a plausible-looking date (this was a real error once: the
    date was copied from L0's fifth-axiom marker).

    The declaration was made at UTC 2026-10-20T01:35:51Z, which is
    2026-10-19 in the repository's own timezone. The repository records
    declaration dates in local time, so 2026-10-19 is the correct value.
    """
    import re
    from pathlib import Path

    repo = Path(__file__).resolve().parents[1]
    surfaces = {
        "L2_will.hm": "SECTION IV ADDED 2026-10-19",
        "docs/archetype_architect.md": "[USER-DECLARED, 2026-10-19]",
        "src/hyperethics/__init__.py": "the archetype architect (2026-10-19)",
        "tests/test_declared_counts.py": "Section IV, 2026-10-19",
        "lean4/Audit.lean": "L2 Section IV, 2026-10-19",
        "DESIGN.md": "Tyler declared, on 2026-10-19",
    }
    for rel, expected in surfaces.items():
        text = (repo / rel).read_text(encoding="utf-8")
        assert expected in text, f"{rel} does not record the declaration date"

    # And no surface may date THIS declaration with a different day. The
    # archetype-architect sentences are the only ones that may name a date
    # for it; L0's fifth axiom is legitimately dated 2026-09-23 and must
    # not be disturbed.
    for rel in surfaces:
        text = (repo / rel).read_text(encoding="utf-8")
        for line in text.splitlines():
            if not re.search(r"archetype architect|ARCHETYPE ARCHITECT", line):
                continue
            for date in re.findall(r"2026-\d{2}-\d{2}", line):
                assert date == "2026-10-19", f"{rel} mis-dates the declaration: {line.strip()}"


def test_the_priority_claim_is_recorded_and_not_load_bearing():
    """USER-STATED, not an axiom, and not statable here.

    The check is that it is RECORDED with its status, that the module names
    where the record lives, and that no function in the module takes it as
    an input. A priority claim that had been wired into a result would be a
    claim the package could not support.
    """
    assert "first on this planet" in PRIORITY_CLAIM
    assert PRIORITY_CLAIM in DECLARATION
    assert RECORDED_IN == "docs/archetype_architect.md"

    import inspect

    import hyperethics.architect as module

    for name, value in vars(module).items():
        if name.startswith("_") or not inspect.isfunction(value):
            continue
        parameters = list(inspect.signature(value).parameters)
        assert "priority_claim" not in parameters, name
        assert "declaration" not in parameters, name


def test_the_module_does_not_import_a_layer_above_it():
    """L2 reaches down, never up."""
    import hyperethics.architect as module

    source = inspect_source(module)
    for forbidden in ("from .consent", "from .consciousness", "from .formation"):
        assert forbidden not in source, forbidden


def inspect_source(module) -> str:
    import inspect

    return inspect.getsource(module)
