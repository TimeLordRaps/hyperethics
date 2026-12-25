"""L4 consent: the three rungs, the seven operations, and the three limits.

These tests check the consent layer only. They check that the three rungs are
three predicates and not three modes of one, that the arrow between them runs
upward and exists exactly once, that the seven operations are constants of a
type rather than verdicts, and that each of the three limits is stated in the
type its declaration is about.

They also check that this layer consumes L3 rather than sitting on it: a
structure whose mind class is broken refutes nothing here, and three derives
reach their conclusions through L3's axioms.

Section V's tests check that standing over a system has one route, that the
route is a necessary condition and never a sufficient one, and that nothing puts
standing anywhere: every placement the axiom allows, the empty one included, is
a model.

THE ABSENCE TESTS AT THE END ARE THE POINT OF THE FILE. No verdict, no legal or
clinical standard, no order on L3's Index, no measure, and no component of L2's
will tensor. Each of those is an absence the layer claims IN PROSE, and prose
that says a word is missing is worth nothing next to a scan that fails when it
appears.
"""

from __future__ import annotations

import itertools
import pathlib
import re
from dataclasses import replace

import pytest

import hyperethics
from hyperethics import consciousness, will
from hyperethics.consent import (
    AXIOM_NAMES,
    AXIOMS,
    AXIOMS_WITHOUT_INDEPENDENCE_MODELS,
    CONTINUATIONS,
    COVERAGE,
    DEONTIC_TOKENS,
    DERIVES,
    DIRECTIONS,
    INDEPENDENCE_MODELS,
    JUSTIFICATIONS,
    LEGAL_TOKENS,
    MODELS,
    NON_DERIVES,
    OPERATIONS,
    ORDER_TOKENS,
    RESCISSION,
    SAFETIES,
    WILL_COORDINATE_NAMES,
    ConsentModel,
    NotAConsentModel,
    _public_tokens,
    act_came_after,
    authority_has_standing,
    authority_is_a_mind,
    authority_is_unique,
    ax_standing_is_from_responsibility,
    benefit_outweighs,
    bridge_is_consent,
    canonical_model,
    cessation_is_decidable,
    check_axioms,
    check_derives,
    compliance_is_consent,
    consent_is_a_contract,
    consent_is_a_will_coordinate,
    consent_is_good,
    consent_is_meta_consent,
    consent_is_symmetric,
    consent_refuted_by,
    d_consent_cannot_be_waived,
    d_consent_has_a_language,
    d_consent_is_minded,
    d_good_and_bad_are_operations,
    d_meta_consent_has_an_authority,
    d_meta_consent_is_minded,
    d_negative_before_weighing,
    d_operations_reach_only_minds,
    d_standing_has_one_source,
    d_ultimate_bad_is_ground_failure,
    d_ultimate_good_needs_no_guard,
    death_is_the_ultimate_bad,
    enough_information_is_analysed,
    every_mind_is_operated_on,
    failed_axioms,
    guarded_is_specification_safe,
    guarded_model,
    hyper_consent_is_meta_consented,
    is_model,
    legal_consent,
    measure_is_supplied,
    meta_consent_is_consent,
    operations_are_seven,
    responsibility_is_analysed,
    responsibility_is_standing,
    rungs_are_a_hierarchy,
    standing_from_agreement,
    standing_is_determination,
    standing_is_singular,
    suffering_is_the_ultimate_bad,
    unconsented_model,
    unguarded_model,
    without_every_system_is_authored,
    without_operations_are_distinct,
    without_rescission_is_never_covered,
    without_standing_is_from_responsibility,
)
from hyperethics.ground import Status

REPO = pathlib.Path(__file__).resolve().parents[1]
LAYER = REPO / "L4_consent.hm"


# ---------------------------------------------------------------------------
# The structures.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("build", MODELS, ids=lambda b: b.__name__)
def test_every_structure_is_a_model(build) -> None:
    """Each structure satisfies every L1, L3 and L4 axiom.

    WITHOUT THIS THE REST OF THE FILE MEANS NOTHING. A failure inside a structure
    that is not a model of the theory refutes nothing at all, and every
    refutation below is read off one of these.
    """
    model = build()
    assert failed_axioms(model) == ()
    assert is_model(model)


def test_the_model_carries_l3_rather_than_copying_it() -> None:
    """`base` is an L3 structure, unflattened, and L3 answers its own questions."""
    model = canonical_model()
    assert type(model.base) is consciousness.MindModel
    assert consciousness.is_model(model.base)
    assert model.base.minds == frozenset({"high-tom-mind", "self-modeling-mind"})


def test_a_broken_mind_class_is_not_a_consent_model() -> None:
    """A structure failing an L3 axiom fails here, and names the layer below."""
    broken = ConsentModel(
        **{
            **{
                field: getattr(canonical_model(), field)
                for field in ConsentModel.__dataclass_fields__
            },
            "name": "broken-below",
            "base": consciousness.without_mind_class(),
        }
    )
    assert not is_model(broken)
    assert "ax-mind-class" in failed_axioms(broken)


def test_every_axiom_holds_in_the_canonical_model() -> None:
    verdicts = check_axioms(canonical_model())
    assert [v.claim for v in verdicts] == list(AXIOM_NAMES)
    assert all(v.status is Status.HOLDS_IN_MODEL for v in verdicts)


def test_every_derive_holds_in_every_model() -> None:
    for build in MODELS:
        model = build()
        for verdict in check_derives(model):
            assert verdict.status is Status.HOLDS_IN_MODEL, (model.name, verdict.claim)


# ---------------------------------------------------------------------------
# Independence.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("build", INDEPENDENCE_MODELS, ids=lambda b: b.__name__)
def test_each_independence_model_fails_exactly_one_axiom(build) -> None:
    """One axiom, not two.

    A structure that failed three axioms would price none of them: it could not
    tell you which one was carrying the work. `without_meta_consent_is_bridged`
    is the one this nearly caught -- adding an unbridged meta-consent also breaks
    the two axioms conditioning it unless `sufficient` and `converged_response`
    are extended alongside.
    """
    failures = failed_axioms(build())
    assert len(failures) == 1, failures
    assert failures[0] in AXIOM_NAMES


def test_every_axiom_is_priced_or_admitted() -> None:
    """Each axiom either has an independence model or is named as having none.

    THE ADMISSION TABLE IS NOT DECORATION. Without this test an axiom could lose
    its independence model silently and the suite would stay green, which is
    exactly how a redundant axiom survives.
    """
    priced = {failed_axioms(build())[0] for build in INDEPENDENCE_MODELS}
    admitted = {name for name, _ in AXIOMS_WITHOUT_INDEPENDENCE_MODELS}
    assert priced | admitted == set(AXIOM_NAMES)
    assert not (priced & admitted)


def test_the_removed_axiom_has_no_independence_model() -> None:
    """The measurement that deleted `ax-meta-consent-infers-on-a-system`.

    It said: every meta-consent's system is determined by its authority. That is
    an INSTANCE of `ax-every-system-is-authored`, which quantifies over every
    system including the provision's, so no structure satisfies the second and
    fails the first. Here is that fact, checked rather than remembered: in the
    one structure where a system loses its authorship, the only meta-consent runs
    in a system that KEPT its authorship -- so the removed axiom would still have
    held there, and there is nowhere else for it to fail.
    """
    model = without_every_system_is_authored()
    assert failed_axioms(model) == ("ax-every-system-is-authored",)
    assert "ax-meta-consent-infers-on-a-system" not in AXIOM_NAMES
    for left, right, provision in model.meta_consent:
        system = model.system(provision)
        assert (model.authority(system), system) in model.hyper_consent
    assert d_meta_consent_has_an_authority(model).status is Status.HOLDS_IN_MODEL


def test_the_layer_file_records_the_removal() -> None:
    """The correction is written down where the next reader will be, not only here."""
    text = LAYER.read_text(encoding="utf-8")
    assert "ax-meta-consent-infers-on-a-system" in text
    assert "^axiom ax-meta-consent-infers-on-a-system" not in text
    assert not re.search(r"(?m)^axiom ax-meta-consent-infers-on-a-system", text)


# ---------------------------------------------------------------------------
# Rung 1: consent.
# ---------------------------------------------------------------------------


def test_the_capacity_to_rescind_is_outside_every_provision() -> None:
    """`ax-rescission-is-never-covered`, and what it buys.

    Not that withdrawing is usually permitted, or permitted absent agreement to
    the contrary: NO provision reaches it, and there is no provision that could.
    """
    model = canonical_model()
    assert RESCISSION == "rescission"
    for provision in model.provisions:
        assert model.coverage(provision) == "excluded"
    assert d_consent_cannot_be_waived(model).status is Status.HOLDS_IN_MODEL


def test_a_provision_can_cover_it_only_outside_a_model() -> None:
    model = without_rescission_is_never_covered()
    assert failed_axioms(model) == ("ax-rescission-is-never-covered",)
    assert d_consent_cannot_be_waived(model).status is Status.FAILS_IN_MODEL


def test_consent_reaches_minds_and_has_a_language() -> None:
    """The three derives that run through L3 rather than around it.

    BOTH RUNGS REACH MINDS, AND THAT IS NOT ONE FACT. Rung 1 gets there by
    ax-consent-is-bridged and rung 2 by ax-meta-consent-is-bridged, which are
    separately priced axioms; d-meta-consent-is-minded is not a corollary of
    d-consent-is-minded, because nothing says a meta-consented triple is ever a
    consented one. Asserting only the first would leave the second checked by
    the all-derives sweep alone, which does not record that they are separate.

    THE SEPARATION IS AT THE TRIPLE AND NOT AT THE PAIR, which cost a wrong
    assertion here: the canonical structure runs both rungs between the SAME two
    minds, over different provisions. Anything read off the pairs alone would
    report the two rungs as coextensive in exactly the structure built to show
    they are not.
    """
    model = canonical_model()
    assert d_consent_is_minded(model).status is Status.HOLDS_IN_MODEL
    assert d_meta_consent_is_minded(model).status is Status.HOLDS_IN_MODEL
    assert d_consent_has_a_language(model).status is Status.HOLDS_IN_MODEL
    for left, right, _ in model.consent:
        assert model.language(left, right) is not None
    assert model.meta_consent - model.consent, "meta-consented and not consented"
    pairs = {(left, right) for left, right, _ in model.consent}
    assert pairs == {(left, right) for left, right, _ in model.meta_consent}


def test_consent_is_a_state_and_not_an_undertaking() -> None:
    """`consent_is_a_contract` refuted: consented over, and rescinded.

    Almost every dispute that gets called a consent dispute is a dispute about
    whether a past state binds a present one. Here it does not, and the reason is
    structural: consent was typed as a state, so there is nothing in the type for
    a future to be bound by.
    """
    model = canonical_model()
    verdict = consent_is_a_contract(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert consent_refuted_by("consent binds a future", verdict, model)


def test_a_bridge_is_a_channel_and_not_a_permission() -> None:
    """`bridge_is_consent`, which is the one refutation the canonical model lacks.

    Its single bridge must carry a consent, or `ax-consent-is-bridged` would hold
    vacuously and the layer's first axiom would check nothing. So the refutation
    lives in its own structure.
    """
    assert bridge_is_consent(canonical_model()).status is Status.HOLDS_IN_MODEL
    model = unconsented_model()
    assert is_model(model)
    assert model.base.bridge
    assert bridge_is_consent(model).status is Status.FAILS_IN_MODEL


def test_holding_is_not_consenting_and_consent_runs_one_way() -> None:
    model = canonical_model()
    assert compliance_is_consent(model).status is Status.FAILS_IN_MODEL
    assert consent_is_symmetric(model).status is Status.FAILS_IN_MODEL


# ---------------------------------------------------------------------------
# Rung 2, and the arrow to rung 3.
# ---------------------------------------------------------------------------


def test_predicting_agreement_is_not_having_it() -> None:
    """`meta_consent_is_consent` refuted. THE REASON THIS LAYER EXISTS.

    L3 hands one mind a model of another's willfield asymmetrically, without the
    other's participation. If meta-consent implied consent, that capacity would be
    a way of supplying someone else's agreement on their behalf.
    """
    model = canonical_model()
    verdict = meta_consent_is_consent(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    left, right, provision = verdict.witness
    assert (left, right, provision) in model.meta_consent
    assert (left, right, provision) not in model.consent


def test_signing_is_not_converging() -> None:
    """`consent_is_meta_consent` refuted: the signature is real, the convergence
    never happened. Nothing in rung 1's axioms mentions information."""
    model = canonical_model()
    assert consent_is_meta_consent(model).status is Status.FAILS_IN_MODEL


def test_the_rungs_are_not_a_hierarchy() -> None:
    """The composite claim a reader forms from the word "stack"."""
    assert rungs_are_a_hierarchy(canonical_model()).status is Status.FAILS_IN_MODEL


def test_there_is_exactly_one_link_between_rungs_and_it_runs_upward() -> None:
    """`d-meta-consent-has-an-authority`, and nothing else.

    Rung 2 reaches rung 3. Rung 1 reaches neither, in either direction: a state
    entered and left at will does not infer upon anything. The stack is a naming
    of three things at different levels of settlement, with one arrow in it.
    """
    model = canonical_model()
    assert d_meta_consent_has_an_authority(model).status is Status.HOLDS_IN_MODEL
    # Section V's axiom also relates authorities to systems and is not caught by
    # name here, which is right: neither of its predicates is a rung.
    systemic = [n for n in AXIOM_NAMES if "system" in n or "authority" in n]
    assert systemic == ["ax-every-system-is-authored"]
    assert not [n for n in AXIOM_NAMES if "hyper" in n]
    assert d_meta_consent_has_an_authority in DERIVES


def test_the_top_rung_is_not_reachable_from_below() -> None:
    """`hyper_consent_is_meta_consented` refuted, and why it composes.

    An authority that is not a medium cannot be a party to a convergence at all,
    so for those authorities the top rung is unreachable BY TYPE. All three of
    the canonical model's authorities are of that kind.
    """
    model = canonical_model()
    assert hyper_consent_is_meta_consented(model).status is Status.FAILS_IN_MODEL
    assert authority_is_a_mind(model).status is Status.FAILS_IN_MODEL
    for authority in model.authorities:
        assert authority not in model.base.mediums


def test_uniqueness_of_an_authority_is_a_typing_decision() -> None:
    """`authority_is_unique`: NOT STATABLE, because `_total` is not an axiom."""
    model = canonical_model()
    assert authority_is_unique(model).status is Status.FAILS_IN_MODEL
    assert not any("unique" in name for name in AXIOM_NAMES)


# ---------------------------------------------------------------------------
# The seven operations.
# ---------------------------------------------------------------------------


def test_the_seven_are_the_declaration_in_order() -> None:
    assert OPERATIONS == (
        "op-authority", "op-responsibility", "op-obligation", "op-commitment",
        "op-governance", "op-goodness", "op-badness",
    )
    assert len(set(OPERATIONS)) == 7


def test_two_named_operations_can_denote_one_value_without_changing_the_carrier() -> None:
    """Price the abstract distinctness axiom instead of testing fixed strings."""
    canonical = canonical_model()
    named = list(canonical.named_operations)
    named[1] = named[0]
    alias = replace(canonical, name="without-operations-are-distinct", named_operations=tuple(named))
    assert alias.operations == canonical.operations
    assert alias.named_operation("op-authority") == alias.named_operation("op-responsibility")
    assert failed_axioms(alias) == ("ax-operations-are-distinct",)
    assert operations_are_seven(alias).witness == ("op-responsibility", "op-unnamed")
    differing = [
        field for field in ConsentModel.__dataclass_fields__
        if field != "name" and getattr(alias, field) != getattr(canonical, field)
    ]
    assert differing == ["named_operations"]


def test_operation_distinctness_witness_is_reachable_from_the_package() -> None:
    """The thirteenth witness is public like the other Layer 4 witnesses."""
    assert hyperethics.without_operations_are_distinct is without_operations_are_distinct
    assert "without_operations_are_distinct" in hyperethics.__all__


def test_named_operation_values_must_be_total_and_in_the_carrier() -> None:
    canonical = canonical_model()
    with pytest.raises(ValueError, match="one value for each declared role"):
        replace(canonical, named_operations=canonical.named_operations[:-1])
    with pytest.raises(ValueError, match="denotes unknown"):
        replace(canonical, named_operations=canonical.named_operations[:-1] + ("foreign",))


def test_retargeting_goodness_changes_which_operation_the_claim_reads() -> None:
    """The role-to-value map must govern a non-derive, not only the axiom count."""
    canonical = canonical_model()
    named = list(canonical.named_operations)
    named[5] = "op-unnamed"
    retargeted = replace(canonical, name="goodness-retargeted", named_operations=tuple(named))
    assert is_model(retargeted)
    assert consent_is_good(canonical).status is Status.FAILS_IN_MODEL
    assert consent_is_good(retargeted).status is Status.HOLDS_IN_MODEL


def test_good_and_bad_sit_among_the_others_with_nothing_added() -> None:
    """They take no extra argument, get no separate axiom, and carry no rank.

    GOODNESS AND BADNESS ARE NOT PROPERTIES A STATE HAS. They are operations on a
    space, reached by the same total map as governance and obligation.
    """
    model = canonical_model()
    assert d_good_and_bad_are_operations(model).status is Status.HOLDS_IN_MODEL
    for space in model.spaces:
        assert model.direction("op-goodness", space) in DIRECTIONS
        assert model.direction("op-badness", space) in DIRECTIONS


def test_direction_is_indexed_by_the_space_and_not_by_the_operation() -> None:
    """The same operation widens one space and narrows another.

    A structure that typed direction on the operation alone would have ruled that
    out by construction -- and would have made "authority reduces your options"
    a theorem instead of a contingency.
    """
    model = canonical_model()
    assert model.direction("op-authority", "wide-space") == "provides"
    assert model.direction("op-authority", "narrowed-space") == "reduces"


def test_the_list_of_operations_is_not_closed() -> None:
    """`operations_are_seven` refuted by a model carrying an eighth.

    Closing the list would have answered a question the declaration does not ask,
    in the direction hardest to take back: once closed, every later omission is a
    refutation.
    """
    model = canonical_model()
    assert operations_are_seven(model).status is Status.FAILS_IN_MODEL
    assert set(OPERATIONS) < set(model.operations)


def test_operations_reach_minds_and_not_every_mind() -> None:
    model = canonical_model()
    assert d_operations_reach_only_minds(model).status is Status.HOLDS_IN_MODEL
    assert every_mind_is_operated_on(model).status is Status.FAILS_IN_MODEL


def test_no_measure_exists_anywhere_in_the_layer() -> None:
    """`measure_is_supplied`: the largest gap between declaration and formalism.

    The declaration says "measurable". What the layer supplies is the LOCATION of
    the quantity and a direction of change. `Space` carries no order, no metric
    and no parts, so no structure can exhibit a magnitude -- which is why this
    verdict fails in every model rather than in one.
    """
    for build in MODELS:
        assert measure_is_supplied(build()).status is Status.FAILS_IN_MODEL
    assert benefit_outweighs(canonical_model()).status is Status.FAILS_IN_MODEL


# ---------------------------------------------------------------------------
# The singularity: one route to standing, and it is a necessary condition only.
# ---------------------------------------------------------------------------


def test_whatever_has_standing_bears_responsibility() -> None:
    """`ax-standing-is-from-responsibility`, and the derive that records its shape."""
    model = canonical_model()
    assert ax_standing_is_from_responsibility(model).status is Status.HOLDS_IN_MODEL
    assert d_standing_has_one_source(model).status is Status.HOLDS_IN_MODEL
    assert model.standing <= model.responsible


def test_the_axiom_never_puts_standing_anywhere() -> None:
    """NO AXIOM HAS STANDING IN ITS CONCLUSION, checked over every placement.

    Every subset of `responsible`, the empty one included, is a model when it is
    taken as `standing`. The axiom rules pairs out and never rules one in, so a
    structure in which nothing has standing over anything satisfies every axiom.
    That is what "names the route and does not open it" means.
    """
    model = canonical_model()
    pairs = sorted(model.responsible)
    placements = [
        frozenset(chosen)
        for size in range(len(pairs) + 1)
        for chosen in itertools.combinations(pairs, size)
    ]
    assert len(placements) == 2 ** len(pairs)
    for standing in placements:
        assert is_model(replace(model, name="placed", standing=standing)), standing


def test_standing_without_responsibility_fails_that_axiom_and_no_other() -> None:
    """The independence model: what the singularity rules out, and all it rules out.

    Only `standing` differs from the canonical structure, and no other axiom
    mentions standing, so nothing else notices.
    """
    model = without_standing_is_from_responsibility()
    assert failed_axioms(model) == ("ax-standing-is-from-responsibility",)
    assert d_standing_has_one_source(model).status is Status.FAILS_IN_MODEL
    canonical = canonical_model()
    differing = [
        field for field in ConsentModel.__dataclass_fields__
        if field != "name" and getattr(model, field) != getattr(canonical, field)
    ]
    assert differing == ["standing"]


def test_the_singularity_links_no_rung() -> None:
    """One axiom mentions standing, and it is not a link between rungs.

    `d-meta-consent-has-an-authority` is still the only arrow between rungs.
    """
    assert [n for n in AXIOM_NAMES if "standing" in n] == [
        "ax-standing-is-from-responsibility",
    ]
    assert [n for n in AXIOM_NAMES if "responsib" in n] == [
        "ax-standing-is-from-responsibility",
    ]


def test_the_reading_offered_first_is_consistent_and_not_entailed() -> None:
    """The unselected reading: whatever determines a frame bears responsibility for it.

    NOT FORMALIZED, AND CHECKED ANYWAY, because a reader will look for it. It
    holds in the canonical structure, so it is consistent with Section V; a
    structure that fails it satisfies every axiom, so Section V does not entail
    it. Being consistent with the axioms does not make it one of them.
    """

    def determiners_are_responsible(model: ConsentModel) -> bool:
        return all(
            (model.authority(system), system) in model.responsible
            for system in model.systems
        )

    model = canonical_model()
    assert determiners_are_responsible(model)
    without = replace(
        model,
        name="determiner-without-responsibility",
        responsible=model.responsible - {("unnamed-default", "open-system")},
    )
    assert is_model(without)
    assert not determiners_are_responsible(without)


def test_determining_a_frame_does_not_give_standing_over_it() -> None:
    """`authority_has_standing` refuted, with the reading offered first holding.

    The witness determines its system, bears responsibility for it, and has no
    standing over it. An authority that also answers for its frame has met a
    necessary condition and nothing more.
    """
    model = canonical_model()
    verdict = authority_has_standing(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    authority, system = verdict.witness
    assert authority == model.authority(system)
    assert (authority, system) in model.hyper_consent
    assert (authority, system) in model.responsible
    assert (authority, system) not in model.standing
    assert consent_refuted_by(
        "being the authority of a system gives standing over it", verdict, model
    )


def test_bearing_responsibility_does_not_give_standing() -> None:
    """`responsibility_is_standing` refuted: the converse of the axiom stays out.

    IF responsibility could be taken up unilaterally, sufficiency would let
    whatever took it up confer standing on itself. The one-way axiom does not
    need to know whether it can.
    """
    model = canonical_model()
    verdict = responsibility_is_standing(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness in model.responsible
    assert verdict.witness not in model.standing
    assert consent_refuted_by(
        "bearing responsibility for a system gives standing over it", verdict, model
    )


def test_agreement_inside_a_frame_gives_its_authority_no_standing() -> None:
    """`standing_from_agreement` refuted, with all three rungs holding.

    Section III's sentence -- whatever standing hyper-consent has does not come
    from the convergence it makes possible -- with a predicate for standing.
    """
    model = canonical_model()
    verdict = standing_from_agreement(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    authority, system, given, converged = verdict.witness
    assert given in {provision for _, _, provision in model.consent}
    assert converged in {provision for _, _, provision in model.meta_consent}
    assert model.system(given) == model.system(converged) == system
    assert (authority, system) in model.hyper_consent
    assert (authority, system) not in model.standing
    assert consent_refuted_by(
        "agreement inside a system gives its authority standing", verdict, model
    )


def test_the_agreement_need_not_have_been_rescinded() -> None:
    """The two structures that remove the doubt about the canonical witness.

    The canonical consent was also rescinded, and whether the rescission came
    after it is NOT STATABLE HERE, so a reader may doubt the agreement is live.
    In the first structure the same two minds consent and meta-consent over the
    SAME provision and nothing is rescinded. In the second, `unconsented_model`,
    there is no consent at all and the meta-consent is checked alone. Both are
    models, and the authority has no standing in either.
    """
    agreed = replace(
        canonical_model(),
        name="agreed-and-unrescinded",
        consent=frozenset({("high-tom-mind", "self-modeling-mind", "withheld-provision")}),
        rescinds=frozenset(),
    )
    assert is_model(agreed)
    assert not agreed.rescinds
    assert agreed.consent == agreed.meta_consent
    verdict = standing_from_agreement(agreed)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (
        "unnamed-default", "open-system", "withheld-provision", "withheld-provision",
    )

    model = unconsented_model()
    assert is_model(model)
    assert not model.consent
    convergences_without_standing = [
        (model.authority(model.system(provision)), model.system(provision), provision)
        for _, _, provision in sorted(model.meta_consent)
        if (model.authority(model.system(provision)), model.system(provision))
        not in model.standing
    ]
    assert convergences_without_standing == [
        ("unnamed-default", "open-system", "withheld-provision"),
    ]


def test_one_route_is_not_one_holder() -> None:
    """`standing_is_singular` refuted. THE SINGULARITY IS OF THE ROUTE.

    Statable, unlike `authority_is_unique`, because `standing` is a relation and
    `authority_of` is a function. The difference is the typing and nothing else.
    """
    model = canonical_model()
    verdict = standing_is_singular(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    first, second, system = verdict.witness
    assert first != second
    for holder in (first, second):
        assert (holder, system) in model.standing
        assert (holder, system) in model.responsible
    assert consent_refuted_by(
        "at most one authority has standing over a system", verdict, model
    )
    assert authority_is_unique(model).status is Status.FAILS_IN_MODEL


def test_standing_and_determination_come_apart_both_ways() -> None:
    """`standing_is_determination` refuted; with `authority_has_standing`, both ways.

    Over one canonical system the two coincide and over the other they come
    apart, and nothing in the axioms prefers either case.
    """
    model = canonical_model()
    verdict = standing_is_determination(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness in model.standing
    assert verdict.witness not in model.hyper_consent
    assert consent_refuted_by(
        "what has standing over a system determines it", verdict, model
    )
    coinciding = [
        system for system in model.systems
        if (model.authority(system), system) in model.standing
    ]
    assert coinciding == ["closed-system"]


def test_responsibility_is_stipulated_and_not_analysed() -> None:
    """`responsibility_is_analysed`: the route is only as determinate as the word.

    THE TWO USES OF THE WORD DO NOT MEET. op-responsibility operates on nothing
    in the canonical structure while `responsible` is not empty, and no map
    relates the two. GC-13 prices it.
    """
    for build in MODELS:
        assert responsibility_is_analysed(build()).status is Status.FAILS_IN_MODEL
    model = canonical_model()
    assert model.responsible
    assert not [medium for op, medium in model.operates if op == "op-responsibility"]


def test_the_layer_file_records_the_declaration_and_the_selection() -> None:
    """The five words, preserved exactly, and a record of whose the reading is."""
    text = LAYER.read_text(encoding="utf-8")
    assert '"Singularity from responsibility to authority"' in text
    assert "THE SELECTION IS TYLER'S" in text
    assert re.search(r"(?m)^axiom ax-standing-is-from-responsibility:", text)
    assert "Borne(norm-standing a s) -> Borne(norm-responsible a s)" in text


# ---------------------------------------------------------------------------
# The three limits.
# ---------------------------------------------------------------------------


def test_the_ultimate_good_needs_nothing_attached() -> None:
    """Three conjuncts, and none of them is a guard.

    There is no guard, monitor, condition or enforcement term anywhere in this
    layer for the antecedent to name.
    """
    model = canonical_model()
    assert d_ultimate_good_needs_no_guard(model).status is Status.HOLDS_IN_MODEL
    assert SAFETIES == ("specification-safe", "guarded", "unsafe")


def test_the_guarded_pair_is_the_argument() -> None:
    """Remove the guard, the safety changes. Therefore it was never specification.

    A property of a freedom's own specification cannot change when something
    outside the specification changes. `guarded_model` and `unguarded_model`
    differ in `safety_of` and in nothing else, and that single difference is the
    whole refutation.
    """
    guarded, unguarded = guarded_model(), unguarded_model()
    assert is_model(guarded) and is_model(unguarded)
    assert guarded.safety("guarded-freedom") == "guarded"
    assert unguarded.safety("guarded-freedom") == "unsafe"
    differing = [
        field for field in ConsentModel.__dataclass_fields__
        if field not in ("name",)
        and getattr(guarded, field) != getattr(unguarded, field)
    ]
    assert differing == ["safety_of"]
    assert guarded_is_specification_safe(guarded).status is Status.FAILS_IN_MODEL
    assert guarded_is_specification_safe(unguarded).status is Status.HOLDS_IN_MODEL


def test_a_guarded_freedom_is_provided_unrestrictive_and_not_the_good() -> None:
    """The case easiest to mistake for the good one, exhibited.

    From inside a working regime a guarded freedom and a specification-safe
    freedom look the same: both are provided, both are unrestrictive, neither is
    doing anyone any visible harm.
    """
    model = canonical_model()
    assert ("high-tom-mind", "guarded-freedom") in model.provides_freedom
    assert "guarded-freedom" in model.unrestrictive
    assert ("high-tom-mind", "guarded-freedom") not in model.ultimate_good


def test_net_negative_is_reached_before_anything_is_weighed() -> None:
    """"Inherently", per the declaration -- not "on balance".

    The derive rests on one axiom of this layer. No space, no magnitude and no
    benefit is named in reaching it, and a reading on which benefits elsewhere
    could offset the removal would need a second axiom that does not exist.
    """
    model = canonical_model()
    assert JUSTIFICATIONS == ("definitional-safety", "risk-reduction", "none")
    assert d_negative_before_weighing(model).status is Status.HOLDS_IN_MODEL
    assert model.justification("safety-removal") != "none"
    assert "safety-removal" not in model.net_negative


def test_the_ultimate_bad_is_the_ground_operation_stopping() -> None:
    """Stated in L0's carrier, not in a new one.

    Nothing was added to the package's moral vocabulary to say what the worst
    thing is. The worst thing is the FIRST thing failing.
    """
    model = canonical_model()
    assert CONTINUATIONS == ("continues", "ceased")
    assert d_ultimate_bad_is_ground_failure(model).status is Status.HOLDS_IN_MODEL
    for realm in model.ultimate_bad:
        assert realm in model.base.base.objects
        assert model.continuation(realm) == "ceased"


def test_the_ultimate_bad_is_neither_death_nor_suffering() -> None:
    """Both USER-DECLARED exclusions, refuted by the same structure.

    A death and a suffering are reductions INSIDE a space that still exists, in a
    realm that goes on originating realms. What is refuted is the identification
    with the third limit, and nothing about how much either matters.
    """
    model = canonical_model()
    for check in (death_is_the_ultimate_bad, suffering_is_the_ultimate_bad):
        verdict = check(model)
        assert verdict.status is Status.FAILS_IN_MODEL
        medium, space, realm = verdict.witness
        assert medium in model.base.minds
        assert model.direction("op-badness", space) == "reduces"
        assert model.continuation(realm) == "continues"
        assert realm not in model.ultimate_bad


def test_the_third_limit_is_stated_and_unapplied() -> None:
    """`cessation_is_decidable` refuted: `continuation_of` is stipulated.

    The limit is FULLY STATED AND ENTIRELY UNAPPLIED, and a reader who expects it
    to adjudicate an actual case is expecting arithmetic from a signature.
    """
    assert cessation_is_decidable(canonical_model()).status is Status.FAILS_IN_MODEL


# ---------------------------------------------------------------------------
# Negation, and the enumerations that stand in for it.
# ---------------------------------------------------------------------------


def test_absence_is_an_enumeration_and_never_a_negated_borne() -> None:
    """L0's `notation Borne` is sound only while nothing negates borne-status.

    Four times this layer needed to say something was absent, and four times it
    used an enumeration and an equation instead -- the same move L2 makes with
    `InvariantSource.ABSENT`.
    """
    assert COVERAGE == ("covered", "excluded")
    assert "none" in JUSTIFICATIONS
    assert "unsafe" in SAFETIES
    assert "ceased" in CONTINUATIONS
    text = LAYER.read_text(encoding="utf-8")
    assert "not Borne" not in text
    assert "UNBORNE" not in text


# ---------------------------------------------------------------------------
# The refusals. Each is an absence the layer claims in prose.
# ---------------------------------------------------------------------------


def test_the_layer_issues_no_verdict() -> None:
    """NOTHING IN THIS LAYER TELLS ANYONE WHAT TO DO.

    `op-goodness` is a constant of a type, and no axiom connects any sign to any
    consent predicate. The countermodel makes the disconnection visible: consent
    holds while `op-goodness` reduces a party's space, and every axiom survives.
    """
    model = canonical_model()
    assert consent_is_good(model).status is Status.FAILS_IN_MODEL
    assert not (_public_tokens() & DEONTIC_TOKENS)


def test_the_layer_states_no_legal_or_clinical_standard() -> None:
    """No age, capacity threshold, competence test, jurisdiction, remedy,
    procedure or party category -- in the module OR in the layer file.

    A structural account of consent is easy to quote as if it were a standard,
    and a structure quoted as a standard is worse than either, because it carries
    the authority of the formalism into a domain where nothing was checked.
    """
    assert legal_consent(canonical_model()).status is Status.FAILS_IN_MODEL
    assert not (_public_tokens() & LEGAL_TOKENS)
    declared = re.findall(r"(?m)^[a-z][a-z-]*\s+([A-Za-z][\w-]*)", LAYER.read_text("utf-8"))
    tokens = {t for name in declared for t in name.lower().split("-")}
    assert not (tokens & LEGAL_TOKENS), sorted(tokens & LEGAL_TOKENS)


def test_the_layer_carries_no_order_on_l3s_index() -> None:
    """`act_came_after`: NOT STATABLE, and the absence is mechanical.

    "After" is an ordering on L3's `Index`, and L3 is emphatic that `Index`
    carries none. Supplying one here would be adding structure to a lower layer's
    type from above to make an upper layer's sentence expressible.
    """
    assert act_came_after(canonical_model()).status is Status.FAILS_IN_MODEL
    assert not (_public_tokens() & ORDER_TOKENS)
    assert consciousness.INDICES


def test_no_coordinate_of_l2s_will_space_is_named_here() -> None:
    """Consent is not a declared coordinate; the vocabulary comes from L2 itself."""
    assert WILL_COORDINATE_NAMES == {c.value for typ in (will.Axis, will.TimeAxis, will.ProgressionKind, will.Invariance) for c in typ}
    assert consent_is_a_will_coordinate(canonical_model()).status is Status.FAILS_IN_MODEL
    assert not (_public_tokens() & WILL_COORDINATE_NAMES)


def test_enough_information_is_absorbed_and_not_analysed() -> None:
    """The debt L3 already owed, now owed twice.

    A layer that absorbs an undischarged word from below has made the debt LARGER
    and not merely carried it. GC-6 prices it.
    """
    assert enough_information_is_analysed(canonical_model()).status is Status.FAILS_IN_MODEL


# ---------------------------------------------------------------------------
# The epistemic contract.
# ---------------------------------------------------------------------------


def test_a_non_model_refutes_nothing() -> None:
    """The one guard that matters at every layer of this package."""
    model = without_rescission_is_never_covered()
    verdict = consent_is_a_contract(model)
    with pytest.raises(NotAConsentModel):
        consent_refuted_by("consent binds a future", verdict, model)


def test_a_holding_verdict_cannot_be_reported_as_a_refutation() -> None:
    model = canonical_model()
    with pytest.raises(ValueError):
        consent_refuted_by("a bridge is consent", bridge_is_consent(model), model)


def test_the_rosters_are_the_sizes_the_layer_declares() -> None:
    """Thirteen axioms, eleven derives, twenty-nine non-derives -- measured, not stated.

    The counts also live in `tests/test_declared_counts.py`, read off the `.hm`
    file. This asserts the implementation agrees with it, which is the only way
    the two can be said to be the same layer.
    """
    assert len(AXIOMS) == len(AXIOM_NAMES) == 13
    assert len(DERIVES) == 11
    assert len(NON_DERIVES) == 29
    assert len(MODELS) == 4
    assert len(INDEPENDENCE_MODELS) == 13
    assert AXIOMS_WITHOUT_INDEPENDENCE_MODELS == ()


def test_the_canonical_model_carries_all_but_one_refutation() -> None:
    """Twenty-eight of twenty-nine, measured.

    The exception is `bridge_is_consent`, which needs a bridge carrying no
    consent and therefore its own structure.
    """
    model = canonical_model()
    holding = [
        check.__name__ for check in NON_DERIVES
        if check(model).status is not Status.FAILS_IN_MODEL
    ]
    assert holding == ["bridge_is_consent"]
