"""L1 entity: the class, the language mediation, and what stays open.

These tests check the entity layer only. They check that the class definition
has two working limbs, that the theory-of-mind route is language-bound, that the
class itself is NOT language-bound, and that nothing here quietly turns
entity-hood into standing.

The tests at the end are refusals: no evaluative vocabulary, no borrowed
electrical term, and no claim that defining a class closed L2's seam.
"""

from __future__ import annotations

import pytest

from hyperethics.entity import (
    AXIOM_NAMES,
    AXIOMS,
    DERIVES,
    INDEPENDENCE_MODELS,
    MODELS,
    EntityModel,
    NotAnEntityModel,
    ax_entity_class,
    ax_entity_is_will_representable,
    ax_subjectify_via_tom,
    ax_tom_via_language,
    canonical_model,
    check_axioms,
    check_derives,
    d_entity_decides,
    d_entity_has_a_will_representation,
    d_entity_subjectifiable,
    d_entity_via_tom_is_linguistic,
    d_tom_decider_has_a_will_representation,
    d_tom_decider_is_entity,
    d_will_representable_decides,
    d_will_representable_is_subjectifiable,
    decision_is_subjectification,
    entities_are_linguistic,
    entity_refuted_by,
    failed_axioms,
    is_model,
    linguistic_model,
    subjectifiable_decides,
    without_entity_class,
    without_entity_is_will_representable,
    without_subjectify_via_tom,
    without_tom_via_language,
)
from hyperethics.ground import NotAModel, Status

# --- the structure ----------------------------------------------------------


def test_the_layer_has_exactly_four_axioms():
    assert len(AXIOMS) == len(AXIOM_NAMES) == 4
    assert AXIOM_NAMES == (
        "ax-entity-class", "ax-subjectify-via-tom", "ax-tom-via-language",
        "ax-entity-is-will-representable",
    )


def test_the_canonical_structure_satisfies_every_axiom():
    model = canonical_model()
    assert is_model(model)
    assert failed_axioms(model) == ()
    assert all(v.status is Status.HOLDS_IN_MODEL for v in check_axioms(model))


def test_every_derive_holds_in_every_model_of_the_axioms():
    for build in MODELS:
        model = build()
        assert is_model(model), model.name
        for verdict in check_derives(model):
            assert verdict.status is Status.HOLDS_IN_MODEL, (model.name, verdict.claim)


def test_a_model_rejects_predicates_over_unknown_objects():
    with pytest.raises(ValueError):
        EntityModel(
            name="bad", objects=("a",), decides=frozenset({"b"}),
            subjectifiable=frozenset(), tom_representable=frozenset(),
            linguistic=frozenset(), entities=frozenset(),
            will_representable=frozenset(),
        )


def test_the_class_is_carried_as_data_so_its_axiom_can_fail():
    """A constraint that cannot fail is not being checked.

    `entities` is a field rather than a computed property, which is exactly what
    makes `ax-entity-class` falsifiable. `without_entity_class` falsifies it.
    """
    verdict = ax_entity_class(without_entity_class())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("opaque-decider",)


# --- the derives ------------------------------------------------------------


def test_every_entity_decides_and_is_subjectifiable():
    model = canonical_model()
    assert d_entity_decides(model).status is Status.HOLDS_IN_MODEL
    assert d_entity_subjectifiable(model).status is Status.HOLDS_IN_MODEL


def test_a_representable_decider_is_an_entity():
    """Tyler's program case, derived rather than carved out beside the class."""
    model = canonical_model()
    assert "deciding-program" in model.decides
    assert "deciding-program" in model.tom_representable
    assert "deciding-program" in model.entities
    assert d_tom_decider_is_entity(model).status is Status.HOLDS_IN_MODEL


def test_the_theory_of_mind_route_is_language_bound():
    """THE CENTRAL RESULT of the layer."""
    assert d_entity_via_tom_is_linguistic(canonical_model()).status is Status.HOLDS_IN_MODEL


def test_the_layer_states_eight_derives():
    assert len(DERIVES) == 8


# --- independence: each axiom is priced -------------------------------------


def test_each_independence_model_fails_exactly_its_own_axiom():
    expected = {
        "without-entity-class": "ax-entity-class",
        "without-subjectify-via-tom": "ax-subjectify-via-tom",
        "without-tom-via-language": "ax-tom-via-language",
        "without-entity-is-will-representable": "ax-entity-is-will-representable",
    }
    for build in INDEPENDENCE_MODELS:
        model = build()
        assert failed_axioms(model) == (expected[model.name],), model.name


def test_dropping_the_language_assumption_breaks_what_depended_on_it():
    """Deleting the assumption does not leave the rest standing.

    This is the only service a mechanization can perform for an assumption it
    cannot defend: show what goes with it, and where.
    """
    model = without_tom_via_language()
    assert ax_tom_via_language(model).status is Status.FAILS_IN_MODEL
    verdict = d_entity_via_tom_is_linguistic(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("deciding-program",)


def test_dropping_the_tom_route_leaves_a_representable_decider_outside_the_class():
    model = without_subjectify_via_tom()
    assert ax_subjectify_via_tom(model).status is Status.FAILS_IN_MODEL
    assert d_tom_decider_is_entity(model).status is Status.FAILS_IN_MODEL


# --- the second declaration: coextension, not possession --------------------


def test_the_modality_is_carried_as_data_so_the_coextension_can_fail():
    """Same discipline as `entities`: a constraint that cannot fail is not checked.

    If `will_representable` were computed from `entities` the second declaration
    would be a definition wearing an axiom's clothes, and no structure could
    witness its cost.
    """
    verdict = ax_entity_is_will_representable(without_entity_is_will_representable())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("inert-subject",)


def test_a_will_representable_object_decides_and_is_subjectifiable():
    """The class definition is recovered through the modality, both limbs.

    This is what the coextension buys: the second declaration reaches the same
    two conjuncts Tyler's first description named, so it adds a way in rather
    than a second class.
    """
    model = canonical_model()
    assert d_will_representable_decides(model).status is Status.HOLDS_IN_MODEL
    assert d_will_representable_is_subjectifiable(model).status is Status.HOLDS_IN_MODEL


def test_every_entity_has_a_will_representation_by_whatever_route():
    model = canonical_model()
    assert d_entity_has_a_will_representation(model).status is Status.HOLDS_IN_MODEL
    assert d_tom_decider_has_a_will_representation(model).status is Status.HOLDS_IN_MODEL


def test_dropping_the_coextension_readmits_a_non_decider():
    """What the second declaration costs, shown at a named object.

    Without it `inert-subject` is will-representable and decides nothing, so the
    modality stops recovering the class. Same service the language assumption
    gets: the assumption is not defended, its price is displayed.
    """
    model = without_entity_is_will_representable()
    assert "inert-subject" in model.will_representable
    assert "inert-subject" not in model.decides
    verdict = d_will_representable_decides(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("inert-subject",)


def test_the_two_readings_of_the_second_declaration_come_apart():
    """It is stated on the class, and that is a choice with a witness.

    The alternative reading -- will-representable exactly when subjectifiable --
    is a one-axiom change recorded in L1_entity.hm. `inert-subject` is where the
    two disagree, so the choice is not a matter of phrasing.
    """
    model = canonical_model()
    assert "inert-subject" in model.subjectifiable
    assert "inert-subject" not in model.will_representable
    assert model.will_representable == model.entities
    assert model.will_representable < model.subjectifiable


def test_representation_is_not_possession():
    """GC-8, kept open on the mechanical side.

    A will-representation is the will that REPRESENTS an object. This module
    offers no way to obtain the will an object BEARS, and `EntityModel` carries
    membership rather than any will, so nothing here can be mistaken for having
    closed the L2 seam from the other side.
    """
    import hyperethics.entity as module

    model = canonical_model()
    assert not hasattr(module, "will_of")
    assert not hasattr(module, "will_representation_of")
    assert isinstance(model.will_representable, frozenset)
    assert all(isinstance(obj, str) for obj in model.will_representable)


# --- the two conclusive separations -----------------------------------------


def test_deciding_is_cheap():
    """THE CHEAPNESS RESULT. One countermodel settles a universal claim.

    The L1 member of a family: creation is cheap at L0 (`rival` creates a realm
    it does not inhabit), self-ascription is cheap at L2
    (`default-functional-entity` represents as creator with an externally sourced
    invariant will), deciding is cheap here.
    """
    model = canonical_model()
    verdict = decision_is_subjectification(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("opaque-decider",)
    report = entity_refuted_by("making decisions entails being subjectifiable", verdict, model)
    assert report.startswith("REFUTED:")
    assert "opaque-decider" in report


def test_subjectifiability_does_not_entail_deciding():
    model = canonical_model()
    verdict = subjectifiable_decides(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("inert-subject",)


def test_both_limbs_of_the_class_definition_are_load_bearing():
    """Neither conjunct implies the other, so the class is narrower than each."""
    model = canonical_model()
    assert decision_is_subjectification(model).status is Status.FAILS_IN_MODEL
    assert subjectifiable_decides(model).status is Status.FAILS_IN_MODEL
    assert model.entities < model.decides | model.subjectifiable


# --- the open problem, kept open --------------------------------------------


def test_the_class_is_not_language_bound_even_though_the_route_is():
    """The axioms do not rule out a non-linguistic entity.

    They also do not produce one. What this shows is that the class is wider than
    the theory-of-mind route, so binding the route to language does not bind the
    class to it.
    """
    model = canonical_model()
    assert d_entity_via_tom_is_linguistic(model).status is Status.HOLDS_IN_MODEL
    verdict = entities_are_linguistic(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("nonlinguistic-subject",)


def test_the_axioms_do_not_choose_between_the_two_readings():
    """Both structures satisfy all four axioms and disagree about the class.

    That undecidedness is nd-nonlinguistic-subjectification seen from the model
    side: the theory as stated does not settle whether language carries every
    first perspective.
    """
    wide, narrow = canonical_model(), linguistic_model()
    assert is_model(wide) and is_model(narrow)
    assert entities_are_linguistic(wide).status is Status.FAILS_IN_MODEL
    assert entities_are_linguistic(narrow).status is Status.HOLDS_IN_MODEL


def test_a_finite_structure_cannot_settle_whether_such_an_object_exists():
    """A model is a formal object. The open problem is about the world.

    `nonlinguistic-subject` shows the AXIOMS admit one. It is not evidence that
    anything answers to it, and the test exists so that a reader who found the
    witness cannot mistake it for a solution to the problem Tyler named.
    """
    model = canonical_model()
    assert "nonlinguistic-subject" in model.entities
    assert "nonlinguistic-subject" not in model.tom_representable
    assert "nonlinguistic-subject" not in model.linguistic


# --- refusals ---------------------------------------------------------------


def test_a_non_model_refutes_nothing():
    model = without_entity_class()
    verdict = decision_is_subjectification(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    with pytest.raises(NotAnEntityModel):
        entity_refuted_by("anything at all", verdict, model)


def test_the_layer_shares_the_ground_layers_refusal_contract():
    assert issubclass(NotAnEntityModel, NotAModel)
    with pytest.raises(TypeError):
        bool(ax_entity_class(canonical_model()))


def test_entity_hood_is_not_evaluative():
    """No public name in this module ranks anything.

    The mechanical half of nd-entity-is-evaluative. The substantive half is that
    no primitive in the package compares two objects for standing, so there is
    nothing to derive a ranking from.
    """
    import hyperethics.entity as module

    evaluative = ("good", "ought", "prefer", "value", "harm", "choose")
    for name in (n for n in dir(module) if not n.startswith("_")):
        assert not any(word in name.lower() for word in evaluative), name


def test_the_vocabulary_of_this_layer_borrows_no_electrical_term():
    import hyperethics.entity as module

    borrowed = ("induct", "ohm", "henry", "farad", "volt", "capacit", "resist")
    for name in (n for n in dir(module) if not n.startswith("_")):
        assert not any(word in name.lower() for word in borrowed), name


def test_the_class_does_not_claim_to_close_the_seam():
    """This layer neither closes the seam nor reaches down to narrow it.

    nd-entity-closes-the-seam records that narrowing the domain of an assumed map
    to a class whose membership is itself unsettled relocates the assumption
    rather than retiring it. The 2026-09-21 reordering put entity BELOW will and
    the narrowing is applied now, but it is applied from above -- `L2_will.hm`
    declares the narrow domain and `Hyperethics.Seam` carries it. Nothing in this
    module does it, and the Python package declares no `will_of` at all, so there
    is nothing here to narrow.

    The last assertion is the mechanical half of a prose claim `L2_will.hm` now
    makes explicitly: the seam is the ONLY line of that file naming an L1 term,
    and the tensor, the roles and the discriminator are stated without one.
    """
    import hyperethics.entity as module
    import hyperethics.will as will_module

    assert not hasattr(module, "will_of")
    assert not hasattr(will_module, "is_entity")
    assert "entity" not in {n.lower() for n in dir(will_module) if not n.startswith("_")}
