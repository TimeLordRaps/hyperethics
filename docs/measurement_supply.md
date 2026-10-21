# Supplying a measure without hiding its premises

**[FRAME] Research contract, checkpoint 39.** The user declaration in
[Layer 4](../L4_consent.hm) locates measurable goodness and badness in operations
that provide or reduce conscious minds' exploration spaces. The existing layer
names `Space`, `space-of`, `Operation`, and `direction-of`. It supplies no parts,
reachable-alternative relation, transition, order or magnitude on `Space`.
Graduation criterion 7 remains OPEN. This document develops a candidate supply;
it does not rewrite that source or graduate a new layer.

## What the native structure leaves free

**[FORM] bounded executable result:** the
[measurement experiment](../scripts/measurement_countermodels.py) checks the
existing canonical consent model against its inherited and Layer-4 axioms, then
adds nine external numerical interpretations without changing that model. Every
operation/space direction is preserved under the additional convention that
`provides` receives a positive integer and `reduces` a negative integer.
This sign convention is a FRAME choice, not a native axiom.

For `op-authority`, the canonical model provides on `wide-space` and reduces on
`narrowed-space`. Let g and l be illustrative positive magnitudes for those two
effects, each ranging over 1, 2 and 3. Assuming a common illustrative unit, the
sum g - l ranges from -2 through 2. The same native structure therefore admits
negative, zero and positive numerical balances under these candidate extensions.
The arithmetic does not establish which extension is ethically appropriate.

`op-goodness` reduces on `narrowed-space` in the canonical model: names alone
do not fix directions. The native `net_negative` removal predicate remains
unchanged across all extensions. No arithmetic balance is identified with it.
This preserves `d-negative-before-weighing` and the open `nd-benefit-outweighs`;
it does not permit offsetting an unjustified removal.

The example establishes nonuniqueness under the stated added convention. It
does not refute the user's claim that goodness and badness can be measured,
prove that no justified measure exists, or enumerate all possible extensions.

**[OPEN] translation boundary, checked at checkpoint 41:** the executable Python
model restricts directions to two distinct string labels. The Lean translation's
`Direction` instead has two named constants with no distinctness or exhaustiveness
axiom. Its `directionOf` returns a `Direction`; it is not proved to return only
one of those constants. Therefore the experiment's strict positive/negative
interpretation must not be transferred to every Lean interpretation without
additional compatibility premises. If the two named constants coincide, one
function cannot map that same value to both a strictly positive and a strictly
negative number. The finite Python example remains valid in its declared model.
The obligation report wording was corrected; no axiom was added to close this gap.

## Counting depends on what counts as one alternative

**[FORM] finite counterexample:** represent one newly reachable alternative,
`explore`, by one label or by three labels that all map to that same alternative.
Raw cardinal gain changes from one to three although the stipulated alternatives
are unchanged. A measure that mistakes labels for distinct possibilities can
reward representational proliferation without any expansion of reachable life.

An illustrative mass assignment of one third to each refined label preserves
the original unit mass. This repairs that example's representation dependence;
it does not justify treating exploration as one unit or every alternative as
equally valuable. The quotient mapping identifying equivalent representations
is itself a substantive supplied premise.

## Candidate finite supply and its obligations

**[FRAME] proposed construction:** for one mind and one declared context, supply
a finite set X of distinguishable reachable alternatives, with representation
equivalence already resolved. Supply subsets B and A of X representing reachable
alternatives before and after a named operation, respectively. These are empirical
or model-relative inputs; `space-of` does not derive them.

Supply nonnegative rational masses w(x), one for every alternative x in X, in a
declared unit. For each subset S of X define:

    μ(S) = sum of w(x) over x in S
    gain = μ(A \ B)
    loss = μ(B \ A)

Here μ is the proposed finite additive measure, S is any subset, and `\` denotes
set difference. All three quantities have the supplied mass unit. The weights
are neither probabilities unless separately normalized and interpreted as such,
nor evidence-confidence values, resource demands, or intrinsic moral worth.
Nonnegative weights can give a distinct alternative zero mass; strict positivity
is an additional premise if every distinct expansion must have positive magnitude.

Keep gain and loss separately. A signed difference is available arithmetically
only on a common scale; adopting it as ethical net value requires an additional
aggregation rule. Keep separate minds' measures separate until cross-person
comparability and aggregation are justified. Counting shared effects twice is
not licensed by multiple records or contributors.

The following are acceptance obligations for the proposed supply:

| Supply | Required distinction or falsification |
|---|---|
| Exact mind, operation and context binding | Changed subject, operation, before/after observations or weights cannot reuse an assessment |
| Alternative identity and coverage | Renaming and mass-preserving refinement leave the declared measure unchanged; omitted possibilities block exhaustive claims |
| Reachability | A listed or imagined option does not automatically establish practical access; reuse the access model only with an explicit correspondence |
| Transition correspondence | Operation labels and direction alone do not prove that the operation caused the before/after change |
| Measure | Empty-set mass is zero; disjoint union is additive; nonnegative masses preserve inclusion order |
| Representation changes | Label splitting cannot increase mass when declared to preserve the same alternatives |
| Units and calibration | Different units require an explicit conversion; equal integers do not establish equal value |
| Sign bridge | Relating the computed difference to `direction-of` is an additional checked premise, not a consequence of totality |
| Normative interpretation | Measurement, comparison, acceptable compensation and authority to act remain distinct |

## Conditional finite implementation

**[FRAME] checkpoint 40:** [finite_measure.py](../src/hyperethics/finite_measure.py)
implements `AlternativeMass`, `FiniteMeasure`, `ReachabilityChange`,
`MeasurementAssessment`, and `measurement_report`. Masses must be exact nonnegative
`Fraction` values. Mutable or foreign subsets, duplicate keys, invalid operations
and reversed/equal observation positions reject. Positions are supplied local
dimensionless ordinals, not an order derived from Layer 3. Empty domains and
zero masses are valid; a zero-mass gain remains visible as a gained alternative.
**[FRAME] checkpoint 86 audit:** `strictly_positive_masses` is the universal
claim that every listed mass exceeds zero, so it is mathematically true for an
empty domain. The report now separately states
`positive_mass_alternative_exists`, which is false for empty and all-zero
domains. Neither field proves that a positive-mass alternative is reachable,
that one was gained, or that its declared mass has ethical value.

The assessment binds the complete history, native operation, context, positions,
before/after sets, alternative definitions, masses and unit. Reordering declared
alternatives preserves arithmetic but changes the binding; reuse then needs a
new assessment. Exact equality prevents transferring old findings to a changed
subject, context, observation or weighting. It does not authenticate copied
evidence or detect semantic aliases with different keys.

Independent findings concern alternative identity, completeness at both observations,
support for the stated reachability sets, and interpretation of the exact masses
in the declared unit. All default to UNKNOWN. Only when all four are SUPPORTED
does the report expose assessed gain/loss. Raw numerical values remain available
in every case and are explicitly distinct from that interpretation. The existing
four-state conjunction policy applies; raw conflicts survive a refuted prerequisite.
REFUTED applicability rejects this interpretation, not all possible measurements
or the existence of a change. Exact rational results are serialized as strings.

[Finite-measure acceptance tests](../tests/test_finite_measure.py) check zero,
additivity and inclusion across 27 three-alternative mass profiles and every pair
of their eight subsets; all 256 interpretation-evidence combinations; relabeling;
mass-preserving refinement; and observation reversal. Native sign interpretation,
causal attribution and ethical net value remain UNKNOWN. No cross-person sum or
permission to offset harm is introduced. Reported practical reachability is
supplied evidence; the access-inventory adapter below can provide independently
assessed source support without rewriting that input report.

**[OPEN]** This is an implemented mathematical candidate with conditional evidence
interpretation, not an adopted ethical scale. Infinite spaces, interactions among alternatives,
empirical calibration, cross-person comparison, and a grounded connection to the
native layers remain open. A finite additive measure need not capture those cases.

## Assessed access as a reachability source

**[FRAME] checkpoint 43:** [access_measurement.py](../src/hyperethics/access_measurement.py)
adds `AccessMeasurementLink` and `access_measurement_report`. Each inventory must
match the entire history, exact observation position, and all alternative keys
and meanings in the finite measure. Both domain definitions must match. Separate
before/after correspondence findings assert that each inventory's conditions,
domain and coverage describe this measurement observation and purpose. Coordinates
and labels alone cannot establish those findings.

The selected axis is explicitly `practical` or `free_informed`. Membership and
candidate feasibility use the existing access conjunction policy. Stipulated
membership remains labeled STIPULATED; supplied membership findings remain ASSESSED.
Raw candidate findings and their conflicts stay in the complete source reports.
UNKNOWN membership or feasibility cannot be treated as absence. A definite listed
set is exposed only when every combined candidate state is SUPPORTED or REFUTED.
It is not an exhaustive reachability claim without source coverage and correspondence.

Known disagreement with a declared before/after set, or a source's established
episode disagreement, blocks projection as CONFLICTED. Unknown coverage or unusable
correspondence blocks it as UNKNOWN. Each side needs its own supported coverage;
measurement-wide coverage cannot substitute for either. Matching sets with complete,
corresponding sources can supply missing reachability support. Contradictory supplied
reachability is retained and produces a conflict instead of being overwritten.

The report separates `input_measurement` from `source_measurement`, and includes
both full inventory reports and observation checks. The latter is the source-bound
interpretation; an input-only assessed magnitude must not be mistaken for its
result. Identity, measurement-wide coverage and mass interpretation remain
independent requirements. Sources supply no operation causation, native sign bridge,
ethical net value or authority to act. [Acceptance tests](../tests/test_access_measurement.py)
exercise both axes, all 16 two-observation candidate-state pairs, membership,
coverage, source disagreement and exact binding.

## General finite algebra and rational representation

**[FORM] checkpoint 42:** [FiniteMeasure.lean](../lean4/Hyperethics/FiniteMeasure.lean)
proves six results for arbitrary finite lists of alternatives, nonnegative natural
number weights and Boolean selection predicates: empty domain, empty selection,
disjoint-union additivity, inclusion monotonicity, partition, and
`before + gain = after + loss`. The order and disjointness premises are explicit
pointwise conditions on the selection predicates. No hyperethics axiom is used.
The kernel dependency report covers every theorem; missing, extra, misclassified
or additionally axiomatized results fail the audit.

The theorems concern numerator sums. `CommonScale` supplies a strictly positive
denominator, and `scaledMass` represents the value as a numerator/denominator pair.
All compared quantities use that same denominator. The list algebra permits
repeated entries; interpreting it as a set of distinct alternatives additionally
requires an enumeration without semantic duplicates. The Python model enforces
unique keys while identity assessment remains responsible for semantic aliases.

**[FRAME] computational connection:** `FiniteMeasure.integer_scale()` computes
the least common multiple of all exact rational denominators (one for an empty
domain), and returns that denominator with the corresponding integer numerator
for each alternative. It changes representation, not the declared measure unit.
Tests check every subset for 27 profiles including nontrivial denominators and
zero masses. This supports exact conversion on the exercised inputs. It is not
a formal proof that Python's implementation refines the Lean definitions, nor
a Lean construction of all rational arithmetic from the numerator representation.

Neither the six theorems nor the conversion establishes ethical calibration,
empirical reachability, admissible compensation, or a native `Space` bridge.

## Reproduction and scope

With hyperethics installed, run `python scripts/measurement_countermodels.py`.
[Acceptance tests](../tests/test_measurement_countermodels.py) check every native
direction in every extension, all nine magnitude pairs, unchanged native negative
predicates, and the representation-refinement example. This is computational
evidence for the examples; the separate Lean results above prove numerator
algebra only. Neither closes criterion 7.

Checkpoint-41 mutation audit: isolated process-local replacements that forced
measurement support or ignored exact-change binding were rejected by the existing
acceptance tests. No mutant was written to production source. This checks those
specific regression guards, not every possible defect or a general correctness proof.
# Partial access bounds (checkpoint 44)

[FRAME] `access_measurement_bounds` retains the complete exact-source report and
adds separate gain/loss intervals in the declared measure unit. SUPPORTED access
admits presence, REFUTED admits absence, UNKNOWN admits either; a combined
CONFLICTED candidate has no Boolean completion and blocks numerical bounds.
Membership and feasibility retain the existing conjunction policy and raw facets.

`listed_bounds` describes only enumerated alternatives. `assessed_bounds` additionally
requires supported identity, mass interpretation, measurement-wide coverage, both
inventory coverages and both semantic correspondences. Known source disagreement
or supplied refuted/conflicted reachability blocks interpretation. Unknown exact
reachability need not block a conditional interval. Producing an interval does not
establish the declared exact before/after sets.

These are marginal outer bounds over Boolean completions, not probabilities or a
jointly attainable rectangle. For one unknown-before/unknown-after alternative of
mass one, gain and loss each range from zero to one, but both cannot equal one in
the same completion. Unrepresented dependencies can narrow the envelope; endpoint
attainability under those dependencies is not claimed. No ethical net score,
cross-person compensation, operation causation or native-sign bridge is supplied.

Validation enumerates all nine singleton and 81 two-alternative partial profiles
against complete Boolean assignments using exact rational masses. This is bounded
computational evidence, not a general formal proof or empirical calibration.


## Partial contradiction preservation (checkpoint 45)

[FRAME] Known candidate facts are compared individually with the declared exact
set even when neighboring candidates are UNKNOWN. The report exposes sorted
`declared_set_disagreements`. With supported semantic correspondence, any such
mismatch makes the observation CONFLICTED and blocks assessed bounds. Unsupported
correspondence still prevents interpreting a local mismatch as an established
cross-source contradiction. Listed arithmetic remains separate and visible.
Four counterexamples reproduced the previous UNKNOWN masking behavior before
repair. Additional checks cover both correspondences, supplied opposition, empty
domains, zero masses and practical versus free-informed access. A zero-width
numerical interval does not establish exact membership when masses can be zero.

## General containment proof (checkpoint 46)

[FORM] Lean `gainBounds` and `lossBounds` prove marginal containment for an
arbitrary finite enumeration and nonnegative natural-number weights. For each
alternative, beforeLo and afterLo imply actual presence; actual presence implies
beforeHi and afterHi. Guaranteed gain selects absence from beforeHi and presence
in afterLo; possible gain selects absence from beforeLo and presence in afterHi.
The actual gain mass lies between their masses. Reversing observations proves
loss containment. All masses are numerator sums; a fixed positive common
 denominator gives the existing rational representation, without normalization.

The predicates are Boolean membership bounds, dimensionless; weights and their
sums use the same declared numerator unit. The conclusions hold for every
compatible completion, including any subset selected by additional dependencies.
They do not prove simultaneous attainability of endpoints, dependency feasibility,
Python refinement, source truth, distinctness of semantic alternatives or ethical
calibration. No hyperethics axiom enters either proof. The full Lean audit reports
265 theorems and leaves all 40 recorded open obligations unchanged.

## Inspectable endpoint sets (checkpoint 47)

[FRAME] Bounds reports now expose `listed_endpoint_sets` and gated
`assessed_endpoint_sets`, each with gain/loss `guaranteed` and `possible` keys.
Before/after lower sets contain SUPPORTED candidates; upper sets contain SUPPORTED
or UNKNOWN candidates. Guaranteed gain is after-lower minus before-upper, possible
gain is after-upper minus before-lower. Loss reverses the observations. The four
reported masses are computed directly from these sets. Zero-mass alternatives
remain visible in the sets; numerical equality never identifies set equality.

An independent oracle enumerates complete assignments for all 81 two-alternative
partial profiles, then intersects/unites actual gain/loss sets. Those results
match the reported sets and numerical endpoints. This connects the executable
construction to the predicates in gainBounds/lossBounds through bounded testing,
not a formal refinement proof. Listed sets remain conditional on the unrestricted
completion model; assessed sets require the same gates as assessed numbers.

[OPEN] Joint constraints need a separately bound admissibility relation. A list
of selected scenarios proves only results about that list unless completeness is
established. A caller-supplied predicate can encode dependencies but cannot itself
establish evidence, completeness or termination. A finite declarative relation
would support exhaustive checks but still needs correspondence and coverage.
No one of these representations is adopted by this increment; next integration
must preserve empty-feasible-set versus unknown evidence and avoid vacuous claims.

## Finite joint relations (checkpoint 48)

[FRAME] JointAccessRelation in src/hyperethics/joint_access.py binds an exact
AccessMeasurementLink, relation definition and immutable tuple of AccessScenario
before/after sets. Duplicate and foreign-key rows reject. The declared table is
filtered against supported/refuted source access; UNKNOWN permits either value,
CONFLICTED combined access blocks evaluation. Compatible row indices and distinct
(gain, loss) pairs remain visible. Marginal bounds derive from those actual pairs.

Correspondence asserts that this table describes admissible assignments for the
bound source link; coverage asserts that every admissible pair is represented.
Both must be supported, together with existing measurement/source gates, before
assessed outcomes are exposed. A nonempty sampled table is not exhaustive. An
empty compatible table supplies no zero bounds: if all applicability gates hold
it records a conflict among the supplied constraints; otherwise interpretation
remains unknown unless a conflict was explicitly supplied. No real-world universal
impossibility follows. Findings are supplied evidence, not authenticated truth.

An explicit finite table was selected over arbitrary callbacks because it is
inspectable, serializable and has finite evaluation. max_rows defaults to 4096;
over-limit evaluation returns no partial outcomes. This is a row-work limit, not
a bound on input construction, source-report size or alternative count. Existing
source and relation evidence are retained. All 16 singleton relations are checked
against direct outcome arithmetic; persistence and incompatible marginal maxima
are separate examples. No probability or moral compensation is inferred.

## Preflight evaluation limits (checkpoint 49)

[FRAME] The checkpoint-48 row limit is superseded by preflight limits on rows
(default 4096), alternatives (4096), and cells (65536). Cells means twice the
row count times the alternative count: dimensionless membership positions, not
bytes, seconds or total machine operations. Equality at a limit is allowed.
All limits must be nonnegative integers, excluding booleans. Exact change and
assessment binding is checked before any limit receipt; mismatched inputs reject.

Exceeded limits return NOT_EVALUATED_LIMIT with counts, limits, no source report,
no scenario serialization, and no outcomes. Assessment remains UNKNOWN because
evidence was not evaluated. The caller must retain the supplied relation; this
compact receipt has no content digest and is not a standalone provenance record.
Constructor/equality costs, histories, strings and rational bit lengths remain
outside these limits. This is not an end-to-end time or memory guarantee.

Independent negative instrumentation rejects calls into source-report construction
and evidence serialization for each exceeded limit. Boundary and wrong-binding
cases are exercised. A two-alternative exclusive-access oracle independently
checks compatible rows and outcome pairs across all 81 partial source profiles.

## Worked formative example (checkpoint 50)

Run `python scripts/dependent_opportunity_example.py` with hyperethics installed.
The script prints a synthetic report; it does not assess real people. Two supplied
histories represent disruptive authority effects without negative intent, and
order with comfort. Practical access to one specified study program remains
UNKNOWN in both observations of both histories. The option's unit mass is an
arbitrary illustrative scale, not a measure of human worth or actual welfare.

| Conditional relation | Joint gain/loss pairs | Interpretation |
|---|---|---|
| Access persists | (0, 0) | Unknown access can remain unchanged |
| Any before/after pair | (0, 0), (0, 1), (1, 0) | Gain and loss each can reach one, but not together |
| Persistence rows without coverage | Listed (0, 0); assessed outcomes withheld | A sample does not establish exhaustiveness |

The arithmetic is the same across both histories; the supplied formative findings
are different. This refutes using equal access arithmetic alone to identify equal
formative experience. It does not establish a ranking between histories. Comfort
cannot establish access, and refuted negative intent does not refute the separately
supported disruptive effect. No conduct or harm assessment is supplied; culpability
and net assessment remain UNKNOWN. The scenario relations are alternative
hypotheses, not assertions to combine simultaneously.

[OPEN] General joint-relation containment follows conceptually by restricting
compatible completions already covered by gainBounds/lossBounds, but no new Lean
relation theorem or Python refinement is claimed by this example. Revisit after
checking relation/source-state semantics at the next scheduled audit.

## Combined source conflict (checkpoint 51)

The joint assessment retains conflicts produced by combining supplied reachability
findings with derived source support. In particular, supplied REFUTED together
with derived SUPPORTED is CONFLICTED, not mere lack of knowledge. The raw supplied
finding, derived result and combined finding remain separately visible. Limited
receipts still report UNKNOWN because their evidence evaluation was not run.
The 16 supplied/source pairs and 16 relation correspondence/coverage pairs are
checked independently, alongside the specific reproduced disagreement.

## Conditional joint-relation proof (checkpoint 52)

[FORM] FiniteMeasure.JointOutcome defines a gain/loss pair as the image of an
admissible before/after Boolean membership pair under finite mass sums.
RelationCompatible requires every admissible pair to respect supplied pointwise
lower and upper membership bounds. `jointOutcomeContained` proves both marginal
inequalities for every joint outcome under that premise. The alternative domain
is finitely enumerated; the abstract admissibility relation need not be finite or
decidable. Gains/losses are natural-number numerator sums in the declared weight
unit. Boolean membership and relation predicates are dimensionless.

`jointOutcomeExistsIff` proves that some outcome exists exactly when an admissible
before/after pair exists. `emptyRelationNoOutcome` rules out every outcome for
the empty relation, including (0,0). Universal containment alone can be vacuously
true and does not establish feasibility. These results do not prove endpoint
attainability, actual-world admissibility, calibration or refinement of the Python
finite-table implementation. Fifteen measure theorems are audited without
hyperethics axioms; the full audit reports 272 theorems and 40 unchanged open
obligations. Mutation checks exercise missing, misclassified and hidden-assumption
reports across every measure theorem, plus rejection of extra declarations.

## Option existence from joint dependence (checkpoint 53)

[FRAME] A complete relation may establish that some option exists even when each
candidate is individually UNKNOWN. For example, exactly one of study or travel
may be accessible in every admissible scenario without identifying which one.
`listed_option_existence` reports before/after SUPPORTED when every compatible row
has a nonempty set, REFUTED when every row has an empty set, otherwise UNKNOWN.
An empty compatible relation supplies no finding; universal quantification over
no rows must not manufacture either availability or absence.

`assessed_option_existence` requires source/relation interpretation gates except
mass_interpretation. This is a set-existence claim, not a cardinal value claim.
The separate `option_blocked_by` list exposes that distinction; a disputed mass
interpretation can block numerical outcomes without blocking option existence.
Coverage, identity, correspondence and access disagreements still matter.

The finding concerns the selected practical or free-informed observation axis.
It does not establish choice at an act. The inspected ConductAccessLink contract
requires decision correspondence, applicable conditions and applicable coverage;
none of those premises follows from a scenario table. A future act adapter must
bind those premises to the exact joint relation and conduct without changing the
existing inventory-only contract. Native Layer4 measure graduation remains OPEN.

## Joint access at a particular act (checkpoint 55)

[FRAME] JointConductLink binds an exact JointAccessRelation, Conduct and selected
before/after observation. That observation cannot postdate the act. Decision
correspondence, conditions applicability (including joint dependencies) and
coverage applicability are separate evidence. Both presence and absence require
all three: relation-derived presence can depend on every admissible row, unlike
one independently established candidate witness. Refuted applicability supplies
UNKNOWN, not absence; conflicted applicability stays CONFLICTED.

joint_conduct_report preserves the selected practical/free-informed axis, raw
conduct harm finding and source report. Source resource limits propagate as
UNKNOWN. Nonnumeric option findings remain independent of cardinal calibration;
source conflicts relevant to options are retained. No uptake, causal contribution,
culpability or action authority follows. Existing inventory-only ConductAccessLink
is unchanged. This adapter is not yet consumed by responsibility profiles.

## Explicit nonnumeric interpretation status (checkpoint 56)

`option_assessment_status` describes whether the option-existence interpretation
is supported, unknown or conflicted. It is separate from numerical
`assessment_status` and from before/after existence values. Supported interpretation
can still yield UNKNOWN existence when compatible rows disagree. Mass calibration
conflict alone does not conflict this status. A fully applicable empty relation
is conflicted even when mass interpretation is unknown. Limited evaluation stays
UNKNOWN. The conduct adapter now consumes this status directly, avoiding duplicate
nested-source conflict rules.

ResponsibilityProfile currently joins FormativeCase with ConductAgency; the latter
supplies consequence awareness and behavioral control. Neither field can be
replaced by an accessible alternative. Any future joint-access integration must
preserve the original profile and expose act-access beside it, with exact history
and conduct correspondence, rather than silently projecting option knowledge into
awareness/control or a culpability rule.

## Exact responsibility evidence join (checkpoint 57)

responsibility_joint_access_report retains responsibility_report unchanged beside
joint_conduct_report. The relation's history and linked conduct must exactly match
the profile's history and conduct; measurement binding is independently validated.
The join passes through bounded evaluation limits. All sixteen awareness/control
state pairs remain unchanged. Available alternatives do not supply either agency
finding, and no normative route is added. Declared-domain completeness does not
establish every responsibility-relevant alternative; exhaustive assessment,
culpability and exculpation remain UNKNOWN. This is an evidence join, not a new
blame rule. Supported option interpretation can coexist with UNKNOWN existence.
# Worked conduct comparison — checkpoint 58

[FRAME] `scripts/dependent_opportunity_example.py` now carries each synthetic
history through a supplied harmful act at ordinal position 2. A separate
conditional relation stipulates study access in every after-observation row.
It is an alternative hypothesis, not a consequence of comfort or formative chaos.
The four decision-correspondence states produce SUPPORTED, REFUTED-to-UNKNOWN,
UNKNOWN, and CONFLICTED access findings as appropriate. Conditions and coverage
applicability remain stipulated supported. Raw applicability and source reports
remain available. Awareness and behavioral control stay UNKNOWN; harm remains
SUPPORTED in every variant. No causal contribution, culpability, exculpation or
net moral ranking follows. Ordinal positions have no physical time unit.

# Native bridge obligations — checkpoint 59

[FRAME] The finite measure remains an application candidate. A proposed bridge
must specify, independently of a desired verdict:

1. Which native `Space`, mind and context a declared alternative domain represents.
2. How native reachability is represented by membership, including semantic aliases,
   coverage and changes of representation.
3. Which before/after observations describe an operation's transition. The native
   `directionOf` map supplies no before/after state transformer.
4. What a direction means for that transition: pure set expansion, mixed gains and
   losses, or another explicitly selected relation. These are different contracts.
5. Which masses, common unit and calibration apply. Nonnegative weights permit
   zero-weight alternatives; strict expansion alone cannot imply positive gain.
6. Why the resulting magnitude bears on goodness or badness. Arithmetic comparison
   alone grants no compensation, culpability, causal attribution or authority.

[FORM, bounded computation] `scripts/measurement_countermodels.py` now enumerates
all 16 before/after subset pairs of two unit-weight alternatives while retaining
the same canonical native model and its `provides` direction at the selected cell.
Gain minus loss ranges from -2 through 2 in illustrative opportunity units. These
are independent transition decorations, not models of an asserted sign-preserving
bridge. They demonstrate the absence of that bridge in this executable construction;
they are not a general Lean independence theorem for the opaque native theory.
A separate zero-weight singleton witnesses strict set expansion with zero gain.

[FORM] Two new Lean theorems establish the exact finite boundary. `massPositiveIff`
states that a selected list has positive numerator mass exactly when a listed
selected occurrence has positive weight. `gainPositiveIff` specializes this to
an alternative absent before and present after. The statements permit repeated
list entries; interpreting entries as distinct choices requires a separate
identity condition. Their kernel dependency reports contain no hyperethics axiom.
The Python measure is also checked against an independent set witness for every
before/after pair and 27 three-alternative weight profiles. This is exercised
correspondence, not a formal Python refinement proof.

[OPEN] The native graduation criterion GC-7 (a measure for goodness and badness)
remains undischarged. A set-inclusion interpretation would preserve nondecreasing
mass with nonnegative weights, but a strictly increasing interpretation needs a
positive mass among the newly included alternatives. Choosing either interpretation
is an additional semantic commitment. No native `Space` membership or ethical
calibration follows from the finite theorem.

## Competing meanings of provision — checkpoint 62

[FRAME] A candidate can read `provides` as **strict set expansion**: every
previously reachable listed alternative stays reachable and at least one new
listed alternative becomes reachable. Another candidate can read it as
**positive total mass change**: measured after mass exceeds measured before
mass. These readings disagree. With illustrative masses 1 for `a` and 2 for
`b`, replacing reachable `{a}` with `{b}` increases total mass while losing
`a`; it satisfies the second reading only. Adding a zero-mass `c` to the empty
set satisfies strict set expansion without positive mass change. The executable
rows in `scripts/measurement_countermodels.py` retain the same native `provides`
cell, with native correspondence and ethical verdict UNKNOWN.

[FORM] `includedMassBalance` proves that on a finite listed domain, supplied
before-to-after inclusion makes after mass equal before mass plus gain.
`includedStrictIncreaseIff` then proves strict measured increase exactly when
a listed newly reachable alternative has positive weight. The inclusion premise
is limited to entries in that list. Repeated entries remain algebraically valid;
identity and coverage are separate interpretation requirements. Both theorems
are audited free of hyperethics axioms.

[OPEN] Neither candidate is selected by the native L4 declaration. `Space` has
no membership map, `directionOf` has no transition target, and neither a list
of alternatives nor its mass is sourced by that layer. GC-7 is still open.

The [conditional native-space bridge](native_space_bridge_contract.md) now
specifies exact snapshot and evidence coordinates and implements a case-level
adapter. Both candidate readings remain available; neither is selected as the
meaning of native `directionOf`.
