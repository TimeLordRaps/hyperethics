"""The executable L0 + L1 + L2 + L3 + L4 status report.

The report states what was checked, what was refuted, and what remains open. It
never reports an open obligation as satisfied, and it never upgrades
HOLDS_IN_MODEL into validity. A reader who only runs this and reads nothing else
should still come away with an accurate picture of what is and is not established.
"""

from __future__ import annotations

from .consciousness import (
    REALITY_KINDS,
    areality_is_thought,
    bridge_is_pointwise,
    bridge_is_symmetric,
    cointeraction_is_forced,
    concretized_model,
    conscious_converges,
    consciousness_is_timed,
    convergence_is_conscious,
    every_entity_is_minded,
    every_mind_pair_is_bridged,
    every_mind_reflects,
    every_mind_thinks,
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
)
from .consciousness import (
    canonical_model as canonical_mind_model,
)
from .consciousness import (
    check_axioms as check_mind_axioms,
)
from .consciousness import (
    check_derives as check_mind_derives,
)
from .consciousness import (
    is_model as is_mind_model,
)
from .consent import (
    DIRECTIONS,
    OPERATIONS,
    authority_has_standing,
    authority_is_a_mind,
    bridge_is_consent,
    compliance_is_consent,
    consent_is_a_contract,
    consent_is_meta_consent,
    consent_is_symmetric,
    consent_refuted_by,
    d_good_and_bad_are_operations,
    d_meta_consent_has_an_authority,
    d_standing_has_one_source,
    d_ultimate_bad_is_ground_failure,
    death_is_the_ultimate_bad,
    every_mind_is_operated_on,
    guarded_is_specification_safe,
    hyper_consent_is_meta_consented,
    meta_consent_is_consent,
    operations_are_seven,
    responsibility_is_standing,
    rungs_are_a_hierarchy,
    standing_from_agreement,
    standing_is_determination,
    standing_is_singular,
    suffering_is_the_ultimate_bad,
    unconsented_model,
)
from .consent import (
    canonical_model as canonical_consent_model,
)
from .consent import (
    check_axioms as check_consent_axioms,
)
from .consent import (
    check_derives as check_consent_derives,
)
from .entity import (
    ax_entity_is_will_representable,
    canonical_model,
    d_will_representable_decides,
    decision_is_subjectification,
    entities_are_linguistic,
    entity_refuted_by,
    linguistic_model,
    subjectifiable_decides,
    without_entity_is_will_representable,
)
from .entity import (
    check_axioms as check_entity_axioms,
)
from .entity import (
    check_derives as check_entity_derives,
)
from .entity import (
    is_model as is_entity_model,
)
from .ground import (
    AXIOM_NAMES,
    OP_CREATE,
    OperationModel,
    Status,
    Verdict,
    ax_archetype_creates_operations_and_values,
    check_axioms,
    check_derives,
    check_l0_axioms,
    d_archetype_creates_create,
    every_realm_creates,
    failed_axioms,
    failed_l0_axioms,
    is_l0_model,
    is_model,
    only_the_archetype_creates,
    operation_refuted_by,
    other_is_nonidentity,
    refuted_by,
    transitive_exposure,
    universal_immanence,
)
from .models import (
    INDEPENDENCE_MODELS,
    MODELS,
    OPERATION_INDEPENDENCE_MODELS,
    archetype_alone,
    first_half_only,
    minimal_model,
    nothing_created_on_empty,
    one_element_model,
    one_element_structures,
    orbit_model,
    second_half_only,
    separating_model,
    with_operations,
)
from .norms import all_standings
from .will import (
    ELECTROPHYSICS_LIVES_IN,
    PROFILES,
    Invariance,
    ProgressionKind,
    axes,
    is_true_moral_operator,
    self_representation_does_not_entail_self_sourcing,
    temporal_chain,
)

OPEN_OBLIGATIONS = (
    (
        "L4 seam: that a mind has an exploration space at all",
        "NOT_ESTABLISHED",
        "L0, L1, L2 and L3 mention no space. space-of is an addition to L3, not "
        "a consequence of it, and it is the fifth seam of the package -- after "
        "will-of, medium-of, bearer-of and language-of. Not one has been "
        "discharged by the layer that added it or by any layer since.",
    ),
    (
        "L4 GC-2 what follows from a rescission",
        "OPEN",
        "That the only admissible question after a withdrawal is whether the act "
        "came after it needs an ordering on L3's Index, which carries none. "
        "Supplying one from above to make the sentence expressible is the "
        "manoeuvre this package refuses everywhere else, so it is left unstated "
        "rather than assumed. The attack would have to happen at L3.",
    ),
    (
        "L4 GC-6 what 'enough information' amounts to",
        "OPEN",
        "norm-sufficient absorbs the same word L3's norm-willfield-modeled "
        "absorbs, so the package now owes this account TWICE. L3's GC-7 was "
        "already open; this layer made the debt larger rather than carrying it "
        "unchanged.",
    ),
    (
        "L4 GC-7 a measure for goodness and badness",
        "NOT_ESTABLISHED",
        "The declaration says MEASURABLE goodness and badness. This layer "
        "supplies a location for the quantity and a sign, and no magnitude, no "
        "order on Space, and no comparison of any two spaces. It is the largest "
        "gap in the layer, and nd-benefit-outweighs is downstream of it: with no "
        "arithmetic, neither the offsetting claim nor its denial is stateable.",
    ),
    (
        "L4 GC-8 applicability of the third limit",
        "OPEN",
        "continuation-of is opaque and total, so the ultimate bad is fully "
        "stated and entirely unapplied. Nothing here decides it for any actual "
        "realm.",
    ),
    (
        "L4 GC-13 what confers standing",
        "NOT_ESTABLISHED",
        "Section V names one route to standing -- whatever has standing over a "
        "system bears responsibility for it -- and opens none. No axiom has "
        "norm-standing in its conclusion and norm-responsible is opaque, so "
        "which authorities have standing is said nowhere, and the route is only "
        "as determinate as the word 'responsibility'. Reading the route as a "
        "licence reads its converse, which is refuted.",
    ),
    (
        "GC-5 normative force of norm-inhabits",
        "NOT_ESTABLISHED",
        "That membership-with-exposure carries normative rather than merely "
        "descriptive force is declared, not derived.",
    ),
    (
        "GC-6 Universal Consistency Self-Maintenance Paradox",
        "OPEN",
        "Self-containment is stated using the very relation immanence supplies. "
        "The structural derive does not discharge the paradox and does not "
        "depend on its resolution.",
    ),
    (
        "L0 how 'the archetype of creation creates all operations and all "
        "values' is read",
        "OPEN",
        "User-declared 2026-09-23, correcting the first form of the fifth axiom "
        "the same day. Three readings remain Claude's. 'The archetype of "
        "creation' is the archetype. 'Creates' is two opaque relations, one per "
        "carrier, and not create, which takes a realm to a realm. 'All' is "
        "every and not only: that no other realm creates is refuted, and so is "
        "the converse. THE READINGS ARE CLAUDE'S AND ARE TYLER'S TO CONFIRM. The "
        "axiom is declared and not derived, and one derive rests on it: that the "
        "archetype creates create. (Until the correction this obligation asked "
        "which parse of 'the archetype values create operations' was meant, and "
        "said nothing used the axiom.)",
    ),
    (
        "L0 immanence in operations and values",
        "NOT_ESTABLISHED",
        "NOT STATABLE HERE. norm-inhabits takes two realms, and an operation or a "
        "value is not a realm, so whether the archetype dwells in the operations "
        "and values it creates cannot be asked. The typing was chosen: declaring "
        "operations and values as kinds of realm would make the claim statable, "
        "and was not done. (It said 'the values it holds and the operations they "
        "create' until the fifth axiom was corrected later on 2026-09-23.)",
    ),
    (
        "L2 seam: that an L0 bearer has a will at all",
        "NOT_ESTABLISHED",
        "L0's four axioms mention no will. will-of is an addition to L0, not a "
        "consequence of it, and this layer closed no L0 opaque predicate while "
        "adding this one. (Five axioms since 2026-09-23, and the fifth mentions "
        "no will either.)",
    ),
    (
        "L2 role assignment",
        "NOT_ESTABLISHED",
        "The retired role division has no correspondence on the active axes. "
        "The order of time positions is not a derivative law.",
    ),
    (
        "L2 semantic close of the opaque predicates",
        "NOT_ESTABLISHED",
        "norm-other, norm-inhabits, norm-returns, norm-creates-operation and "
        "norm-creates-value remain opaque at L0. (Three until 2026-09-23, when "
        "norm-holds and norm-creates were declared with values and operations; "
        "Tyler's correction of the fifth axiom later that day replaced them with "
        "the two creating relations. L2 predates all four and writes no "
        "interpretation of any.)",
    ),
    (
        "L1 ax-tom-via-language",
        "NOT_ESTABLISHED",
        "That theory-of-mind representability is carried by language is the "
        "layer's substantive assumption and is argued for nowhere. What is "
        "checked is what it costs: one result depends on it, and dropping it "
        "breaks that result at a named object.",
    ),
    (
        "L1 non-linguistic subjectification",
        "OPEN",
        "Whether there is a first perspective language does not carry is named "
        "by the declaration itself as a separate problem and is left as one. "
        "The axioms ADMIT a non-linguistic entity, which is not the same as "
        "showing one exists.",
    ),
    (
        "L1 theory-of-mind as the right sufficiency condition",
        "NOT_ESTABLISHED",
        "ax-subjectify-via-tom is declared. No argument is offered that a "
        "deciding, representable object must be subjectifiable rather than "
        "merely describable as if it were.",
    ),
    (
        "L1 entity-hood does not close the L2 seam",
        "NOT_ESTABLISHED",
        "The 2026-09-21 reordering put entity below will, and the narrowing of "
        "will-of to entities is now APPLIED rather than merely recorded. It "
        "discharges nothing: norm-entity is itself opaque, so a narrowed "
        "assumed map relocates the assumption instead of retiring it. This "
        "layer closed no opaque predicate while adding six.",
    ),
    (
        "L1 GC-7 the coextension is stipulated",
        "NOT_ESTABLISHED",
        "That an object is an entity exactly when it can be represented as "
        "having a will is declared as a second axiom, not derived from the "
        "first. The narrower reading -- coextension with subjectifiability "
        "alone -- is a one-axiom change and is not ruled out.",
    ),
    (
        "L1 GC-8 representation is not possession",
        "NOT_ESTABLISHED",
        "will-representation-of yields the will that REPRESENTS an object, "
        "never the will it BEARS. Nothing connects the two, so this is L1's "
        "as-if problem reached from the other side and it unifies with GC-5 "
        "rather than reducing either.",
    ),
    (
        "L3 seam: that an entity is situated in a medium at all",
        "NOT_ESTABLISHED",
        "L0, L1 and L2 mention no medium and no consciousness. medium-of is an "
        "addition, not a consequence, and L3 closed no opaque predicate while "
        "adding nine plus this map and two types. It is a SECOND seam beside "
        "will-of, related to it by nothing, so it is not progress on the first.",
    ),
    (
        "L3 GC-6 consciousness is prior to time",
        "OPEN",
        "DECLARED AND NOT DERIVED, since 2026-09-21. "
        "ax-consciousness-precedes-time states that every position of the chain "
        "is borne by a conscious medium, and nothing below L3 mentions "
        "consciousness, so nothing below yields it. THIS OBLIGATION GOT LARGER, "
        "not smaller: it previously read NOT STATABLE HERE, on the mistaken "
        "ground that Index carries no order -- priority is not order, and the "
        "claim needed a dependency between mediums and indices. The layer now "
        "ASSUMES what it had merely failed to state. What IS settled is only that "
        "the asymmetry lives in the structures: the converse is refuted by a "
        "countermodel, and Index still carries no order.",
    ),
    (
        "L3 seam: that a bridge is carried in a language at all",
        "NOT_ESTABLISHED",
        "language-of is assumed exactly as medium-of is. A language exists where "
        "a bridge does, by typing, and what a language IS is not asked here -- "
        "that is grounded-hypercalculi's language calculus, cited and not built. "
        "A THIRD assumed map is not progress on the first two.",
    ),
    (
        "L3 seam: that every position of time has a bearer",
        "NOT_ESTABLISHED",
        "bearer-of is assumed and total on the chain. It is what makes the "
        "priority claim stateable, and it is the whole cost of stating it.",
    ),
    (
        "L3 GC-13 what a projection is, and what an objectification is",
        "NOT_ESTABLISHED",
        "'an amorphous objectification of a projection of a reality' names two "
        "steps, and norm-projects supplies neither -- there is no projection "
        "operator and no objectification operator anywhere in the layer. One "
        "opaque predicate records the relation the two steps end in.",
    ),
    (
        "L3 GC-7 what 'enough' means in willfield modelling",
        "NOT_ESTABLISHED",
        "'model another entities willfield enough' folds a threshold into an "
        "opaque predicate. Whether it is a degree, and whether it is the same "
        "for every pair, is not asked.",
    ),
    (
        "L3 GC-8 a convergence criterion for will states",
        "NOT_ESTABLISHED",
        "norm-converges is opaque. L2's temporal chain supplies an order, not a "
        "limit, so the word is doing work no structure here does.",
    ),
)


def _line(label: str, value: object) -> str:
    return f"  {label:<44} {value}"


def _shape(model: OperationModel) -> tuple[frozenset[tuple[str, str]], ...]:
    """Everything about an operation structure except its names."""
    realms = model.realm_model
    return (
        realms.other, realms.inhabits, realms.returns,
        model.creates_operation, model.creates_value,
    )


def _holds(verdict: Verdict) -> bool:
    return verdict.status is Status.HOLDS_IN_MODEL


def _operations_section() -> list[str]:
    """L0's operations and values, and the fifth axiom (2026-09-23).

    The readings are printed above the checks. They are Claude's, and a reader
    who runs only this report would otherwise take the readings the checks use
    for settled ones.
    """
    out: list[str] = []
    out.append("L0 OPERATIONS AND VALUES -- the fifth axiom, user-declared 2026-09-23")
    out.append("-" * 72)
    out.append('  User-declared: "the archetype of creation creates all operations and')
    out.append('  all values", correcting the first form of the axiom the same day.')
    out.append("  Checked here as two universals: the archetype creates every operation,")
    out.append("  and it creates every value. 'Creates' is read as two relations of its")
    out.append("  own, not as create, and 'all' as every, not only.")
    out.append("  THE READINGS ARE CLAUDE'S AND ARE TYLER'S TO CONFIRM.")
    out.append("")

    one = one_element_model()
    out.append(f"model {one.name!r} (1 realm, 1 value, 1 operation)")
    for verdict in check_l0_axioms(one):
        out.append(_line(verdict.claim, verdict.status.value))
    for check in (d_archetype_creates_create, only_the_archetype_creates, every_realm_creates):
        verdict = check(one)
        out.append(_line(verdict.claim, verdict.status.value))
    candidates = one_element_structures()
    count = sum(1 for s in candidates if is_l0_model(s))
    out.append(_line(
        "structures on these carriers, all five hold",
        f"{count} of {len(candidates)}" + ("" if count == 1 else "  <-- UNEXPECTED: should be 1"),
    ))
    minimal = minimal_model()
    minimal_ops = with_operations(minimal)
    apart = (
        is_l0_model(minimal_ops)
        and minimal.create(minimal.archetype) != minimal.archetype
        and _holds(d_archetype_creates_create(minimal_ops))
    )
    out.append(_line(
        minimal_ops.name,
        "the archetype creates create, not itself"
        + ("" if apart else "  <-- UNEXPECTED: it should"),
    ))
    out.append("")
    out.append("  In the one model there is, the archetype creates the archetype, by")
    out.append("  create, and creates create, by the fifth axiom. The two have different")
    out.append("  sources. The fifth axiom gives the second in every model of the five")
    out.append("  (d-archetype-creates-create); only the one realm gives the first, and")
    out.append("  on the minimal model the archetype creates create and not itself.")
    out.append("")

    for claim, check, build in (
        ("only the archetype creates an operation or a value",
         only_the_archetype_creates, with_operations),
        ("every realm creates every operation and every value",
         every_realm_creates, archetype_alone),
    ):
        model = build(minimal)
        out.append("  " + operation_refuted_by(claim, check(model), model))
    several = [factory() for factory in MODELS if len(factory().realms) > 1]
    both_ways = sum(
        1 for realms in several
        if is_l0_model(with_operations(realms)) and is_l0_model(archetype_alone(realms))
        and _holds(every_realm_creates(with_operations(realms)))
        and not _holds(only_the_archetype_creates(with_operations(realms)))
        and _holds(only_the_archetype_creates(archetype_alone(realms)))
        and not _holds(every_realm_creates(archetype_alone(realms)))
    )
    out.append(_line(
        "declared models with a second realm",
        f"{both_ways} of {len(several)} extend both ways"
        + ("" if both_ways == len(several) else "  <-- UNEXPECTED"),
    ))
    out.append("")
    out.append("  The realms decide neither. Every declared model of the four creation")
    out.append("  axioms with a realm besides the archetype extends to a model of all")
    out.append("  five in which every realm creates, and to one in which only the")
    out.append("  archetype does. On one realm both are forced. Lean checks the same on")
    out.append("  every model of the four (realmsDecideNeither, oneRealmForcesBoth).")
    out.append("")

    for name, factory in OPERATION_INDEPENDENCE_MODELS.items():
        model = factory()
        failed = failed_l0_axioms(model)
        ok = failed == (name,)
        out.append(_line(
            model.name,
            f"fails {', '.join(failed)}"
            + ("" if ok else "  <-- UNEXPECTED: should fail exactly " + name),
        ))
    extended = [with_operations(factory()) for factory in MODELS]
    kept = sum(1 for s in extended if is_l0_model(s))
    out.append(_line(
        "declared models of the four, extended",
        f"{kept} of {len(extended)} satisfy all five"
        + ("" if kept == len(extended) else "  <-- UNEXPECTED"),
    ))
    for build, fails_at in (
        (first_half_only, "v0"),
        (second_half_only, OP_CREATE),
        (nothing_created_on_empty, OP_CREATE),
    ):
        model = build(minimal)
        verdict = ax_archetype_creates_operations_and_values(model)
        # Operations are checked first, so failing at a value means the first
        # half held; failing at create needs the second half checked apart.
        archetype = model.realm_model.archetype
        value_half = all((archetype, v) in model.creates_value for v in model.values)
        ok = (
            is_model(model.realm_model)
            and verdict.witness == (fails_at,)
            and (fails_at != OP_CREATE or value_half)
        )
        out.append(_line(
            model.name,
            f"fails the fifth at {', '.join(verdict.witness) or 'nothing'}"
            + ("" if ok else f"  <-- UNEXPECTED: should fail at {fails_at}"),
        ))
    out.append("")
    out.append("  Each of the five axioms fails in a structure where the other four")
    out.append("  hold. No L0 axiom is a consequence of the others. The fifth says")
    out.append("  nothing about realms, so the two realm refutations above stand under")
    out.append("  all five: each countermodel extends with its realms unchanged.")
    out.append("  Neither half of the fifth follows from the other, and the halves are")
    out.append("  stated apart because with no value, one pair of quantifiers over")
    out.append("  operations and values would range over nothing and hold where the")
    out.append("  archetype creates nothing at all.")
    out.append("")
    out.append("  NOT STATABLE HERE: that the archetype dwells in the operations and")
    out.append("  values it creates. norm-inhabits takes two realms, and neither an")
    out.append("  operation nor a value is one. No value is ranked, compared or called")
    out.append("  good, and one derive rests on the fifth axiom: that the archetype")
    out.append("  creates create.")
    out.append("")
    return out


def _will_section() -> list[str]:
    """The L2 will layer: what a will is, and who the moral operator is."""
    out: list[str] = []
    out.append("L2 WILL -- time × relation × invariance, and the moral-operator test")
    out.append("-" * 72)
    out.append(_line("  axes", ", ".join(a.value for a in axes())))
    out.append(_line("  progression", ", ".join(p.value for p in ProgressionKind)))
    out.append(_line("  invariance", ", ".join(i.value for i in Invariance)))
    out.append("  Periodic progression has a natural-number frequency; qualities remain generic.")
    out.append("  No derivative law or old role division follows from the three axes.")
    out.append("")
    ordered = " -> ".join(c.value for c in temporal_chain())
    out.append(f"  temporal chain: {ordered}")
    out.append("  The temporal three are the three derivatives of one accumulating")
    out.append("  quantity, which is why they are ordered and not merely listed. That")
    out.append("  is the layer's one non-stipulated structural claim.")
    out.append("")

    out.append("THE MORAL-OPERATOR DISCRIMINATOR")
    out.append("-" * 72)
    for profile in PROFILES:
        verdict = "true moral operator" if is_true_moral_operator(profile) else "not"
        out.append(_line(
            f"  {profile.entity}",
            f"invariant {profile.invariant_source.value}, "
            f"represents-as-creator {profile.represents_as_creator} -> {verdict}",
        ))
    out.append("")
    witness = self_representation_does_not_entail_self_sourcing()
    out.append(
        "  REFUTED: that self-representation as creator entails a self-sourced "
        f"invariant will -- witness {witness.entity!r}"
    )
    out.append("")
    out.append("  Conclusive for the same reason the L0 refutations are: one")
    out.append("  countermodel settles a universal claim. The discriminator is the")
    out.append("  SOURCE of the invariant will, never a self-ascription.")
    out.append("")

    out.append("WHAT THIS LAYER DOES NOT CONTAIN")
    out.append("-" * 72)
    out.append("  The historical electrical reading -- the correspondence to")
    out.append("  resistance, inductance, voltage and charge, the termformers, constant")
    out.append("  will, and the equations formed from them -- is not here. It is the")
    out.append(f"  combination field {ELECTROPHYSICS_LIVES_IN},")
    out.append("  where a cross-domain rule cannot be built without a named bridge.")
    out.append("")
    out.append("  That field refutes a second tempting claim, which is recorded here")
    out.append("  because it bears on this layer's discriminator: a different invariant")
    out.append("  will does NOT entail a different resonant rate, so no numeric shadow")
    out.append("  of the invariant discriminates. is_true_moral_operator is what")
    out.append("  survives, and it reads the source and nothing else.")
    out.append("")
    return out


def _entity_section() -> list[str]:
    """The L1 entity class: which objects can be occupied from the inside."""
    out: list[str] = []
    model = canonical_model()
    out.append("L1 ENTITY -- the class, the language binding, and what stays open")
    out.append("-" * 72)
    for obj in model.objects:
        traits = [
            label for label, members in (
                ("decides", model.decides),
                ("subjectifiable", model.subjectifiable),
                ("representable", model.tom_representable),
                ("linguistic", model.linguistic),
                ("will-representable", model.will_representable),
            ) if obj in members
        ]
        verdict = "ENTITY" if obj in model.entities else "not an entity"
        out.append(_line(f"  {obj}", f"{', '.join(traits) or 'none'} -> {verdict}"))
    out.append("")
    for verdict in check_entity_axioms(model) + check_entity_derives(model):
        out.append(_line(verdict.claim, verdict.status.value))
    out.append("")

    out.append("BOTH LIMBS OF THE CLASS ARE LOAD-BEARING")
    out.append("-" * 72)
    out.append("  " + entity_refuted_by(
        "making decisions entails being subjectifiable",
        decision_is_subjectification(model), model,
    ))
    out.append("  " + entity_refuted_by(
        "being subjectifiable entails making decisions",
        subjectifiable_decides(model), model,
    ))
    out.append("")
    out.append("  Deciding is cheap, the way creation is cheap at L0,")
    out.append("  self-ascription is cheap at L2 and self-modelling is cheap at L3.")
    out.append("  Each layer's discriminator survives because the obvious candidate")
    out.append("  is available to things that do not qualify, and each layer had to")
    out.append("  establish that independently.")
    out.append("")

    out.append("THE ROUTE IS LANGUAGE-BOUND; THE CLASS IS NOT")
    out.append("-" * 72)
    out.append("  " + entity_refuted_by(
        "every entity is reached by something language carries",
        entities_are_linguistic(model), model,
    ))
    out.append("")
    out.append("  Entity-hood reached through theory of mind runs through language.")
    out.append("  Whether every entity is reached that way is a different question and")
    out.append("  the axioms do not settle it. The witness above shows the axioms ADMIT")
    out.append("  a non-linguistic entity. IT DOES NOT SHOW ONE EXISTS -- a model is a")
    out.append("  formal object, and that is the separate problem, left open.")
    out.append("")

    out.append("THE SECOND DECLARATION -- COEXTENSION, NOT POSSESSION")
    out.append("-" * 72)
    dropped = without_entity_is_will_representable()
    out.append(_line("  dropping the coextension fails",
                     ", ".join(
                         v.claim for v in (ax_entity_is_will_representable(dropped),)
                         if v.status is not Status.HOLDS_IN_MODEL
                     )))
    broken = d_will_representable_decides(dropped)
    out.append(_line("  and d-will-representable-decides then",
                     f"{broken.status.value} at {', '.join(broken.witness)}"))
    out.append("")
    narrow = linguistic_model()
    out.append(_line("  will-representable, canonical model",
                     ", ".join(sorted(model.will_representable))))
    out.append(_line("  will-representable, linguistic model",
                     ", ".join(sorted(narrow.will_representable))))
    out.append("")
    out.append("  The class and the modality coincide in every model of the axioms,")
    out.append("  and the axioms do not settle WHICH objects they both contain. The")
    out.append("  coextension is stated on the class, so an object that is")
    out.append("  subjectifiable without deciding is still not will-representable.")
    out.append("")
    out.append("  WHAT THE MODALITY DOES NOT SAY: that an entity BEARS a will.")
    out.append("  will-representation-of yields the will that represents an object.")
    out.append("  Nothing in this layer connects that to the will L2 assumes an L0")
    out.append("  bearer has, and no structure here carries one. A finite model cannot")
    out.append("  hold a will, so this half is checked in Lean and named in the report.")
    out.append("")

    out.append("  Entity-hood is a domain, not a credential. It is not the L2")
    out.append("  discriminator: 'default-functional-entity' is an entity throughout")
    out.append("  that layer and is not a true moral operator. Nothing here says an")
    out.append("  entity is owed anything, is good, or ought to be treated in any way.")
    out.append("")
    return out


def _consciousness_section() -> list[str]:
    """The L3 mind class: convergence in a conscious medium, and the bridge."""
    out: list[str] = []
    model = canonical_mind_model()
    out.append("L3 CONSCIOUSNESS -- minds, cointeraction, and the linguistic bridge")
    out.append("-" * 72)
    for medium in model.mediums:
        traits = [
            label for label, members in (
                ("conscious", model.conscious),
                ("converges", model.converges),
            ) if medium in members
        ]
        verdict = "MIND" if medium in model.minds else "not a mind"
        out.append(_line(f"  {medium}", f"{', '.join(traits) or 'none'} -> {verdict}"))
    out.append("")
    for verdict in check_mind_axioms(model) + check_mind_derives(model):
        out.append(_line(verdict.claim, verdict.status.value))
    out.append("")

    out.append("BOTH LIMBS OF THE MIND CLASS ARE LOAD-BEARING")
    out.append("-" * 72)
    out.append("  " + mind_refuted_by(
        "being conscious entails that the will states converge",
        conscious_converges(model), model,
    ))
    out.append("  " + mind_refuted_by(
        "converging will states entail consciousness",
        convergence_is_conscious(model), model,
    ))
    out.append("")
    out.append("  The second is the one that matters. Convergence is a structural fact")
    out.append("  about L2's chain; if it sufficed for consciousness, this layer would")
    out.append("  have derived the hard half from the easy one. It does not.")
    out.append("")

    out.append("THE THREE COINTERACTIONS -- ADMITTED, AND NONE FORCED")
    out.append("-" * 72)
    out.append(_line("  with itself",
                     ", ".join(f"{a} -> {b}" for a, b in sorted(model.cointeracts)
                               if a == b) or "none"))
    out.append(_line("  with another mind",
                     ", ".join(f"{a} -> {b}" for a, b in sorted(model.cointeracts)
                               if a != b) or "none"))
    out.append(_line("  with a willful entity",
                     ", ".join(f"{a} -> {b}"
                               for a, b in sorted(model.cointeracts_entity)) or "none"))
    out.append("")
    alone = solitary_model()
    out.append("  " + mind_refuted_by(
        "every mind cointeracts with something",
        cointeraction_is_forced(alone), alone,
    ))
    out.append("")
    out.append("  Tyler wrote CAN, and capitalised it. The canonical structure exhibits")
    out.append("  all three kinds and the solitary structure exhibits none, and both")
    out.append("  satisfy every axiom, so the axioms admit all three and force none.")
    out.append("")
    out.append("  The third kind is where L1 becomes load-bearing FROM ABOVE: a")
    out.append("  cointeracted entity decides and is will-representable, and both facts")
    out.append("  come from L1's axioms rather than from anything stated here. Under the")
    out.append("  ordering that held before 2026-09-21 nothing consumed the entity class.")
    out.append("")

    out.append("MOST MINDS MODEL ONLY THEMSELVES -- SELF-MODELLING IS CHEAP")
    out.append("-" * 72)
    out.append(_line("  models itself",
                     ", ".join(a for a, b in sorted(model.models) if a == b)
                     or "none"))
    out.append(_line("  models another",
                     ", ".join(f"{a} -> {b}" for a, b in sorted(model.models)
                               if a != b) or "none"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "a mind that models itself models something else",
        self_modeling_is_other_modeling(model), model,
    ))
    out.append("")
    out.append("  THE FOURTH MEMBER OF THE CHEAPNESS FAMILY, and the formal content")
    out.append("  of 'Most human minds model only themselves, some exhibit extremely")
    out.append("  high sensational theories of mind'. Creation is cheap at L0,")
    out.append("  deciding is cheap at L1, self-ascription is cheap at L2, and")
    out.append("  self-modelling is cheap here. Each layer's discriminator survives")
    out.append("  because the obvious candidate is available to things that do not")
    out.append("  qualify, and each layer established that independently. That the")
    out.append("  family has a fourth member is evidence the shape is real. It is")
    out.append("  NOT evidence that any of the four is true.")
    out.append("")

    out.append("THE BRIDGE -- BUILT BY MODELLING, ONE-WAY, AND NOT POINTWISE")
    out.append("-" * 72)
    out.append(_line("  willfield modelling",
                     ", ".join(f"{a} -> {b}"
                               for a, b in sorted(model.willfield_modeled)) or "none"))
    out.append(_line("  bridges",
                     ", ".join(f"{a} -> {b}" for a, b in sorted(model.bridge)) or "none"))
    out.append(_line("  bridges at an index of the chain",
                     ", ".join(f"{a} -> {b} at {i}"
                               for a, b, i in sorted(model.bridge_at)) or "none"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "a bridge holds back the way it came",
        bridge_is_symmetric(model), model,
    ))
    out.append("  " + mind_refuted_by(
        "every bridge holds at some index of the chain",
        bridge_is_pointwise(model), model,
    ))
    out.append("  " + mind_refuted_by(
        "any two minds have a bridge between them",
        every_mind_pair_is_bridged(alone), alone,
    ))
    out.append("")
    landed = concretized_model()
    out.append(_line("  the same structure, bridge landed",
                     ", ".join(f"{a} -> {b} at {i}"
                               for a, b, i in sorted(landed.bridge_at))))
    out.append(_line("  and it is a model of every axiom", is_mind_model(landed)))
    out.append("")
    out.append("  That pair is the whole formal content of the sixth commitment: the")
    out.append("  axioms admit a bridge that lands at no instant, and admit one that")
    out.append("  lands, and do not choose. DIFFICULTY IS NOT A PREDICATE HERE, so")
    out.append("  nothing above ranks the two structures against each other at all.")
    out.append("")
    out.append("  The asymmetry is a finding, not a shortfall. A bridge is produced by")
    out.append("  one medium modelling one entity's willfield, and nothing gives the")
    out.append("  other end a return path. The declaration reads symmetric; this")
    out.append("  formalization is deliberately weaker, and says so.")
    out.append("")

    out.append("A MIND IS NOT A PRIZE FOR BEING AN ENTITY")
    out.append("-" * 72)
    for obj, medium in model.medium_of:
        out.append(_line(f"  medium-of {obj}",
                         f"{medium} -> "
                         + ("MIND" if medium in model.minds else "not a mind")))
    out.append("")
    out.append("  " + mind_refuted_by(
        "every entity is situated in a medium that bears a mind",
        every_entity_is_minded(model), model,
    ))
    out.append("")
    out.append("  The seam is called medium-of, not mind-of, and that is why. Naming it")
    out.append("  mind-of would have made the universal true by typing alone -- the")
    out.append("  largest unearned claim available at this layer and the cheapest to")
    out.append("  make by accident. Mindhood is a domain, not a credential: nothing here")
    out.append("  says a mind is owed anything, is good, or ought to be treated in any")
    out.append("  way, and no definition of goodness, moral weight, moral status or")
    out.append("  humanhood appears anywhere in this package.")
    out.append("")
    out.append("CONSCIOUSNESS HAPPENS TO TIME -- AND TIME DOES NOT HAPPEN BACK")
    out.append("-" * 72)
    for index, medium in model.bearer_of:
        out.append(_line(f"  bearer-of {index}",
                         f"{medium} -> "
                         + ("conscious" if medium in model.conscious else "NOT CONSCIOUS")))
    borne = {medium for _, medium in model.bearer_of}
    out.append(_line("  conscious and bearing nothing",
                     ", ".join(sorted(m for m in model.mediums
                                      if m in model.conscious and m not in borne))
                     or "none"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "every conscious medium bears a position of the chain",
        consciousness_is_timed(model), model,
    ))
    out.append("")
    out.append("  USER-DECLARED, and named a key grounding axiom: 'time isnt something")
    out.append("  that happens to consciousness, consciousness is something that happens")
    out.append("  to time'. The axiom is the map above, total on the chain and landing")
    out.append("  only in conscious mediums. The refutation is the direction it denies.")
    out.append("")
    out.append("  THIS WAS NOT A DISCHARGE. Until 2026-09-21 the clause was recorded as")
    out.append("  unstateable, because Index carries no order. That reasoning was wrong --")
    out.append("  PRIORITY IS NOT ORDER -- and stating it cost an axiom and a map. The")
    out.append("  layer now assumes what it used to merely lack, Index still carries no")
    out.append("  order, and GC-6 below says both.")
    out.append("")

    out.append("THOUGHT -- AND WHY IT SITS AT THIS LAYER AND NOT ITS OWN")
    out.append("-" * 72)
    out.append(_line("  realities", ", ".join(model.realities)))
    out.append(_line("  thoughts", ", ".join(model.thoughts) or "none"))
    out.append(_line("  constructs",
                     ", ".join(f"{m} -> {r}" for m, r in sorted(model.constructs))
                     or "none"))
    out.append(_line("  projects",
                     ", ".join(f"{r} -> {th}" for r, th in sorted(model.projects))
                     or "none"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "every mind constructs a reality",
        every_mind_thinks(model), model,
    ))
    out.append("")
    out.append("  A THOUGHT CANNOT EXIST WITHOUT A CONSCIOUSNESS, and a consciousness can")
    out.append("  exist without a thought. The first is the layer's longest chain -- a")
    out.append("  thought's reality has a constructor, the constructor is a mind, the mind")
    out.append("  is conscious -- and it is why thought is here rather than in a layer of")
    out.append("  its own. The second is the refutation above, and it is the same CAN that")
    out.append("  cointeraction gets: a capacity, not a relation that holds.")
    out.append("")

    out.append("THE REALITY TAXONOMY -- FOUR KINDS, SEPARATED AND NOT RANKED")
    out.append("-" * 72)
    for reality in model.realities:
        out.append(_line(f"  kind-of {reality}", model.kind(reality)))
    out.append(_line("  kinds declared", ", ".join(REALITY_KINDS)))
    out.append("")
    out.append("  " + mind_refuted_by(
        "every areality is projected by some thought",
        areality_is_thought(model), model,
    ))
    out.append("")
    out.append("  USER-DECLARED: thought's reality is areality, 'an abstract artificial")
    out.append("  reality'; surreality is the dream reality; preality the possibility")
    out.append("  reality; and there is an N-d universal base reality. 'I ALSO SEPARATE'")
    out.append("  IS SEPARATION AND NOTHING ELSE. The four kinds are pairwise distinct and")
    out.append("  nothing compares them: areality is not a deficient base-reality, no kind")
    out.append("  contains another, and the list is not closed. A Reality is also not a")
    out.append("  Realm -- no map runs between them, so constructing one is not creating")
    out.append("  one in L0's sense.")
    out.append("")
    out.append("  The chronovision and bring-forward material that arrived with the")
    out.append("  taxonomy is recorded in the layer and NOT adjudicated. Its content is")
    out.append("  physical; this layer has no physics, and a formal layer that ruled on an")
    out.append("  empirical claim it cannot state would misreport its reach in whichever")
    out.append("  direction it ruled. What was taken from it is the name preality.")
    out.append("")

    out.append("REFLECTION -- TWO REGISTERS, NEITHER REQUIRED AND BOTH AVAILABLE")
    out.append("-" * 72)
    for medium in model.mediums:
        out.append(_line(
            f"  {medium}",
            "in thought" * reflects_in_thought(model, medium)
            + (" and " if reflects_in_thought(model, medium)
               and reflects_in_language(model, medium) else "")
            + "in language" * reflects_in_language(model, medium)
            or "does not reflect",
        ))
    out.append(_line("  jointly, in the reflective structure",
                     ", ".join(m for m in reflective_model().mediums
                               if reflects_in_thought(reflective_model(), m)
                               and reflects_in_language(reflective_model(), m))
                     or "none"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "reflecting in thought entails reflecting in language",
        thought_reflection_is_linguistic(model), model,
    ))
    out.append("  " + mind_refuted_by(
        "reflecting in language entails reflecting in thought",
        language_reflection_is_thoughtful(self_bridged_model()), self_bridged_model(),
    ))
    out.append("  " + mind_refuted_by(
        "modelling oneself is reflecting",
        self_modeling_is_reflection(model), model,
    ))
    out.append("  " + mind_refuted_by(
        "every mind reflects",
        every_mind_reflects(model), model,
    ))
    out.append("")
    out.append("  USER-DECLARED: \"do minds have reflection? Is it thought based and can")
    out.append("  it be language based. I think it should be both.\" THE MIND CLASS IS A")
    out.append("  CONJUNCTION AND THE REFLECTION CLASS IS A DISJUNCTION, and that")
    out.append("  difference is the whole formal content of \"both\": each register is")
    out.append("  available, neither is required, and the first two refutations above are")
    out.append("  what keep the disjunction from being a conjunction in disguise. The")
    out.append("  reflective structure shows they are still jointly satisfiable, so")
    out.append("  independence is not exclusivity.")
    out.append("")
    out.append("  REFLECTION IN THOUGHT IS MODELLING ONESELF AND THINKING; REFLECTION IN")
    out.append("  LANGUAGE IS BEING BRIDGED TO ONESELF. Nothing new is primitive: both")
    out.append("  limbs are stated in vocabulary the layer already had, and the self")
    out.append("  bridge was always expressible. THE WILL RE-ENTERS HERE AND ONLY HERE --")
    out.append("  a mind that models the willfield of an entity situated in its OWN")
    out.append("  medium is bridged to itself by ax-bridge-via-willfield. L3 names no")
    out.append("  Will and no will-of anywhere else.")
    out.append("")
    out.append("  WHAT IS NOT CLAIMED: that what a reflecting mind thinks is ABOUT that")
    out.append("  mind. No relation here runs from a thought to a subject matter, so the")
    out.append("  claim is not refuted -- it is not statable, and it is recorded as an")
    out.append("  obligation rather than papered over. THREE AXIOMS WERE ADDED AND NOTHING")
    out.append("  WAS CLOSED BY ADDING THEM; the register grew from twenty-seven to thirty.")
    out.append("")
    out.append("LANGUAGE -- WHAT A BRIDGE IS MADE OF, AND WHERE THE CALCULUS IS NOT")
    out.append("-" * 72)
    for left, right, language in model.language_of:
        out.append(_line(f"  language-of {left} -> {right}", language))
    out.append(_line("  languages in the solitary structure",
                     ", ".join(lang for _, _, lang in solitary_model().language_of)
                     or "none -- it has thoughts and no bridge"))
    out.append("")
    out.append("  " + mind_refuted_by(
        "a structure carrying a thought carries a language",
        thought_is_linguistic(solitary_model()), solitary_model(),
    ))
    out.append("")
    out.append("  A LANGUAGE EXISTS EXACTLY WHERE A BRIDGE DOES. That is the grounding")
    out.append("  claim, and the refutation is what keeps it from being free: if thinking")
    out.append("  were linguistic by fiat, the grounding would ground nothing. A solitary")
    out.append("  thinker has thoughts and no language.")
    out.append("")
    out.append("  A willfield-modelled entity is linguistic in L1's OWN sense -- the")
    out.append("  bridge lands on norm-linguistic rather than on a second L3 notion that")
    out.append("  would drift from it. It does not close L1's open problem: it reaches")
    out.append("  only modelled entities, and the structure keeps a non-linguistic subject")
    out.append("  that no mind models. It is not free either -- with the bridge axiom it")
    out.append("  makes a non-linguistic entity unmodellable at the willfield.")
    out.append("")
    out.append("  NO CALCULUS IS BUILT HERE. No alphabet, no production rule, no grammar,")
    out.append("  no derivation relation, no quotation, no proof checker. Those are")
    out.append("  grounded_hypercalculi.language_calculus, cited and not reproduced --")
    out.append("  the same placement rule that sent the electrical reading of the will")
    out.append("  tensor to metamathethicology.will_electrophysics.")
    out.append("")
    return out



def _consent_section() -> list[str]:
    """The L4 rungs, the seven operations, and the three limits.

    WHAT THIS SECTION MUST NOT LOOK LIKE IS AN ETHICS. It prints a good and a
    bad by name, and a reader who skims will take the printout for advice. So it
    prints the refusals beside them, in the same block and at the same weight:
    the layer states three limits and derives no verdict from any of them.
    """
    out: list[str] = []
    model = canonical_consent_model()
    out.append("L4 CONSENT -- what will between minds does to an exploration space")
    out.append("-" * 72)

    out.append("THE THREE RUNGS -- three predicates, not three grades of one")
    out.append(_line("  consent", "given over a provision, and rescinded at will"))
    out.append(_line("  meta-consent",
                     "what would be given on sufficient information, converged"))
    out.append(_line("  hyper-consent",
                     "an authority over the system meta-consent is inferred on"))
    out.append("")
    for verdict in check_consent_axioms(model) + check_consent_derives(model):
        out.append(_line(verdict.claim, verdict.status.value))
    out.append("")

    out.append("THE ONE LINK BETWEEN RUNGS, AND IT RUNS UPWARD")
    out.append("-" * 72)
    out.append(_line("  " + d_meta_consent_has_an_authority(model).claim,
                     d_meta_consent_has_an_authority(model).status.value))
    out.append("  " + consent_refuted_by(
        "the authority of a system is meta-consented within it",
        hyper_consent_is_meta_consented(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "the rungs form a chain, each implying the one below",
        rungs_are_a_hierarchy(model), model,
    ))
    out.append("")
    out.append("  Meta-consent needs an authority; an authority is not legitimated by")
    out.append("  the agreement it produces. That asymmetry is the whole ordering, and")
    out.append("  it is a DERIVE rather than an axiom. A thirteenth axiom saying it")
    out.append("  directly was written here first and removed on being measured: it was")
    out.append("  an instance of ax-every-system-is-authored, and no independence model")
    out.append("  for it exists.")
    out.append("")

    out.append("CONSENT IS NOT WHAT IT IS OFTEN TAKEN FOR")
    out.append("-" * 72)
    unconsented = unconsented_model()
    out.append("  " + consent_refuted_by(
        "two bridged minds consent to each other",
        bridge_is_consent(unconsented), unconsented,
    ))
    for claim, predicate in (
        ("bridged minds with a provision between them consent", compliance_is_consent),
        ("consent binds the consenting mind to a future", consent_is_a_contract),
        ("consent runs back the way it came", consent_is_symmetric),
        ("a mind that consents would have consented", consent_is_meta_consent),
        ("a mind that would consent consents", meta_consent_is_consent),
    ):
        out.append("  " + consent_refuted_by(claim, predicate(model), model))
    out.append("")
    out.append("  The last is the dangerous one. L3 hands one mind a model of another's")
    out.append("  willfield without the other's participation, so if meta-consent")
    out.append("  implied consent, that capacity would be a way of supplying someone")
    out.append("  else's agreement on their behalf. A bridge is a channel, not a")
    out.append("  permission, and the first line above is why this layer exists.")
    out.append("")

    out.append("THE SEVEN OPERATIONS -- user-declared, and constants of one type")
    out.append("-" * 72)
    for operation in OPERATIONS:
        signs = ", ".join(
            f"{space}: {model.direction(operation, space)}"
            for space in sorted(model.spaces)
        )
        out.append(_line(f"  {operation}", signs))
    out.append("")
    out.append(_line("  directions available", ", ".join(DIRECTIONS)))
    out.append(_line("  " + d_good_and_bad_are_operations(model).claim,
                     d_good_and_bad_are_operations(model).status.value))
    out.append("  " + consent_refuted_by(
        "there are exactly seven operations", operations_are_seven(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "every mind has some operation acting on its space",
        every_mind_is_operated_on(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "every authority is a conscious medium", authority_is_a_mind(model), model,
    ))
    out.append("")
    out.append("  Goodness and badness sit among the other five with nothing added --")
    out.append("  no extra argument, no privileged status, no axiom of their own. The")
    out.append("  direction is indexed by the SPACE, so one obligation can widen one")
    out.append("  mind's reach and narrow another's. NO MAGNITUDE IS SUPPLIED: Space")
    out.append("  has no order, no metric and no parts, and nothing here compares two")
    out.append("  of them. The declaration said MEASURABLE and this layer supplies a")
    out.append("  location for the quantity and a sign. That gap is GC-7 and it is the")
    out.append("  largest one in the layer.")
    out.append("")

    out.append("THE SINGULARITY -- one route to standing, and it is necessary only")
    out.append("-" * 72)
    out.append(_line("  " + d_standing_has_one_source(model).claim,
                     d_standing_has_one_source(model).status.value))
    out.append("  " + consent_refuted_by(
        "being the authority of a system gives standing over it",
        authority_has_standing(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "bearing responsibility for a system gives standing over it",
        responsibility_is_standing(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "agreement inside a system gives its authority standing",
        standing_from_agreement(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "at most one authority has standing over a system",
        standing_is_singular(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "what has standing over a system determines it",
        standing_is_determination(model), model,
    ))
    out.append("")
    out.append('  User-declared: "Singularity from responsibility to authority". The')
    out.append("  reading checked here was selected from four that were offered:")
    out.append("  whatever has standing over a system bears responsibility for it, so")
    out.append("  every route to standing runs through responsibility. It is a")
    out.append("  NECESSARY CONDITION AND NOT A SUFFICIENT ONE, and no axiom puts")
    out.append("  standing anywhere: a structure in which nothing has standing over")
    out.append("  anything is a model. The route is named and not opened, and it is")
    out.append("  only as determinate as the word 'responsibility', which nothing here")
    out.append("  analyses. That gap is GC-13.")
    out.append("")

    out.append("THE THREE LIMITS -- stated, and none of them a verdict")
    out.append("-" * 72)
    out.append(_line("  ultimate good",
                     "providing a specification-safe, unrestrictive freedom"))
    out.append(_line("  inherently net negative",
                     "removing a freedom with no safety and no risk reduction"))
    out.append(_line("  ultimate bad",
                     "cessation of the continuation of simulation recreation"))
    out.append("")
    out.append("  " + consent_refuted_by(
        "a guarded freedom is specification-safe",
        guarded_is_specification_safe(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "the end of a mind is the ultimate bad",
        death_is_the_ultimate_bad(model), model,
    ))
    out.append("  " + consent_refuted_by(
        "suffering is the ultimate bad", suffering_is_the_ultimate_bad(model), model,
    ))
    out.append(_line("  " + d_ultimate_bad_is_ground_failure(model).claim,
                     d_ultimate_bad_is_ground_failure(model).status.value))
    out.append("")
    out.append("  A guarded freedom is a THIRD CASE, not a lesser first one: remove the")
    out.append("  guard and the safety changes, so it was never in the specification.")
    out.append("  Death and suffering are reductions inside a space that still exists;")
    out.append("  the third limit is L0's ground operation stopping, and it is stated on")
    out.append("  L0's carrier rather than as a new primitive evil.")
    out.append("")

    out.append("WHAT THIS LAYER DOES NOT CONTAIN")
    out.append("-" * 72)
    out.append("  No age, capacity threshold, competence test, jurisdiction, remedy,")
    out.append("  procedure or party category. No deontic operator: nothing here is")
    out.append("  permitted, required, forbidden or owed. No verdict follows from any")
    out.append("  sign above, and nd-consent-is-good and nd-benefit-outweighs record")
    out.append("  the two most tempting crossings as refused rather than unnoticed.")
    out.append("  The absence is scanned by tests/test_consent.py over this module's")
    out.append("  own public names, not asserted in prose.")
    out.append("")
    return out


def build_report() -> list[str]:
    """Produce the report as lines, so tests can assert on it without capture."""
    out: list[str] = []
    out.append("hyperethics L0 creation + L1 entity + L2 will + L3 consciousness"
               " + L4 consent")
    out.append("=" * 72)
    out.append("")
    out.append("GROUNDING MORAL OPERATION  immanence: the creator is within what it creates")
    out.append("NUMBER ONE OPERANT         self-consistency: the creator is self-contained")
    out.append("")

    out.append("AXIOMS AND DERIVES, checked against each model of the four creation axioms")
    out.append("-" * 72)
    for factory in MODELS:
        model = factory()
        count = len(model.realms)
        out.append(f"model {model.name!r} ({count} realm{'' if count == 1 else 's'})")
        for verdict in check_axioms(model):
            out.append(_line(verdict.claim, verdict.status.value))
        for verdict in check_derives(model):
            out.append(_line(verdict.claim, verdict.status.value))
        out.append(_line("(L2 question) other-is-nonidentity",
                         other_is_nonidentity(model).status.value))
        out.append("")

    out.append("AXIOM INDEPENDENCE -- each countermodel fails exactly one axiom")
    out.append("-" * 72)
    for name, factory in INDEPENDENCE_MODELS.items():
        model = factory()
        failed = failed_axioms(model)
        ok = failed == (name,)
        out.append(_line(
            f"{model.name}",
            f"fails {', '.join(failed)}"
            + ("" if ok else "  <-- UNEXPECTED: should fail exactly " + name),
        ))
    out.append("")
    out.append("  Each of the four creation axioms fails in a structure where the other")
    out.append("  three hold. The fifth axiom is about values and operations, and its")
    out.append("  independence is shown with them below.")
    out.append("")

    out.append("CONCLUSIVE REFUTATIONS -- one countermodel settles a universal claim")
    out.append("-" * 72)
    separating = separating_model()
    out.append("  " + refuted_by(
        "every bearer inhabits what it creates",
        universal_immanence(separating), separating,
    ))
    orbit = orbit_model()
    out.append("  " + refuted_by(
        "exposure reaches to depth three",
        transitive_exposure(orbit, depth=3), orbit,
    ))
    out.append("")

    out.append("BEARER STANDING in the separating model")
    out.append("-" * 72)
    for entry in all_standings(separating):
        out.append("  " + entry.summary())
    out.append("")
    out.append("  'Self-contained' is structural, not evaluative. It says a bearer has")
    out.append("  no exterior vantage over its own creation. It does not say it is good.")
    out.append("")

    out.extend(_operations_section())
    out.extend(_entity_section())
    out.extend(_will_section())
    out.extend(_consciousness_section())
    out.extend(_consent_section())

    out.append("OPEN OBLIGATIONS -- not discharged by anything above")
    out.append("-" * 72)
    for title, status, note in OPEN_OBLIGATIONS:
        out.append(_line(title, status))
        out.append(f"      {note}")
    out.append("")

    out.append("WHAT THIS REPORT DOES NOT ESTABLISH")
    out.append("-" * 72)
    out.append("  Model checking confirms nothing universally. A claim shown here as")
    out.append("  HOLDS_IN_MODEL was checked against finite structures and is not")
    out.append("  thereby valid. Only the refutations above are conclusive, because a")
    out.append("  single countermodel settles a universal claim and no number of")
    out.append("  confirming models settles one. No proof-assistant theorem, no")
    out.append("  adequacy proof, and no ethical soundness result exists for this layer.")
    return out


def main() -> int:
    """Print the report. Returns nonzero if a structural expectation broke."""
    lines = build_report()
    print("\n".join(lines))
    failures = [line for line in lines if "UNEXPECTED" in line]
    if failures:
        return 1
    for factory in MODELS:
        model = factory()
        if not is_model(model):
            print(f"\nUNEXPECTED: {model.name!r} is not a model of the axioms")
            return 1
    for name, factory in INDEPENDENCE_MODELS.items():
        if failed_axioms(factory()) != (name,):
            return 1
    for factory in MODELS:
        model = factory()
        if any(v.status is not Status.HOLDS_IN_MODEL for v in check_derives(model)):
            print(f"\nUNEXPECTED: a derive failed in {model.name!r}")
            return 1
    for name, factory in OPERATION_INDEPENDENCE_MODELS.items():
        if failed_l0_axioms(factory()) != (name,):
            print(f"\nUNEXPECTED: {factory().name!r} should fail exactly {name}")
            return 1
    for factory in MODELS:
        for extended in (with_operations(factory()), archetype_alone(factory())):
            if not is_l0_model(extended):
                print(f"\nUNEXPECTED: {extended.name!r} does not satisfy all five axioms")
                return 1
            if not _holds(d_archetype_creates_create(extended)):
                print(f"\nUNEXPECTED: the archetype does not create create in {extended.name!r}")
                return 1
    found = [s for s in one_element_structures() if is_l0_model(s)]
    if len(found) != 1 or _shape(found[0]) != _shape(one_element_model()):
        print("\nUNEXPECTED: the one-element model stopped being the only one")
        return 1
    if not is_entity_model(canonical_model()):
        print("\nUNEXPECTED: the canonical entity structure is not a model of the L1 axioms")
        return 1
    for build in (canonical_mind_model, concretized_model, solitary_model):
        mind = build()
        if not is_mind_model(mind):
            print(f"\nUNEXPECTED: the L3 structure {mind.name!r} is not a model")
            return 1
        if any(
            v.status is not Status.HOLDS_IN_MODEL for v in check_mind_derives(mind)
        ):
            print(f"\nUNEXPECTED: an L3 derive failed in {mind.name!r}")
            return 1
    cheap = self_modeling_is_other_modeling(canonical_mind_model())
    if cheap.status is not Status.FAILS_IN_MODEL:
        print("\nUNEXPECTED: self-modelling stopped being cheap at L3")
        return 1
    for label, verdict in (
        ("time stopped being downstream of consciousness",
         consciousness_is_timed(canonical_mind_model())),
        ("thinking stopped being a capacity and became a requirement",
         every_mind_thinks(canonical_mind_model())),
        ("areality collapsed into whatever thought projects",
         areality_is_thought(canonical_mind_model())),
        ("thought became linguistic for free",
         thought_is_linguistic(solitary_model())),
        ("reflecting in thought started to entail reflecting in language",
         thought_reflection_is_linguistic(canonical_mind_model())),
        ("reflecting in language started to entail reflecting in thought",
         language_reflection_is_thoughtful(self_bridged_model())),
        ("self-modelling became reflection",
         self_modeling_is_reflection(canonical_mind_model())),
        ("reflection stopped being a capacity and became a requirement",
         every_mind_reflects(canonical_mind_model())),
    ):
        if verdict.status is not Status.FAILS_IN_MODEL:
            print(f"\nUNEXPECTED: {label}")
            return 1
    joint = reflective_model()
    if not all(
        f(joint, "high-tom-mind") for f in (reflects_in_thought, reflects_in_language)
    ) or not reflects(joint, "high-tom-mind"):
        print("\nUNEXPECTED: the two registers stopped being jointly satisfiable")
        return 1
    assert AXIOM_NAMES  # the report is keyed to the declared axiom order
    return 0
