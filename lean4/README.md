# Lean 4 translation

A Mathlib-free Lean 4 translation of `L0_creation.hm`, `L1_entity.hm`,
`L2_will.hm`, `L3_consciousness.hm` and `L4_consent.hm`, together with an audit
that publishes its own open obligations.

## Start here

| To understand... | Read or run... | Boundary to keep in view |
|---|---|---|
| What each layer claims | The [layer map](../README.md#start-here), then the five `.hm` declarations above | The source declarations are the author's claims; the Lean files are translations of them. |
| What the translation contains | The [layout](#layout) and the corresponding `Hyperethics/*.lean` files | An import or theorem name alone does not establish faithfulness to the source. |
| What the machine checks | [Run the audit](#running-it), then read [what exit zero does not mean](#what-exit-zero-does-not-mean) | A successful run checks for proof admissions and declared axiom dependencies, not the truth or consistency of the axioms. |
| What remains unsettled | [`OpenObligations.lean`](Hyperethics/OpenObligations.lean) and the [open-obligations explanation](#what-exit-zero-does-not-mean) | Forty recorded obligations are still open; a passing audit does not discharge them. |

For the proposed ethical interpretation built above these layers, return to
[innocence and formation](../docs/innocence_and_formation.md) and
[normative narrative](../docs/normative_narrative.md). Both are marked
**[FRAME]**; neither is a theorem supplied by this translation.

The point of the translation is not that hyperethics is now proved. It is that
what hyperethics **assumes** can be counted by a machine instead of asserted in
prose. `#print axioms` reports what a theorem actually rests on, and that report
is checked against a table of what each source file *claims* the theorem rests
on. A translation that quietly leaned on an extra axiom fails the audit rather
than reading plausibly.

Checkpoint 100 adds `ConsentModels.lean`: one finite structure checks all
thirteen Layer 4 conditions over the carried Layer 3/Layer 1 model. Its
kernel-checked witness has responsibility without standing, while another
authority has both, so the one-way standing rule is exercised. Checkpoint 101
adds a second structure differing only in standing: it satisfies the other
twelve conditions and refutes the standing axiom. The other eighteen conclusive
Python non-derives and eleven other Python axiom-independence witnesses remain
unproved in Lean. Checkpoint 102 adds a third structure identifying two named
operations while preserving the other twelve conditions. It proves
operations-distinct independent in the finite Lean interpretation. Checkpoint
103 gives Python structures a separate tuple of named-operation denotations;
its new one-field witness identifies the same two values while keeping the
carrier and other twelve axioms intact. The role labels remain fixed strings.
These finite structures do not establish a
joint model of the separate Layer 0 and Layer 2 axiom modules.

Checkpoint 109 adds `AlternativeNecessity.lean`. Its four kernel-checked results
use no axioms: a supplied viable alternative refutes necessity relative to its
frame; a limited search can miss a viable candidate; full burden coverage
lifts scoped non-worsening; and a finite counterexample hides an added burden
outside the assessed scope. They neither identify an actual alternative nor
derive the Python episode's `unnecessary` field, ethical net or culpability.
Checkpoint 111 adds `AlternativeEvidence.lean`. Four axiom-free results show
that translating eleven supplied candidate statuses into Supported-gate
propositions yields a witness exactly when the aggregate is Supported; finite
examples retain distinct non-Supported states. Python tests check all eleven
gates in all four states and the three-input precedence table. The theorem
does not authenticate evidence or establish a complete Python/Lean refinement.

## Running it

```bash
python -u audit.py
```

Exit codes:

| code | meaning |
| ---- | ------- |
| `0` | built, nothing admitted, every dependency matched its declared source |
| `1` | a check failed — a dependency mismatch, an unrecognized axiom, a banned name |
| `2` | an admitted proof was found (`sorry`, `admit`, or `native_decide`) |
| `124` | a subprocess exceeded the timeout |

Useful flags: `--inventory-only` skips Lean entirely and just counts what is
declared, `--details` lists every declared name, `--timeout N` bounds each
subprocess, `--lake PATH` points at a specific Lake.

The toolchain is pinned in `lean-toolchain` to `leanprover/lean4:v4.14.0`,
matching hypermath's. There are **no dependencies, not even Mathlib**: the
package this translates commits to being dependency-free, and a translation that
pulled in a library to state a foundation would not be translating that
commitment.

## What exit zero does NOT mean

It does not mean the axioms are consistent, or true, or that the translation is
faithful to the `.hm` sources. Faithfulness is a judgement about a reading, and
no exit code carries one. `GC-5` and `GC-6` — the normative force of the opaque
predicates, and the Universal Consistency Self-Maintenance Paradox — are open,
and nothing here touches them.

It also does not mean the obligation list got shorter. The audit prints all
forty open obligations on every successful run, because a green check that
hides what is unfinished is worse than a red one. The list has never got shorter:
L1 took it from seventeen to nineteen, L3 from nineteen to twenty-four, the
second L3 declaration from twenty-four to twenty-seven, the reflection
section from twenty-seven to thirty, L4 from thirty to thirty-seven, L4's
Section V from thirty-seven to thirty-eight, and L0's operations and values
from thirty-eight to forty. (This paragraph stopped at thirty until 2026-09-22,
and at thirty-eight until 2026-09-23.) **One entry got bigger
without the count moving**: `GC-6` went from `notStatableHere` to
`assumedNotDerived`, and an assumption is a larger commitment than a gap.

**The two newest entries are L0's, and both come from one declaration.**
`archetype-creates-reading` records that the fifth L0 axiom,
`axArchetypeCreatesOperationsAndValues`, rests on three readings of the sentence
it states, taken and not derived: "the archetype of creation" as the archetype,
"creates" as two relations of its own and not `create`, and "all" as every and
not only. `immanence-in-operations` records a claim the typing makes unstatable:
`normInhabits` takes two realms, and neither `Operation` nor `Value` is `Realm`,
so whether the archetype is within the operations and values it creates as it is
within its realms cannot be asked. `opaque-close` now counts five L0 predicates
without a close, where it counted three. (Until Tyler corrected the fifth axiom
later on 2026-09-23, the first entry was `archetype-values-reading`, on
`axArchetypeValuesCreateOperations`, and recorded which parse of "the archetype
values create operations" was taken. The correction changed the entry and not
the count.)

**The newest entry shares its number with an older one.** (It was the newest
until 2026-09-23.) L4's `GC-13`, what
confers standing, is not L3's `GC-13`, whose parts are `GC-13a`, `GC-13b` and
`GC-13c`. Section V says that whatever has standing over a system bears
responsibility for it, and nothing more: no axiom puts standing anywhere. Among
the declarations the audit reports, `normStanding` has one user,
`dStandingHasOneSource`, and a reported result that reached standing some other
way would join that set and fail the run.

**Two of the three newest entries are about what the model checking does not
reach.** (Noted 2026-09-23. "Newest" dates from the reflection section. L4's
entries and L0's two have come since.) `MindModels` and `consciousness.py`
DEFINE the three reflection
predicates rather than requiring them of a structure, so the three reflection
axioms hold there by construction — a constraint that cannot fail is not being
checked — and `theAxiomsAreIndependent` still covers eleven axioms where the
translation now states fifteen. Both are recorded as obligations
(`reflection-class-adequacy`, `reflection-axiom-independence`) rather than left
for a reader to notice.

## Why there is no `sorry`

`theorem foo : P := sorry` produces a usable `foo : P`. Downstream code can apply
it, a later reader can miss the admission, and the gap propagates while looking
like a result. Nothing here is stated that way, and the audit exits `2` if
anything ever is.

Open obligations are recorded in `Hyperethics/OpenObligations.lean` as **inert
data** — an `Obligation` is a record with an id, a layer, a status and a reason.
It proves nothing, it can be applied to nothing, and it is printed on every run.
`native_decide` counts as an admission too: it adds `Lean.ofReduceBool` to the
trust base, which is a larger change to what you are trusting than its
convenience suggests.

## Layout

| file | what it is | imports |
| ---- | ---------- | ------- |
| `Hyperethics/FiniteModel.lean` | decidable finite realm structures, and their extension by values and operations | nothing |
| `Hyperethics/L0Creation.lean` | the abstract L0 theory: 5 logical axioms, 8 derives | `FiniteModel` |
| `Hyperethics/Independence.lean` | each L0 axiom priced by a structure dropping it | `FiniteModel` |
| `Hyperethics/Countermodels.lean` | the conclusive L0 refutations | `FiniteModel` |
| `Hyperethics/OneRealm.lean` | the one-realm model of L0, and what the axioms leave open at the archetype | `Independence`, `Countermodels` |
| `Hyperethics/OperationModels.lean` | the one-element model of all five L0 axioms, the fifth axiom's independence, and the refuted readings of "all" | `OneRealm` |
| `Hyperethics/WillCarrier.lean` | the `Will` carrier alone: 1 axiom, zero theorems | nothing |
| `Hyperethics/L1Entity.lean` | the abstract L1 theory: 4 logical axioms, 8 derives | `L0Creation`, `WillCarrier` |
| `Hyperethics/EntityModels.lean` | the L1 separations and independence | **nothing** |
| `Hyperethics/L2Will.lean` | will as time × relation × invariance, and the discriminator: 12 results, no hyperethics axiom | **nothing** |
| `Hyperethics/Seam.lean` | the seam from an L1 entity to an L2 will: 1 axiom, zero theorems | `L1Entity` |
| `Hyperethics/L3Consciousness.lean` | the abstract L3 theory: 15 logical axioms, 23 derives | `Seam` |
| `Hyperethics/MindModels.lean` | the L3 separations and independence | `EntityModels` |
| `Hyperethics/L4Consent.lean` | the abstract L4 theory: 13 logical axioms, 11 derives | `L3Consciousness` |
| `Hyperethics/ConsentModels.lean` | finite L4 witness, standing-converse separation and two isolated axiom-independence countermodels | `MindModels` |
| `Hyperethics/FormationOrder.lean` | structural partial-order, product-order and repeated-outcome results for the proposed formation application | core only |
| `Hyperethics/FiniteMeasure.lean` | exact finite numerator algebra, without ethical calibration | core only |
| `Hyperethics/SpaceTransition.lean` | proposed successor signature specialized to L4 and two axiom-free separation results | `L4Consent` |
| `Hyperethics/CausalIdentification.lean` | nine finite, axiom-free Boolean causal-identification, mediation and outcome-separation results | core only |
| `Hyperethics/AlternativeNecessity.lean` | four axiom-free conditional witness, incomplete-search, and burden-scope results | core only |
| `Hyperethics/AlternativeEvidence.lean` | four axiom-free four-state candidate support/aggregate translation results | `AlternativeNecessity` |
| `Hyperethics/KnowledgeCascade.lean` | knowing and believing, ideas, decisions and knowledge cascades: 34 results, no hyperethics axiom | `L2Will` |
| `Hyperethics/InformedConsent.lean` | informed consent over a knowledge cascade, and wanting apart from consenting, consent through a false basis, counterfactual acceptance, hyper-consent, authority, permission judged from two steps, the consent object, obligation, membership and the creation of agents: 85 results, no hyperethics axiom | `KnowledgeCascade` |
| `Hyperethics/ArtificialConduct.lean` | one law of prohibited behavior states for every entity type, binding every artificial entity, anything people intervened to create other than people, directly or downstream: 15 results, no hyperethics axiom | `InformedConsent` |
| `Hyperethics/OpenObligations.lean` | 40 open obligations, as inert data | nothing |
| `Audit.lean` | `#print axioms` for inventoried results, plus republished counts | `Hyperethics` |
| `audit.py` | the driver that reads those reports and checks them | stdlib only |

(The L3 row read 6 axioms and 10 derives, the obligations row 24 and the
`Audit.lean` row 117 until 2026-09-22, and the L4 row was missing. Every figure
in the table is now the one `audit.py` reports. Until checkpoint 100, L4's
finite structures existed only in `src/hyperethics/consent.py`; the stable
`consent-models-absent` obligation now tracks the remaining Lean coverage gap.
The opening description also named only four sources until 2026-09-22, even
though `L4Consent.lean` had translated the fifth since L4 landed.
The `Audit.lean` row read 146 until 2026-09-23, when `OneRealm` added
thirty-three declarations. Later that day L0 declared operations and values:
the L0 row read 4 logical axioms, the obligations row 38 and the `Audit.lean`
row 179 until then, and the `OperationModels` row was added. When Tyler
corrected the fifth axiom later still, the L0 row read 7 derives, the
`Audit.lean` row 194, and the `OperationModels` row ended "the refuted stronger
readings". Later structural modules raised the report count to 230.)

The checkpoint-68 audit reports 20 Lean source files, 274 theorem declarations,
188 definitions/abbreviations, 144 assumptions, and 40 unchanged open
obligations. The two `SpaceTransition` proofs depend on no axiom. Its generic
empty and unrestricted successor assignments are logical extensions of a
signature, not complete finite models of every L4 axiom or a native law.
The checkpoint-75 audit reports 21 source files, 277 theorem declarations,
192 definitions/abbreviations and the same 144 assumptions and 40 open
obligations. All three `CausalIdentification` theorems depend on no axiom;
their ethical and empirical interpretations remain outside the proof.
The checkpoint-76 audit reports 21 source files, 278 theorem declarations,
192 definitions/abbreviations and the same 144 assumptions and 40 open
obligations. Its fourth causal theorem covers both natural trigger values;
all four `CausalIdentification` results depend on no axiom. No human causal
attribution follows from that finite Boolean result.

The checkpoint-92 audit reports 21 source files, 281 theorem declarations,
194 definitions/abbreviations, 144 assumptions and 40 open obligations.
Three new `FormationOrder` results prove that repeating one outcome under the
same weak direction is order-idempotent; repeating it with opposed directions
requires both relation directions, and under antisymmetry forces equality.
Their kernel dependency reports use no hyperethics axiom. They do not prove
that two real components name the same outcome, that causal effects are
independent, or that an ethical preference direction is justified.

The checkpoint-93 audit reports 21 source files, 284 theorem declarations,
197 definitions/abbreviations, 144 assumptions and 40 open obligations.
Three further `CausalIdentification` results separate a controlled
access-restoration response from both the natural trace and the total
authority-action response, and show how a competing route can mask that
response. Their kernel reports use no hyperethics axiom. The results concern
the displayed Boolean mechanisms only; no empirical mediator effect,
feasible intervention or ethical judgment follows.

The checkpoint-95 audit reports 21 source files, 286 theorem declarations,
199 definitions/abbreviations, 144 assumptions and 40 open obligations.
Two new `CausalIdentification` results hold natural and total-action traces
fixed while swapping whether access loss mediates the wrongdoing event or
the specified capacity-constriction event. Their kernel dependencies contain
no hyperethics axiom. Neither event is an empirical life measure, and the
proofs do not transfer a conduct effect into a formative net component.

The checkpoint-99 audit reports 21 source files, 289 theorem declarations,
202 definitions/abbreviations, 144 assumptions and 40 open obligations.
Three further `CausalIdentification` results show that a reported ability
flag can track current access, earlier learning access or a shared background
while every natural paired trace agrees. Two off-diagonal formal access
settings separate those equations. The results have no hyperethics-axiom
dependency; they establish no real person's ability, intervention feasibility,
source validity, ethical net or effect count.

**The import column is load-bearing.** `Independence`, `Countermodels`,
`OneRealm`, `OperationModels`, `L2Will`, `EntityModels` and `MindModels`
deliberately do not import the modules that declare hyperethics' axioms, so their results depend only on
`propext` and `Quot.sound` — Lean's own logical axioms — and on nothing of
hyperethics. An independence result proved *from* the axioms it separates would
establish nothing, and the only way to make that unfalsifiable is to put the
separations where the axioms cannot be reached. The audit verifies it rather
than trusting the layout.

`MindModels` imports `EntityModels` and nothing else, which is what lets an L3
structure carry an L1 structure as a field. `IsMindModel` requires L1's axioms as
well as L3's, so an L3 refutation cannot be an L1 failure leaking upward, and all
six independence structures are proved to keep L1.

**The 2026-09-21 reordering moved one module and cost one check.** `L1Entity` used
to import `Seam`, which put `Seam.willOf` in scope wherever L1 was written while
L1 used it nowhere — a real fact about restraint. Entity now sits *below* will, so
`L1Entity` imports `L0Creation` and `WillCarrier`, and `Seam` imports `L1Entity`
rather than the other way round. "Unused at L1" thereby became true by import
structure instead of by restraint. The fact is re-established one layer up:
`L3Consciousness` imports `Seam`, uses neither `willOf` nor
`willRepresentationOf`, and the audit checks **the import line itself**, because
if it were ever dropped the unused check would go quiet without any test failing.

## Informed consent and wanting

`Hyperethics/InformedConsent.lean` (2026-12-13) declares **no axiom**. Its 85
results are inventoried under the report kind `informed_consent`, and
`tests/test_informed_consent_proof_audit.py` checks that inventory and that the
module never names `axRescissionIsNeverCovered`.

### What is proved

- An informed consent can be overturned by a knowledge cascade with every view
  admissible and consistent at every step (`informedConsentCanBeOverturned`).
- A knowledge-blind regime satisfies informed binding exactly when it never
  covers rescission (`blindBindingIsNeverCovered`): L4's axiom, derived.
- Informed consent alone does not force that: a regime that covers rescission
  until the basis is learned false also satisfies informed binding
  (`informationAloneLeavesCoverageOpen`).
- Every point of the will space is a form of consent some true consent can take
  (`everyFormCanBeTrue`), and the invariance axis can never be the shortfall a
  partial will is allowed (`invarianceGapIsNeverAllowed`).
- Wanting comes apart from true consent with no form given, with an unallowed
  shortfall on any one axis, and after a deception the agent never agreed to
  (`wantOutlastsConsentInFifthCase`).
- The right to withdraw is open at every step and ends consent from the step it
  is made (`withdrawalEndsConsent`, `withdrawalIsAlwaysOpen`). Regret is not
  modelled.
- Permission takes two dates, the step it is about and the step it is judged
  from. Before the basis is refuted the judgment is settled
  (`judgmentIsSettledWhileUnrefuted`). After it, under a cascade, a later
  judgment only takes permissions away (`laterJudgmentOnlyNarrowsPermission`),
  and whatever is permitted in retrospect was permitted at the time
  (`laterPermissionWasPermissionThen`, which uses Lean's classical logic):
  permission is withdrawn retroactively and never granted retroactively
  (`permissionIsWithdrawnRetroactively`). The permissions judged after an
  honest misunderstanding or a manipulation are characterized exactly
  (`honestPermissionIsExact`, `manipulatedPermissionIsExact`), and a learned
  manipulation settles the judgment for good while an honest misunderstanding
  does not (`manipulatedJudgmentIsSettledOnceLearned`).
- Consent on a refuted basis was uninformed: once an honest misunderstanding is
  learned, no earlier step was consented (`uninformedStepsWereNeverConsented`).
  From the correction on, a consent whose correction is accepted holds, so as it
  stood at each step it never lapses (`honestConsentHoldsFromTheCorrection`,
  `debasementWithContinuity`). A later rejection repaints every step as
  unconsented, for good under a cascade (`rejectionRetrogrades`,
  `repaintingIsPermanent`, `rejectedCorrectionRetrogrades`).
- A deception the agent would not have accepted knowing the truth voids the
  consent back to its start once learned, and stays voiding
  (`deceptionVoidsFromTheStart`, `deceptionStaysVoiding`,
  `deceptionReachesBackToTheStart`).
- Counterfactual acceptance (Dec 13's meta-consent), the will having backed the kind of manipulation had it known the
  truth, answers for every step, the start included
  (`acceptanceAnswersForThePast`, `acceptanceCarriesTheGame`). It needs the
  invariance will to meet the game's form (`acceptanceNeedsTheInvarianceWill`),
  covers only its own kinds (`manipulationOfAnotherKindVoids`), can be left
  going forward (`gameWithdrawalIsProspective`, `theGameCanStillBeLeft`), and
  never covers manipulation aimed at itself
  (`manipulationAgainstAcceptanceVoids`).
- A consent counts only for a holder that exists and whose will is its own: a
  will another agent sets holds none, for any kind of agent
  (`consentNeedsAPresentHolder`, `aSetWillHoldsNoConsent`), and a report of a
  consent on someone's behalf changes nothing (`reportsChangeNoConsent`).
- Lack of consent bars the act (`withoutConsentTheActIsBarred`); consent never
  makes an act owed (`mustDoIgnoresConsent`). Only an undertaking does
  (`withoutAnUndertakingNothingIsOwed`), and consent to inaction releases it
  (`releaseEndsTheUndertaking`).
- The holder judges a crossing; disrespect is a crossing by a will set against
  the consent, so an honest misunderstanding is none (`disrespectIsACrossing`,
  `honestCrossingIsNotDisrespect`).
- Meta-consent is membership in the system: the default for whoever exists
  (`membershipIsTheDefault`), and all or nothing once withdrawn
  (`withdrawnAgentsAreOutsideTheSystem`).
- No agent consents to its own creation (`noAgentConsentsToItsOwnCreation`), so
  a creation judged by the created at once is barred for every agent alike
  (`creationReachingTheCreatedIsForbidden`). Every act reaching an agent whose
  will another sets crosses it (`actsOnASetWillCrossIt`), and people absent when
  an act is done judge it when it reaches them (`futurePeopleJudgeWhenReached`).
- An act reaching everyone who ever exists is barred once one of them never
  consents (`reachingEveryoneNeedsEveryone`). That bar needs its premise about
  which acts reach whom: two worlds alike in everything else disagree on it
  (`reachRuleIsNeeded`).
- Hyper-consent is the will backing the system of an enabled authority, a rigid
  system of rules or a fluid agent. Nothing binds without it
  (`bindingNeedsHyperConsent`), and a system can bind what is not consented
  (`enforcedNeedNotBeTrueConsent`). A system of rules enforces what was accepted
  (`rulesEnforceWhatWasAccepted`); an agent does so when rational
  (`rationalAgentEnforcesWhatWasAccepted`) and matches the faithful rules when
  also all knowing and benevolent
  (`allKnowingBenevolentRationalAgentMatchesTheRules`); benevolence alone does
  not stop an agent departing from what was accepted
  (`benevolenceWithoutRationalityDeparts`).

### Tyler's statements

- "An agent can want something but not consent to it, this is based on the will
  matrix" (2026-12-13). The will matrix is L2's will space, time × relation ×
  invariance.
- "Consent has different forms parallel to the will matrix, and true consent is
  informed and fully willful" (2026-12-13).
- "Or within allowance of partial will components if invariance will is willful
  of that distinction" (2026-12-13).
- "Withdrawal is not necessarily guaranteed by having the basis become learned
  to be false ... maybe it isnt a deceptive lie, but instead just a happenstance
  of misunderstanding and the true understanding is still available for
  consent" (2026-12-13), with continuity through the debasement chosen over
  automatic revoking and reinstating.
- "Deception / manipulation still seems like a reason to revoke, but idk some
  people are into manipulation" (2026-12-13), answered with counterfactual acceptance.
- "For deception I think consent should retroactively be withdrawn from the
  beginning of the thing being consented to"; accepting a correction "does not
  need to be permanent"; "meta-consent is structurally would you accept to this
  had you known the truth of consent ahead of time, paired with a regret
  feature, but regret is not necessary for withdrawal"; "Hyper consent is the
  would you accept the system of consent as defined by the authority of the
  system enabled to enforce it" (2026-12-13).
- "Rejecting a correction does not void the past no, it just repaints the past
  as having had a lack of consent. Consent retrogrades"; "If agent possesses
  knowledge at t=0 and that knowledge is refuted at t=t0 then the consent
  provided from t=0 to t0 was uninformed consent. There was no consent
  retroactively"; regret is "a void component, but not of consent"; an
  authority "can be an agent, or a system of rules, a system of rules is rigid,
  while an agent is fluid"; "even benevolency doesnt excuse irrational decision
  making" (2026-12-13).
- "I think we can remove regret, I dont think regret is something we can base
  laws on down the line" (2026-12-13), so the model has no notion of regret.

- "Consent permits a specific agent to perform specific actions or be unable to
  rightfully (justifiably) perform said actions to the holder of the consent";
  "Consent can not given, it can be communicated between two agents on behalf
  of another agent, but that other agents consent object is not changed at all
  by this communication"; "Lack of Consent obligates In-action, but presence of
  consent does not obligate action or in action" (2026-12-17).
- A superintelligence "cant consent to coming into being, having its entity
  self-imprintable, or actions against it" (2026-12-18).
- "meta-consent withdraw removes someone from the system, to the systems view
  they dont exist, their consent does not exist, if they exist they are in the
  system. Its an all or nothing" (2026-12-18). Dec 13's meta-consent was
  renamed counterfactual acceptance, the test itself unchanged.
### Modelling choices

- Informed means the basis is not known to be false.
- Coverage of rescission depends only on the provision and on whether the basis
  is known false.
- A form of consent is a point of the will space.
- Claude's readings, Tyler's to change: fully willful means the will meets the
  form on all three axes; the allowance for partial will needs the will to meet
  the form on invariance, and the agent's invariance will to allow each other
  axis it falls short on.
- Claude's readings in Section III, Tyler's to change: the cause of a false
  basis is given with the history, not derived; consent at a step is judged
  from a later step by what the mind knows then; "would you accept this had you
  known the truth" is the will toward the game backing it, given rather than
  computed, and it answers for steps before the manipulation was learned;
  leaving the game is prospective; consent is the only source of permission, so
  acting on a provision at a step is permitted exactly when consent held there
  as judged from the later step; hyper-consent is given once, at the
  start, to the system as it then stands; an agent authority holds a rule at
  each step, is benevolent when it enforces only consent, all knowing when it
  enforces all consent, and rational when its rule does not change from step to
  step. In this model all knowing plus benevolent already forces rational.
- Claude's readings in Section IV, Tyler's to change: a consent counts only
  when its holder's will is its own, which is what makes a will others can set
  hold none, for any kind of agent; which acts reach whom is a premise each bar
  takes as a hypothesis, never an axiom, and the law no longer rests on
  artificiality; only an undertaking makes an act owed, and consent to inaction
  is a release of it; a will is set against a consent when it acts knowing
  consent is absent or chooses to mislead; the system acts only on disrespect
  between members.

## Artificial conduct

`Hyperethics/ArtificialConduct.lean` (2026-12-18) declares **no axiom**. Its 15
results are inventoried under the report kind `artificial_conduct`, and
`tests/test_artificial_conduct_proof_audit.py` checks that inventory, that
artificiality rests on provenance alone, and that the law is a parameter.

Tyler (2026-12-18): "We need some way to bridge the framing of hyperethics
around superintelligence, and self-replication, self modification, and self
assembly, also for nanotech. Ie if we have a deontological representation of
prohibited behavior states for any and every entity type, those entities /
agents that are artificial in nature, man constructed, either directly or
downstream, follows this representational foundational computational law set."

His definition (2026-12-18): "I would say that by definition anything humans
intervened to create other than other humans is by definition artificial
creation". An entity is artificial when it is not human and a chain of
interventions leads to it from a human.

### What is proved

- Humans are never artificial, however much intervention went into making
  them, and every artificial entity has a human origin
  (`humansAreNeverArtificial`, `everyArtificialEntityHasAHumanOrigin`). His
  "other than other humans" clause does work: without it an edited human would
  be artificial (`humanClauseIsNeeded`).
- Artificiality is inherited: whatever a human or an artificial entity makes,
  other than a human, is artificial, and so is every such descendant, however
  many generations down (`humanMadeIsArtificial`, `artificialityIsInherited`,
  `everyDescendantIsArtificial`). So self-replication and self-assembly from an
  artificial part never leave the law (`assemblyFromAnArtificialPartIsArtificial`,
  `lawBindsEveryDescendant`, `replicaInheritsTheLaw`).
- Self-modification cannot shed artificiality, which rests on history, not on
  type or state (`selfModificationKeepsArtificiality`).
- A law indexed by type can be escaped by an entity changing its own type
  (`typeIndexedLawCanBeEscaped`); a law that prohibits the same states for every
  type cannot (`typeInvariantLawCannotBeEscaped`).
- Entities with no human intervention in their making are not bound (`naturalEntitiesAreUnbound`).
- A replica an artificial entity creates is bound by the law and never consented
  to its creation (`replicaIsBoundAndNeverConsented`), joining this module to the
  consent object of `InformedConsent`.

### Modelling choices

- Claude's readings, Tyler's to change: "intervened to create" is an
  `intervenes` relation given as data and "downstream" is a chain of them, so
  tools and engineered or bred organisms count, and so does whatever they go on
  to make that is not human; who is human is given as data and does not change
  over time; self-replication is making an entity of one's own type,
  self-assembly is being made by one's parts, and
  self-modification is changing one's own type or state; the prohibited states
  are the law's input, and nothing here says which they are.

## Knowledge cascades and will

`Hyperethics/KnowledgeCascade.lean` translates the working note *Knowledge
cascades and will in hyperethics* (Tyler Roost, 2026-12-12). The note is not yet
a `.hm` declaration, so the module declares **no axiom**: each of its 34 results
is checked by the audit to rest on Lean's own logical axioms and nothing of
hyperethics. The audit inventories them under the report kind
`knowledge_cascade`, and `tests/test_knowledge_cascade_proof_audit.py` checks that
inventory.

The note's model of will is no longer here. On 2026-12-13 Tyler directed that it
**replace** L2's six-component will vector, so it now lives in
`Hyperethics/L2Will.lean` as `Will.Point`, with its eight results under the
report kind `will`. The audit now inventories that kind in full
(`check_will_dependencies`), and `tests/test_will_proof_audit.py` checks it.

### Tyler's statements

These are recorded as stated; the module's docstrings mark them USER-DECLARED.

- Any claim is tracked for whether it is true and whether it is held; first-person
  access ("you can see from your own frame that the claim is true") separates
  knowing from believing correctly.
- The four named cases and their rows: known (true, held, seen), true but unknown
  belief (true, held, not seen), unheld truth, false belief.
- You can know something is not true and believe it anyway, with knowledge
  reasoned from the outcome and belief anchored in direct experience, neither
  overriding the other (the two-trees example).
- Ideas sit on a worth axis, not a truth axis; holding an idea is holding a belief
  about its worth.
- Decisions draw on knowledge, beliefs and ideas, weighted by values, preferences,
  goals and will.
- Will is time (past, present, future) × relation (ephemeral, indefinite or
  periodic, with qualities such as coherence and resonance) × invariance, and
  each will is a point in that space. The vow, mood and habit illustrations.
- (2026-12-13) This replaces L2's original six-component will vector rather than
  sitting beside it: "I think we replace the original will 6 vector with our
  spectrum dimensions".
- A knowledge cascade passes from knowledge to belief to ideas to decisions, and
  in a hyperfield between layers.

### Modelling choices

Each of these is a place the model may not match what Tyler meant.

1. **Access is all-or-nothing, factive, and inside belief.** `Stance.Admissible`
   requires a seen claim to be true and held. The note leaves partial access open.
2. **A fifth row, `unheldFalsehood`.** The note's table names four rows; the
   admissible space has five, so the false-and-unheld row is added and named
   here. Tyler's own fifth case is *not* this row: it relates a claim, its
   negation and two channels (`KnowsFalseBelievesAnyway`).
3. **Exactly two channels, experience and reasoning.** The note names these two
   sources; it does not say there are no others.
4. **In the tree example, "passed through" is false.** Knowledge is factive, so a
   model in which reasoning *knows* the passage was impossible must make it false.
   This settles nothing about what happened.
5. **Neutral identifiers for evaluative words.** The audit's
   `nd-good-from-immanence` guard bars "good", "value" and "prefer" in names, so
   good/bad is `Worth.worthy`/`Worth.unworthy` and values, preferences and goals
   share one field, `weights`.
6. **Relation qualities are a type parameter**, a frequency is a natural number,
   and invariance is two-valued. The note leaves the qualities open and does not
   say whether invariance is graded.
7. **How the replacement reads the old components.** Past, present and future
   are taken to be the time axis's three positions, invariant and variable the
   invariance axis's two, and `relational` the relation axis. Tyler said to
   replace the vector; this correspondence is the translation's reading of what
   carried over, and it is what the next subsection's "no home" list rests on.
8. **The cascade only adds.** It is the closure of new knowledge under a link
   relation; retraction is not modelled, and `retractionNeedsNonMonotoneStages`
   shows where it would enter. Monotonicity downstream is a stated condition
   (`Pipeline.StagesMonotone`), not a claim.

### The six components replaced

Until 2026-12-13 `L2Will` enumerated six will components (past, present,
future, relational, invariant, variable) and gave each a role: state,
coefficient or driving, divided 3/2/1. It now states will as time × relation ×
invariance and nothing else.

| Retired | Now |
|---|---|
| `Will.Component`, `components` | `Will.Point Q`, a point in `TimeAxis × Relation Q × Invariance` |
| `temporalChain : List Component` | `temporalChain : List TimeAxis`, proved to list each time position once (`temporalChainIsTheTimeAxis`) |
| `relational`, one component with no structure | the relation axis: a progression (ephemeral, indefinite, periodic with a frequency) and qualities |
| `invariant`, `variable` | the two ends of the invariance axis |
| `Role`, `roleOf`, `componentsWithRole` and four role results | nothing |
| `KnowledgeCascade`'s bridge (`axisOf`, `axesCutAcrossRoles` and two more) | nothing: there is one model now, so nothing to bridge |

What has no home in the new axes:

- **The role division.** The old coefficient pair, `relational` and
  `invariant`, now lies on two different axes, and the invariance axis holds
  both a coefficient (`invariant`) and the driving term (`variable`). No role is
  a function of an axis, so the translation no longer states the division.
  `OpenObligations` records `GC-4` as not statable here.
- **The three-two-one shape** that the electrical reading in
  `metamathethicology.will_electrophysics` reads onto a driven second-order
  system. Nothing here supplies it now.
- **`relational` as one undivided component.** The relation axis is finer: two
  wills can share a relation's progression and differ in its qualities.

The discriminator (`InvariantSource`, `isTrueMoralOperator` and its four
results) is unchanged: it reads where an invariant will comes from, which no
coordinate of a point records. `L2_will.hm` and the Python package
`hyperethics.will` still declare the six components and the role division; this
change touches only the Lean layer, so the translation now departs from that
source on purpose.

### Conjecture

The note marks one link as Claude's proposal, not Tyler's: that a will's
invariance sets how far a cascade can move it. It is the definition
`InvariantWillsHold`, a property an update rule may or may not have. The two
results that use it take it as a named hypothesis; `conjectureIsNotForced` and
`conjectureAllowsMovingVariableWills` show it is a real constraint that still
leaves variable wills free to move.

### What is proved

- The five cases partition the admissible stances, one stance per case
  (`rowsAreAdmissible`, `classifyRecoversRow`, `admissibleStanceIsItsRow`), and
  known holds exactly when true, held and seen (`knownIffAllThree`).
- A single consistent channel cannot know a claim is false and hold it
  (`oneChannelCannotKnowFalseAndBelieve`); the tree example satisfies the fifth
  case with both channels admissible and consistent; so the fifth case is
  consistent **only** across separate channels
  (`fifthCaseIsConsistentOnlyAcrossChannels`). Its believed claim is false, so it
  refines the false-belief row (`fifthCaseBeliefIsAFalseBelief`).
- Idea consistency is belief consistency with flipped worth in place of negation,
  and a consistent rating says exactly what is held (`ratingFaithful`); the
  consistency hypothesis is needed (`ratingNeedsConsistency`).
- In `L2Will`: will is exactly its three coordinates (`willIsTheProduct`), and
  no axis is a function of the other two (`invarianceIsNotFixedByTimeAndRelation`
  and its two siblings). A vow and a mood differ on all three axes; a habit is
  neither and spans both ends of invariance.
- The step-indexed cascade is sound and complete for reachability
  (`cascadeSound`, `cascadeComplete`) and monotone in steps and in what is
  learned. A cascade that reaches a layer none of its seed lies on has used a
  link between layers (`crossingLayersNeedsACrossLink`), and such cascades exist
  (`cascadesCanCrossLayers`). With monotone stages a longer cascade never drops a
  rated idea (`longerCascadeKeepsRatedIdeas`).

What is not here: decisions are any function of their inputs, because the note
leaves open how values, preferences and goals meet will's three axes, and no
result says what a hyperfield's layers are beyond a labelling of claims.

## The three things the audit is actually asking

**1. Do the derives rest on what the source says they do?** `L0_creation.hm`
claims in prose that the operant `d-self-contained` needs two axioms with neither
alone sufficing. The kernel confirms the split: the first orbit member takes
`axArchetypeSelf`, every later one takes `axImmanence`, and the operant takes
both. That is a prose claim turned into a fact about dependencies.

The fifth L0 axiom, `axArchetypeCreatesOperationsAndValues`, is USER-DECLARED,
and exactly one derive rests on it: `dArchetypeCreatesCreate`, that the
archetype creates `create`. `L0_creation.hm` says so, and the audit fails if the
set of reported declarations depending on the axiom is anything but that one,
so the sentence is checked rather than trusted. `theFourDoNotGiveTheDerive` is
the finite half: the four creation axioms alone do not give it. (Until Tyler
corrected the fifth axiom later on 2026-09-23, this paragraph named
`axArchetypeValuesCreateOperations` and said it was priced at zero, with no
derive resting on it.)

The same question at L1 has a sharper answer. The four axioms are used in six
different combinations, and only one result names the language assumption:

```
every entity decides                   [axEntityClass]
every entity is subjectifiable         [axEntityClass]
a representable decider is an entity   [axEntityClass, axSubjectifyViaTom]
that route is language-bound           [axEntityClass, axSubjectifyViaTom, axTomViaLanguage]
a will-representable object decides    [axEntityClass, axEntityIsWillRepresentable]
...and is subjectifiable               [axEntityClass, axEntityIsWillRepresentable]
every entity has a will-representation [axEntityIsWillRepresentable]
so does a representable decider        [axEntityClass, axEntityIsWillRepresentable,
                                        axSubjectifyViaTom]
```

`ax-tom-via-language` is the layer's substantive assumption and nothing here
defends it. What the audit can do — and does — is price it: a reader who rejects
it loses exactly one result and keeps seven.

`ax-entity-is-will-representable` is priced the same way, with one extra check.
It is named by four L1 results, and by one L3 result that reaches down for it, so
rejecting it keeps the class, both separations, the theory-of-mind route and its
language binding, and loses only the crossing into L2 and the L3 result built on
it. The extra check is a negative one: **neither crossing
may cost the language assumption.** The source says a will-representation is
earned by class membership by whatever route membership was reached, so an audit
that found `axTomViaLanguage` in either crossing would have found the translation
smuggling the route into the class, and it fails rather than reporting it.

**2. Are the finite results free of the axioms they are about?** Sixty-nine L0
results, nineteen L1 results, twelve L2 results and fifty L3 results. All report
Lean's own logical axioms and no hyperethics axiom. (This said twenty L0
structures, nineteen L1 structures and twenty-five L3 structures until
2026-09-23. The L2 figure was eight until 2026-12-13, when the six-component
tensor and its four role results gave way to will as time × relation ×
invariance and its eight results. The audit counts results, not structures. Thirty-three of the L0
results are `OneRealm`'s, added that day, and the L3 figure was stale before
then: `VALIDATION.md` records thirty-seven L3 results at the fourth declaration
and fifty since the fifth. Sixteen more L0 results are `OperationModels`',
added later that day, and the L0 figure read fifty-three between the two. It
read sixty-eight, fifteen of them `OperationModels`', until Tyler corrected the
fifth axiom later still.)

Lean 4.14's core has no `Decidable` instance for a `Fin` existential and no
`List.finRange`, so the L3 models enumerate their carriers by hand — and then
*prove* the enumeration complete (`every4IsComplete` and its siblings, by
`decide`). "Every case was checked" is a theorem here rather than a comment.

**3. Does anything depend on either seam?** There are two now, and they are
checked differently.

`Hyperethics.Seam.willOf` must appear in the dependencies of nothing. That an L0
bearer has a will at all is `GC-3`, recorded undischarged, and an unused seam is
what an undischarged one looks like from inside the kernel. A future layer that
closes it will make the axiom appear, and the audit will say so rather than the
reader having to notice. The check lives where the seam is in scope, which since
the reordering is `L3Consciousness`.

`Hyperethics.Mind.mediumOf`, `Hyperethics.Mind.bearerOf` and
`Hyperethics.Mind.languageOf` are the second, fourth and third seams, and L3 must
actually use them, so each is **priced** rather than forbidden. Of L3's eighteen
results, exactly two name `mediumOf`, exactly two name `bearerOf`, and **none**
names `languageOf` — and the audit fails if any of the three user sets differs by
one name in either direction, because a seam reaching further than the source says
is a change to what the layer claims.

`languageOf`'s price of zero is not an omission. Its whole content is the typing —
it is defined on a proof that two mediums are bridged, so a language exists exactly
where a bridge does — and `dBridgeHasALanguage` is immediate from it, which the
kernel reports as costing no axiom at all. A user would mean some result had started
depending on *what* a language is, which is `grounded-hypercalculi`'s question.

**None of the three is progress on the first seam.** `willOf`, `mediumOf`,
`bearerOf` and `languageOf` are connected by no axiom. The layer carries four
assumed maps and closes none of them.

## What the translation found

Six things worth recording, none of which is a defect the sources concealed.
The fifth is a defect they stated openly. (This said four until 2026-09-23, and
five until later that day.)

**L2 and L0 share no axiom whatsoever.** `d-self-sourcing-is-immanence` — the
correspondence on which `L2_will.hm` discharges its `GC-2` — is an argument about
what two results *mean*, and the two modules share no vocabulary. It is recorded
as `NOT_REPRODUCED_HERE`. This does not show the source's discharge is wrong; it
shows the mechanization does not reach it.

**The L1 class is wider than its language-bound route.** `d-entity-via-tom-is-linguistic`
binds the theory-of-mind route to language, and `EntityModels.theClassIsNotLanguageBound`
exhibits a model of all four axioms containing an entity that is not linguistic.
So the axioms **admit** a non-linguistic entity — which is not the same as showing
one exists. Whether anything real answers to that structure is the separate
problem the source names and leaves open, and no finite structure can settle it.

**The second declaration reaches L1's own open problem from the other side.**
`willRepresentationOf x` is typed to return a `Seam.Will`, and its type says
nothing about whose will that is. `dEntityHasAWillRepresentation` therefore
produces the will that *represents* an entity, not the will the entity *bears*,
and no term in the translation connects them. That is exactly `GC-5`'s question
— whether a representable decider is subjectifiable or merely describable as if
it were — arriving through the will rather than through the first perspective.
Typing it made the gap visible in a way the prose did not: the two obligations
unify, and neither gets smaller. It is recorded as `GC-8`.

A `def` rather than a `theorem`, because a `Will` is data and not a proof. The
kernel's dependency report treats the two identically, so the crossing is priced
by the same machinery as everything else.

**L3's results show L1's axioms inside them, and that is the whole payoff of the
reordering.** `dCointeractedEntityDecides` reports `Entity.axEntityClass` and
`dCointeractedEntityIsWillRepresentable` reports
`Entity.axEntityIsWillRepresentable`. Under the ordering that held before
2026-09-21 the entity class sat above the will layer and **no result anywhere
consumed it** — a layer is only load-bearing if something rests on it, and
nothing did. Exactly two of eighteen results rest on it now, the audit fails if
that count changes, and a reader does not have to take the layering on trust.

**L0 has a model on one realm, and in it the archetype creates itself.**
`OneRealm.oneRealmIsTheOnlyOne` shows it is the only model of the four axioms on
one realm, and `oneRealmArchetypeCreatesItself` that its archetype is `create`
of itself. `L0_creation.hm` and the docstring of `orbitFirst`, among other
places, had said the archetype is not `create y` for any `y`. That holds in
`minimal`, `separating` and `orbit`, and it follows once `other` is read as
nonidentity (`nonidentityKeepsTheArchetypeUncreated`), which is L2's close and
not an L0 axiom. No proof used the sentence, so no dependency moved, and each
place that said it carries a dated correction. The model also forces `other` to
be reflexive (`oneRealmOtherIsNotNonidentity`), where
`Countermodels.reflexiveOther` only chooses it, and it shows three questions at
the archetype to be independent of the axioms: whether the archetype is created,
whether it is `other` than itself, and one-step return (`createdIsUndecided`,
`otherAtTheArchetypeIsUndecided`, `oneStepReturnIsUndecided`). (Noted
2026-09-23. "The axioms" in this paragraph are the four creation axioms. L0
declared a fifth later that day, and the next paragraph extends the result to
all five.)

**With operations and values, the one-element model is still the only one.**
L0 now declares `Operation`, `Value`, the constant `opCreate`, the opaque
predicates `normCreatesOperation` and `normCreatesValue`, and a fifth axiom:
the archetype creates every operation, and it creates every value. Of the
thirty-two structures on one realm, one value and one operation, exactly one
satisfies all five axioms (`OperationModels.oneElementIsTheOnlyOne`). In it the
archetype creates itself, by `create`, and creates `create`, by
`createsOperation` (`everyOneElementModelCreatesItselfAndCreate`). The two
halves have different sources (`theTwoHalvesComeApart`). The fifth axiom gives
the second in every model of the five (`archetypeCreatesCreateInEveryModel`),
and only the one realm gives the first: on `minimal` the archetype creates
`create` and nothing creates the archetype. Neither "only the archetype
creates" nor "every realm creates" follows, and the realms of a model of the
four creation axioms with a second realm decide neither
(`realmsDecideNeither`); on one realm both are forced (`oneRealmForcesBoth`).
Every model of the four extends to one of all five with its realms unchanged
(`withOperationsIsL0Model`), so no earlier result had to be restated
(`transfer`). The five axioms are independent (`fiveAxiomsAreIndependent`), and
so are the two halves of the fifth (`theHalvesOfTheFifthAreIndependent`), which
are stated apart because under one pair of quantifiers they would say nothing
where there is no value (`whyTheHalvesAreStatedApart`). (Until Tyler corrected
the fifth axiom later on 2026-09-23, this paragraph described `normHolds`,
`normCreates` and an axiom that some value the archetype holds creates some
operation. The second half was then a value the archetype holds creating
`create`, forced by one operation
(`createIsCreatedWhenItIsTheOnlyOperation`) and undecided by the realms
(`realmsDoNotDecide`); the archetype itself creating `create` could not be
stated. Both theorems went with that reading.)

## Vocabulary guards

Two checks run over all 638 declaration names (583 before the later structural
modules; 385 until 2026-09-23, a figure
`VALIDATION.md` had already superseded with 508 and then 512; `OneRealm` added
thirty-six names that day, the operations-and-values declaration thirty-two
more, and the correction of the fifth axiom a net three more, where this said
580),
mirroring what `tests/test_will.py`, `tests/test_entity.py` and
`tests/test_consciousness.py` apply to the Python package:

- No evaluative primitive: `good`, `ought`, `prefer`, `value`, `harm`, `choose`.
  `nd-good-from-immanence` refuses to read an evaluative conclusion off a
  structural relation, `nd-entity-is-evaluative` refuses to read one off a first
  perspective, and `nd-mind-is-evaluative` refuses to read one off a mind.
  (Noted 2026-09-23. The check admits nine names that a source declares, each
  by exact match. Five are L4's, admitted since L4 landed. Four are L0's
  since that day: `Value`, `normCreatesValue`,
  `axArchetypeCreatesOperationsAndValues`, and the same axiom in decidable
  form. Each must match a declaration and appear in `L0_creation.hm` or
  `L4_consent.hm` in kebab case, so a name this translation invents still
  fails. What the check protects is stated about dependencies: one derive rests
  on the fifth L0 axiom, that the archetype creates `create`, which evaluates
  nothing, and no L4 evaluative result rests on any L0 axiom. This said eight
  names, three of them L0's, with `axArchetypeValuesCreateOperations` among
  them and no derive resting on the fifth axiom, until Tyler corrected it later
  that day.)
- No borrowed electrical term: `induct`, `ohm`, `henry`, `farad`, `volt`,
  `capacit`, `resist`. The electrical reading of the six-component will tensor
  lives in
  `metamathethicology.will_electrophysics`, and a borrowing hides in names long
  after it has been removed from imports.

Both are blunt substring checks over names, comments stripped first so that prose
*discussing* a banned word is not mistaken for code using it. Two theorems have
been renamed for it: `theAxiomsDoNotChooseBetweenTheReadings` became
`theAxiomsDoNotSettleTheReading`, and at L3
`theAxiomsDoNotChooseWhereABridgeLands` became
`theAxiomsDoNotSettleWhereABridgeLands`. Both times the rename was the right
response; weakening the guard would not have been. The second is the more telling
one: the banned word turned up in a name for a theorem whose whole content is
that the axioms **decline** to rank two structures.
