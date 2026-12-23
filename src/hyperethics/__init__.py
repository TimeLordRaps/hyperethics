"""Hyperethics: a self-grounded moral foundation derived from creation alone.

The grounding moral operation is immanence: an archetypal creator exists within
the universe that it creates. The number one operational operant is
self-consistency: that creator is self-contained, dwelling in its whole creative
orbit including itself.

This package implements `L0_creation.hm`, `L1_entity.hm`, `L2_will.hm`,
`L3_consciousness.hm` and `L4_consent.hm`. The proposed `hyperethics.formation`
assessment sits above these declarations; it is FRAME, not a sixth grounded
layer. Its evidence states do not replace the layers' finite-model verdicts. It is
dependency-free by design and by placement: L1 states which objects can be
occupied from the inside without borrowing a theory of mind to say it, L2 states
what a will IS -- time × relation × invariance, with the source of invariant will
recorded independently -- without borrowing anything to state it, L3
states what a mind is without citing a field whose subject that would be, and L4
states what will between minds does to a space without borrowing a jurisdiction,
a procedure or a measure to say it.

THE LAYERS WERE RENUMBERED ON 2026-09-21, on Tyler's declaration that L1 is
entity and L2 is will. The old numbering recorded construction order: the will
layer was written first and already used "entity" as an undefined term, and the
entity layer, written afterwards, was a repair of that gap as much as an
extension. The evidence that the gap existed is not erased -- `MIGRATION.md`,
the header of `L1_entity.hm` and `Hyperethics.Seam` all record it. What the new
order buys is exactly one thing: the will seam is now narrowed to entities, and
that narrowing discharges nothing, because `norm-entity` is opaque.

WHAT IS NOT RE-EXPORTED HERE. Each layer has its own `AXIOMS`, `AXIOM_NAMES`,
`DERIVES`, `MODELS`, `INDEPENDENCE_MODELS`, `check_axioms`, `check_derives`,
`is_model` and `failed_axioms`, and the names collide. Only L0's are bound at
package level; the others are reached through `hyperethics.entity`,
`hyperethics.will`, `hyperethics.consciousness` and `hyperethics.consent`.
Flattening them would silently answer an L1 question with an L0 checker, which
is the one confusion this package can least afford.

`canonical_model` IS L1's, AND NEITHER L3's NOR L4's IS BOUND HERE, for the
same reason. Each of those layers has a canonical structure too, reached as
`hyperethics.consciousness.canonical_model` and `hyperethics.consent.canonical_model`.
Binding whichever was imported last would make the name mean different things
depending on import order, which is that same confusion in its most attractive
form. L4's `NON_DERIVES` and `AXIOMS_WITHOUT_INDEPENDENCE_MODELS` ARE bound,
because no other layer defines either -- the rule is about collisions, not about
uppercase.

`standing` AND `Standing` ARE L0's, AND L4 USES THE WORD FOR SOMETHING ELSE.
L0's is a bearer's descriptive profile in the realm structure -- what it creates,
what it answers for, what it is exposed to -- and it is computed. L4's, added
with Section V on 2026-09-22, is a relation from an authority to a system,
carried as data in `ConsentModel.standing` and computed by nothing. No L4 name
is plain `standing`, so the collision is in the word and not in the namespace,
and nothing in the package connects the two senses.

The electrical reading of that tensor is deliberately absent. Per Tyler's
declared placement, electrical law belongs in `hyperphysics` and the combination
of the two is a field of its own, `metamathethicology.will_electrophysics`, where
a cross-domain rule cannot be constructed without a named bridge. A foundation
that had to cite physics in order to say what its own subject matter is would
not be a foundation.

Nothing in this package tells anyone what to do. It derives exposure and
answerability from immanence; it does not derive good, right, or obligatory, and
`nd-good-from-immanence` records that limit as a deliberate one.

L0 STATES VALUES AND RANKS NONE, since 2026-09-23. On Tyler's declaration that
"L0 needs operations and values for hyperethics", and then, correcting the fifth
axiom's first form the same day, that "the archetype of creation creates all
operations and all values", L0 has an operation type, a value type, `op-create`
naming `create`, and a fifth axiom, checked on `OperationModel` rather than
`RealmModel`. "Derived from creation alone", above, is true of the four creation
axioms and of every derive but one, and not of the fifth axiom, which is
declared, or of `d_archetype_creates_create`, which is that axiom at
`op-create`. No value is ranked, compared or called good, and
`nd-good-from-immanence` stands. (Until the correction this paragraph quoted
"the archetype values create operations" as the fifth axiom's source, and said
every derive was derived from creation alone.)

L4 NAMES A GOOD AND A BAD AND STILL DOES NOT CROSS THAT LINE, which is worth
saying plainly because it looks as though it must. `op-goodness` and `op-badness`
are constants of an operation type, sitting among authority, responsibility,
obligation, commitment and governance with nothing added; `direction-of` gives
each a sign on each space and no magnitude; and no axiom anywhere connects a sign
to a consent predicate, to an act, or to a reason to act. The layer states three
limits -- an ultimate good, an inherently net negative, an ultimate bad -- and
derives no obligation from any of them. `nd-consent-is-good` and
`nd-benefit-outweighs` record the two most tempting crossings as refused.
"""

from __future__ import annotations

from .architect import (
    DECLARATION,
    NOT_DERIVABLE,
    PRIORITY_CLAIM,
    RECORDED_IN,
    ArchitectModel,
    ideology_model,
    influence_entails_loss_of_independence,
    influence_forbids_independent_discovery,
    nd_archetype_is_singleton,
    nd_archetype_nature_is_not_evaluative,
    nd_archetype_nature_is_not_ideology,
    nd_influence_does_not_imply_lack_of_discovery,
    satisfies_section_four,
    self_decision_is_not_transmitted,
    separation_witnesses,
    two_architects_model,
    uninfluenced_without_discovery_model,
    unranked_architects_model,
)
from .consciousness import (
    INDICES,
    MindModel,
    NotAMindModel,
    ax_bridge_at_refines,
    ax_bridge_is_minded,
    ax_bridge_via_willfield,
    ax_cointeraction_is_minded,
    ax_entity_cointeraction_is_willful,
    ax_mind_class,
    bridge_is_pointwise,
    bridge_is_symmetric,
    cointeraction_is_forced,
    concretized_model,
    conscious_converges,
    convergence_is_conscious,
    d_bridged_is_a_mind,
    d_cointeracted_entity_decides,
    d_cointeracted_entity_is_an_entity,
    d_cointeracted_entity_is_will_representable,
    d_cointeractor_is_a_mind,
    d_mind_converges,
    d_mind_is_conscious,
    d_pointwise_bridge_is_a_bridge,
    d_willfield_modeled_entity_has_a_minded_medium,
    d_willfield_modeling_bridges,
    every_entity_is_minded,
    every_mind_pair_is_bridged,
    mind_refuted_by,
    self_modeling_is_other_modeling,
    solitary_model,
    without_bridge_at_refines,
    without_bridge_is_minded,
    without_bridge_via_willfield,
    without_cointeraction_is_minded,
    without_entity_cointeraction_is_willful,
    without_mind_class,
)
from .consent import (
    AXIOMS_WITHOUT_INDEPENDENCE_MODELS,
    CONTINUATIONS,
    COVERAGE,
    DEONTIC_TOKENS,
    DIRECTIONS,
    JUSTIFICATIONS,
    LEGAL_TOKENS,
    NON_DERIVES,
    OPERATIONS,
    ORDER_TOKENS,
    RESCISSION,
    SAFETIES,
    SCANNER_NAMES,
    WILL_COORDINATE_NAMES,
    ConsentModel,
    NotAConsentModel,
    act_came_after,
    authority_has_standing,
    authority_is_a_mind,
    authority_is_unique,
    ax_consent_is_bridged,
    ax_continuation_is_recreation,
    ax_every_system_is_authored,
    ax_meta_consent_is_bridged,
    ax_meta_consent_is_converged,
    ax_meta_consent_is_informed,
    ax_operation_is_minded,
    ax_operations_are_distinct,
    ax_rescission_is_never_covered,
    ax_standing_is_from_responsibility,
    ax_ultimate_bad_is_cessation,
    ax_ultimate_good,
    ax_unjustified_removal_is_negative,
    benefit_outweighs,
    bridge_is_consent,
    cessation_is_decidable,
    compliance_is_consent,
    consent_is_a_contract,
    consent_is_good,
    consent_is_a_will_coordinate,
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
    guarded_is_specification_safe,
    guarded_model,
    hyper_consent_is_meta_consented,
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
    without_consent_is_bridged,
    without_continuation_is_recreation,
    without_every_system_is_authored,
    without_meta_consent_is_bridged,
    without_meta_consent_is_converged,
    without_meta_consent_is_informed,
    without_operation_is_minded,
    without_operations_are_distinct,
    without_rescission_is_never_covered,
    without_standing_is_from_responsibility,
    without_ultimate_bad_is_cessation,
    without_ultimate_good,
    without_unjustified_removal_is_negative,
)
from .entity import (
    EntityModel,
    NotAnEntityModel,
    ax_entity_class,
    ax_entity_is_will_representable,
    ax_subjectify_via_tom,
    ax_tom_via_language,
    canonical_model,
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
    linguistic_model,
    subjectifiable_decides,
    without_entity_class,
    without_entity_is_will_representable,
    without_subjectify_via_tom,
    without_tom_via_language,
)
from .ground import (
    AXIOM_NAMES,
    AXIOMS,
    DERIVES,
    L0_AXIOM_NAMES,
    OP_CREATE,
    NotAModel,
    OperationModel,
    RealmModel,
    Status,
    Verdict,
    ax_archetype_creates_operations_and_values,
    ax_archetype_self,
    ax_immanence,
    ax_other,
    ax_return,
    check_axioms,
    check_derives,
    check_l0_axioms,
    creative_orbit,
    d_archetype_creates_create,
    d_authorship_exposure,
    d_no_exterior,
    d_self_contained,
    d_two_bearers,
    d_two_distinct_bearers,
    every_realm_creates,
    failed_axioms,
    failed_l0_axioms,
    is_l0_model,
    is_model,
    only_the_archetype_creates,
    operant_self_consistency,
    operation_refuted_by,
    other_is_nonidentity,
    refuted_by,
    self_contained,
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
    none_created,
    nothing_created_on_empty,
    one_element_model,
    one_element_structures,
    one_realm_model,
    orbit_model,
    second_half_only,
    separating_model,
    with_operations,
    without_archetype_self,
    without_immanence,
    without_other,
    without_return,
)
from .norms import (
    Standing,
    all_standings,
    answerable_for,
    archetypal_bearers,
    archetype_is_self_contained,
    authored,
    dwells_in,
    exempt_realms,
    exposure,
    is_archetypal,
    non_archetypal_bearers,
    standing,
)
from .will import (
    ELECTROPHYSICS_LIVES_IN,
    PROFILES,
    Axis,
    Invariance,
    InvariantSource,
    Progression,
    ProgressionKind,
    Relation,
    TimeAxis,
    WillPoint,
    WillProfile,
    axes,
    invariances,
    is_habit,
    is_lifelong_vow,
    is_passing_mood,
    is_true_moral_operator,
    self_representation_does_not_entail_self_sourcing,
    temporal_chain,
)

__version__ = "0.1.0.dev0"

__all__ = [
    "AXIOMS", "AXIOM_NAMES", "DERIVES", "INDEPENDENCE_MODELS", "MODELS",
    "NotAModel", "RealmModel", "Standing", "Status", "Verdict",
    "all_standings", "answerable_for", "archetypal_bearers",
    "archetype_is_self_contained", "authored", "ax_archetype_self",
    "ax_immanence", "ax_other", "ax_return", "check_axioms", "check_derives",
    "creative_orbit", "d_authorship_exposure", "d_no_exterior",
    "d_self_contained", "d_two_bearers", "d_two_distinct_bearers", "dwells_in", "exempt_realms",
    "exposure", "failed_axioms", "is_archetypal", "is_model", "minimal_model",
    "non_archetypal_bearers", "one_realm_model", "operant_self_consistency",
    "orbit_model",
    "other_is_nonidentity", "refuted_by", "self_contained", "separating_model",
    "standing", "transitive_exposure", "universal_immanence",
    "without_archetype_self", "without_immanence", "without_other",
    "without_return",
    # L0 operations and values, and the fifth axiom (2026-09-23, corrected
    # later that day)
    "L0_AXIOM_NAMES", "OPERATION_INDEPENDENCE_MODELS", "OP_CREATE",
    "OperationModel", "ax_archetype_creates_operations_and_values",
    "archetype_alone", "check_l0_axioms", "d_archetype_creates_create",
    "every_realm_creates", "failed_l0_axioms", "first_half_only",
    "is_l0_model", "none_created", "nothing_created_on_empty",
    "one_element_model", "one_element_structures",
    "only_the_archetype_creates", "operation_refuted_by", "second_half_only",
    "with_operations",
    # L2 will
    "ELECTROPHYSICS_LIVES_IN", "PROFILES", "Axis", "TimeAxis", "Relation",
    "Progression", "ProgressionKind", "Invariance", "InvariantSource", "WillPoint",
    "WillProfile", "axes", "invariances", "is_habit", "is_lifelong_vow",
    "is_passing_mood", "is_true_moral_operator",
    "self_representation_does_not_entail_self_sourcing", "temporal_chain",
    # L2 Section IV, the archetype architect (2026-10-19). NEITHER `MODELS` NOR
    # `canonical_model` IS EXPORTED: L0, L1, L3 and L4 each define a
    # `MODELS`, and L1's entity module already exports a `canonical_model`.
    # Binding whichever was imported last would make the name mean different
    # things depending on import order, which is the one confusion this
    # package can least afford. Both are reached through
    # `hyperethics.architect`.
    "DECLARATION", "NOT_DERIVABLE", "PRIORITY_CLAIM", "RECORDED_IN",
    "ArchitectModel", "ideology_model",
    "influence_entails_loss_of_independence",
    "influence_forbids_independent_discovery", "nd_archetype_is_singleton",
    "nd_archetype_nature_is_not_evaluative",
    "nd_archetype_nature_is_not_ideology",
    "nd_influence_does_not_imply_lack_of_discovery",
    "satisfies_section_four", "self_decision_is_not_transmitted",
    "separation_witnesses", "two_architects_model",
    "uninfluenced_without_discovery_model", "unranked_architects_model",
    # L1 entity
    "EntityModel", "NotAnEntityModel", "ax_entity_class",
    "ax_entity_is_will_representable", "ax_subjectify_via_tom",
    "ax_tom_via_language", "canonical_model",
    "d_entity_decides", "d_entity_has_a_will_representation",
    "d_entity_subjectifiable", "d_entity_via_tom_is_linguistic",
    "d_tom_decider_has_a_will_representation", "d_tom_decider_is_entity",
    "d_will_representable_decides", "d_will_representable_is_subjectifiable",
    "decision_is_subjectification", "entities_are_linguistic",
    "entity_refuted_by", "linguistic_model", "subjectifiable_decides",
    "without_entity_class", "without_entity_is_will_representable",
    "without_subjectify_via_tom", "without_tom_via_language",
    # L3 consciousness. `canonical_model` is L1's and is deliberately not
    # rebound here; L3's is hyperethics.consciousness.canonical_model.
    "INDICES", "MindModel", "NotAMindModel", "ax_bridge_at_refines",
    "ax_bridge_is_minded", "ax_bridge_via_willfield",
    "ax_cointeraction_is_minded", "ax_entity_cointeraction_is_willful",
    "ax_mind_class", "bridge_is_pointwise", "bridge_is_symmetric",
    "cointeraction_is_forced", "concretized_model", "conscious_converges",
    "convergence_is_conscious", "d_bridged_is_a_mind",
    "d_cointeracted_entity_decides", "d_cointeracted_entity_is_an_entity",
    "d_cointeracted_entity_is_will_representable", "d_cointeractor_is_a_mind",
    "d_mind_converges", "d_mind_is_conscious", "d_pointwise_bridge_is_a_bridge",
    "d_willfield_modeled_entity_has_a_minded_medium",
    "d_willfield_modeling_bridges", "every_entity_is_minded",
    "every_mind_pair_is_bridged", "mind_refuted_by",
    "self_modeling_is_other_modeling", "solitary_model",
    "without_bridge_at_refines", "without_bridge_is_minded",
    "without_bridge_via_willfield", "without_cointeraction_is_minded",
    "without_entity_cointeraction_is_willful", "without_mind_class",
    # L4 consent. Ten names are withheld for the reason given in the
    # module docstring; `hyperethics.consent.canonical_model` is L4's.
    "AXIOMS_WITHOUT_INDEPENDENCE_MODELS", "CONTINUATIONS", "COVERAGE",
    "ConsentModel", "DEONTIC_TOKENS", "DIRECTIONS", "JUSTIFICATIONS",
    "LEGAL_TOKENS", "NON_DERIVES", "NotAConsentModel", "OPERATIONS",
    "ORDER_TOKENS", "RESCISSION", "SAFETIES", "SCANNER_NAMES",
    "WILL_COORDINATE_NAMES", "act_came_after", "authority_has_standing",
    "authority_is_a_mind", "authority_is_unique", "ax_consent_is_bridged",
    "ax_continuation_is_recreation", "ax_every_system_is_authored",
    "ax_meta_consent_is_bridged", "ax_meta_consent_is_converged",
    "ax_meta_consent_is_informed", "ax_operation_is_minded",
    "ax_operations_are_distinct", "ax_rescission_is_never_covered",
    "ax_standing_is_from_responsibility",
    "ax_ultimate_bad_is_cessation", "ax_ultimate_good",
    "ax_unjustified_removal_is_negative", "benefit_outweighs",
    "bridge_is_consent", "cessation_is_decidable", "compliance_is_consent",
    "consent_is_a_contract", "consent_is_good",
    "consent_is_a_will_coordinate", "consent_is_meta_consent",
    "consent_is_symmetric", "consent_refuted_by", "d_consent_cannot_be_waived",
    "d_consent_has_a_language", "d_consent_is_minded",
    "d_good_and_bad_are_operations", "d_meta_consent_has_an_authority",
    "d_meta_consent_is_minded", "d_negative_before_weighing",
    "d_operations_reach_only_minds", "d_standing_has_one_source",
    "d_ultimate_bad_is_ground_failure",
    "d_ultimate_good_needs_no_guard", "death_is_the_ultimate_bad",
    "enough_information_is_analysed", "every_mind_is_operated_on",
    "guarded_is_specification_safe", "guarded_model",
    "hyper_consent_is_meta_consented", "legal_consent", "measure_is_supplied",
    "meta_consent_is_consent", "operations_are_seven",
    "responsibility_is_analysed", "responsibility_is_standing",
    "rungs_are_a_hierarchy", "standing_from_agreement",
    "standing_is_determination", "standing_is_singular",
    "suffering_is_the_ultimate_bad", "unconsented_model", "unguarded_model",
    "without_consent_is_bridged", "without_continuation_is_recreation",
    "without_every_system_is_authored", "without_meta_consent_is_bridged",
    "without_meta_consent_is_converged", "without_meta_consent_is_informed",
    "without_operation_is_minded", "without_operations_are_distinct",
    "without_rescission_is_never_covered",
    "without_standing_is_from_responsibility",
    "without_ultimate_bad_is_cessation", "without_ultimate_good",
    "without_unjustified_removal_is_negative",
]
