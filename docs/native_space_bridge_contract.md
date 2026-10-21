# A conditional bridge from native Space to finite reachability

**[FRAME] Proposed research contract, checkpoint 63.** [Layer 4](../L4_consent.hm)
declares an exploration `Space` for each medium and a direction for an operation
on a space. It does not define parts of a space, a successor space, or a measure.
This contract states the extra data needed to test a finite interpretation. It
does not select one or change the native declaration. Graduation criterion GC-7
remains **[OPEN]**.

## Coordinates that must be supplied

Let `M0` and `M1` be source and target snapshots that each satisfy the applicable
native model axioms. Let `m` be the *same identified medium* in both snapshots,
`o` the same identified operation, and `c` the bounded context. The two spaces
are `s0 = spaceOf_M0(m)` and `s1 = spaceOf_M1(m)`. The source direction is
`d = directionOf_M0(o, s0)`. Snapshot validity and this direction establish no
claim that `o` caused or even preceded `M1`.

An external transition finding `T(o, m, c, M0, M1)` must say that this operation
accounts for the change in this context. The transition's identity, temporal
ordering, intervening causes and coverage need evidence. A second valid snapshot
or a matching operation name is insufficient.

Let `A` be a finite list of *identified semantic alternatives* relevant to this
mind and context. For each `a` in `A`, independently assess whether `a` was
reachable at `M0` and at `M1` on a declared axis such as practical access or free
informed access. Call the resulting sets `B` and `C`. Identity and coverage are
separate findings: two labels need not be two alternatives, and a finite list
need not contain every relevant alternative.

Assign each listed alternative a nonnegative exact mass `w(a)` in one declared
unit `U`. Define `μ(X) = Σ w(a)` for members `a` of subset `X` of `A`; `Σ`
means finite sum. `B`, `C`, and `w` must refer to the same alternative meanings.
The finite law is `μ(B) + μ(C ∖ B) = μ(C) + μ(B ∖ C)`: gain and loss remain
separate. The unit and weights need independent interpretation and calibration.

## Two possible direction laws

| Candidate for `d = provides` | Condition on established `B`, `C`, and `w` | What can falsify it |
|---|---|---|
| Strict set expansion | `B` is a proper subset of `C`: every old option remains and at least one new option appears | A known lost option, or a complete unchanged domain |
| Positive measured change | `μ(B) < μ(C)` in unit `U` | Supported complete observations and calibrated masses with `μ(C) ≤ μ(B)` |

These candidates disagree. With weights `w(a)=1`, `w(b)=2`, replacing `{a}`
with `{b}` satisfies positive measured change while losing `a`. With
`w(c)=0`, changing the empty set to `{c}` satisfies strict set expansion with
no positive measured change. [The executable experiment](../scripts/measurement_countermodels.py)
also pairs two native-valid snapshots for the same mind: both retain the same
direction table and source `provides` sign, while an illustrative space-to-option
map gives either unchanged or reduced access. Those pairings are hypotheses,
since native Layer 4 supplies no transition relation between snapshots.

**[FORM] Conditional finite result:** if every listed old option remains,
`μ(C) = μ(B) + μ(C ∖ B)`. Thus `μ(C) > μ(B)` exactly when some newly listed
option has positive weight. These statements are proved in
[FiniteMeasure.lean](../lean4/Hyperethics/FiniteMeasure.lean), with inclusion
limited to listed entries. They do not prove that native `Space` has this set
structure or that `directionOf` obeys either candidate law.

## Promotion and falsification

To use either candidate for one bounded real case, the subject and operation
identity, snapshot correspondence, transition contribution, alternative meanings,
reachability axis and coverage, and mass interpretation must all be assessed.
Unknown evidence keeps the bridge **UNKNOWN**; incompatible evidence is
**CONFLICTED**. A supported native `provides` finding together with a supported
transition and a supported counterexample to the selected law would **REFUTE
that candidate law in the stated scope**. It would not refute every possible
meaning of provision.

The native sign, finite gain, harm, unnecessary disruption, authority's causal
contribution, negative intent, and an actor's awareness or control are distinct
findings. A bridge result cannot silently turn one into another or authorize a
net moral ranking. The current [formation example](../scripts/dependent_opportunity_example.py)
keeps these distinctions separate.

## Exact-pair application adapter — checkpoint 64

**[FRAME]** `hyperethics.space_snapshot_bridge` implements this contract as a
conditional, case-level assessment. `SpaceSnapshotPair` binds an existing
`ReachabilityChange` to one independently valid target consent model and a
declared access axis. The source model, subject, operation, context, positions,
alternative meanings and masses remain those of the exact change.
`SpaceBridgeAssessment` supplies three separate findings: whether the subject,
operation and context correspond across snapshots; whether that operation
contributed to the transition; and whether the spaces represent the measured
alternatives on the selected axis. The existing `MeasurementAssessment` supplies
alternative identity, coverage, reachability and mass interpretation. Reports
retain the source measurement, target snapshot, findings and target digest.

The report evaluates strict set change and strict measured change separately in
the direction named by the **finite Python consent model**. The set case does
not require mass interpretation; the measured case does. A `SUPPORTED` or
`REFUTED` **conditional case status** means the supplied evidence permits that
one case to match or contradict that particular candidate law. It neither
establishes a universal law nor selects it as native semantics. `UNKNOWN` or
`CONFLICTED` inputs remain visible. `native_bridge_status` stays `UNKNOWN` even
when a conditional case status is `SUPPORTED`. Lean's opaque `Direction` is not
proved exhaustive or distinct by this Python enumeration, and no formal
refinement from the Python adapter to Lean is claimed.

The adapter rejects a target model failing native axioms and rejects reuse of
pair evidence after the source change or target snapshot changes. Its exact
snapshot check concerns syntax and model validity; evidence locators do not
authenticate actual history, causation or ethical significance. The associated
[tests](../tests/test_space_snapshot_bridge.py) exercise both sign directions,
all four evidence states, branch-specific mass gating, changed bindings and
JSON-serializable output.

## Access-sourced application — checkpoint 65

**[FRAME]** `snapshot_access_bridge_report` accepts an
`AccessMeasurementLink` on the same axis and exact change as the snapshot pair.
It calls the existing `access_measurement_report` and uses that report's combined
reachability finding, rather than substituting the raw declared sets for source
evidence. The before and after observation states are also explicit gates. An
unknown source observation blocks a definite conditional result; a source
disagreement yields `CONFLICTED`. Supported source observations can supply a
missing reachability finding, while opposition between supplied and derived
reachability stays `CONFLICTED` under the existing access rule.

The output retains both the original measurement and the full access report,
including inventory sources, declared-set disagreements and the projected
measurement. `source_mode` distinguishes this assessed route from the older
`SUPPLIED_ONLY` route. Access evidence does not establish alternative identity,
measurement-wide coverage, mass interpretation, snapshot correspondence,
transition contribution or the native sign law. `native_bridge_status` and
`ethical_net_value` remain `UNKNOWN` in either mode.

## Exact-case candidate falsification — checkpoint 66

**[FRAME]** `CandidateLawHypothesis` names one of the two non-equivalent
readings for an exact snapshot pair. `asserted_as_native` records the supplied
claim that this reading applies in the case's scope;
`translation_supported` separately records the proposed correspondence between
the finite Python source direction and the intended native sign. Neither
finding is inferred from a direction label or authenticated by its locator.
`snapshot_law_falsification_report` consumes the access-sourced comparison and
returns a *conditional case-falsification status*. A supported, opposite case
falsifies the asserted reading **in that bounded case**; a matching case does
not prove the law universally. An unasserted or unsupported translation leaves
the attempted falsification `UNKNOWN`; conflicting source or hypothesis evidence
stays `CONFLICTED`. The full source and snapshot report remains attached.

Two synthetic witnesses in
[the tests](../tests/test_space_snapshot_bridge.py) separate the candidate
readings even when each listed access observation is supported. Replacing a
one-unit option with a two-unit option contradicts strict set expansion while
satisfying positive measured change. Adding only a zero-mass option satisfies
strict set expansion while contradicting positive measured change. The target
snapshot is independently native-valid, but the transition, representation,
law assertion and translation are synthetic supplied findings. Their locators
prove no real operation or empirical effect. `native_law_status` remains
`UNKNOWN`; Layer 4 graduation criterion 7 (GC-7) remains **[OPEN]**.

## A typed successor proposal — checkpoint 68

**[FRAME]** [SpaceTransition.lean](../lean4/Hyperethics/SpaceTransition.lean)
specializes a minimal signature to Layer 4's existing `Operation`, `Medium`,
`Space` and opaque `Direction` carriers. For a source snapshot, a proposed
relation `successor(o,m,c,s1)` asks whether target space `s1` may follow
operation `o` on medium `m` in context `c`; the source space is
`spaceOf(m)` in that snapshot. `c` is a context value with no chosen time unit
or chronology. This is a relation rather than a total next-space function:
zero or several targets remain expressible. The file adds no Layer 4 axiom,
selects no transition, and gives no observational or causal evidence.

**[FORM] Signature-level separation:** for any supplied operation, medium,
context and target, the empty and unrestricted successor assignments have the
same entire native fragment, including `directionOf`, yet disagree on that
transition. The theorem proves that a direction label by itself does not
determine the new relation. It does **not** show two complete finite models of
every Layer 4 axiom; that Lean obligation is still recorded separately.

**[FORM] Context-sensitive representation counterexample:** with one unchanged
space and one option, the option is reachable in one context and not in
another. No function of space and option alone represents both observations.
Actual practical access can depend on means, constraints, information or
refusal conditions even where the native `Space` value is unchanged. This is a
finite mathematical witness, not evidence about anyone's actual opportunity.
A future bridge must state whether its alternative-domain representation is
context-indexed and when two contexts are comparable. `Space` still has no
native parts, order or measure, and GC-7 remains **[OPEN]**.

## Space and access independence — checkpoint 69

**[FRAME]** [The executable countermodels](../scripts/space_context_countermodels.py)
use the exact snapshot/access bridge on one identified alternative. They cross
unchanged versus changed native `Space` with unchanged versus changed *assessed*
practical access. All four combinations occur as synthetic, internally supported
source observations. In particular, the same `Space` can accompany lost access
when means fail, and two different `Space` values can accompany the same listed
access. A separate pair holds practical access fixed while loss of meaningful
refusal changes free-informed access. The access axis therefore matters.

The bridge now reports `space_only_mapping_case`: a bounded test of the
**candidate** that listed access on the named axis is determined solely by
native `Space`, independent of context. It requires assessed before/after
observations, combined reachability support, alternative identity, coverage and
snapshot correspondence. The old supplied-only route remains `UNKNOWN` for this
test. A supported difference in listed access under the same `Space` yields
`REFUTED_IN_CASE`; unknown or conflicting premises remain `UNKNOWN` or
`CONFLICTED`. Other combinations are only `NOT_REFUTED_IN_CASE`, never proofs of
the candidate. Neither operation contribution nor an asserted space-to-access
representation is silently used to establish this candidate; it is what the
diagnostic challenges.

These are fixtures, not observations of a person or proof that a context change
*caused* a lost option. The current pair has one bounded context label and two
local observation positions. The checkpoint-69 diagnostic alone does not
provide separate typed context snapshots, a context-comparability rule, or a
context-indexed representation relation. Thus it can defeat a **static Space-only** reading in a
supplied case, while leaving context-indexed readings **[OPEN]**. The native
transition, direction law, innocence, culpability and ethical net remain
`UNKNOWN`; GC-7 remains **[OPEN]**.

## Declared-context comparison — checkpoint 70

**[FRAME]** `ContextObservation` identifies a before or after context snapshot
by a key and a definition, and binds it to the exact native model and access
inventory for that episode. `ContextSnapshotPair` requires the before model to
be the source model, the after model to be the target model, the inventories to
be those of the exact `AccessMeasurementLink`, and the access axis to match the
`SpaceSnapshotPair`. A context snapshot key names an observation; even matching
definitions or different keys establish no equivalence or change of conditions.

`ContextBridgeAssessment` separately supplies `comparison_supported` and
`same_declared_conditions`. The latter concerns only the conditions selected in
the context definitions. For example, an institutional rule might stay the
same while a person's means, information or freedom to refuse changes. Those
access facets remain distinct. `SUPPORTED` says the declared conditions are
equivalent, `REFUTED` says they differ; `UNKNOWN` and `CONFLICTED` remain open.
These are supplied findings with locators, not authenticated observations.

`snapshot_context_bridge_report` tests one proposed representation: listed
access on the chosen axis is determined by native `Space` and the **declared**
context. It requires a supported exact access comparison, snapshot
correspondence, context comparability and an assessed condition-identity state.
If both `Space` and declared conditions are supported as unchanged but listed
access differs, that candidate is `REFUTED_IN_CASE`. If the declared conditions
differ, the same access difference is `NOT_REFUTED_IN_CASE`; it does not prove
that the context difference caused the access difference. Unknown or conflicting
sources block a definite result. The report lists changed *evidence states*
for means, constraints, information, meaningful refusal and formal permission
by alternative; those state differences are not verified changes in reality.

The updated [experiment](../scripts/space_context_countermodels.py) holds
`Space` fixed and loses the specified study option through an assessed loss of
means. Under a supplied *unchanged institutional rule*, the candidate using
only that rule and `Space` is refuted in the case; under a supplied changed rule,
it is not refuted; with unknown rule identity, it is `UNKNOWN`. This leaves a
richer context index, other alternatives, operation causation, native direction
law and ethical net **[OPEN]**. The new bridge is an interpretation test, not a
native Layer 4 axiom or proof of a general context-to-access function.

## An authority-to-context application — checkpoint 71

**[FRAME]** The [authority-context assessment](../src/hyperethics/authority_context.py)
uses the exact context pair but does not infer that an authority changed it.
One episode strictly between the observations supplies chaos, unnecessary
character and the authority's contribution to that chaos. A bound link
separately assesses whether the named
operation corresponds to that episode, whether the chaos contributed to the
change in declared conditions, and whether that change contributed to strict
contraction of listed access on the selected axis. Neither source/target order
nor the finite Python `provides` label fills a missing causal finding.

The report keeps negative intent independent; a conditional effect may be
supported with negative intent refuted. Context change requires supplied
comparability and snapshot correspondence, while contraction requires supported
access observations and alternative identity/coverage. Unestablished or
conflicting evidence blocks the path. Native transition, ethical net and any
claim about actual people remain **[OPEN]**. The
[formation account](innocence_and_formation.md#authority-induced-chaos-declared-context-and-access)
states how this limited route relates to innocence and responsibility.
