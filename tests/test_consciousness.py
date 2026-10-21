"""L3 consciousness: the mind class, the three cointeractions, and the bridge.

These tests check the consciousness layer only. They check that the mind class
has two working limbs, that all three kinds of cointeraction are admitted and
none is forced, that a bridge is built by willfield modelling and runs one way,
and that a bridge need not land at any index of L2's temporal chain.

They also check that this layer consumes L1 rather than sitting on it: a
structure whose entity class is broken refutes nothing here, and two derives
reach their conclusions through L1's axioms.

The tests at the end are refusals: no evaluative vocabulary, no borrowed
electrical term, no claim that the seam below was closed, and no entity handed a
mind for free.
"""

from __future__ import annotations

import pathlib

import pytest

from hyperethics.consciousness import (
    AXIOM_NAMES,
    AXIOMS,
    DERIVES,
    INDEPENDENCE_MODELS,
    INDICES,
    MODELS,
    REALITY_KINDS,
    MindModel,
    NotAMindModel,
    areality_is_thought,
    ax_bridge_at_refines,
    ax_bridge_is_minded,
    ax_bridge_via_willfield,
    ax_cointeraction_is_minded,
    ax_consciousness_precedes_time,
    ax_construction_is_minded,
    ax_entity_cointeraction_is_willful,
    ax_language_reaches_the_entity,
    ax_mind_class,
    ax_thought_class,
    ax_thought_is_areal,
    bridge_is_pointwise,
    bridge_is_symmetric,
    canonical_model,
    check_axioms,
    check_derives,
    cointeraction_is_forced,
    concretized_model,
    conscious_converges,
    consciousness_is_timed,
    convergence_is_conscious,
    d_cointeracted_entity_decides,
    d_cointeracted_entity_is_an_entity,
    d_cointeracted_entity_is_will_representable,
    d_reflection_in_thought_is_areal,
    d_thought_entails_consciousness,
    d_willfield_modeled_entity_has_a_minded_medium,
    d_willfield_modeling_bridges,
    every_entity_is_minded,
    every_mind_pair_is_bridged,
    every_mind_reflects,
    every_mind_thinks,
    failed_axioms,
    is_model,
    language_reflection_is_thoughtful,
    mind_refuted_by,
    reflective_model,
    reflects,
    reflects_in_language,
    reflects_in_thought,
    self_bridged_model,
    self_modeling_is_other_modeling,
    self_modeling_is_reflection,
    solitary_model,
    thought_is_linguistic,
    thought_reflection_is_linguistic,
    without_entity_cointeraction_is_willful,
)
from hyperethics.entity import EntityModel
from hyperethics.entity import canonical_model as entity_canonical
from hyperethics.ground import NotAModel, Status


def _despite_english(name: str) -> str:
    """A declaration name, lowered, with one English collision removed.

    THE GUARD IS SUBSTRING-BASED AND STAYS THAT WAY. "ought" inside a longer word
    is exactly the kind of thing it should catch, so it is not weakened to word
    boundaries. But "thought" contains "ought" and is not an evaluative term, and
    the second declaration put thought at this layer.

    Removing the literal word is the smallest change that keeps the guard tight:
    a name like `thoughtful_ought` still trips it, because what is left after the
    removal still contains "ought".
    """
    return name.lower().replace("thought", "")

# --- the structure ----------------------------------------------------------


def test_the_layer_has_exactly_eleven_axioms():
    """Six from the first declaration, five from the second.

    The order is the declaration order, and the report is keyed to it.
    """
    assert len(AXIOMS) == len(AXIOM_NAMES) == 11
    assert AXIOM_NAMES == (
        "ax-mind-class",
        "ax-cointeraction-is-minded",
        "ax-entity-cointeraction-is-willful",
        "ax-bridge-is-minded",
        "ax-bridge-via-willfield",
        "ax-bridge-at-refines",
        "ax-consciousness-precedes-time",
        "ax-construction-is-minded",
        "ax-thought-class",
        "ax-thought-is-areal",
        "ax-language-reaches-the-entity",
    )


def test_every_canonical_structure_is_a_model():
    for build in MODELS:
        model = build()
        assert is_model(model), (model.name, failed_axioms(model))


def test_every_derive_holds_in_every_model():
    for build in MODELS:
        model = build()
        for verdict in check_derives(model):
            assert verdict.status is Status.HOLDS_IN_MODEL, (model.name, verdict.claim)


def test_each_independence_structure_fails_exactly_its_own_axiom():
    """One structure per axiom, and each breaks only the axiom it is named for.

    An independence structure that broke two axioms would not show what the first
    one buys, because the second failure could be doing the work.
    """
    for build in INDEPENDENCE_MODELS:
        model = build()
        expected = model.name.removeprefix("without-")
        assert failed_axioms(model) == (f"ax-{expected}",), model.name


def test_the_three_indices_are_bare_names_in_derivative_order():
    """`Index` carries no order, no metric and no direction.

    The tuple records the three state components of L2's chain and nothing more.
    Anything that gave it structure would let nd-consciousness-precedes-time be
    written down, and writing it down would be inventing the content.
    """
    assert INDICES == ("past", "present", "future")


# --- the mind class ---------------------------------------------------------


def test_a_mind_is_a_convergence_in_a_conscious_medium():
    model = canonical_model()
    assert ax_mind_class(model).status is Status.HOLDS_IN_MODEL
    assert model.minds == frozenset({"self-modeling-mind", "high-tom-mind"})


def test_both_limbs_of_the_class_are_load_bearing():
    """Neither conjunct implies the other, so the class is narrower than each.

    `unconverged-medium` is conscious without converging; `converged-nonconscious`
    converges without being conscious. Neither is a mind, and each refutes one
    direction conclusively.
    """
    model = canonical_model()
    left = conscious_converges(model)
    right = convergence_is_conscious(model)
    assert left.status is Status.FAILS_IN_MODEL
    assert right.status is Status.FAILS_IN_MODEL
    assert left.witness == ("unconverged-medium",)
    assert right.witness == ("converged-nonconscious",)
    assert "REFUTED" in mind_refuted_by("every conscious medium converges", left, model)


def test_convergence_alone_does_not_deliver_consciousness():
    """The limb that matters most, stated on its own.

    A convergence of will states is a structural fact about L2's chain. If it
    sufficed for consciousness, this layer would have derived the hard half from
    the easy one, and the countermodel is the check that it did not.
    """
    model = canonical_model()
    assert "converged-nonconscious" in model.converges
    assert "converged-nonconscious" not in model.conscious
    assert "converged-nonconscious" not in model.minds


# --- the three cointeractions ------------------------------------------------


def test_all_three_kinds_of_cointeraction_are_admitted():
    """A mind with itself, a mind with another mind, and a mind with an entity."""
    model = canonical_model()
    assert ("self-modeling-mind", "self-modeling-mind") in model.cointeracts
    assert ("high-tom-mind", "self-modeling-mind") in model.cointeracts
    assert ("high-tom-mind", "deciding-program") in model.cointeracts_entity
    assert ax_cointeraction_is_minded(model).status is Status.HOLDS_IN_MODEL
    assert ax_entity_cointeraction_is_willful(model).status is Status.HOLDS_IN_MODEL
    assert is_model(model)


def test_no_kind_of_cointeraction_is_forced():
    """"CAN cointeract" is a capacity, not a relation that holds.

    The canonical structure exhibits all three kinds and the solitary structure
    exhibits none, and both satisfy every axiom. The axioms therefore admit all
    three and force none.
    """
    assert cointeraction_is_forced(canonical_model()).status is Status.HOLDS_IN_MODEL
    model = solitary_model()
    verdict = cointeraction_is_forced(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert "REFUTED" in mind_refuted_by("every mind cointeracts", verdict, model)


def test_the_third_kind_lands_in_the_entity_class_and_costs_l1():
    """A cointeracted entity decides and is will-representable, through L1.

    This is the layer reaching DOWN into L1 for a conclusion, which is what the
    2026-09-21 reordering makes possible. Both facts are about `deciding-program`
    and neither is stated at this layer: they come from `ax-entity-class` and
    `ax-entity-is-will-representable`.
    """
    model = canonical_model()
    assert d_cointeracted_entity_is_an_entity(model).status is Status.HOLDS_IN_MODEL
    assert d_cointeracted_entity_decides(model).status is Status.HOLDS_IN_MODEL
    assert (
        d_cointeracted_entity_is_will_representable(model).status
        is Status.HOLDS_IN_MODEL
    )
    assert "deciding-program" in model.base.decides
    assert "deciding-program" in model.base.will_representable


def test_dropping_the_third_kind_costs_membership_and_not_deciding():
    """The axiom buys class membership, and the countermodel shows precisely that.

    `opaque-decider` decides. What it cannot do is be occupied from the inside, so
    L1 keeps it out of the class. Deleting `ax-entity-cointeraction-is-willful`
    lets a mind cointeract with it: membership and will-representability fail,
    and deciding survives.
    """
    model = without_entity_cointeraction_is_willful()
    assert ax_entity_cointeraction_is_willful(model).status is Status.FAILS_IN_MODEL
    assert d_cointeracted_entity_is_an_entity(model).status is Status.FAILS_IN_MODEL
    assert (
        d_cointeracted_entity_is_will_representable(model).status
        is Status.FAILS_IN_MODEL
    )
    assert d_cointeracted_entity_decides(model).status is Status.HOLDS_IN_MODEL


# --- modelling and the bridge ------------------------------------------------


def test_self_modeling_does_not_reach_another_mind():
    """THE CHEAPNESS RESULT AT L3, and the fourth member of the family.

    "Most human minds model only themselves". `self-modeling-mind` models itself
    and nothing else inside a structure satisfying every axiom, so the claim that
    self-modelling reaches something else is refuted conclusively.
    """
    model = canonical_model()
    verdict = self_modeling_is_other_modeling(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("self-modeling-mind",)
    assert "REFUTED" in mind_refuted_by(
        "a mind that models itself models something else", verdict, model
    )


def test_willfield_modeling_builds_the_bridge():
    """The bridge is reached by modelling, not stipulated.

    `high-tom-mind` models the willfield of `deciding-program`, and the bridge it
    has is to that entity's medium. Nothing else in the structure produces a
    bridge.
    """
    model = canonical_model()
    assert ("high-tom-mind", "deciding-program") in model.willfield_modeled
    assert model.medium("deciding-program") == "self-modeling-mind"
    assert model.bridge == frozenset({("high-tom-mind", "self-modeling-mind")})
    assert ax_bridge_via_willfield(model).status is Status.HOLDS_IN_MODEL
    assert d_willfield_modeling_bridges(model).status is Status.HOLDS_IN_MODEL


def test_modeling_reaches_minds_and_does_not_manufacture_them():
    """You can only bridge to an entity whose medium is ALREADY a mind.

    From `ax-bridge-via-willfield` and `ax-bridge-is-minded` together. A high
    theory of mind is not a way of conferring mindhood on what it is aimed at, and
    this is the result that says so.
    """
    model = canonical_model()
    assert (
        d_willfield_modeled_entity_has_a_minded_medium(model).status
        is Status.HOLDS_IN_MODEL
    )
    assert ax_bridge_is_minded(model).status is Status.HOLDS_IN_MODEL
    assert model.medium("deciding-program") in model.minds


def test_the_bridge_runs_one_way():
    """REFUTED: a bridge does not hold back the way it came.

    Willfield modelling is something one medium does to one entity, and nothing
    gives the entity's medium a return path. The declaration's "between our minds"
    reads symmetric; this formalization is deliberately weaker, and the asymmetry
    is exhibited rather than assumed.
    """
    model = canonical_model()
    verdict = bridge_is_symmetric(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("high-tom-mind", "self-modeling-mind")
    assert ("self-modeling-mind", "high-tom-mind") not in model.bridge


def test_two_minds_need_not_be_bridged_at_all():
    """REFUTED, and it is what keeps L1's open problem open.

    A layer that bridged every pair of minds linguistically would have settled,
    from above and by assertion, whether there is a first perspective language
    does not carry.
    """
    model = solitary_model()
    verdict = every_mind_pair_is_bridged(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert "REFUTED" in mind_refuted_by("any two minds are bridged", verdict, model)


# --- the time result ---------------------------------------------------------


def test_a_bridge_need_not_land_at_any_index():
    """THE TIME RESULT: "hard to concretize in real time, easier across time".

    The canonical structure carries a bridge that holds at no index of L2's chain
    and satisfies every axiom, so the claim that every bridge concretizes is
    refuted conclusively.
    """
    model = canonical_model()
    assert model.bridge_at == frozenset()
    verdict = bridge_is_pointwise(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("high-tom-mind", "self-modeling-mind")
    assert "REFUTED" in mind_refuted_by("every bridge holds at an index", verdict, model)


def test_the_axioms_do_not_choose_between_the_two_temporal_readings():
    """Both structures satisfy every axiom, and they differ in exactly one pair.

    That undecidedness is the whole formal content of commitment 6. Difficulty is
    not a predicate anywhere in this layer, so nothing here says the cross-time
    bridge is EASIER -- only that the axioms permit it without the pointwise one.
    """
    across = canonical_model()
    at_an_index = concretized_model()
    assert is_model(across) and is_model(at_an_index)
    assert at_an_index.bridge == across.bridge
    assert at_an_index.bridge_at == frozenset(
        {("high-tom-mind", "self-modeling-mind", "present")}
    )
    assert bridge_is_pointwise(at_an_index).status is Status.HOLDS_IN_MODEL
    assert ax_bridge_at_refines(at_an_index).status is Status.HOLDS_IN_MODEL


def test_consciousness_is_prior_to_time_and_time_is_not_prior_to_consciousness():
    """ax-consciousness-precedes-time, and the direction it denies.

    USER-DECLARED and named a key grounding axiom: "time isnt something that
    happens to consciousness, consciousness is something that happens to time".

    BOTH HALVES ARE CHECKED HERE. Every position of the chain has a bearer and
    every bearer is conscious; and the converse fails in a structure satisfying
    every axiom, so the asymmetry is a fact about the structures rather than about
    the phrasing.
    """
    model = canonical_model()
    assert ax_consciousness_precedes_time(model).status is Status.HOLDS_IN_MODEL
    assert {index for index, _ in model.bearer_of} == set(INDICES)
    for index in INDICES:
        assert model.bearer(index) in model.conscious
    assert consciousness_is_timed(model).status is Status.FAILS_IN_MODEL
    assert "REFUTED:" in mind_refuted_by(
        "every conscious medium bears a position of the chain",
        consciousness_is_timed(model), model,
    )


def test_the_time_axiom_gives_the_chain_no_order():
    """PRIORITY IS NOT ORDER, and the axiom adds no structure to `INDICES`.

    Until 2026-09-21 this layer used the flatness of `INDICES` as its reason for
    not stating the priority of consciousness. That reasoning was wrong -- the
    claim relates mediums to indices, not indices to each other -- but the
    flatness itself is still real and still deliberate, and nd-time-orders-itself
    records that no ordering claim is stateable here.

    THERE IS ALSO NO INVERSE. `bearer_of` takes an index to a medium and nothing
    in the module goes the other way, which is the whole of the asymmetry.
    """
    import hyperethics.consciousness as module

    for name in (n for n in dir(module) if not n.startswith("_")):
        assert "before" not in name.lower(), name
        assert "earlier" not in name.lower(), name
        assert "order" not in name.lower(), name
    assert not hasattr(module, "Index")
    assert not hasattr(module, "index_of")
    assert not hasattr(module, "indices_of")
    assert isinstance(INDICES, tuple)
    assert all(isinstance(i, str) for i in INDICES)
    assert not hasattr(MindModel, "index")


# --- the seam ----------------------------------------------------------------


def test_the_seam_yields_a_medium_and_not_a_mind():
    """REFUTED: an entity's medium need not be a mind.

    The reason the map is called `medium_of`. `nonlinguistic-subject` is an L1
    entity and its medium is converged and not conscious, so it bears no mind.
    Calling the map `mind_of` would have made the universal true by typing.
    """
    model = canonical_model()
    assert model.medium("nonlinguistic-subject") == "converged-nonconscious"
    verdict = every_entity_is_minded(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("nonlinguistic-subject", "converged-nonconscious")
    assert "REFUTED" in mind_refuted_by("every entity bears a mind", verdict, model)


def test_the_seam_is_total_on_the_entity_class_and_applies_nowhere_else():
    """Totality is a TYPE condition, not an axiom, and the spec says so.

    The map is declared on `norm-entity(x)`. A structure where it is partial is
    not a structure of this signature, so `__post_init__` refuses it; applying it
    to a non-entity is a type error rather than a false claim.
    """
    model = canonical_model()
    assert {obj for obj, _ in model.medium_of} == set(model.base.entities)
    with pytest.raises(ValueError):
        model.medium("opaque-decider")


def test_a_structure_missing_a_medium_for_an_entity_is_refused():
    base = canonical_model()
    with pytest.raises(ValueError):
        MindModel(
            name="partial-seam",
            mediums=base.mediums,
            base=base.base,
            conscious=base.conscious,
            converges=base.converges,
            minds=base.minds,
            models=base.models,
            cointeracts=base.cointeracts,
            cointeracts_entity=base.cointeracts_entity,
            willfield_modeled=base.willfield_modeled,
            bridge=base.bridge,
            bridge_at=base.bridge_at,
            medium_of=(("deciding-program", "self-modeling-mind"),),
            bearer_of=base.bearer_of,
            realities=base.realities,
            thoughts=base.thoughts,
            kind_of=base.kind_of,
            constructs=base.constructs,
            projects=base.projects,
            language_of=base.language_of,
        )


def test_a_structure_rejects_predicates_over_unknown_mediums():
    base = canonical_model()
    with pytest.raises(ValueError):
        MindModel(
            name="stranger",
            mediums=base.mediums,
            base=base.base,
            conscious=base.conscious | {"nowhere"},
            converges=base.converges,
            minds=base.minds,
            models=base.models,
            cointeracts=base.cointeracts,
            cointeracts_entity=base.cointeracts_entity,
            willfield_modeled=base.willfield_modeled,
            bridge=base.bridge,
            bridge_at=base.bridge_at,
                    medium_of=base.medium_of,
            bearer_of=base.bearer_of,
            realities=base.realities,
            thoughts=base.thoughts,
            kind_of=base.kind_of,
            constructs=base.constructs,
            projects=base.projects,
            language_of=base.language_of,
        )


# --- the contract, and the refusals ------------------------------------------


def test_a_structure_that_breaks_l1_refutes_nothing_here():
    """This layer's theory CONTAINS L1, so a refutation must satisfy L1 too.

    A structure whose entity class is broken could exhibit almost anything, and
    nothing it exhibited would be about minds.
    """
    base = entity_canonical()
    broken = EntityModel(
        name="broken-entities",
        objects=base.objects,
        decides=base.decides,
        subjectifiable=base.subjectifiable,
        tom_representable=base.tom_representable,
        linguistic=base.linguistic,
        entities=base.entities | {"opaque-decider"},
        will_representable=base.will_representable | {"opaque-decider"},
    )
    good = canonical_model()
    model = MindModel(
        name="over-broken-entities",
        mediums=good.mediums,
        base=broken,
        conscious=good.conscious,
        converges=good.converges,
        minds=good.minds,
        models=good.models,
        cointeracts=good.cointeracts,
        cointeracts_entity=good.cointeracts_entity,
        willfield_modeled=good.willfield_modeled,
        bridge=good.bridge,
        bridge_at=good.bridge_at,
        medium_of=good.medium_of + (("opaque-decider", "unconverged-medium"),),
        bearer_of=good.bearer_of,
        realities=good.realities,
        thoughts=good.thoughts,
        kind_of=good.kind_of,
        constructs=good.constructs,
        projects=good.projects,
        language_of=good.language_of,
    )
    assert not is_model(model)
    assert "ax-entity-class" in failed_axioms(model)
    verdict = every_entity_is_minded(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    with pytest.raises(NotAMindModel):
        mind_refuted_by("anything at all", verdict, model)


def test_the_layer_shares_the_ground_layers_refusal_contract():
    assert issubclass(NotAMindModel, NotAModel)
    with pytest.raises(TypeError):
        bool(ax_mind_class(canonical_model()))


def test_mindhood_is_not_evaluative():
    """No public name in this module ranks anything.

    The mechanical half of nd-mind-is-evaluative. The substantive half is
    `every_entity_is_minded`: mindhood is not even automatic for entities, let
    alone a standing that follows from it.
    """
    import hyperethics.consciousness as module

    evaluative = ("good", "ought", "prefer", "value", "harm", "choose")
    for name in (n for n in dir(module) if not n.startswith("_")):
        assert not any(word in _despite_english(name) for word in evaluative), name


def test_the_vocabulary_of_this_layer_borrows_no_electrical_term():
    import hyperethics.consciousness as module

    borrowed = ("induct", "ohm", "henry", "farad", "volt", "capacit", "resist")
    for name in (n for n in dir(module) if not n.startswith("_")):
        assert not any(word in name.lower() for word in borrowed), name


def test_no_object_in_any_structure_is_named_after_a_person_or_a_species():
    """Naming is not interpretation, at this layer as at the two below.

    `high-tom-mind` is named for a structural property. Nothing in the package is
    named for anyone who has it, and no medium is called a human, a person, an
    animal or a machine.
    """
    forbidden = ("human", "person", "people", "animal", "machine", "tyler", "timelord")
    for build in MODELS + INDEPENDENCE_MODELS:
        model = build()
        for name in model.mediums + model.base.objects:
            assert not any(word in name.lower() for word in forbidden), name


def test_this_layer_closes_no_seam_below_it():
    """L3 ADDS a seam. It closes none.

    `medium_of` and L2's `will_of` are separate assumed maps with the same domain
    and different codomains, and nothing relates them. A reader who took this
    layer as progress on L2's GC-3 would be reading a second assumption as a
    discharge of the first.
    """
    import hyperethics.consciousness as module
    import hyperethics.will as will_module

    assert not hasattr(module, "will_of")
    assert not hasattr(module, "mind_of")
    assert not hasattr(will_module, "medium_of")
    assert "medium" not in {
        n.lower() for n in dir(will_module) if not n.startswith("_")
    }


def test_every_layer_result_is_checked_against_every_structure():
    """No derive is asserted anywhere without being run somewhere.

    A cheap guard against a result being added to `DERIVES` and never exercised,
    which would let the layer report a count it had not earned.
    """
    assert len(DERIVES) == 23
    for build in MODELS:
        assert len(check_axioms(build())) == len(AXIOMS)
        assert len(check_derives(build())) == len(DERIVES)


# --- thought, the taxonomy, and language -------------------------------------


def test_a_thought_cannot_exist_without_a_consciousness():
    """The layer's longest chain, and why thought sits at L3.

    A thought objectifies a projection of a reality; that reality has a
    constructor; the constructor is a mind; the mind is conscious. Three axioms
    and one derive, and nothing shorter reaches the conclusion.
    """
    model = canonical_model()
    assert model.projects
    assert ax_thought_class(model).status is Status.HOLDS_IN_MODEL
    assert ax_construction_is_minded(model).status is Status.HOLDS_IN_MODEL
    assert d_thought_entails_consciousness(model).status is Status.HOLDS_IN_MODEL
    for reality, _ in model.projects:
        builders = [m for m, r in model.constructs if r == reality]
        assert builders
        for builder in builders:
            assert builder in model.minds
            assert builder in model.conscious


def test_thinking_is_a_capacity_and_not_a_requirement():
    """"a reality one CAN construct with their mind" -- the same CAN as before.

    The canonical structure carries a mind that constructs nothing, which refutes
    the reading on which mindedness entails thought. It is the same shape as
    `cointeraction_is_forced`, and the pair is what makes the entailment above run
    in one direction only.
    """
    model = canonical_model()
    assert every_mind_thinks(model).status is Status.FAILS_IN_MODEL
    thinkers = {m for m, _ in model.constructs}
    assert model.minds - thinkers


def test_a_thought_objectifies_an_areality_and_not_every_areality_is_a_thought():
    model = canonical_model()
    assert ax_thought_is_areal(model).status is Status.HOLDS_IN_MODEL
    for reality, _ in model.projects:
        assert model.kind(reality) == "areality"
    assert areality_is_thought(model).status is Status.FAILS_IN_MODEL


def test_the_four_kinds_are_separated_and_never_ranked():
    """"I also separate" is separation and nothing else.

    Four distinct kinds, no order, no containment, no degree -- the same
    discipline `INDICES` gets. A module that compared two kinds would have
    supplied a scale the declaration does not contain.
    """
    import hyperethics.consciousness as module

    assert REALITY_KINDS == ("areality", "surreality", "preality", "base-reality")
    assert len(set(REALITY_KINDS)) == 4
    for name in (n for n in dir(module) if not n.startswith("_")):
        lowered = name.lower()
        assert "more_real" not in lowered, name
        assert "less_real" not in lowered, name
        assert "rank" not in lowered, name
    assert not hasattr(module, "realer_than")
    model = canonical_model()
    assert {model.kind(r) for r in model.realities} == set(REALITY_KINDS)


def test_a_reality_is_not_a_realm():
    """Construction is not L0 creation, and no map runs between the types.

    Reading one as the other would import L0's self-containment operant into a
    place nothing put it, and would make every thinker a creator by type error.
    """
    model = canonical_model()
    assert set(model.realities).isdisjoint(set(model.base.objects))
    for _, reality in model.constructs:
        assert reality not in model.base.objects


def test_a_language_exists_exactly_where_a_bridge_does():
    """The grounding claim, in both directions.

    Total on `bridge` by typing, and defined nowhere else -- asking for the
    language of two unbridged minds is a type error, not a false claim.
    """
    model = canonical_model()
    assert {(a, b) for a, b, _ in model.language_of} == set(model.bridge)
    for left, right in model.bridge:
        assert model.language(left, right)
    with pytest.raises(ValueError):
        model.language("self-modeling-mind", "high-tom-mind")


def test_thought_is_not_linguistic_for_free():
    """A solitary thinker has thoughts and no language.

    IF THINKING WERE LINGUISTIC BY FIAT THE GROUNDING WOULD GROUND NOTHING.
    Language is earned by bridging between two minds, not by one mind thinking,
    and this is the structure that makes that a commitment rather than a slogan.
    """
    model = solitary_model()
    assert model.thoughts
    assert model.language_of == ()
    assert model.bridge == frozenset()
    assert thought_is_linguistic(model).status is Status.FAILS_IN_MODEL


def test_the_bridge_lands_on_l1s_own_notion_of_language():
    """No second notion of language is introduced at this layer.

    `ax_language_reaches_the_entity` lands on `base.linguistic`, which is what
    L1's `ax_tom_via_language` runs entity-hood through. A fresh L3 predicate
    would have drifted from it the moment either was edited.

    IT DOES NOT CLOSE L1'S OPEN PROBLEM, and that survival is checked here rather
    than asserted in a comment: the canonical structure still carries a
    non-linguistic subject, and no mind models its willfield.
    """
    model = canonical_model()
    assert ax_language_reaches_the_entity(model).status is Status.HOLDS_IN_MODEL
    for medium, obj in model.willfield_modeled:
        if obj in model.base.entities:
            assert obj in model.base.linguistic
    assert "nonlinguistic-subject" in model.base.entities
    assert "nonlinguistic-subject" not in model.base.linguistic
    assert not any(obj == "nonlinguistic-subject" for _, obj in model.willfield_modeled)


def test_no_calculus_of_languages_is_built_here():
    """The foundation is stated; the calculus is cited.

    grounded-hypercalculi's language calculus takes languages as given and studies
    their syntax. A second copy of it written into hyperethics would diverge from
    the first the moment either was edited, which is the placement rule that sent
    the electrical reading of the will tensor out of L2.
    """
    import hyperethics.consciousness as module

    for banned in (
        "alphabet", "grammar", "production", "symbol", "derivation",
        "quotation", "parse", "token", "syntax",
    ):
        for name in (n for n in dir(module) if not n.startswith("_")):
            assert banned not in name.lower(), (banned, name)
    assert not hasattr(module, "Language")


# --- reflection ---------------------------------------------------------------


def test_the_reflection_class_is_a_disjunction_and_the_mind_class_is_not():
    """The whole formal content of "I think it should be both".

    `ax_mind_class` demands consciousness AND convergence of every mind;
    reflection demands neither register and offers both. If the reflection class
    were a conjunction, `reflective_model` would be the ONLY reflector in this
    package -- and the two structures below would reflect not at all.
    """
    conj = canonical_model()
    assert ax_mind_class(conj).status is Status.HOLDS_IN_MODEL
    for medium in conj.minds:
        assert medium in conj.conscious and medium in conj.converges

    thought_only = canonical_model()
    language_only = self_bridged_model()
    assert reflects(thought_only, "high-tom-mind")
    assert reflects(language_only, "unreached-mind")
    assert not reflects_in_language(thought_only, "high-tom-mind")
    assert not reflects_in_thought(language_only, "unreached-mind")


def test_the_two_registers_are_independent_in_both_directions():
    """Both limbs refuted, which is what earns the disjunction.

    A disjunction whose disjuncts entailed each other would be a conjunction
    wearing a weaker connective. These two refutations are the reason it is not.
    """
    assert (
        thought_reflection_is_linguistic(canonical_model()).status
        is Status.FAILS_IN_MODEL
    )
    assert (
        language_reflection_is_thoughtful(self_bridged_model()).status
        is Status.FAILS_IN_MODEL
    )


def test_the_two_registers_are_still_jointly_satisfiable():
    """Independence is not exclusivity.

    Neither limb implies the other and both can hold at once. Without this the
    "both" would be availability with no witness that anything takes both routes.
    """
    model = reflective_model()
    assert is_model(model)
    assert reflects_in_thought(model, "high-tom-mind")
    assert reflects_in_language(model, "high-tom-mind")


def test_reflection_is_strictly_stronger_than_self_modeling():
    """Naming reflection did not rename the cheap thing the layer already had.

    `self_modeling_is_other_modeling` refutes self-modelling as a discriminator,
    and the SAME medium refutes it as reflection. One structure, two results, and
    the second is the one that keeps the new vocabulary from being decorative.
    """
    model = canonical_model()
    assert self_modeling_is_other_modeling(model).status is Status.FAILS_IN_MODEL
    assert self_modeling_is_reflection(model).status is Status.FAILS_IN_MODEL
    assert ("self-modeling-mind", "self-modeling-mind") in model.models
    assert not reflects(model, "self-modeling-mind")


def test_reflection_is_a_capacity_and_not_a_requirement():
    """The same CAN that cointeraction and thinking get.

    A mind that reflects in neither register, in a structure satisfying every
    axiom.
    """
    model = canonical_model()
    assert every_mind_reflects(model).status is Status.FAILS_IN_MODEL
    assert model.minds - {m for m in model.mediums if reflects(model, m)}


def test_thought_based_reflection_carries_no_language():
    """THE ASYMMETRY BETWEEN THE TWO REGISTERS.

    `language_of` is defined on bridges, so the language limb carries a language
    by construction and the thought limb carries none. A mind can therefore
    reflect with no language involved at all, which is the reflexive case of the
    fact `thought_is_linguistic` already establishes for thought in general.
    """
    model = canonical_model()
    assert reflects_in_thought(model, "high-tom-mind")
    assert not any(
        left == right == "high-tom-mind" for left, right, _ in model.language_of
    )
    languaged = self_bridged_model()
    assert reflects_in_language(languaged, "unreached-mind")
    assert languaged.language("unreached-mind", "unreached-mind")


def test_the_will_re_enters_only_through_the_language_limb():
    """Where `Will` touches L3 at all, and it is one axiom wide.

    L3 names no `Will` and no `will_of`: the link is `ax_bridge_via_willfield`,
    which turns modelling an entity's willfield into a bridge to that entity's
    medium. Where the entity is situated in the modelling medium ITSELF that
    bridge is a self-bridge -- so the willfield route can produce reflection in
    language, and produces nothing in thought.
    """
    import hyperethics.consciousness as module
    import hyperethics.will as will_module

    assert not hasattr(module, "Will")
    assert not hasattr(module, "will_of")
    assert not any("reflect" in n for n in dir(will_module) if not n.startswith("_"))

    model = canonical_model()
    assert ax_bridge_via_willfield(model).status is Status.HOLDS_IN_MODEL
    for medium, obj in model.willfield_modeled:
        if obj in model.base.entities:
            assert (medium, model.medium(obj)) in model.bridge


def test_thinking_is_not_merely_constructing():
    """An unprojected reality is constructed and not thought in.

    The canonical structure's `unprojected-areality` is exactly that case, and it
    is why `thinks` is not `constructs`. Without the distinction, reflection in
    thought would be available to a mind that had never projected anything.
    """
    model = canonical_model()
    projected = {r for r, _ in model.projects}
    assert "unprojected-areality" in model.realities
    assert "unprojected-areality" not in projected
    assert model.kind("unprojected-areality") == "areality"


def test_reflection_in_thought_is_areal_and_never_base():
    """What a mind reflects in is an ARTIFICIAL reality. Derived, not declared."""
    for build in MODELS:
        model = build()
        assert d_reflection_in_thought_is_areal(model).status is Status.HOLDS_IN_MODEL
        for medium in model.mediums:
            if not reflects_in_thought(model, medium):
                continue
            kinds = {
                model.kind(r)
                for m, r in model.constructs
                if m == medium and r in {x for x, _ in model.projects}
            }
            assert "areality" in kinds
            assert "base-reality" not in kinds


def test_nothing_here_says_what_a_reflection_is_about():
    """`nd-reflection-is-about-the-reflector`, and why it has no countermodel.

    The thought limb demands self-modelling and thinking and CANNOT demand that
    the two coincide, because no relation in this module runs from a thought to a
    subject matter. The claim is not refuted here; it is not statable here, which
    is the same treatment `nd-good-from-immanence` gets at L0.
    """
    import hyperethics.consciousness as module

    for banned in ("about", "subject_matter", "content_of", "refers", "denotes"):
        for name in (n for n in dir(module) if not n.startswith("_")):
            assert banned not in name.lower(), (banned, name)
    model = canonical_model()
    assert reflects_in_thought(model, "high-tom-mind")
    assert not any(
        m == "high-tom-mind" and r == "high-tom-mind" for m, r in model.constructs
    )


def test_the_source_of_record_and_this_module_declare_the_same_counts():
    """Nothing else in this package checks a `.hm` against its translation.

    That gap is the family's standing blind spot, and it has already produced one
    live divergence at L0: `L0_creation.hm` and `Countermodels.lean` each carry
    three refusals and they are not the same three. This test closes the numeric
    half of it for L3 -- it does not check that the NAMES correspond, only that
    the counts do, and a same-count disagreement about which results exist would
    still pass. The stronger check is worth writing and is not this one.

    `L3_consciousness.hm` leads; this module follows. If the two disagree, the
    `.hm` is right and the Python is behind.
    """
    source = pathlib.Path(__file__).resolve().parents[1] / "L3_consciousness.hm"
    if not source.is_file():
        pytest.skip(f"{source} is not present, so the counts cannot be compared")
    text = source.read_text(encoding="utf-8")
    declared = {
        keyword: len(
            [
                line
                for line in text.splitlines()
                if line.startswith(keyword + " ")
            ]
        )
        for keyword in ("derive", "non-derive", "axiom", "opaque")
    }
    assert declared["derive"] == len(DERIVES)
    assert declared["axiom"] == len(AXIOMS) + 4, (
        "the .hm declares four axioms this module does not check: "
        "ax-reality-kinds-are-separate holds by construction in the encoding, "
        "and the three reflection class axioms are definitions here -- see the "
        "reflection-class-adequacy obligation"
    )
    assert declared["non-derive"] == 28
    assert declared["opaque"] == 18
