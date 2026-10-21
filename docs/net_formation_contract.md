# Comparative net formation: proposed contract

**[FRAME]** This proposal develops the user's claim that people shaped by chaos
and people shaped by order, comfort and expanding horizons are differently
impacted at net. A difference in formative impact, a preference between outcomes,
a cardinal magnitude, and culpability are distinct propositions. The declaration
does not itself prescribe a scalar score or weights.

The existing [paired case](../src/hyperethics/formative_case.py) retains evidence
but cannot establish a net relation by juxtaposition alone. The proposal below
adds a conditional comparative meaning. It does not redefine full hyperethics
completion as producing this one partial relation.

## Explicit premises before a comparison

1. Bind the two exact cases and their scopes. A comparison of current state,
   formative history, or causal impact must name which one it assesses.
2. Declare each component's meaning, domain and direction. Less corruption and
   more actual opportunity are candidate directions, not consequences of a
   field name. Pleasure and comfort need their own justification; neither is
   automatically a moral improvement.
3. Supply a component comparison, not merely two occurrence findings. Two
   SUPPORTED harm findings do not establish equal harm. The binary values in
   the experiment below are abstract component levels, never evidence states.
4. Declare whether the components cover the intended net claim. An incomplete
   component list can support a listed-profile relation only. Missing relevant
   dimensions cannot silently be assumed equal or irrelevant.
5. State the aggregation assumptions. The initial proposal permits every
   valuation that respects the declared component directions; it selects none
   as the person's actual value function. It supplies no exchange weights.

**[OPEN]** Establishing these premises for real histories is a substantive
ethical and empirical obligation. None is discharged by data-class validation.

## What follows under the proposed premises

**[FORM]** Let `n` be a positive integer, the number of components. Let `P` be
the set `{0,1}^n` of binary profiles. A profile `x` has component `x_i`, with
index `i` ranging from 1 through `n`. The labels 0 and 1 have no physical unit;
1 is the declared preferred level in that component. Define `x <= y` to mean
`x_i <= y_i` for every component. Let `M` contain every function from `P` to
`{0,1}` that preserves this order. The output labels also have no physical unit
and provide no cardinal moral magnitude.

Then `x <= y` if and only if `f(x) <= f(y)` for every `f` in `M`.

Proof: the forward direction is the definition of order preservation. For the
reverse direction, if `x <= y` fails, some component `j` has `x_j = 1` and
`y_j = 0`. The projection `f(z) = z_j` preserves component order, yet
`f(x) > f(y)`, contradicting the proposed universal inequality. This is a
mathematical statement about the declared binary model, not its ethical adequacy.

The theorem establishes a weak relation. Even when `x < y` in the sense that
`x <= y` and `x != y`, the constant-zero function belongs to `M` and ties them.
A strict overall conclusion therefore requires an additional responsiveness
premise. Do not silently upgrade weak non-worsening to strict benefit.

For crossing profiles `(1,0,0)` and `(0,1,0)`, projection onto the first
component favors the first profile; projection onto the second favors the
second. Equal numbers of preferred components do not establish indifference.

## Executed countermodels

[The experiment](../scripts/net_formation_countermodels.py) exhausts all eight
three-component profiles and all 256 binary-valued functions on them. Exactly
20 preserve component order. Across all 64 ordered profile pairs, universal
weak comparison agrees with componentwise comparison. The
[result artifact](../validation/net-formation-countermodels.json) includes both
opposed crossing valuations and a constant valuation witnessing a tie despite
strict component improvement. [Acceptance tests](../tests/test_net_formation_countermodels.py)
check these results. This computation is exhaustive only for that finite model;
the prose argument above supplies the general finite-binary statement. No Lean
kernel proof or real-world validation is claimed for this increment.

Reproduce with `python scripts/net_formation_countermodels.py`. The script prints
its result and does not rewrite evidence files automatically.

## Production acceptance contract

**[FRAME] implemented at checkpoint 24 in `net_formation.py`:** report separate states for exact
listed-component comparison and whole-scope comparison. Expose each component's
source, direction, comparison basis, uncertainty and declared coverage. In the
initial no-exchange interpretation:

- All aligned component relations support conditional weak dominance.
- Opposed component relations produce a crossing profile; neither ordering is
  justified without more assumptions. Crossing is not indifference.
- Unknown and conflicted comparisons remain distinct. Missing comparability
  must not become evidence of equality.
- Incomplete coverage blocks promotion from listed components to whole scope.
- A weak relation must not be labelled strict benefit, moral superiority,
  equal harm, or relative culpability.
- Duplicate components cannot be counted repeatedly as added evidence.
- Changing the cases, meanings, directions or coverage invalidates reuse of
  bound component evidence.

Counterexamples must precede implementation: crossing benefits and burdens;
all-equal recorded evidence with unknown actual magnitudes; strict component
gain under an insensitive valuation; missing dimensions; invalid evidence
transfer; and favorable context contributing to wrongdoing.

## Remaining scope

This is an explicit intermediate contract, not a substitute for the user's
entire net-impact claim. Cardinal measurement, differing component salience,
causal interactions, correlated uncertainty, and responsibility still need
definitions and evidence. Layer 4's open measure obligation in
[OpenObligations.lean](../lean4/Hyperethics/OpenObligations.lean) remains open.
No sibling repository change is needed to execute these countermodels.

## Implemented interface and source bridge

`ComparisonFrame` binds two exact FormativeCase values and a comparison scope.
Each `ComponentComparison` declares a unique key/meaning, raw ComponentRelation,
preferred ComponentDirection, comparison evidence and direction evidence.
`NetComparison` binds these to coverage and monotonicity findings. Empty component
lists and duplicate keys or exact meanings are rejected. A component from a
changed frame cannot be silently reused. Creating a new component is a new
assessment; this does not authenticate any copied evidence locator.

`net_comparison_report` returns listed_component_relation separately from
whole_scope_relation. LEFT_NO_WORSE and RIGHT_NO_WORSE are weak relations;
COMPONENTWISE_EQUAL concerns declared components only. CROSSING, UNKNOWN,
CONFLICTED and NOT_COMPARABLE remain distinct. Unsupported comparison evidence
does not imply the opposite relation. An unsupported direction blocks orientation.
No EvidenceState is accepted as a ComponentRelation or converted to magnitude.

The synthetic `validation/net-comparison-example.json` shows a supplied crossing
profile. **[FRAME] checkpoint 26:** `OpportunityComponent` also binds an exact
`OpportunityComparison` to the ordered histories of a `ComparisonFrame`. It
requires a named component meaning, axis (`practical` or `free_informed`),
interpretation evidence, preference direction, and direction evidence. The
interpretation finding asserts that this domain and axis represent this component
for this frame's scope. Names alone do not support that correspondence.

`NetComparison` accepts supplied and opportunity-derived components together.
The adapter uses `domain_practical_relation` or `domain_free_informed_relation`,
never a listed-set result promoted past missing inventory coverage. Subset and
superset map to less and more by inclusion, with no physical unit, count-based
ranking, or cardinal magnitude. Incomparable sets remain CROSSING; UNKNOWN,
CONFLICTED and NOT_COMPARABLE remain distinct. Net coverage and source-domain
coverage are separate premises. A supported one cannot replace the other.

Every derived component report retains `source_binding`, the full `source_report`,
the interpreted `comparison`, and its `oriented_relation`. Unsupported
interpretation cannot support dominance. Preference for more opportunity is not
inferred. Swapped histories and reuse under a changed case frame are rejected;
repeating the exact source and axis under different component names is rejected.
Different but overlapping sources can still coexist: independence and exhaustive
coverage remain assessed assumptions, not conclusions from distinct names.

Source observations need not precede conduct because this interface compares
declared conditions; it does not assert that those conditions caused the act.
Conduct-specific causal paths retain their own chronology and contribution gates.
The [adapter acceptance cases](../tests/test_opportunity_net.py) cover source
uncertainty, coverage, interpretation, axis separation, exact bindings, and mixed
supplied/derived crossing profiles. Empirical validity and the broader net-impact
theory remain OPEN.

**[FRAME] checkpoint 27:** `AspectComponent` binds an exact snapshot `Comparison`
to the ordered case histories with axis `corruption` or `exposure`. Interpretation
and direction evidence remain separate. LESS_AFFECTED and MORE_AFFECTED become
LEFT_LESS and LEFT_MORE for the selected aspect set; incomparable sets remain
CROSSING. Neither counts nor evidence-state labels become moral magnitudes.
The complete comparison, both axis orders, possible orders, exact positions,
and source findings remain in `source_report`; `source_binding` preserves the
component interpretation. Exact source/axis aliases are rejected.

The meaning is confined to the explicitly declared aspects at the snapshots.
It does not establish total corruption, total exposure or lifetime innocence.
Net coverage is a separately supplied premise about the intended net claim,
not proof that the aspect inventory covers an entire mind. Exposure can decline
while corruption stays equal; a currently uncorrupted observation can belong to
a history whose preservation was refuted. No causal effect follows from either.

The existing trajectory contradiction rule is shared with the adapter: supported
historical preservation together with supported snapshot corruption is CONFLICTED.
Both sides' `history_consistency` findings are exposed. Such a contradiction blocks
an unqualified corruption-component order while preserving the raw computed order.
It does not change the independent exposure order. UNKNOWN consistency means the
one-way contradiction check established no conflict, not that it proved agreement.
The [aspect tests](../tests/test_aspect_net.py) include these counterexamples and a
mixed opportunity-gain/corruption-burden assessment that remains CROSSING.

## General product-order justification

**[FORM] checkpoint 28:** Let `X` be a type of profiles, and let `R(x,y)` mean
that profile `x` precedes `y` in a declared weak preference order. Assume `R` is
reflexive (`R(x,x)`) and transitive (`R(x,y)` and `R(y,z)` imply `R(x,z)`). A
predicate valuation `P : X -> Prop` preserves `R` when `R(x,y)` and `P(x)` imply
`P(y)`. These predicates have no physical unit or cardinal magnitude.

Then `R(x,y)` holds exactly when every preserving predicate true at `x` is true
at `y`. Forward: apply preservation. Reverse: choose the principal upper-set
predicate `P(z) = R(x,z)`. Transitivity makes it preserving, reflexivity makes
it true at `x`, and the universal premise therefore gives `R(x,y)`.

For an index type `I`, component domains `X_i`, and component relations `R_i`,
a profile selects `x_i` from each `X_i`. Define the product relation by requiring
`R_i(x_i,y_i)` for every `i` in `I`. Component reflexivity and transitivity imply
the same properties for the product, so the theorem applies to that product.
Finiteness and antisymmetry are unnecessary for this statement. Inclusion and
reverse inclusion of aspect or opportunity predicates meet these assumptions;
which direction is preferred is supplied separately.

The eight new theorems in [FormationOrder.lean](../lean4/Hyperethics/FormationOrder.lean)
establish this argument, the oriented-inclusion premises, and two limits:

- For crossing profiles, their two principal upper sets supply opposite
  preserving predicates. Universal preference cannot resolve the crossing.
- A constant predicate preserves any relation and ties any two profiles.
  Strict component improvement therefore does not force every preserving
  valuation to distinguish them.

The kernel audit reports no axioms for these eight results. The broader audit
still carries 40 open obligations; none is discharged by these structural proofs.

**[FORM, finite execution]** `python scripts/net_formation_countermodels.py --sets`
enumerates two two-member domains: corrupted aspects ordered by reverse inclusion,
and available opportunities ordered by inclusion. There are 16 profiles, 65,536
binary valuations, and 168 preserving valuations. All 256 ordered profile pairs
agree with universal comparison over those valuations. The
[recorded result](../validation/net-set-countermodels.json) includes opposing
crossing witnesses and a constant tie. The
[integration test](../tests/test_net_set_countermodels.py) independently compares
all 256 pairs through the actual AspectComponent/OpportunityComponent path.

**[FRAME]** Applying this theorem to formative assessment still assumes meaningful
component domains, valid observations, justified directions, and adequate coverage.
**[OPEN]** The general Lean theorem does not prove the Python implementation for
all inputs, including uncertain/conflicted observations; the finite integration
check covers fully determined two-member domains only. Cardinal measurement,
causal interactions, empirical validity, and relative culpability remain open.

## Decisive subprofiles under uncertainty

**[FRAME] checkpoint 29:** a supported crossing component, or two supported
opposing component directions, supplies a crossing witness. Once present, no
completion of another valid component's unknown order can restore dominance.
This argument holds for any nonempty subset of completions and does not require
independent uncertainties. It does not establish that the supplied evidence is
jointly consistent; explicit CONFLICTED and NOT_COMPARABLE states still block
unqualified aggregation.

The report's `crossing_witness_components` identifies one deterministic witness:
one crossing component or one component in each opposing direction. These keys
remain visible even when another component or whole-scope premise blocks a final
relation. They certify only the reported subprofile, not the whole assessment.

Unknown order values and unsupported ordering premises differ. Crossing survives
the former when comparison/interpretation and direction premises are supported.
Derived components additionally require supported source comparability, and
opportunity components require supported coverage on both source inventories.
Otherwise the aggregate remains UNKNOWN while retaining its crossing witness.
Whole-scope coverage and monotonicity gates remain independent and unchanged.

The independent completion test covers all 125 three-component profiles drawn
from less/equal/more/crossing/unknown, comparing every concrete completion.
Source-adapter tests separately withhold each premise. This is bounded executable
evidence, not a general proof of the Python implementation or evidence validity.

## A formative difference without a preferred direction

**[FRAME] checkpoint 77:** The comparison receipt now reports
`supplied_difference_witness_components` for declared component contrasts whose
comparison evidence is `SUPPORTED`. A witnessed `LEFT_LESS`, `LEFT_MORE` or
`CROSSING` relation says the supplied, scoped component profiles differ. It
requires neither an ethical preference direction nor whole-net coverage.
For derived opportunity components, the source comparison and both domain
coverage findings must also be supported; for derived aspect components, the
source comparison must be supported and a corruption-history conflict cannot
serve as a difference witness. The result can therefore retain a known
contrast even when another component is unknown or a preference direction has
not been justified.

For example, one supplied comparison may support different current corruption
on a declared aspect while evidence about access is missing. The witness names
that aspect; `whole_scope_relation` stays `UNKNOWN`. Or a supported opportunity
contrast may survive an unknown judgment about whether more of that opportunity
is preferable for the stated purpose. The contrast is descriptive, while
preference and ethical net remain separate. An empty witness list does not
establish sameness: missing or conflicted evidence can hide a difference.

**[OPEN]** A scoped recorded difference is not a causal difference, a difference
in cardinal net impact, or a culpability ranking. It does not authenticate the
supplied comparison or prove that the listed dimensions exhaust a life.

## Historical path as a conditional net component

**[FRAME] checkpoint 91:** `HistoricalPathComponent` binds a supplied effect
comparison to an exact `HistoryCorrespondence` for the two ordered case
histories. Its gates are independent: comparable joint-facet difference,
interpretation of that path as the named component, causal contribution to the
declared effect contrast, the effect's comparison basis, and its preferred
direction. The correspondence report is retained with the original supplied
effect and both path findings. It cannot substitute current snapshot equality
for a life path, and a changed history cannot reuse the component.

The [regression](../tests/test_historical_path_net.py) gives two synthetic
people the same supported harmful act and equal current declared corruption.
One recorded path includes unnecessary authority chaos without negative intent;
the other includes supplied order and comfort. With all five path/effect gates
and whole-scope coverage and monotonicity supplied, the path effect supports a
conditional `RIGHT_NO_WORSE` relation on the declared components. Removing the
causal premise or one facet alignment returns `UNKNOWN`; an unknown preferred
direction preserves the supported path-effect contrast but blocks ethical
orientation. A non-difference in the recorded facet pattern does not prove
equal formative effects. Refuted semantic alignment is `NOT_COMPARABLE`, and
conflicted effect evidence remains `CONFLICTED`.

**[OPEN]** The effect comparison and causal contribution are supplied findings,
not estimated from episode evidence or authenticated by reference locators.
Even a conditional weak whole-scope relation depends on contestable coverage
and monotonicity premises. Equal supported harm findings do not establish equal
harm magnitude. Strict net benefit, cardinal net difference, and relative
culpability remain `UNKNOWN`.

**[FRAME] checkpoint 96 named formative capacity:**
[`FormativeCapacityObservation`](../src/hyperethics/capacity_outcome.py)
records whether one defined ability is present under written conditions at an
ordinal position after the exact history's recorded episodes. Its Boolean flag
has no physical unit, intensity or moral magnitude. This applied ability is distinct
from Layer 4's capacity to rescind a provision and from actual access to a
particular opportunity. A locator identifies a source without authenticating
the observation.

[`CapacityPathComponent`](../src/hyperethics/net_formation.py) binds one such
observation to each ordered history of a `HistoricalPathComponent`. The target
key must match; changed histories and an observation before the formative
episodes are rejected. The raw presence pair yields `LEFT_LESS`, `LEFT_MORE`
or `EQUAL`. To use that pair as the named historical effect, separate supplied
findings must support both measurements, common outcome meaning, temporal
alignment, transportability, effect correspondence and contribution of the
formative path to this *specific capacity*. The historical path's own facet,
interpretation, causal, effect-comparison and ethical-direction gates still
apply. A generic conduct-causal finding cannot fill the capacity-specific
contribution. If fully comparable observations disagree with a declared effect
relation, the component reports `CONFLICTED` even when ethical direction is
unknown.

The [acceptance cases](../tests/test_capacity_path_net.py) hold supported act
harm on both sides while a matched capacity difference conditionally changes
only the listed component relation. With coverage and monotonicity left
unknown, `whole_scope_relation`, strict benefit, cardinal net difference and
relative culpability remain `UNKNOWN`. The ability definition, measurements,
transport and causation are supplied; this does not establish a real person's
capacity, path-specific effect or comparison of whole lives. A controlled
*conduct* receipt is not a source for this capacity component.

## Repeated outcomes and causal overlap

**[FORM] checkpoint 92:** Let `α` be an outcome type, `r : α → α → Prop` a
declared weak relation, and `x,y : α` two outcomes. There is no physical unit
or cardinal magnitude in the relation. `Repeated x` places `x` under both
Boolean coordinate labels. The assumption-free
[Lean results](../lean4/Hyperethics/FormationOrder.lean) prove that the product
order on `(x,x)` and `(y,y)` with `r` in both coordinates holds exactly when
`r x y` holds. Repeating the *same outcome with the same direction* is
idempotent for weak order; it cannot establish a second independent gain.

If the second coordinate reverses the direction, the product order holds
exactly when both `r x y` and `r y x` hold. If `r` is antisymmetric, this
requires `x = y`. The synthetic [overlap cases](../tests/test_historical_path_net.py)
show the current report's corresponding behavior: two differently named
copies of one supplied path effect still yield only a weak no-worse relation,
and opposed supplied directions yield a declared `CROSSING`, not a verdict
about which preference is right. Two difference-witness keys can therefore
name one stipulated effect; their count is not effect count or benefit size.

**[FRAME]** Distinct outcomes may share a causal route, such as authority chaos
reducing opportunity and later capacity. This dependence does not by itself
invalidate a componentwise weak order, and an independence gate would exclude
valid dependent profiles. Conversely, distinct keys, words or evidence
locators do not establish distinct outcomes, justified directions or adequate
coverage. The current interface cannot authenticate that two meanings are
aliases. A generic source-overlap warning would only restate supplied metadata,
so no new automatic gate is added. Outcome identity and any claimed mediation
must be established for the particular comparison before interpreting witness
keys as distinct effects. An actual moral disagreement over one outcome's
direction remains **[OPEN]**; the structural `CROSSING` does not settle it.

**[FRAME] checkpoint 98:** The
[capacity/opportunity overlap cases](../tests/test_capacity_opportunity_overlap.py)
bind a named post-history ability and practical access to a named course to
the same ordered histories. Both differences can be supported, yielding two
*component-key* witnesses and only a conditional weak listed order. There
are at least three live readings of that same pair of records: access and
ability describe one operational effect; access enables a distinct later
ability; or their identity and dependence are unresolved. The current
observations cannot choose among those readings. Two keys therefore do not
establish two distinct gains, and a missing capacity transport finding cannot
be supplied by the opportunity result. If the supported components point
opposite ways, `CROSSING` describes the declared profile while overlap,
ethical priority and whole net stay open. A blanket independence gate would
exclude the valid access-to-ability path, so no new automatic gate is added.
An effect-identity assessment would need its own outcome definitions, timing,
source provenance and causal assumptions before it could justify counting
distinct effects.

**[FRAME] checkpoint 106:** `InformationConductComparison` in the
[information-to-conduct module](../src/hyperethics/information_conduct.py)
requires the net frame's left and right formative cases to equal those carried
by two exact joined information/conduct receipts. The
[characterization and countercases](../tests/test_information_conduct_comparison.py)
show that the raw `NetComparison` could already report two difference-witness
keys for one stipulated ability effect, yet had no binding to either
information receipt. The new wrapper preserves the raw conditional component
order and reports effect identity and any derivation of those components from
the withholding paths as `UNKNOWN`. It does not add an independence gate:
dependent but genuinely distinct outcomes remain admissible, while repeated
labels cannot be counted as distinct gains. Even supported declared coverage
and monotonicity do not convert its weak order into actual lifetime net,
strict benefit, equal harm or relative culpability.

**[FORM, finite] checkpoint 107:** The
[effect-identity countermodels](../scripts/effect_identity_countermodels.py)
stipulate either one `course_access` outcome read under two labels, or separate
`course_access` and `retained_ability` outcomes with the second depending on
the first. Both produce exactly the same natural reports for access absent and
present. Setting the access target to absent also produces the same reports.
Altering only the ability *report* can make the two labels disagree in either
model without changing how many outcome targets exist. An independent ability-
target operation is defined only in the second model; that difference is a
model assumption, not a real-world intervention result. The
[recorded traces](../validation/effect-identity-countermodels.json) and
[acceptance cases](../tests/test_effect_identity_countermodels.py) reproduce
these finite claims. The earlier checkpoint99 models test *which access or
background condition controls a flag*; these models isolate the different
question of whether the flag names a second target at all.

**[OPEN]** Before a real `NetComparison` could treat two keys as two outcome
coordinates, it would need target definitions, subject and time alignment,
measurement/construct validity, provenance for the reported values, and a
defensible account of whether one reading is an alias, a proxy, or a distinct
dependent consequence. A valid separate target probe might help, but it is
not assumed feasible, ethical, or the only possible evidence. Manipulating a
report is not manipulating its target. Distinct outcome coordinates alone
still do not establish additive value, a cardinal gain, whole-scope coverage
or relative blame.

**[FORM, finite] checkpoint 99:** Let `B` be a Boolean background condition,
`L` earlier learning access, `A` current practical access, and `F` a reported
ability flag. Every variable is dimensionless; none is a moral magnitude.
Three explicit mechanisms set `F = A` (current-access proxy), `F = L`
(retained ability shaped by earlier access), or `F = B` (ability supplied by
the background). In ordinary recorded histories `L = A = B`, so both
background values yield the same full reported trace under all three
mechanisms. Holding `B = L = true` while setting `A = false` separates the
proxy; holding `B = A = true` while setting `L = false` separates the
learning route. The [Python models](../scripts/capacity_opportunity_countermodels.py)
and [assumption-free Lean results](../lean4/Hyperethics/CausalIdentification.lean)
check those finite equations. The proxy also has a different outcome meaning:
its flag is not an independently measured retained ability. The two retained
ability readings share a proposed outcome meaning but disagree about its
cause. Natural paired records therefore identify neither meaning nor causal
route. The formal interventions specify what would distinguish these models
*if* their measurements, feasibility, timing, alternative routes and
transport were justified; they are not a human intervention protocol or
evidence that any person's ability was changed. Effect count and ethical net
remain **[OPEN]**.

**[FRAME] checkpoint 93:** Causal dependence is a further question from
component overlap. The [access-mediation countermodels](../scripts/authority_mediation_countermodels.py)
hold the natural traces and even the total authority-action response fixed
between two models while changing the response to controlled access
restoration. A `HistoricalPathComponent` cannot obtain its
`causal_contribution` finding from a recorded path, an access-loss observation
or a total-action contrast alone. Those sources may motivate a probe, but
the controlled intervention's meaning, feasibility, exclusion of other
routes and outcome relevance need independent assessment. An effect on one
wrongdoing event is not a measurement of lifetime formative net.

**[FRAME] checkpoint 94:** The [controlled-mediator receipt](../src/hyperethics/controlled_mediator.py)
now binds hypothetical access settings and later-conduct observations to the
exact authority case, opportunity axis, domain, operation and background.
It preserves the raw pair separately from a conditional controlled response
gated by ten supplied validity findings, including pair-to-dossier and
dossier-to-act outcome correspondence. `NOT_DETECTED` after equal pair
outcomes cannot rule out mediation masked by a competing route. Even
`PRESENT` cannot automatically support `HistoricalPathComponent`'s
formative-effect contrast: the latter may concern a different outcome,
interval and ethical meaning. A bridge must identify that common outcome,
the causal relation and coverage before either receipt bears on net order.

**[FORM, finite] checkpoint 95:** The [conduct/capacity countermodels](../scripts/conduct_capacity_countermodels.py)
set wrongdoing `Y` and capacity constriction `C` to different Boolean
functions of authority action `A` and access loss `L`. Their natural and total
action traces agree, while restoring access at fixed action changes only `Y`
in one mechanism and only `C` in the other. Two axiom-free
[Lean results](../lean4/Hyperethics/CausalIdentification.lean) establish the
same finite distinction. These event flags have no physical unit, cardinal
weight or verified human referent. **[FRAME]** The controlled-mediator receipt
now independently gates pair-to-dossier and dossier-to-act outcome meaning.
Even a supported *conduct* response cannot fill a formative capacity effect
in `HistoricalPathComponent`; that cross-outcome, cross-history transfer has
no valid adapter yet and remains `UNKNOWN`.

## Comparing the meaning of two recorded paths

**[FRAME] checkpoint 80:** The [cross-history correspondence
contract](../src/hyperethics/history_correspondence.py) takes two exact
histories, a purpose, five written comparison definitions, five broad supplied
findings and nine separate facet alignments. Scope, relative temporal stages
and facet meanings must
align; authority and system labels can be abstracted only when their respective
role findings support that move for the stated purpose. Both episode-coverage
findings must be supported. The report retains the raw `compare_histories`
receipt beside its conditional `comparable_joint_facet_difference`.

**[FRAME] checkpoint 81 refinement:** the whole-history `facet_interpretation`
finding cannot certify all nine episode propositions by itself. Every compared
facet now carries separate left/right meanings and an alignment finding.
Missing one gives `UNKNOWN`; refuting one gives `NOT_COMPARABLE`; a conflicted
one gives `CONFLICTED`. Matching evidence states for `corruption`, for example,
cannot conceal that one side calls ordinary difficult information corruption
while the other refers to distorted self-direction under avoidable authority
chaos. A supported alignment is still supplied evidence about meanings, not
proof that either causal proposition occurred. The whole-pattern result is
withheld unless every compared facet is aligned.

The [acceptance cases](../tests/test_history_correspondence.py) show both
directions of the naming trap: different authority names need not distinguish
the facet pattern, and matching names do not establish shared meanings or
scope. Refuted, conflicted and unknown alignment remain separate. The
comparison uses relative ordinal ranks, not matched ages or durations; even
supported declarations and `NOT_DETECTED` do not prove equivalent lives.
The causal, innocence, net and culpability outputs remain `UNKNOWN`.

The [authority-context path](../src/hyperethics/authority_context.py)
asks a different question within one history: whether a named authority-chaos
episode contributed through changed conditions to reduced access. The
[authority-conduct case](../src/hyperethics/authority_conduct.py) then requires
a separate supplied finding for relevance to one later wrong act. Comparing
the meanings of two histories supplies neither path. Even a supported path in
each history would not establish the counterfactual contrast between those
people, or the moral net of their experiences. The
[causal-evidence dossier](../src/hyperethics/causal_protocol.py) still leaves
real-world attribution `UNKNOWN` when its supplied review gates are favorable.

**[OPEN]** This contract supplies no independent evidence authentication,
operational equivalence test, causal path identification, component interaction
model or ethical aggregation rule. A comparable descriptive pattern cannot be
promoted to a real-world difference at net without those further premises.

## Present equality and historical path are different scopes

**[FRAME] checkpoint 78:** A current `AspectComponent` can have relation
`EQUAL` on its declared corruption and exposure aspects while the paired
histories have different recorded episode configurations. The finite
[acceptance case](../tests/test_history_joint_patterns.py) holds current
findings equal and varies how authority-chaos and corruption evidence join in
earlier episodes. `NetComparison.cases.histories` now exposes
`recorded_joint_pattern_difference` alongside the current component order.
The componentwise equality result remains conditional on its *current-aspect*
scope and supplied coverage; it is not historical equivalence. Marginal
per-facet tallies cannot repair this loss of episode association. Absolute
ordinal gaps and episode keys are not treated as shared time units or semantic
identities.

**[OPEN]** A recorded historical pattern difference does not by itself prove a
different causal impact at net. A path-sensitive ethical account still needs
comparability of histories, causal evidence, interaction semantics and a
justified normative relation that can value the path rather than just its
current endpoint.

**[FRAME] checkpoint 83:** A specified accurate claim, direct experience of
its condition, choice over the encounter and authority withholding are now
independently represented in [WorldContactCase](../src/hyperethics/world_contact.py).
None is a net-comparison component merely because it is present. Before one
could enter a formative comparison, its meaning, direction, causal role and
scope coverage would need independent justification. The native Layer 4
`informed` and `sufficient` relations are unstructured model records; they
cannot supply an exchange rate between protected innocence, information and
lost practical opportunity, nor establish actual consent.

**[FRAME] checkpoint 84:** The
[information-opportunity link](../src/hyperethics/information_opportunity.py)
can conditionally support an authority-withholding path to loss of one named
free informed option. That path uses separately supplied meaning, necessity
and causal findings. A named option can be lost while the whole declared
domain is crossing or incompletely covered, so even a conditional local loss
does not establish a domain contraction. A domain contraction would still not
assign a common value to protection, knowledge, opportunity and formative
corruption. The contact and shielding receipts remain source evidence for a
future comparative claim, not a net relation themselves.

**[FRAME] checkpoint 85:** An equivalent accurate information route available
at the observation can conflict with the claim that the withheld statement was
indispensable. A later route can support a later recovery comparison without
rewriting the earlier interval. Matching names for protective and withholding
authority do not supply common purpose or causal contribution. Neither an
earlier lost option nor later recovery sets a scalar or ordinal ethical net;
the timing, duration, other options, experiential effects and comparison rule
remain separately needed.

**[FRAME] checkpoint 87:** Opposed recorded receipt states for the same
declared claim and episode create a contact-consistency tension, not a
verified substitute or a proven fact about the person. Reusing one evidence
locator for different declared claims creates no moral exchange rate, and
using different locators for opposed observations does not adjudicate them.
The information route remains conditional; neither contact consistency nor
source independence establishes the ethical net of protection and disclosure.

**[FRAME] checkpoint 88:** A [matched protective-disclosure report](../src/hyperethics/protective_disclosure.py)
now offers a narrower, explicit component order for two declared interventions.
It requires supported counterfactual alignment and feasibility, equivalent
protection, comparable complete free-informed opportunity inventories, a
contact-consistent informed/withheld branch role, a complete risk comparison
with a justified preferred direction, and a supplied
preference for safe informed freedom. `LEFT_NO_WORSE` means only that the
disclosing branch is no worse on the declared opportunity and risk axes under
those premises. If its added informed option comes with more declared risk,
the relation is `CROSSING`; without the directional or preference premise it
is `UNKNOWN`. The risk relation is ordinal and dimensionless; no physical unit
or ethical exchange rate is supplied. The report retains the two underlying
shielding and information receipts, and keeps authority standing and actual
consent separate. Its `strict_net_benefit`, `cardinal_net_difference` and native
Layer 4 justification remain `UNKNOWN` in every branch.
Refuted receipt or authority withholding cannot be hidden by a favorable
opportunity inventory: such a pair is `NOT_COMPARABLE` under these role names.

**[FRAME] checkpoint 89:** The [native-limit countermodels](protective_native_boundary.md)
vary Section VI's provision, justification and standing while holding the
applied result fixed. Even a complete declared opportunity/risk comparison
does not determine native `Freedom` or `Removal` membership, and a native
`norm-net-negative` consequence for an identified unjustified removal is not
a scalar balance over a person's formative life. The missing typed links and
their causal and safety criteria are separate **[OPEN]** obligations.
