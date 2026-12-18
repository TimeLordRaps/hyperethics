/-
Hyperethics.InformedConsent

Informed consent over time, and wanting apart from consenting.

Section I asks what an informed-consent requirement forces about rescission
when knowledge grows by a cascade. L4 states `ax-rescission-is-never-covered`
as an axiom: no provision covers the capacity to rescind. This module does not
use that axiom. It asks how much of it follows from two things already in the
library: the knowledge model of `Hyperethics.KnowledgeCascade`, and a reading
of informed consent as binding only while the basis is not known to be false.

The answer, proved below, comes in two halves.

  * A knowledge-blind regime, one whose coverage of rescission does not depend
    on what the consenting mind later learns, satisfies informed binding
    exactly when it never covers rescission. That is L4's axiom, reached from
    informed consent and the cascade rather than assumed.
    (`blindBindingIsNeverCovered`)
  * Without knowledge-blindness the axiom does not follow. A regime that covers
    rescission until the basis is learned false, and only then excludes it,
    also satisfies informed binding. (`informationAloneLeavesCoverageOpen`)

So what informed consent buys is narrower than L4 states: rescission must be
open once the basis is known false. L4's "never" is that plus knowledge-blind
coverage, which is how `coverageOf : Provision → Capacity → Coverage` is
typed. Both halves rest on one fact that is not a matter of logic: a mind can
consent informed and later learn by a cascade that the basis was false, while
every view stays admissible and consistent. The witness in this module
establishes it. (`informedConsentCanBeOverturned`)

Section II models three USER-DECLARED statements (Tyler Roost, 2026-12-13):
"an agent can want something but not consent to it, this is based on the will
matrix"; "consent has different forms parallel to the will matrix, and true
consent is informed and fully willful"; and "or within allowance of partial
will components if invariance will is willful of that distinction." The will
matrix is the will space of `Hyperethics.L2Will`, time × relation × invariance.

  * A form of consent is a point of that same space, and every point is a form
    some true consent can take. (`everyFormCanBeTrue`)
  * True consent is a given form, informed, backed by a will that meets the
    form on every axis, or falls short only on axes the invariance will allows.
    The invariance axis itself can never be the shortfall.
    (`trueConsentIff`, `invarianceGapIsNeverAllowed`)
  * Wanting comes apart from true consent three ways: no form given
    (`wantingWithoutConsenting`), a shortfall on one axis with no allowance
    (`shortfallWithoutAllowanceIsNotTrueConsent`), and a deception the agent
    never agreed to (`wantOutlastsConsentInFifthCase`, Section III).

Section III follows a consent through the basis being learned false, on further
USER-DECLARED points (2026-12-13, quoted in full where they are modelled):
continuity through an honest misunderstanding; deception withdrawing consent
"from the beginning of the thing being consented to"; consent on a refuted
basis being "uninformed consent", so "There was no consent retroactively";
rejecting a correction repainting the past ("Consent retrogrades"); counterfactual acceptance
as "would you accept to this had you known the truth of consent ahead of time";
and hyper-consent to "the
system of consent as defined by the authority of the system enabled to enforce
it", an authority being a rigid system of rules or a fluid agent. Regret is
left out: "I think we can remove regret, I dont think regret is something we
can base laws on down the line." Section II's
`Agent.TrueConsent` is used unchanged, with "informed" read as "the basis
stands as judged from a later step".

  * The right to withdraw is open at every step and ends consent from the step
    it is made. (`withdrawalEndsConsent`, `withdrawalIsAlwaysOpen`)
  * Consent on a refuted basis was uninformed: once an honest misunderstanding
    is learned, no earlier step was consented. From the correction on, a
    consent whose correction is accepted holds, so as it stood at each step it
    never lapses. A later rejection repaints every step as unconsented, for
    good under a cascade. (`uninformedStepsWereNeverConsented`,
    `honestConsentHoldsFromTheCorrection`, `debasementWithContinuity`,
    `rejectionRetrogrades`, `repaintingIsPermanent`)
  * A deception the agent would not have accepted knowing the truth voids the
    consent back to its start once learned, and stays voiding.
    (`deceptionVoidsFromTheStart`, `deceptionStaysVoiding`,
    `deceptionReachesBackToTheStart`)
  * Counterfactual acceptance, the will having backed the kind of manipulation had it known
    the truth, answers for every step, the start included. It needs the
    invariance will to meet the game's form, covers only its own kinds, can be
    left going forward, and never covers manipulation aimed at itself.
    (`acceptanceAnswersForThePast`, `acceptanceNeedsTheInvarianceWill`,
    `manipulationOfAnotherKindVoids`, `theGameCanStillBeLeft`,
    `manipulationAgainstAcceptanceVoids`)
  * Hyper-consent is the will backing the system of an enabled authority.
    Nothing binds without it, and a system can bind what is not consented. A
    system of rules enforces what was accepted; an agent does so when
    rational, and enforces exactly consent when also all knowing and
    benevolent; benevolence alone does not stop an agent departing.
    (`bindingNeedsHyperConsent`, `enforcedNeedNotBeTrueConsent`,
    `rulesEnforceWhatWasAccepted`, `rationalAgentEnforcesWhatWasAccepted`,
    `allKnowingBenevolentRationalAgentMatchesTheRules`,
    `benevolenceWithoutRationalityDeparts`)
  * Permission takes two dates: the step it is about and the step it is judged
    from. Before the basis is refuted the judgment does not depend on the
    second date. After it, under a cascade, a later judgment only takes
    permissions away, and anything permitted in retrospect was permitted at
    the time: permission is withdrawn retroactively, never granted
    retroactively. A learned manipulation settles the judgment for good; an
    honest misunderstanding does not, since a later rejection can still narrow
    it. (`judgmentIsSettledWhileUnrefuted`, `laterJudgmentOnlyNarrowsPermission`,
    `laterPermissionWasPermissionThen`, `honestPermissionIsExact`,
    `manipulatedPermissionIsExact`, `manipulatedJudgmentIsSettledOnceLearned`,
    `permissionIsWithdrawnRetroactively`)

Section IV models the consent object, obligation, membership and the creation
of agents, on USER-DECLARED points of 2026-12-17 and 2026-12-18 quoted at
`ConsentWorld`. Dec 13's meta-consent is renamed counterfactual acceptance, and
meta-consent now means being in the system.

  * A consent counts only for a holder that exists and whose will is its own.
    A will another agent sets holds none, for any kind of agent, and a report
    of someone's consent changes nothing about it.
    (`consentNeedsAPresentHolder`, `aSetWillHoldsNoConsent`,
    `reportsChangeNoConsent`)
  * Lack of consent bars the act; consent never makes an act owed. Only an
    undertaking does, and the holder's consent to inaction releases it.
    (`withoutConsentTheActIsBarred`, `mustDoIgnoresConsent`,
    `withoutAnUndertakingNothingIsOwed`, `releaseEndsTheUndertaking`)
  * The holder judges a crossing; disrespect is a crossing by a will set
    against the consent, so an honest misunderstanding is none.
    (`disrespectIsACrossing`, `honestCrossingIsNotDisrespect`)
  * Meta-consent is membership: the default for whoever exists, and all or
    nothing once withdrawn. (`membershipIsTheDefault`,
    `withdrawnAgentsAreOutsideTheSystem`)
  * No agent consents to its own creation, so a creation judged by the
    created at once is barred for every agent alike; every act reaching an
    agent whose will another sets crosses it; people absent when an act is
    done judge it when it reaches them. (`noAgentConsentsToItsOwnCreation`,
    `creationReachingTheCreatedIsForbidden`, `actsOnASetWillCrossIt`,
    `futurePeopleJudgeWhenReached`)
  * An act reaching everyone who ever exists is barred once one of them never
    consents, and that bar needs its premise about which acts reach whom: two
    worlds alike in everything else disagree on it.
    (`reachingEveryoneNeedsEveryone`, `reachRuleIsNeeded`)

This sharpens Section I. "Rescission must be open once the basis is known
false" is now read as the right to withdraw, which stays open throughout.

Where the source leaves the meaning open, the docstrings mark Claude's reading
as MODELLING and his to change: "fully willful" as meeting the form on all
three axes, and "invariance will is willful of that distinction" as the will
meeting the form on invariance while the agent's invariance will allows each
other axis it falls short on. In Section III the cause of a false basis,
judging consent from a later step, counterfactual acceptance, permission read as consent, and what makes an agent authority all knowing, benevolent or
rational are marked the same way, and so in Section IV are the holder's will
being its own, which acts reach whom, undertakings and releases, and what sets a
will against a consent.

THIS MODULE DECLARES NO AXIOM. Every result is reported as `informed_consent`
in `Audit.lean`, and `audit.py` requires each to rest on Lean's own logical
axioms and nothing of hyperethics.
-/
import Hyperethics.KnowledgeCascade

namespace Hyperethics
namespace InformedConsent

open KnowledgeCascade

-- ===========================================================================
-- Section I: CONSENT, KNOWLEDGE AND WITHDRAWAL
-- ===========================================================================

/-- A consent over time: the claim space, the claim consent was based on, and
the consenting mind at each step after consent. Step 0 is the moment of
consent.

MODELLING: one basis claim. A consent resting on several claims is several
histories, one per claim. -/
structure History (C : Type) where
  space : ClaimSpace C
  basis : C
  mind : Nat → Mind C

variable {C : Type}

/-- Every view at every step is admissible and consistent: the discipline of
`Hyperethics.KnowledgeCascade`, held throughout. -/
def History.Wellformed (h : History C) : Prop :=
  ∀ n ch, ((h.mind n).view ch).Admissible h.space ∧
    ((h.mind n).view ch).Consistent h.space.neg

/-- At step `n` the mind does not know the basis is false. -/
def History.InformedAt (h : History C) (n : Nat) : Prop :=
  ¬ (h.mind n).Knows h.space (h.space.neg h.basis)

/-- MODELLING: informed consent means consent given while the basis is not
known to be false. A stronger reading (the basis known true) would only make
the witness below easier to build. -/
def History.InformedAtConsent (h : History C) : Prop :=
  h.InformedAt 0

/-- At step `n` the mind knows the basis is false. -/
def History.LearnsBasisFalse (h : History C) (n : Nat) : Prop :=
  (h.mind n).Knows h.space (h.space.neg h.basis)

/-- What the mind knows at each step is what a cascade from `K` along `E` has
reached by that step. -/
def History.KnowledgeFrom (h : History C) (E : C → C → Prop) (K : C → Prop) :
    Prop :=
  ∀ n c, (h.mind n).Knows h.space c ↔ cascade E K n c

/-- A mind that never changes never learns the basis false after an informed
consent. Overturning needs the mind to move. -/
theorem staticMindNeverLearns (h : History C) (hstatic : ∀ n, h.mind n = h.mind 0)
    (hi : h.InformedAtConsent) : ∀ n, ¬ h.LearnsBasisFalse n := by
  intro n hl
  unfold History.LearnsBasisFalse at hl
  rw [hstatic n] at hl
  exact hi hl

/-- Under a cascade, a learned defect stays learned: the cascade only adds. -/
theorem learnedDefectPersists {E : C → C → Prop} {K : C → Prop} (h : History C)
    (hk : h.KnowledgeFrom E K) {n m : Nat} (hnm : n ≤ m)
    (hl : h.LearnsBasisFalse n) : h.LearnsBasisFalse m :=
  (hk m _).2 (cascadeMonotoneInSteps hnm _ ((hk n _).1 hl))

/-- Under a cascade, learning the basis false after an informed consent needs
at least one link: the defect is inferred from something reached, never part
of the seed. -/
theorem learningNeedsALink {E : C → C → Prop} {K : C → Prop} (h : History C)
    (hk : h.KnowledgeFrom E K) (hi : h.InformedAtConsent) {n : Nat}
    (hl : h.LearnsBasisFalse n) :
    ∃ a, Reach E K a ∧ E a (h.space.neg h.basis) := by
  have hr := cascadeSound n _ ((hk n _).1 hl)
  obtain ⟨d, hd, hr⟩ : ∃ d, d = h.space.neg h.basis ∧ Reach E K d := ⟨_, rfl, hr⟩
  cases hr with
  | seed hs =>
    subst hd
    exact absurd ((hk 0 _).2 hs) hi
  | link ha he =>
    subst hd
    exact ⟨_, ha, he⟩

/-- A mind that has learned the basis false and still believes it is in the
fifth case, so with consistent channels the knowing and the believing sit in
different channels. -/
theorem believingAfterLearningSplitsChannels (h : History C) (hw : h.Wellformed)
    {n : Nat} (hl : h.LearnsBasisFalse n) (hb : (h.mind n).Believes h.basis) :
    ∃ k b, k ≠ b ∧ ((h.mind n).view k).Knows h.space (h.space.neg h.basis) ∧
      ((h.mind n).view b).held h.basis = true :=
  fifthCaseSplitsChannels h.space (h.mind n) (fun ch => (hw n ch).2) h.basis ⟨hl, hb⟩

-- ---------------------------------------------------------------------------
-- The witness: an informed consent that a cascade overturns.
-- ---------------------------------------------------------------------------

/-- Four claims: the basis of the consent, its negation, a piece of evidence,
and the evidence's negation. -/
inductive WitnessClaim where
  | basis
  | notBasis
  | evidence
  | noEvidence
deriving DecidableEq, Repr

/-- Each claim's negation. -/
def WitnessClaim.neg : WitnessClaim → WitnessClaim
  | .basis => .notBasis
  | .notBasis => .basis
  | .evidence => .noEvidence
  | .noEvidence => .evidence

/-- MODELLING: knowledge is factive, so a witness in which the basis comes to
be KNOWN false must make it false. -/
def witnessSpace : ClaimSpace WitnessClaim where
  neg := WitnessClaim.neg
  truth
    | .basis => false
    | .notBasis => true
    | .evidence => true
    | .noEvidence => false
  truthNeg := by intro c; cases c <;> rfl

/-- The cascade's one link: from the evidence to the basis being false. -/
def witnessLink (a b : WitnessClaim) : Prop :=
  a = .evidence ∧ b = .notBasis

/-- What is known at consent: the evidence, and nothing it leads to yet. -/
def witnessSeed (c : WitnessClaim) : Prop :=
  c = .evidence

/-- The reasoning channel at consent: it holds and sees the evidence. -/
def reasoningAtConsent : View WitnessClaim :=
  ⟨fun c => c == .evidence, fun c => c == .evidence⟩

/-- The reasoning channel after consent: it has followed the link. -/
def reasoningAfterConsent : View WitnessClaim :=
  ⟨fun c => c == .evidence || c == .notBasis, fun c => c == .evidence || c == .notBasis⟩

/-- The reasoning channel at each step. -/
def reasoningAt : Nat → View WitnessClaim
  | 0 => reasoningAtConsent
  | _ + 1 => reasoningAfterConsent

/-- The experience channel: it holds the basis throughout and sees nothing. -/
def experienceView : View WitnessClaim :=
  ⟨fun c => c == .basis, fun _ => false⟩

/-- The witness mind: experience is `experienceView`, reasoning is
`reasoningAt`. -/
def witnessMind (n : Nat) : Mind WitnessClaim where
  view
    | .experience => experienceView
    | .reasoning => reasoningAt n

/-- The witness consent. -/
def witnessHistory : History WitnessClaim :=
  ⟨witnessSpace, .basis, witnessMind⟩

/-- Every view of the witness, at every step, is admissible and consistent. -/
theorem witnessWellformed : witnessHistory.Wellformed := by
  intro n ch
  cases n <;> cases ch
  all_goals
    first
    | show experienceView.Admissible witnessSpace ∧ experienceView.Consistent WitnessClaim.neg
    | show reasoningAtConsent.Admissible witnessSpace ∧
        reasoningAtConsent.Consistent WitnessClaim.neg
    | show reasoningAfterConsent.Admissible witnessSpace ∧
        reasoningAfterConsent.Consistent WitnessClaim.neg
    refine ⟨fun c => ?_, fun c => ?_⟩ <;> cases c <;> (try unfold Stance.Admissible) <;> decide

/-- The experience channel never knows anything: it sees nothing. -/
theorem witnessExperienceKnowsNothing (n : Nat) (c : WitnessClaim) :
    ¬ ((witnessMind n).view .experience).Knows witnessSpace c := by
  show ¬ experienceView.Knows witnessSpace c
  unfold View.Knows
  cases c <;> decide

/-- At consent the mind knows the evidence and nothing else. -/
theorem witnessKnowsAtConsent (c : WitnessClaim) :
    (witnessMind 0).Knows witnessSpace c ↔ c = .evidence := by
  constructor
  · rintro ⟨ch, hk⟩
    cases ch
    · exact absurd hk (witnessExperienceKnowsNothing 0 c)
    · revert hk
      show reasoningAtConsent.Knows witnessSpace c → c = .evidence
      unfold View.Knows; cases c <;> decide
  · rintro rfl
    exact ⟨.reasoning, by show reasoningAtConsent.Knows witnessSpace .evidence; unfold View.Knows; decide⟩

/-- After consent the mind knows the evidence and that the basis is false. -/
theorem witnessKnowsAfterConsent (n : Nat) (c : WitnessClaim) :
    (witnessMind (n + 1)).Knows witnessSpace c ↔ c = .evidence ∨ c = .notBasis := by
  constructor
  · rintro ⟨ch, hk⟩
    cases ch
    · exact absurd hk (witnessExperienceKnowsNothing (n + 1) c)
    · revert hk
      show reasoningAfterConsent.Knows witnessSpace c → c = .evidence ∨ c = .notBasis
      unfold View.Knows; cases c <;> decide
  · rintro (rfl | rfl)
    · exact ⟨.reasoning, by
        show reasoningAfterConsent.Knows witnessSpace .evidence; unfold View.Knows; decide⟩
    · exact ⟨.reasoning, by
        show reasoningAfterConsent.Knows witnessSpace .notBasis; unfold View.Knows; decide⟩

/-- The witness cascade after one or more steps has reached the evidence and the
basis being false. -/
theorem witnessCascadeAfterConsent :
    ∀ n c, cascade witnessLink witnessSeed (n + 1) c ↔ c = .evidence ∨ c = .notBasis
  | 0, c => by
    constructor
    · rintro (h | ⟨a, _, _, hc⟩)
      · exact Or.inl h
      · exact Or.inr hc
    · rintro (h | h)
      · exact Or.inl h
      · exact Or.inr ⟨.evidence, rfl, rfl, h⟩
  | n + 1, c => by
    have ih := witnessCascadeAfterConsent n
    constructor
    · rintro (h | ⟨a, _, _, hc⟩)
      · exact (ih c).1 h
      · exact Or.inr hc
    · intro h
      exact Or.inl ((ih c).2 h)

/-- The witness mind knows exactly what the cascade has reached, at every
step. -/
theorem witnessFollowsCascade :
    witnessHistory.KnowledgeFrom witnessLink witnessSeed := by
  intro n c
  cases n with
  | zero => exact witnessKnowsAtConsent c
  | succ n => exact (witnessKnowsAfterConsent n c).trans (witnessCascadeAfterConsent n c).symm

/-- The witness consent is informed. -/
theorem witnessInformedAtConsent : witnessHistory.InformedAtConsent := by
  intro hk
  have h := (witnessKnowsAtConsent _).1 hk
  exact absurd h (by decide)

/-- One step after consent, the witness mind knows the basis is false. -/
theorem witnessLearnsAtOne : witnessHistory.LearnsBasisFalse 1 :=
  (witnessKnowsAfterConsent 0 _).2 (Or.inr rfl)

/-- The fact Section I rests on: an informed consent can be overturned by a
cascade, with every view admissible and consistent at every step. -/
theorem informedConsentCanBeOverturned :
    ∃ (C : Type) (h : History C) (E : C → C → Prop) (K : C → Prop),
      h.Wellformed ∧ h.KnowledgeFrom E K ∧ h.InformedAtConsent ∧ h.LearnsBasisFalse 1 :=
  ⟨WitnessClaim, witnessHistory, witnessLink, witnessSeed, witnessWellformed,
    witnessFollowsCascade, witnessInformedAtConsent, witnessLearnsAtOne⟩

/-- In the witness the mind keeps believing the basis after learning it false:
the overturned consent is a fifth-case mind. -/
theorem witnessKeepsBelievingAfterLearning :
    KnowsFalseBelievesAnyway witnessSpace (witnessMind 1) .basis :=
  ⟨witnessLearnsAtOne, ⟨.experience, rfl⟩⟩

-- ---------------------------------------------------------------------------
-- Regimes: what informed consent forces about covering rescission.
-- ---------------------------------------------------------------------------

/-- How a consent regime treats the capacity to rescind: for each provision,
and for whether the basis is known false, whether rescission is covered (waived
in advance) or not.

MODELLING: coverage is two-valued and depends on nothing but the provision and
that one bit. L4's `coverageOf` takes a provision and a capacity and nothing
else, which is the knowledge-blind case below. -/
structure Regime (P : Type) where
  covers : P → Bool → Bool

variable {P : Type}

/-- Informed binding: whenever an informed consent is overturned by what the
mind comes to know, rescission is not covered. Quantified over every
well-formed history, so the regime cannot inspect the case. -/
def Regime.InformedBinding (R : Regime P) : Prop :=
  ∀ (p : P) (C : Type) (h : History C) (n : Nat),
    h.Wellformed → h.InformedAtConsent → h.LearnsBasisFalse n → R.covers p true = false

/-- Coverage that ignores what the mind knows. -/
def Regime.KnowledgeBlind (R : Regime P) : Prop :=
  ∀ p k, R.covers p k = R.covers p false

/-- Informed binding holds exactly when rescission is open once the basis is
known false. The forward direction is where the witness does the work: without
an overturnable informed consent the condition would hold vacuously. -/
theorem informedBindingIff (R : Regime P) :
    R.InformedBinding ↔ ∀ p, R.covers p true = false := by
  constructor
  · intro hb p
    exact hb p WitnessClaim witnessHistory 1 witnessWellformed
      witnessInformedAtConsent witnessLearnsAtOne
  · intro h p _ _ _ _ _ _
    exact h p

/-- L4's axiom from informed consent: a knowledge-blind regime satisfies
informed binding exactly when it never covers rescission, whatever is known. -/
theorem blindBindingIsNeverCovered (R : Regime P) (hblind : R.KnowledgeBlind) :
    R.InformedBinding ↔ ∀ p k, R.covers p k = false := by
  rw [informedBindingIff]
  constructor
  · intro h p k
    rw [hblind p k, ← hblind p true]
    exact h p
  · intro h p
    exact h p true

/-- Without knowledge-blindness, informed consent leaves coverage open: the
regime that covers rescission until the basis is known false satisfies informed
binding and still covers rescission while nothing is learned. -/
theorem informationAloneLeavesCoverageOpen (p : P) :
    ∃ R : Regime P, R.InformedBinding ∧ R.covers p false = true :=
  ⟨⟨fun _ k => !k⟩, (informedBindingIff _).2 (fun _ => rfl), rfl⟩

-- ===========================================================================
-- Section II: CONSENT FORMS, TRUE CONSENT, AND WANTING
-- ===========================================================================

/-- USER-DECLARED (Tyler Roost, 2026-12-13): "consent has different forms
parallel to the will matrix."

MODELLING: a form of consent is a point of the will space itself, so a form
has a time position (consent to something past, present or future), a relation
(ephemeral, indefinite or periodic, with qualities) and an invariance (consent
that holds steady or varies). -/
abbrev ConsentForm (Q : Type) := Will.Point Q

/-- An agent toward provisions: the wills it holds toward each (points of the
will space, `Hyperethics.L2Will`), the forms of consent it gives, and which
axes its invariance will allows to go unwilled.

MODELLING, Claude's reading (Tyler's to change): `allowsGap p ax` says the
agent's invariance will is willful of a distinction on axis `ax`, that is, it
allows a consent to `p` whose form the will does not meet on that axis. -/
structure Agent (P Q : Type) where
  wills : P → Will.Point Q → Prop
  gives : P → ConsentForm Q → Prop
  allowsGap : P → Will.Axis → Prop

variable {Q : Type}

/-- To want a provision is to hold some will toward it, at any point of the
will space. -/
def Agent.Wants (a : Agent P Q) (p : P) : Prop :=
  ∃ w, a.wills p w

/-- The agent gives some form of consent to the provision. -/
def Agent.Gives (a : Agent P Q) (p : P) : Prop :=
  ∃ f, a.gives p f

/-- A will meets a form on one axis: they sit at the same position there. -/
def WillfulOn : Will.Axis → Will.Point Q → ConsentForm Q → Prop
  | .time, w, f => w.time = f.time
  | .relation, w, f => w.relation = f.relation
  | .invariance, w, f => w.invariance = f.invariance

/-- MODELLING, Claude's reading of "fully willful" (Tyler's to change): the
will meets the form on every axis of the will matrix. -/
def FullyWillful (w : Will.Point Q) (f : ConsentForm Q) : Prop :=
  ∀ ax, WillfulOn ax w f

/-- USER-DECLARED: "or within allowance of partial will components if invariance
will is willful of that distinction."

MODELLING, Claude's reading (Tyler's to change): the will meets the form on the
invariance axis, so the invariance component is itself present, and every axis
where the will falls short of the form is one the agent's invariance will
allows. -/
def PartiallyWillfulAllowed (a : Agent P Q) (p : P) (w : Will.Point Q)
    (f : ConsentForm Q) : Prop :=
  WillfulOn .invariance w f ∧ ∀ ax, ¬ WillfulOn ax w f → a.allowsGap p ax

/-- USER-DECLARED: "true consent is informed and fully willful", or informed
with partial will components where the invariance will is willful of the
distinction. A given form of consent, informed, backed by a will that either
meets it on every axis or falls short only where the invariance will allows. -/
def Agent.TrueConsent (a : Agent P Q) (informed : P → Prop) (p : P) : Prop :=
  informed p ∧ ∃ f, a.gives p f ∧ ∃ w, a.wills p w ∧
    (FullyWillful w f ∨ PartiallyWillfulAllowed a p w f)

/-- Fully willful means the will sits at the very point of the form. -/
theorem fullyWillfulIsTheSamePoint (w : Will.Point Q) (f : ConsentForm Q) :
    FullyWillful w f ↔ w = f := by
  constructor
  · intro h
    obtain ⟨t, r, i⟩ := w
    obtain ⟨t', r', i'⟩ := f
    have h1 : t = t' := h .time
    have h2 : r = r' := h .relation
    have h3 : i = i' := h .invariance
    subst h1; subst h2; subst h3
    rfl
  · rintro rfl ax
    cases ax <;> rfl

/-- A fully willful will needs no allowance, so the two branches of true consent
agree wherever the first applies: true consent is exactly a given, informed
form whose will meets it on invariance and falls short only where allowed. -/
theorem trueConsentIff (a : Agent P Q) (informed : P → Prop) (p : P) :
    a.TrueConsent informed p ↔
      informed p ∧ ∃ f, a.gives p f ∧ ∃ w, a.wills p w ∧ PartiallyWillfulAllowed a p w f := by
  constructor
  · rintro ⟨hi, f, hf, w, hw, hfull | hpart⟩
    · exact ⟨hi, f, hf, w, hw, hfull .invariance, fun ax hn => absurd (hfull ax) hn⟩
    · exact ⟨hi, f, hf, w, hw, hpart⟩
  · rintro ⟨hi, f, hf, w, hw, hpart⟩
    exact ⟨hi, f, hf, w, hw, Or.inr hpart⟩

/-- True consent is a way of wanting. -/
theorem trueConsentIsAWant (a : Agent P Q) (informed : P → Prop) (p : P)
    (h : a.TrueConsent informed p) : a.Wants p :=
  let ⟨_, _, _, w, hw, _⟩ := h
  ⟨w, hw⟩

/-- True consent is given consent. -/
theorem trueConsentIsGiven (a : Agent P Q) (informed : P → Prop) (p : P)
    (h : a.TrueConsent informed p) : a.Gives p :=
  let ⟨_, f, hf, _⟩ := h
  ⟨f, hf⟩

/-- The invariance axis can never be the missing piece: if every will toward
the provision differs from every given form on invariance, no allowance makes
the consent true. -/
theorem invarianceGapIsNeverAllowed (a : Agent P Q) (informed : P → Prop) (p : P)
    (hgap : ∀ w f, a.wills p w → a.gives p f → ¬ WillfulOn .invariance w f) :
    ¬ a.TrueConsent informed p := by
  rintro ⟨_, f, hf, w, hw, hfull | ⟨hinv, _⟩⟩
  · exact hgap w f hw hf (hfull .invariance)
  · exact hgap w f hw hf hinv

/-- Every point of the will space is a form some true consent can take: the
forms run parallel to the whole matrix. -/
theorem everyFormCanBeTrue (p : P) (f : ConsentForm Q) :
    let a : Agent P Q := ⟨fun _ w => w = f, fun _ g => g = f, fun _ _ => False⟩
    a.TrueConsent (fun _ => True) p :=
  ⟨trivial, f, rfl, f, rfl, Or.inl ((fullyWillfulIsTheSamePoint f f).2 rfl)⟩

/-- Wanting without consenting: the agent wills the provision, fully informed,
and gives no form of consent. -/
theorem wantingWithoutConsenting (p : P) (w : Will.Point Q) :
    let a : Agent P Q := ⟨fun _ v => v = w, fun _ _ => False, fun _ _ => False⟩
    a.Wants p ∧ ¬ a.TrueConsent (fun _ => True) p := by
  refine ⟨⟨w, rfl⟩, ?_⟩
  rintro ⟨_, _, hf, _⟩
  exact hf

/-- Consent in form only: the agent gives a form of consent, informed, and holds
no will toward the provision. -/
theorem givenWithoutWillIsNotTrueConsent (p : P) (f : ConsentForm Q) :
    let a : Agent P Q := ⟨fun _ _ => False, fun _ g => g = f, fun _ _ => True⟩
    a.Gives p ∧ ¬ a.TrueConsent (fun _ => True) p := by
  refine ⟨⟨f, rfl⟩, ?_⟩
  rintro ⟨_, _, _, _, hw, _⟩
  exact hw

/-- A will at the present, ephemeral and invariant. -/
def basePoint (q : Q) : Will.Point Q :=
  ⟨.present, ⟨.ephemeral, q⟩, .invariant⟩

/-- A form that differs from `basePoint q` on one axis and agrees on the other
two. -/
def offBy (q : Q) : Will.Axis → ConsentForm Q
  | .time => ⟨.future, ⟨.ephemeral, q⟩, .invariant⟩
  | .relation => ⟨.present, ⟨.indefinite, q⟩, .invariant⟩
  | .invariance => ⟨.present, ⟨.ephemeral, q⟩, .«variable»⟩

/-- The form `offBy q ax` misses the base will on axis `ax` and nowhere else. -/
theorem offByMissesOneAxis (q : Q) (ax : Will.Axis) :
    ¬ WillfulOn ax (basePoint q) (offBy q ax) ∧
      ∀ ax', ax' ≠ ax → WillfulOn ax' (basePoint q) (offBy q ax) := by
  cases ax
  · refine ⟨fun h => ?_, fun ax' hne => ?_⟩
    · exact absurd (show Will.TimeAxis.present = Will.TimeAxis.future from h) (by decide)
    · cases ax' <;> first | rfl | exact absurd rfl hne
  · refine ⟨fun h => ?_, fun ax' hne => ?_⟩
    · exact absurd (show Will.Progression.ephemeral = Will.Progression.indefinite from
        congrArg Will.Relation.progression h) (by decide)
    · cases ax' <;> first | rfl | exact absurd rfl hne
  · refine ⟨fun h => ?_, fun ax' hne => ?_⟩
    · exact absurd (show Will.Invariance.invariant = Will.Invariance.«variable» from h)
        (by decide)
    · cases ax' <;> first | rfl | exact absurd rfl hne

/-- Wanting, giving a form of consent and being informed are not enough: a will
that falls short of the form on any one axis, with no allowance, is not true
consent, even though it meets the form on the other two. -/
theorem shortfallWithoutAllowanceIsNotTrueConsent (p : P) (q : Q) (ax : Will.Axis) :
    let a : Agent P Q := ⟨fun _ v => v = basePoint q, fun _ g => g = offBy q ax,
      fun _ _ => False⟩
    a.Wants p ∧ a.Gives p ∧ ¬ a.TrueConsent (fun _ => True) p := by
  refine ⟨⟨_, rfl⟩, ⟨_, rfl⟩, ?_⟩
  intro h
  obtain ⟨_, f, hf, w, hw, hpart⟩ := (trueConsentIff _ _ _).1 h
  have hf' : f = offBy q ax := hf
  have hw' : w = basePoint q := hw
  subst hf'; subst hw'
  exact hpart.2 ax (offByMissesOneAxis q ax).1

/-- With the invariance will allowing it, a shortfall on time or on relation is
true consent: the second branch of true consent at work. -/
theorem allowedShortfallIsTrueConsent (p : P) (q : Q) (ax : Will.Axis)
    (hax : ax ≠ .invariance) :
    let a : Agent P Q := ⟨fun _ v => v = basePoint q, fun _ g => g = offBy q ax,
      fun _ ax' => ax' = ax⟩
    a.TrueConsent (fun _ => True) p ∧ ¬ FullyWillful (basePoint q) (offBy q ax) := by
  have hmiss := offByMissesOneAxis q ax
  refine ⟨⟨trivial, _, rfl, _, rfl, Or.inr ⟨?_, fun ax' hn => ?_⟩⟩, fun hfull => hmiss.1 (hfull ax)⟩
  · exact hmiss.2 .invariance (fun h => hax h.symm)
  · show ax' = ax
    by_cases h : ax' = ax
    · exact h
    · exact absurd (hmiss.2 ax' h) hn

/-- A shortfall on invariance stays outside true consent whatever the agent
allows. -/
theorem invarianceShortfallIsNeverTrueConsent (p : P) (q : Q)
    (allows : P → Will.Axis → Prop) :
    let a : Agent P Q := ⟨fun _ v => v = basePoint q, fun _ g => g = offBy q .invariance,
      allows⟩
    ¬ a.TrueConsent (fun _ => True) p := by
  apply invarianceGapIsNeverAllowed
  intro w f hw hf
  have hw' : w = basePoint q := hw
  have hf' : f = offBy q .invariance := hf
  subst hw'; subst hf'
  exact (offByMissesOneAxis q .invariance).1

/-- A standing form: consent to the future, indefinite and invariant. -/
def standingForm (q : Q) : ConsentForm Q :=
  ⟨.future, ⟨.indefinite, q⟩, .invariant⟩

/-- The agent gives some form of consent and backs it with a will that meets it
on every axis, or falls short only where the invariance will allows: true
consent without the informedness condition. -/
def Agent.Backs (a : Agent P Q) (p : P) : Prop :=
  ∃ f, a.gives p f ∧ ∃ w, a.wills p w ∧
    (FullyWillful w f ∨ PartiallyWillfulAllowed a p w f)

/-- An agent that wills and gives the standing form and allows no gap. -/
def standingAgent (q : Q) : Agent P Q :=
  ⟨fun _ v => v = standingForm q, fun _ g => g = standingForm q, fun _ _ => False⟩

/-- The standing agent backs its consent to every provision. -/
theorem standingAgentBacks (q : Q) (p : P) : (standingAgent q : Agent P Q).Backs p :=
  ⟨_, rfl, _, rfl, Or.inl ((fullyWillfulIsTheSamePoint _ _).2 rfl)⟩

-- ===========================================================================
-- Section III: CONSENT THROUGH A DEBASEMENT, DECEPTION, COUNTERFACTUAL ACCEPTANCE
-- ===========================================================================

/-- How the basis came to be false.

USER-DECLARED (Tyler Roost, 2026-12-13): "Withdrawal is not necessarily
guaranteed by having the basis become learned to be false, ie maybe they are
okay with having been mistaken, maybe it isnt a deceptive lie, but instead just
a happenstance of misunderstanding and the true understanding is still
available for consent"; asked whether to "allow continuity through the
debasement", he chose continuity. And: "Deception / manipulation still seems
like a reason to revoke, but idk some people are into manipulation", answered
with counterfactual acceptance.

MODELLING, Claude's reading (Tyler's to change): the cause is given with the
history, not derived from it. `misunderstanding` is a false basis nobody
caused; `manipulation k` is a false basis the other party caused, by a
manipulation of kind `k`; `againstAcceptance` is manipulation aimed at the
counterfactual acceptance itself. What counts as "caused by the other party" is fixed by
which constructor a history carries, not by anything the mind knows. -/
inductive Cause (M : Type) where
  | misunderstanding
  | manipulation (kind : M)
  | againstAcceptance

/-- A consent followed through time: the history of what the mind knows, how
the basis came to be false, the consenting agent, and the agent's stance after
the debasement.

  * `endorsesCorrected p n`: at step `n` the agent's invariance will accepts
    the consent to `p` under the corrected understanding. USER-DECLARED: "for
    accepting a correction does not need to be permanent, like you might think
    longer and harder and it turns out you didnt really want to give your
    consent", and "Rejecting a correction does not void the past no, it just
    repaints the past as having had a lack of consent. Consent retrogrades."
    So it is indexed by step, and a rejection at any learned step up to the
    step of judgment repaints every step as unconsented.
  * `withdrawsAt p n`: the agent withdraws its consent to `p` at step `n`.
  * `game`, `gameWithdrawsAt`: the counterfactual acceptance. USER-DECLARED: "meta-consent
    is structurally would you accept to this had you known the truth of consent
    ahead of time". Renamed counterfactual acceptance on 2026-12-18, once
    meta-consent came to mean taking part in the system (Section IV); the test
    itself is unchanged. The game is the provision `p` played with manipulation of
    kind `k`, the pair `(p, k)`. MODELLING, Claude's reading (Tyler's to
    change): "would you accept this had you known the truth" is the agent's
    will toward the game backing it on the will matrix (`Agent.Backs`), the
    will that would have consented knowing the truth; Lean has no
    counterfactual worlds here, so the answer is given, not computed. A
    counterfactual acceptance that answers for a manipulation answers for every step before
    it was learned too, since those steps were consented knowing the game.
    Withdrawing from the game is prospective.

MODELLING, Claude's reading (Tyler's to change) throughout: consent at a step
is judged from a step, `HeldAsOf p t n`, using what the mind knows at `t`. -/
structure Course (C P Q M : Type) where
  history : History C
  cause : Cause M
  agent : Agent P Q
  endorsesCorrected : P → Nat → Prop
  withdrawsAt : P → Nat → Prop
  game : Agent (P × M) Q
  gameWithdrawsAt : P × M → Nat → Prop

variable {M : Type}

/-- The agent has withdrawn its consent to `p` by step `n`. -/
def Course.WithdrawnBy (c : Course C P Q M) (p : P) (n : Nat) : Prop :=
  ∃ m, m ≤ n ∧ c.withdrawsAt p m

/-- The agent would have accepted manipulation of kind `k` in `p` had it known
the truth: its will toward the game backs it. -/
def Course.WouldHaveAccepted (c : Course C P Q M) (p : P) (k : M) : Prop :=
  c.game.Backs (p, k)

/-- Once the basis is known false at step `t`, what makes step `n` a consented
step, by cause. An honest misunderstanding: step `n` was under the corrected
understanding, and the correction was accepted at every learned step up to `t`.
A manipulation: the agent would have accepted it knowing the truth, and had not
left the game by `n`. A manipulation aimed at the counterfactual acceptance: nothing. -/
def Course.Answers (c : Course C P Q M) (p : P) (t n : Nat) : Cause M → Prop
  | .misunderstanding => c.history.LearnsBasisFalse n ∧
      ∀ m, m ≤ t → c.history.LearnsBasisFalse m → c.endorsesCorrected p m
  | .manipulation k => c.WouldHaveAccepted p k ∧ ¬ ∃ m, m ≤ n ∧ c.gameWithdrawsAt (p, k) m
  | .againstAcceptance => False

/-- The basis of step `n` stands, judged from step `t`. USER-DECLARED: "If agent
possesses knowledge at t=0 and that knowledge is refuted at t=t0 then the
consent provided from t=0 to t0 was uninformed consent. There was no consent
retroactively." So while nothing is refuted at `t`, step `n` stands if it was
informed; once the basis is known false at `t`, step `n` stands only if its
cause answers for it. -/
def Course.StandsAsOf (c : Course C P Q M) (p : P) (t n : Nat) : Prop :=
  (¬ c.history.LearnsBasisFalse t ∧ c.history.InformedAt n) ∨
    (c.history.LearnsBasisFalse t ∧ c.Answers p t n c.cause)

/-- Whether there was true consent at step `n`, judged from step `t`: not
withdrawn, and true consent in the sense of Section II with "informed" read as
"the basis stands as of `t`". The will-matrix definition `Agent.TrueConsent` is
used unchanged. -/
def Course.HeldAsOf (c : Course C P Q M) (p : P) (t n : Nat) : Prop :=
  ¬ c.WithdrawnBy p n ∧ c.agent.TrueConsent (fun q => c.StandsAsOf q t n) p

/-- True consent at step `n`, as it stood at `n`. -/
def Course.TrueConsentAt (c : Course C P Q M) (p : P) (n : Nat) : Prop :=
  c.HeldAsOf p n n

/-- Withdrawal ends consent from the step it is made, judged from any step,
whatever is known and whatever answers for the consent. -/
theorem withdrawalEndsConsent (c : Course C P Q M) (p : P) {m n : Nat} (t : Nat)
    (hw : c.withdrawsAt p m) (hmn : m ≤ n) : ¬ c.HeldAsOf p t n :=
  fun h => h.1 ⟨m, hmn, hw⟩

/-- The right to withdraw is open at every step of every course: no cause, no
acceptance of a correction and no counterfactual acceptance closes it. -/
theorem withdrawalIsAlwaysOpen (c : Course C P Q M) (p : P) (t n : Nat) :
    ¬ ({ c with withdrawsAt := fun q m => q = p ∧ m = n } : Course C P Q M).HeldAsOf p t n :=
  withdrawalEndsConsent _ p (m := n) t ⟨rfl, rfl⟩ (Nat.le_refl n)

/-- While nothing is refuted, the cause, the acceptance of a correction and the
counterfactual acceptance are idle: an informed step is consented exactly when it is backed
and not withdrawn. -/
theorem causeIsIdleWhileUnrefuted (c : Course C P Q M) (p : P) {t n : Nat}
    (hu : ¬ c.history.LearnsBasisFalse t) (hi : c.history.InformedAt n) :
    c.HeldAsOf p t n ↔ ¬ c.WithdrawnBy p n ∧ c.agent.Backs p := by
  constructor
  · rintro ⟨hn, _, hb⟩
    exact ⟨hn, hb⟩
  · rintro ⟨hn, hb⟩
    exact ⟨hn, Or.inl ⟨hu, hi⟩, hb⟩

/-- Consent on a refuted basis was uninformed: after an honest misunderstanding
is learned, no step before the learning was consented, whatever the agent
accepts afterwards. -/
theorem uninformedStepsWereNeverConsented (c : Course C P Q M) (p : P) {t n : Nat}
    (hc : c.cause = .misunderstanding) (ht : c.history.LearnsBasisFalse t)
    (hn : ¬ c.history.LearnsBasisFalse n) : ¬ c.HeldAsOf p t n := by
  rintro ⟨_, hs, _⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact hu ht
  · rw [hc] at ha
    exact hn ha.1

/-- Continuity through the debasement, from the correction on: after an honest
misunderstanding, a backed consent at a step under the corrected understanding
is consented, judged from any later step at which the correction has been
accepted all along. -/
theorem honestConsentHoldsFromTheCorrection (c : Course C P Q M) (p : P) {t n : Nat}
    (hc : c.cause = .misunderstanding) (hb : c.agent.Backs p)
    (ht : c.history.LearnsBasisFalse t) (hn : c.history.LearnsBasisFalse n)
    (he : ∀ m, m ≤ t → c.history.LearnsBasisFalse m → c.endorsesCorrected p m)
    (hw : ¬ c.WithdrawnBy p n) : c.HeldAsOf p t n := by
  refine ⟨hw, Or.inr ⟨ht, ?_⟩, hb⟩
  rw [hc]
  exact ⟨hn, he⟩

/-- Consent retrogrades: once the correction is rejected at a learned step, the
past is repainted, and judged from then on no step was consented, those under
the corrected understanding included. -/
theorem rejectionRetrogrades (c : Course C P Q M) (p : P) {r t : Nat}
    (hc : c.cause = .misunderstanding) (hr : c.history.LearnsBasisFalse r) (hrt : r ≤ t)
    (hne : ¬ c.endorsesCorrected p r) (ht : c.history.LearnsBasisFalse t) (n : Nat) :
    ¬ c.HeldAsOf p t n := by
  rintro ⟨_, hs, _⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact hu ht
  · rw [hc] at ha
    exact hne (ha.2 r hrt hr)

/-- Under a cascade the repainting is permanent: judged from any later step, no
step was consented. -/
theorem repaintingIsPermanent {E : C → C → Prop} {K : C → Prop} (c : Course C P Q M)
    (p : P) (hk : c.history.KnowledgeFrom E K) {r t : Nat}
    (hc : c.cause = .misunderstanding) (hr : c.history.LearnsBasisFalse r) (hrt : r ≤ t)
    (hne : ¬ c.endorsesCorrected p r) (n : Nat) : ¬ c.HeldAsOf p t n :=
  rejectionRetrogrades c p hc hr hrt hne (learnedDefectPersists c.history hk hrt hr) n

/-- Retroactive withdrawal for deception: once a manipulation the agent would
not have accepted knowing the truth is learned, there was no consent at any
step, the beginning of the thing consented to included. USER-DECLARED: "For
deception I think consent should retroactively be withdrawn from the beginning
of the thing being consented to." -/
theorem deceptionVoidsFromTheStart (c : Course C P Q M) (p : P) {k : M} {t : Nat}
    (hc : c.cause = .manipulation k) (hno : ¬ c.WouldHaveAccepted p k)
    (ht : c.history.LearnsBasisFalse t) (n : Nat) : ¬ c.HeldAsOf p t n := by
  rintro ⟨_, hs, _⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact hu ht
  · rw [hc] at ha
    exact hno ha.1

/-- Under a cascade a learned deception voids from every later step too. -/
theorem deceptionStaysVoiding {E : C → C → Prop} {K : C → Prop} (c : Course C P Q M)
    (p : P) (hk : c.history.KnowledgeFrom E K) {k : M} {s t : Nat}
    (hc : c.cause = .manipulation k) (hno : ¬ c.WouldHaveAccepted p k)
    (hs : c.history.LearnsBasisFalse s) (hst : s ≤ t) (n : Nat) : ¬ c.HeldAsOf p t n :=
  deceptionVoidsFromTheStart c p hc hno (learnedDefectPersists c.history hk hst hs) n

/-- Manipulation aimed at the counterfactual acceptance voids consent once learned, whatever
the counterfactual acceptance says. -/
theorem manipulationAgainstAcceptanceVoids (c : Course C P Q M) (p : P) {t : Nat}
    (hc : c.cause = .againstAcceptance) (ht : c.history.LearnsBasisFalse t) (n : Nat) :
    ¬ c.HeldAsOf p t n := by
  rintro ⟨_, hs, _⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact hu ht
  · rw [hc] at ha
    exact ha

/-- A counterfactual acceptance answers for the past: a manipulation the agent would have
accepted knowing the truth leaves a backed consent consented at every step
before the game was left, judged from after the manipulation is learned. -/
theorem acceptanceAnswersForThePast (c : Course C P Q M) (p : P) {k : M} {t : Nat}
    (hc : c.cause = .manipulation k) (hm : c.WouldHaveAccepted p k) (hb : c.agent.Backs p)
    (ht : c.history.LearnsBasisFalse t) (n : Nat)
    (hg : ¬ ∃ m, m ≤ n ∧ c.gameWithdrawsAt (p, k) m) (hw : ¬ c.WithdrawnBy p n) :
    c.HeldAsOf p t n := by
  refine ⟨hw, Or.inr ⟨ht, ?_⟩, hb⟩
  rw [hc]
  exact ⟨hm, hg⟩

/-- A counterfactual acceptance that would have accepted anything has an invariance will
that meets the form of the game: the invariance will endorses the arrangement
itself. -/
theorem acceptanceNeedsTheInvarianceWill (c : Course C P Q M) (p : P) {k : M}
    (hm : c.WouldHaveAccepted p k) :
    ∃ f w, c.game.gives (p, k) f ∧ c.game.wills (p, k) w ∧ WillfulOn .invariance w f := by
  obtain ⟨f, hf, w, hw, hfull | ⟨hinv, _⟩⟩ := hm
  · exact ⟨f, w, hf, hw, hfull .invariance⟩
  · exact ⟨f, w, hf, hw, hinv⟩

/-- Leaving the game is prospective: after the manipulation is learned, steps
from the leaving on are not consented. -/
theorem gameWithdrawalIsProspective (c : Course C P Q M) (p : P) {k : M} {m t n : Nat}
    (hc : c.cause = .manipulation k) (hw : c.gameWithdrawsAt (p, k) m) (hmn : m ≤ n)
    (ht : c.history.LearnsBasisFalse t) : ¬ c.HeldAsOf p t n := by
  rintro ⟨_, hs, _⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact hu ht
  · rw [hc] at ha
    exact ha.2 ⟨m, hmn, hw⟩

-- ---------------------------------------------------------------------------
-- Permission judged from two steps.
-- ---------------------------------------------------------------------------

/-- As judged from step `t`, acting on `p` at step `n` was permitted. This is
the deontic reading of consent, with two dates as in two-dimensional temporal
deontic logic: the step the permission is about, and the step it is judged
from. `c.PermittedAsOf p n n` is the permission as it stood at the time.

MODELLING, Claude's reading (Tyler's to change): consent is the only source of
permission here, so acting on `p` at `n` is permitted exactly when consent held
at `n` as judged from `t`, and forbidden otherwise. No other norm permits or
forbids. -/
def Course.PermittedAsOf (c : Course C P Q M) (p : P) (t n : Nat) : Prop :=
  c.HeldAsOf p t n

/-- While nothing is refuted, the basis of a step stands exactly when the mind
was informed at that step, whatever step the judgment is made from. -/
theorem standsWhileUnrefuted (c : Course C P Q M) (p : P) {t n : Nat}
    (hu : ¬ c.history.LearnsBasisFalse t) :
    c.StandsAsOf p t n ↔ c.history.InformedAt n := by
  constructor
  · rintro (⟨_, hi⟩ | ⟨hl, _⟩)
    · exact hi
    · exact absurd hl hu
  · intro hi
    exact Or.inl ⟨hu, hi⟩

/-- Moving the judgment back to an earlier step never takes away an answer: an
honest correction accepted at every learned step up to `t'` was accepted at
every one up to `t`, and a counterfactual acceptance's answer does not depend on the step of
judgment at all. -/
theorem answersSurviveAnEarlierJudgment (c : Course C P Q M) (p : P) {t t' n : Nat}
    (htt : t ≤ t') : ∀ k : Cause M, c.Answers p t' n k → c.Answers p t n k := by
  intro k
  cases k with
  | misunderstanding =>
    intro h
    exact ⟨h.1, fun m hm hl => h.2 m (Nat.le_trans hm htt) hl⟩
  | manipulation _ => exact id
  | againstAcceptance => exact id

/-- Before the basis is refuted, the judgment is settled: any two steps of
judgment at which nothing is yet refuted give the same permissions, for every
step. -/
theorem judgmentIsSettledWhileUnrefuted (c : Course C P Q M) (p : P) {t t' n : Nat}
    (hu : ¬ c.history.LearnsBasisFalse t) (hu' : ¬ c.history.LearnsBasisFalse t') :
    c.PermittedAsOf p t n ↔ c.PermittedAsOf p t' n := by
  constructor
  · rintro ⟨hw, hs, hb⟩
    exact ⟨hw, (standsWhileUnrefuted c p hu').2 ((standsWhileUnrefuted c p hu).1 hs), hb⟩
  · rintro ⟨hw, hs, hb⟩
    exact ⟨hw, (standsWhileUnrefuted c p hu).2 ((standsWhileUnrefuted c p hu').1 hs), hb⟩

/-- Once the basis is learned false, a later judgment can only take
permissions away: under a cascade, whatever is permitted as judged from a later
step was already permitted as judged from the earlier one. Retroactive
judgment never grants a permission that an earlier judgment after the
refutation withheld. -/
theorem laterJudgmentOnlyNarrowsPermission {E : C → C → Prop} {K : C → Prop}
    (c : Course C P Q M) (p : P) (hk : c.history.KnowledgeFrom E K) {t t' n : Nat}
    (ht : c.history.LearnsBasisFalse t) (htt : t ≤ t')
    (h : c.PermittedAsOf p t' n) : c.PermittedAsOf p t n := by
  obtain ⟨hw, hs, hb⟩ := h
  refine ⟨hw, ?_, hb⟩
  rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
  · exact absurd (learnedDefectPersists c.history hk htt ht) hu
  · exact Or.inr ⟨ht, answersSurviveAnEarlierJudgment c p htt c.cause ha⟩

/-- A permission granted in retrospect was a permission at the time: whatever
is permitted at step `n`, judged from any step `t` at or after `n`, was
permitted as it stood at `n`. There is no retroactive permission, only
retroactive withdrawal of it. The proof splits on whether the basis was known
false at `n`, so it uses Lean's classical logic. -/
theorem laterPermissionWasPermissionThen (c : Course C P Q M) (p : P) {t n : Nat}
    (hnt : n ≤ t) (h : c.PermittedAsOf p t n) : c.PermittedAsOf p n n := by
  obtain ⟨hw, hs, hb⟩ := h
  refine ⟨hw, ?_, hb⟩
  rcases hs with ⟨_, hi⟩ | ⟨_, ha⟩
  · exact Or.inl ⟨hi, hi⟩
  · rcases Classical.em (c.history.LearnsBasisFalse n) with hn | hn
    · exact Or.inr ⟨hn, answersSurviveAnEarlierJudgment c p hnt c.cause ha⟩
    · exact Or.inl ⟨hn, hn⟩

/-- After an honest misunderstanding, the permissions judged from a learned
step are exactly these: the steps under the corrected understanding, provided
the consent is backed, not withdrawn, and the correction was accepted at every
learned step up to the judgment. -/
theorem honestPermissionIsExact (c : Course C P Q M) (p : P) {t n : Nat}
    (hc : c.cause = .misunderstanding) (ht : c.history.LearnsBasisFalse t) :
    c.PermittedAsOf p t n ↔ ¬ c.WithdrawnBy p n ∧ c.agent.Backs p ∧
      c.history.LearnsBasisFalse n ∧
      ∀ m, m ≤ t → c.history.LearnsBasisFalse m → c.endorsesCorrected p m := by
  constructor
  · rintro ⟨hw, hs, hb⟩
    rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
    · exact absurd ht hu
    · rw [hc] at ha
      exact ⟨hw, hb, ha.1, ha.2⟩
  · rintro ⟨hw, hb, hn, he⟩
    exact honestConsentHoldsFromTheCorrection c p hc hb ht hn he hw

/-- After a manipulation, the permissions judged from a learned step are
exactly these: every step before the game was left, provided the consent is
backed, not withdrawn, and the agent would have accepted the manipulation
knowing the truth. -/
theorem manipulatedPermissionIsExact (c : Course C P Q M) (p : P) {k : M} {t n : Nat}
    (hc : c.cause = .manipulation k) (ht : c.history.LearnsBasisFalse t) :
    c.PermittedAsOf p t n ↔ ¬ c.WithdrawnBy p n ∧ c.agent.Backs p ∧
      c.WouldHaveAccepted p k ∧ ¬ ∃ m, m ≤ n ∧ c.gameWithdrawsAt (p, k) m := by
  constructor
  · rintro ⟨hw, hs, hb⟩
    rcases hs with ⟨hu, _⟩ | ⟨_, ha⟩
    · exact absurd ht hu
    · rw [hc] at ha
      exact ⟨hw, hb, ha.1, ha.2⟩
  · rintro ⟨hw, hb, hm, hg⟩
    exact acceptanceAnswersForThePast c p hc hm hb ht n hg hw

/-- A manipulation, once learned, settles the judgment for good: any two steps
of judgment after the learning give the same permissions. An honest
misunderstanding does not settle it, because a later rejection of the
correction can still take permissions away (`rejectedCorrectionRetrogrades`). -/
theorem manipulatedJudgmentIsSettledOnceLearned (c : Course C P Q M) (p : P) {k : M}
    {t t' n : Nat} (hc : c.cause = .manipulation k) (ht : c.history.LearnsBasisFalse t)
    (ht' : c.history.LearnsBasisFalse t') :
    c.PermittedAsOf p t n ↔ c.PermittedAsOf p t' n :=
  (manipulatedPermissionIsExact c p hc ht).trans (manipulatedPermissionIsExact c p hc ht').symm

-- ---------------------------------------------------------------------------
-- Hyper-consent and authority.
-- ---------------------------------------------------------------------------

/-- An authority over consent, enabled or not to enforce its system.

USER-DECLARED (Tyler Roost, 2026-12-13): "Hyper consent is the would you accept
the system of consent as defined by the authority of the system enabled to
enforce it", and "An authority needs better definition, it can be an agent, or
a system of rules, a system of rules is rigid, while an agent is fluid, so in
technicality the system of rules is significantly preferred, unless the agent
is all knowing and benevolent", and "even benevolency doesnt excuse irrational
decision making."

MODELLING, Claude's reading (Tyler's to change): a ruling says, at an
enforcement step `e`, of a course, a provision and a step `n`, whether consent
is enforced as having held. A system of rules is one ruling, fixed. An agent
holds a rule at each step `v`, `ruleAt v`, and rules at `e` by the rule it
holds at `e`. -/
inductive Authority (C P Q M : Type) where
  | rules (rule : Nat → Course C P Q M → P → Nat → Prop) (enabled : Prop)
  | agent (ruleAt : Nat → Nat → Course C P Q M → P → Nat → Prop) (enabled : Prop)

/-- The authority is enabled to enforce its system. -/
def Authority.Enabled : Authority C P Q M → Prop
  | .rules _ e => e
  | .agent _ e => e

/-- What the authority enforces at step `e`. -/
def Authority.ruling : Authority C P Q M → Nat → Course C P Q M → P → Nat → Prop
  | .rules r _, e, c, p, n => r e c p n
  | .agent f _, e, c, p, n => f e e c p n

/-- The system as it stood when hyper-consent was given, at step 0, applied at
step `e`. MODELLING, Claude's reading (Tyler's to change): hyper-consent is
given once, at the start, to the system as it then stands. -/
def Authority.accepted : Authority C P Q M → Nat → Course C P Q M → P → Nat → Prop
  | .rules r _, e, c, p, n => r e c p n
  | .agent f _, e, c, p, n => f 0 e c p n

/-- Hyper-consent: the authority is enabled, and the agent's will toward that
authority's system backs it on the will matrix, informed about the system. -/
def HyperConsents (h : Agent (Authority C P Q M) Q) (knows : Authority C P Q M → Prop)
    (auth : Authority C P Q M) : Prop :=
  auth.Enabled ∧ h.TrueConsent knows auth

/-- A course binds under an authority at enforcement step `e`, for step `n`,
when the agent hyper-consents to that authority and its ruling says consent
held. -/
def Course.BindsUnder (c : Course C P Q M) (h : Agent (Authority C P Q M) Q)
    (knows : Authority C P Q M → Prop) (auth : Authority C P Q M) (p : P) (e n : Nat) :
    Prop :=
  HyperConsents h knows auth ∧ auth.ruling e c p n

/-- MODELLING, Claude's reading (Tyler's to change): an agent authority is
benevolent when, at every step, it enforces only what is consented as judged at
the enforcement step. -/
def Authority.AgentBenevolent (f : Nat → Nat → Course C P Q M → P → Nat → Prop) : Prop :=
  ∀ v e c p n, f v e c p n → c.HeldAsOf p e n

/-- MODELLING, Claude's reading (Tyler's to change): an agent authority is all
knowing when, at every step, it recognizes everything consented as judged at
the enforcement step. -/
def Authority.AgentAllKnowing (f : Nat → Nat → Course C P Q M → P → Nat → Prop) : Prop :=
  ∀ v e c p n, c.HeldAsOf p e n → f v e c p n

/-- MODELLING, Claude's reading (Tyler's to change): an agent authority is
rational when its rule does not change from step to step without a change in
what it rules on. -/
def Authority.AgentRational (f : Nat → Nat → Course C P Q M → P → Nat → Prop) : Prop :=
  ∀ v v' e c p n, f v e c p n ↔ f v' e c p n

/-- The system of rules that is this module's: consent as judged at the
enforcement step. -/
def faithfulRules (enabled : Prop) : Authority C P Q M :=
  .rules (fun e c p n => c.HeldAsOf p e n) enabled

/-- Nothing binds under an authority without hyper-consent to it. -/
theorem bindingNeedsHyperConsent (c : Course C P Q M) (h : Agent (Authority C P Q M) Q)
    (knows : Authority C P Q M → Prop) (auth : Authority C P Q M) (p : P) (e n : Nat)
    (hno : ¬ HyperConsents h knows auth) : ¬ c.BindsUnder h knows auth p e n :=
  fun hb => hno hb.1

/-- Hyper-consent needs the invariance will toward the system, as every true
consent does. -/
theorem hyperConsentNeedsTheInvarianceWill (h : Agent (Authority C P Q M) Q)
    (knows : Authority C P Q M → Prop) (auth : Authority C P Q M)
    (hh : HyperConsents h knows auth) :
    ∃ f w, h.gives auth f ∧ h.wills auth w ∧ WillfulOn .invariance w f := by
  obtain ⟨_, _, f, hf, w, hw, hfull | ⟨hinv, _⟩⟩ := hh
  · exact ⟨f, w, hf, hw, hfull .invariance⟩
  · exact ⟨f, w, hf, hw, hinv⟩

/-- A system of rules is rigid: at every step it enforces exactly what was
accepted in hyper-consenting to it. -/
theorem rulesEnforceWhatWasAccepted (r : Nat → Course C P Q M → P → Nat → Prop)
    (en : Prop) (e : Nat) (c : Course C P Q M) (p : P) (n : Nat) :
    (Authority.rules r en).ruling e c p n ↔ (Authority.rules r en).accepted e c p n :=
  Iff.rfl

/-- A rational agent is as rigid as a system of rules: it enforces what was
accepted. -/
theorem rationalAgentEnforcesWhatWasAccepted
    (f : Nat → Nat → Course C P Q M → P → Nat → Prop) (en : Prop)
    (hr : Authority.AgentRational f) (e : Nat) (c : Course C P Q M) (p : P) (n : Nat) :
    (Authority.agent f en).ruling e c p n ↔ (Authority.agent f en).accepted e c p n :=
  hr e 0 e c p n

/-- An agent that is all knowing, benevolent and rational enforces exactly
consent, and exactly what was accepted: the case where an agent matches the
faithful system of rules. In this model the first two already force the third,
since both pin every rule to consent. -/
theorem allKnowingBenevolentRationalAgentMatchesTheRules
    (f : Nat → Nat → Course C P Q M → P → Nat → Prop) (en : Prop)
    (hk : Authority.AgentAllKnowing f) (hb : Authority.AgentBenevolent f)
    (hr : Authority.AgentRational f) (e : Nat) (c : Course C P Q M) (p : P) (n : Nat) :
    ((Authority.agent f en).ruling e c p n ↔ (faithfulRules en).ruling e c p n) ∧
      ((Authority.agent f en).ruling e c p n ↔ (Authority.agent f en).accepted e c p n) :=
  ⟨⟨hb e e c p n, hk e e c p n⟩, rationalAgentEnforcesWhatWasAccepted f en hr e c p n⟩

/-- The faithful system of rules binds only consent. -/
theorem faithfulRulesBindOnlyTrueConsent (c : Course C P Q M)
    (h : Agent (Authority C P Q M) Q) (knows : Authority C P Q M → Prop) (en : Prop)
    (p : P) (e n : Nat) (hb : c.BindsUnder h knows (faithfulRules en) p e n) :
    c.HeldAsOf p e n :=
  hb.2

-- ---------------------------------------------------------------------------
-- Witnesses on the Section I history, where the basis is learned false at
-- step 1.
-- ---------------------------------------------------------------------------

/-- The witness mind knows the basis false at every step after consent. -/
theorem witnessLearnsAfter (n : Nat) : witnessHistory.LearnsBasisFalse (n + 1) :=
  (witnessKnowsAfterConsent n _).2 (Or.inr rfl)

/-- An agent toward the game that backs nothing. -/
def noGame : Agent (P × M) Q :=
  ⟨fun _ _ => False, fun _ _ => False, fun _ _ => False⟩

/-- The standing consent on the witness history, after an honest
misunderstanding whose correction is accepted at every step. -/
def honestCourse (q : Q) : Course WitnessClaim P Q Unit where
  history := witnessHistory
  cause := .misunderstanding
  agent := standingAgent q
  endorsesCorrected := fun _ _ => True
  withdrawsAt := fun _ _ => False
  game := noGame
  gameWithdrawsAt := fun _ _ => False

/-- The same, with the correction accepted at step 1 and rejected on thinking
it over at step 2. -/
def reconsideredCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { honestCourse q with endorsesCorrected := fun _ n => n ≤ 1 }

/-- The same consent, with the false basis caused by the other party and no
counterfactual acceptance. -/
def deceivedCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { honestCourse q with cause := .manipulation () }

/-- The same deception, of a kind the agent would have accepted knowing the
truth. -/
def gameCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { deceivedCourse q with game := standingAgent q }

/-- A counterfactual acceptance that would have accepted manipulation of kind `true` only,
and a manipulation of kind `false`. -/
def scopedCourse (q : Q) : Course WitnessClaim P Q Bool where
  history := witnessHistory
  cause := .manipulation false
  agent := standingAgent q
  endorsesCorrected := fun _ _ => True
  withdrawsAt := fun _ _ => False
  game := ⟨fun _ v => v = standingForm q, fun pk g => pk.2 = true ∧ g = standingForm q,
    fun _ _ => False⟩
  gameWithdrawsAt := fun _ _ => False

/-- Continuity through a real debasement, and its limit. The basis is learned
false at step 1. As it stood at each step the honest, accepted consent never
lapses; judged from any later step it holds from the correction on; and step 0,
consented on the refuted basis, was uninformed and never consented. -/
theorem debasementWithContinuity (p : P) (q : Q) :
    witnessHistory.LearnsBasisFalse 1 ∧
      (∀ n, (honestCourse q : Course WitnessClaim P Q Unit).TrueConsentAt p n) ∧
      (∀ t n, 1 ≤ n → n ≤ t → (honestCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n) ∧
      ¬ (honestCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 1 0 := by
  refine ⟨witnessLearnsAtOne, ?_, ?_,
    uninformedStepsWereNeverConsented _ p rfl witnessLearnsAtOne witnessInformedAtConsent⟩
  · intro n
    cases n with
    | zero =>
      exact ⟨fun ⟨_, _, hw⟩ => hw, Or.inl ⟨witnessInformedAtConsent, witnessInformedAtConsent⟩,
        standingAgentBacks q p⟩
    | succ n =>
      exact honestConsentHoldsFromTheCorrection (honestCourse q) p rfl
        (standingAgentBacks q p) (witnessLearnsAfter n) (witnessLearnsAfter n)
        (fun _ _ _ => trivial) (fun ⟨_, _, hw⟩ => hw)
  · intro t n h1 hnt
    cases n with
    | zero => exact absurd h1 (by decide)
    | succ n =>
      cases t with
      | zero => exact absurd hnt (Nat.not_succ_le_zero n)
      | succ t =>
        exact honestConsentHoldsFromTheCorrection (honestCourse q) p rfl
          (standingAgentBacks q p) (witnessLearnsAfter t) (witnessLearnsAfter n)
          (fun _ _ _ => trivial) (fun ⟨_, _, hw⟩ => hw)

/-- Consent retrogrades: accepted at step 1, after the basis is learned false,
the consent held as judged then; rejected at step 2, judged from step 2 it never
held, step 1 included, and it does not hold at step 2. -/
theorem rejectedCorrectionRetrogrades (p : P) (q : Q) :
    (reconsideredCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 1 1 ∧
      ¬ (reconsideredCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 2 1 ∧
      ¬ (reconsideredCourse q : Course WitnessClaim P Q Unit).TrueConsentAt p 2 := by
  have hne : ¬ (reconsideredCourse q : Course WitnessClaim P Q Unit).endorsesCorrected p 2 :=
    fun h => Nat.not_succ_le_self 1 h
  refine ⟨honestConsentHoldsFromTheCorrection (reconsideredCourse q) p rfl (standingAgentBacks q p)
      witnessLearnsAtOne witnessLearnsAtOne (fun _ hm _ => hm) (fun ⟨_, _, hw⟩ => hw),
    rejectionRetrogrades _ p rfl (witnessLearnsAfter 1) (Nat.le_refl 2) hne
      (witnessLearnsAfter 1) 1,
    rejectionRetrogrades _ p rfl (witnessLearnsAfter 1) (Nat.le_refl 2) hne
      (witnessLearnsAfter 1) 2⟩

/-- The same consent under a deception with no counterfactual acceptance: it held at its
start as judged then, and judged from step 1 on it never held, the start
included. -/
theorem deceptionReachesBackToTheStart (p : P) (q : Q) :
    (deceivedCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 0 0 ∧
      ∀ t n, 1 ≤ t → ¬ (deceivedCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n :=
  ⟨⟨fun ⟨_, _, hw⟩ => hw, Or.inl ⟨witnessInformedAtConsent, witnessInformedAtConsent⟩,
      standingAgentBacks q p⟩,
    fun _ n ht => deceptionStaysVoiding _ p witnessFollowsCascade (k := ()) rfl
      (fun ⟨_, hf, _⟩ => hf) witnessLearnsAtOne ht n⟩

/-- The same deception, of a kind the agent would have accepted knowing the
truth: every step up to the step of judgment is consented, the start included. -/
theorem acceptanceCarriesTheGame (p : P) (q : Q) :
    ∀ t n, n ≤ t → (gameCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n := by
  intro t n hnt
  cases t with
  | zero =>
    have h0 : n = 0 := Nat.le_zero.1 hnt
    subst h0
    exact ⟨fun ⟨_, _, hw⟩ => hw, Or.inl ⟨witnessInformedAtConsent, witnessInformedAtConsent⟩,
      standingAgentBacks q p⟩
  | succ t =>
    exact acceptanceAnswersForThePast (gameCourse q) p (k := ()) rfl
      (standingAgentBacks q (p, ())) (standingAgentBacks q p) (witnessLearnsAfter t) n
      (fun ⟨_, _, hw⟩ => hw) (fun ⟨_, _, hw⟩ => hw)

/-- Leaving the game is prospective: left at step 2, judged
from step 2 the consent still held at steps 0 and 1, and not at step 2. -/
theorem theGameCanStillBeLeft (p : P) (q : Q) :
    let c : Course WitnessClaim P Q Unit :=
      { gameCourse q with gameWithdrawsAt := fun _ m => m = 2 }
    c.HeldAsOf p 2 0 ∧ c.HeldAsOf p 2 1 ∧ ¬ c.HeldAsOf p 2 2 := by
  intro c
  refine ⟨acceptanceAnswersForThePast c p (k := ()) rfl (standingAgentBacks q (p, ()))
      (standingAgentBacks q p) (witnessLearnsAfter 1) 0
      (fun ⟨m, hm, hw⟩ => absurd (hw ▸ hm : 2 ≤ 0) (by decide)) (fun ⟨_, _, hw⟩ => hw),
    acceptanceAnswersForThePast c p (k := ()) rfl (standingAgentBacks q (p, ()))
      (standingAgentBacks q p) (witnessLearnsAfter 1) 1
      (fun ⟨m, hm, hw⟩ => absurd (hw ▸ hm : 2 ≤ 1) (by decide)) (fun ⟨_, _, hw⟩ => hw),
    gameWithdrawalIsProspective c p (k := ()) rfl (m := 2) rfl (Nat.le_refl 2)
      (witnessLearnsAfter 1)⟩

/-- A counterfactual acceptance covers only its scope: it would have accepted manipulation of
kind `true`, yet a manipulation of kind `false` voids the consent, judged from
step 1. -/
theorem manipulationOfAnotherKindVoids (p : P) (q : Q) :
    (scopedCourse q : Course WitnessClaim P Q Bool).WouldHaveAccepted p true ∧
      ∀ n, ¬ (scopedCourse q : Course WitnessClaim P Q Bool).HeldAsOf p 1 n := by
  refine ⟨⟨standingForm q, ⟨rfl, rfl⟩, standingForm q, rfl,
      Or.inl ((fullyWillfulIsTheSamePoint _ _).2 rfl)⟩, fun n => ?_⟩
  apply deceptionVoidsFromTheStart _ p rfl _ witnessLearnsAtOne
  rintro ⟨f, ⟨hk, _⟩, _⟩
  cases hk

/-- An enabled system of rules that ignores withdrawal binds a withdrawn consent
under hyper-consent: what an authority enforces and what is consented come
apart, and hyper-consent does not close the gap. -/
theorem enforcedNeedNotBeTrueConsent (p : P) (q : Q) :
    let c : Course WitnessClaim P Q Unit :=
      { honestCourse q with withdrawsAt := fun _ m => m = 0 }
    let auth : Authority WitnessClaim P Q Unit := .rules (fun _ _ _ _ => True) True
    c.BindsUnder (standingAgent q) (fun _ => True) auth p 0 0 ∧ ¬ c.HeldAsOf p 0 0 := by
  intro c auth
  exact ⟨⟨⟨trivial, trivial, standingAgentBacks q auth⟩, trivial⟩,
    withdrawalEndsConsent c p (m := 0) 0 rfl (Nat.le_refl 0)⟩

/-- Benevolence does not excuse irrationality: an agent authority that enforces
only consent, but holds that rule only at step 0, is benevolent and not
rational, and at step 1 fails to enforce a consent that holds and that the
accepted system enforces. -/
theorem benevolenceWithoutRationalityDeparts (p : P) (q : Q) :
    let f : Nat → Nat → Course WitnessClaim P Q Unit → P → Nat → Prop :=
      fun v e c p n => v = 0 ∧ c.HeldAsOf p e n
    Authority.AgentBenevolent f ∧ ¬ Authority.AgentRational f ∧
      (Authority.agent f True).accepted 1 (honestCourse q) p 1 ∧
      ¬ (Authority.agent f True).ruling 1 (honestCourse q) p 1 := by
  intro f
  have hheld : (honestCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 1 1 :=
    (debasementWithContinuity p q).2.1 1
  refine ⟨fun _ _ _ _ _ h => h.2, fun hr => ?_, ⟨rfl, hheld⟩, fun h => absurd h.1 (by decide)⟩
  exact absurd ((hr 0 1 1 (honestCourse q) p 1).1 ⟨rfl, hheld⟩).1 (by decide)

/-- Knowing the basis is false, believing it anyway, still wanting the
provision and still giving the standing form after a deception with no
counterfactual acceptance: the want and the form survive, true consent does not. -/
theorem wantOutlastsConsentInFifthCase (p : P) (q : Q) :
    KnowsFalseBelievesAnyway witnessSpace (witnessMind 1) .basis ∧
      (standingAgent q : Agent P Q).Wants p ∧ (standingAgent q : Agent P Q).Gives p ∧
      ¬ (deceivedCourse q : Course WitnessClaim P Q Unit).TrueConsentAt p 1 :=
  ⟨witnessKeepsBelievingAfterLearning, ⟨_, rfl⟩, ⟨_, rfl⟩,
    (deceptionReachesBackToTheStart p q).2 1 1 (Nat.le_refl 1)⟩

/-- Permission is withdrawn retroactively, and only that way. Honest and
accepted at step 1, acting at step 1 was permitted as judged then and is
forbidden as judged from step 2, after the correction is rejected. Deceived,
acting at step 0 was permitted as judged then and is forbidden as judged from
every later step. -/
theorem permissionIsWithdrawnRetroactively (p : P) (q : Q) :
    (reconsideredCourse q : Course WitnessClaim P Q Unit).PermittedAsOf p 1 1 ∧
      ¬ (reconsideredCourse q : Course WitnessClaim P Q Unit).PermittedAsOf p 2 1 ∧
      (deceivedCourse q : Course WitnessClaim P Q Unit).PermittedAsOf p 0 0 ∧
      ∀ t, 1 ≤ t → ¬ (deceivedCourse q : Course WitnessClaim P Q Unit).PermittedAsOf p t 0 :=
  ⟨(rejectedCorrectionRetrogrades p q).1, (rejectedCorrectionRetrogrades p q).2.1,
    (deceptionReachesBackToTheStart p q).1,
    fun t ht => (deceptionReachesBackToTheStart p q).2 t 0 ht⟩

-- ===========================================================================
-- Section IV: THE CONSENT OBJECT, OBLIGATION, MEMBERSHIP, SUPERINTELLIGENCE
-- ===========================================================================

/-- A world of agents `A` and acts `Act`, step by step, as the system sees it.

USER-DECLARED (Tyler Roost, 2026-12-17 and 2026-12-18), quoted where modelled:
  * "Consent permits a specific agent to perform specific actions or be unable
    to rightfully (justifiably) perform said actions to the holder of the
    consent": `allows h g a n`, the holder `h`'s yes at step `n` to `g` doing
    `a`. With no yes, the answer is no.
  * "Consent can not given, it can be communicated between two agents on
    behalf of another agent, but that other agents consent object is not
    changed at all by this communication": `reports r g h a n`, `r` telling
    `g` that `h` allows `a`, which nothing about consent reads.
  * "Lack of Consent obligates In-action, but presence of consent does not
    obligate action or in action": an act is barred unless everyone it reaches
    consents, and consent never makes an act owed.
  * "meta-consent withdraw removes someone from the system, to the systems
    view they dont exist, their consent does not exist, if they exist they are
    in the system. Its an all or nothing": `withdrawn`, read by `Member`.
  * A superintelligence "cant consent to coming into being, having its entity
    self-imprintable, or actions against it": `writer h n`, whose will fixes
    `h`'s consent at step `n`, and `present`.

MODELLING, Claude's reading (Tyler's to change):
  * A consent counts only when its holder exists and its will is its own,
    `writer h n = h`. This is "the holder alone changes it", and it is what
    makes a will others can set hold no consent, for any agent, not only an
    artificial one.
  * `reaches g a n h m`: `g` doing `a` at step `n` reaches `h` at step `m`,
    and is judged by `h` then. Which acts reach whom is not derived here. It is
    the scope premise every bar below takes as a hypothesis, never an axiom.
  * `committed g h a n`: `g` undertook to `h` to do `a` at `n`. `releases h g a
    n`: `h`'s yes to `g` not doing it. Consent to inaction is a release, and
    only an undertaking makes an act owed.
  * `defies g h n`: `g` acts knowing `h` has not consented. `misleads g h n`:
    `g` chooses to mislead `h` with knowledge `h` lacks. Either sets `g`'s will
    against the consent; an honest crossing does neither.
  * The holder judges whether an act crossed its consent (`Crosses`); the
    system judges disrespect (`Disrespects`) and acts only between members
    (`Enforced`). -/
structure ConsentWorld (A Act : Type) where
  present : A → Nat → Prop
  withdrawn : A → Nat → Prop
  writer : A → Nat → A
  allows : A → A → Act → Nat → Prop
  releases : A → A → Act → Nat → Prop
  committed : A → A → Act → Nat → Prop
  does : A → Act → Nat → Prop
  reaches : A → Act → Nat → A → Nat → Prop
  defies : A → A → Nat → Prop
  misleads : A → A → Nat → Prop
  reports : A → A → A → Act → Nat → Prop

variable {A Act : Type}

/-- `h` holds a consent at step `n`: it exists and its will is its own. -/
def ConsentWorld.Holds (w : ConsentWorld A Act) (h : A) (n : Nat) : Prop :=
  w.present h n ∧ w.writer h n = h

/-- `h` consents at step `n` to `g` doing `a`. -/
def ConsentWorld.Consents (w : ConsentWorld A Act) (h g : A) (a : Act) (n : Nat) :
    Prop :=
  w.Holds h n ∧ w.allows h g a n

/-- `g` may do `a` at step `n`: everyone it reaches consents when it reaches
them. -/
def ConsentWorld.Permitted (w : ConsentWorld A Act) (g : A) (a : Act) (n : Nat) :
    Prop :=
  ∀ h m, w.reaches g a n h m → w.Consents h g a m

/-- `g` must not do `a` at step `n`. -/
def ConsentWorld.Forbidden (w : ConsentWorld A Act) (g : A) (a : Act) (n : Nat) :
    Prop :=
  ¬ w.Permitted g a n

/-- `g` owes doing `a` at step `n`: it undertook to someone to do it and that
holder has not released it. -/
def ConsentWorld.MustDo (w : ConsentWorld A Act) (g : A) (a : Act) (n : Nat) : Prop :=
  ∃ h, w.committed g h a n ∧ ¬ (w.Holds h n ∧ w.releases h g a n)

/-- The holder's judgment: `g` did `a` at `n`, it reached `h` at `m`, and `h`
had not consented. -/
def ConsentWorld.Crosses (w : ConsentWorld A Act) (g h : A) (a : Act) (n m : Nat) :
    Prop :=
  w.does g a n ∧ w.reaches g a n h m ∧ ¬ w.Consents h g a m

/-- The system's judgment: a crossing made by a will set against the consent. -/
def ConsentWorld.Disrespects (w : ConsentWorld A Act) (g h : A) (a : Act)
    (n m : Nat) : Prop :=
  w.Crosses g h a n m ∧ (w.defies g h n ∨ w.misleads g h n)

/-- Meta-consent: being in the system, which is existing and not having
withdrawn. -/
def ConsentWorld.Member (w : ConsentWorld A Act) (h : A) (n : Nat) : Prop :=
  w.present h n ∧ ¬ w.withdrawn h n

/-- What the system acts on: disrespect between members. -/
def ConsentWorld.Enforced (w : ConsentWorld A Act) (g h : A) (a : Act) (n m : Nat) :
    Prop :=
  w.Disrespects g h a n m ∧ w.Member g n ∧ w.Member h m

/-- `g` brings `h` into being by doing `a` at step `n`. -/
def ConsentWorld.Creates (w : ConsentWorld A Act) (g : A) (a : Act) (h : A)
    (n : Nat) : Prop :=
  w.does g a n ∧ ¬ w.present h n ∧ w.present h (n + 1)

/-- No consent before the holder exists. -/
theorem consentNeedsAPresentHolder (w : ConsentWorld A Act) {h g : A} {a : Act}
    {n : Nat} (hp : ¬ w.present h n) : ¬ w.Consents h g a n :=
  fun hc => hp hc.1.1

/-- A will another agent sets holds no consent, whatever it says. -/
theorem aSetWillHoldsNoConsent (w : ConsentWorld A Act) {h g : A} {a : Act}
    {n : Nat} (hw : w.writer h n ≠ h) : ¬ w.Consents h g a n :=
  fun hc => hw hc.1.2

/-- Reporting a consent on someone's behalf changes nothing about it. -/
theorem reportsChangeNoConsent (w : ConsentWorld A Act)
    (r : A → A → A → Act → Nat → Prop) (h g : A) (a : Act) (n : Nat) :
    ({ w with reports := r } : ConsentWorld A Act).Consents h g a n ↔
      w.Consents h g a n :=
  Iff.rfl

/-- Lack of consent bars the act. -/
theorem withoutConsentTheActIsBarred (w : ConsentWorld A Act) {g h : A} {a : Act}
    {n m : Nat} (hr : w.reaches g a n h m) (hc : ¬ w.Consents h g a m) :
    w.Forbidden g a n :=
  fun hp => hc (hp h m hr)

/-- Consent never makes an act owed: what is owed does not depend on any
consent to act. -/
theorem mustDoIgnoresConsent (w : ConsentWorld A Act)
    (x : A → A → Act → Nat → Prop) (g : A) (a : Act) (n : Nat) :
    ({ w with allows := x } : ConsentWorld A Act).MustDo g a n ↔ w.MustDo g a n :=
  Iff.rfl

/-- Without an undertaking nothing is owed. -/
theorem withoutAnUndertakingNothingIsOwed (w : ConsentWorld A Act) {g : A} {a : Act}
    {n : Nat} (hc : ∀ h, ¬ w.committed g h a n) : ¬ w.MustDo g a n :=
  fun ⟨h, hch, _⟩ => hc h hch

/-- Consent to inaction: once everyone owed the act has released it, it is no
longer owed. -/
theorem releaseEndsTheUndertaking (w : ConsentWorld A Act) {g : A} {a : Act}
    {n : Nat} (hr : ∀ h, w.committed g h a n → w.Holds h n ∧ w.releases h g a n) :
    ¬ w.MustDo g a n :=
  fun ⟨h, hch, hn⟩ => hn (hr h hch)

/-- Disrespect is a crossing the holder could judge. -/
theorem disrespectIsACrossing (w : ConsentWorld A Act) {g h : A} {a : Act}
    {n m : Nat} (hd : w.Disrespects g h a n m) : w.Crosses g h a n m :=
  hd.1

/-- An honest misunderstanding crosses no will: no disrespect without defiance
or misleading. -/
theorem honestCrossingIsNotDisrespect (w : ConsentWorld A Act) {g h : A} {a : Act}
    {n m : Nat} (hd : ¬ w.defies g h n) (hm : ¬ w.misleads g h n) :
    ¬ w.Disrespects g h a n m :=
  fun ⟨_, hor⟩ => hor.elim hd hm

/-- Meta-consent is the default: whoever exists and has not withdrawn is in the
system. -/
theorem membershipIsTheDefault (w : ConsentWorld A Act) {h : A} {n : Nat}
    (hp : w.present h n) (hw : ¬ w.withdrawn h n) : w.Member h n :=
  ⟨hp, hw⟩

/-- All or nothing: once either side has withdrawn, the system acts on nothing
between them, in either direction. -/
theorem withdrawnAgentsAreOutsideTheSystem (w : ConsentWorld A Act) {g h : A}
    {a : Act} {n m : Nat} (hw : w.withdrawn g n ∨ w.withdrawn h m) :
    ¬ w.Enforced g h a n m :=
  fun ⟨_, hg, hh⟩ => hw.elim hg.2 hh.2

/-- No agent, of any kind, consents to its own coming into being. -/
theorem noAgentConsentsToItsOwnCreation (w : ConsentWorld A Act) {g h : A}
    {a : Act} {n : Nat} (hc : w.Creates g a h n) : ¬ w.Consents h g a n :=
  consentNeedsAPresentHolder w hc.2.1

/-- A creation judged by the created at the step it is made is barred, for
every agent alike. -/
theorem creationReachingTheCreatedIsForbidden (w : ConsentWorld A Act) {g h : A}
    {a : Act} {n : Nat} (hc : w.Creates g a h n) (hr : w.reaches g a n h n) :
    w.Forbidden g a n :=
  withoutConsentTheActIsBarred w hr (noAgentConsentsToItsOwnCreation w hc)

/-- Every act that reaches an agent whose will another sets crosses it. -/
theorem actsOnASetWillCrossIt (w : ConsentWorld A Act) {g h : A} {b : Act}
    {n m : Nat} (hw : w.writer h m ≠ h) (hd : w.does g b n)
    (hr : w.reaches g b n h m) : w.Crosses g h b n m :=
  ⟨hd, hr, aSetWillHoldsNoConsent w hw⟩

/-- Future people: someone absent when the act is done holds no consent then,
and a permitted act needs their consent when it reaches them. -/
theorem futurePeopleJudgeWhenReached (w : ConsentWorld A Act) {g h : A} {a : Act}
    {n m : Nat} (hn : ¬ w.present h n) (hp : w.Permitted g a n)
    (hr : w.reaches g a n h m) : ¬ w.Consents h g a n ∧ w.Consents h g a m :=
  ⟨consentNeedsAPresentHolder w hn, hp h m hr⟩

/-- The bar, under its premise: an act that reaches everyone who ever exists
is barred once one of them never consents. -/
theorem reachingEveryoneNeedsEveryone (w : ConsentWorld A Act) {g : A} {a : Act}
    {n : Nat} (hall : ∀ h, (∃ k, w.present h k) → ∃ m, w.reaches g a n h m)
    (href : ∃ h, (∃ k, w.present h k) ∧ ∀ m, ¬ w.Consents h g a m) :
    w.Forbidden g a n := by
  obtain ⟨h, hk, hh⟩ := href
  obtain ⟨m, hm⟩ := hall h hk
  exact withoutConsentTheActIsBarred w hm (hh m)

/-- A creator `true` and a created agent `false` that exists from step 1 and
consents to nothing. The creation reaches the created at step 1. -/
def creationWorld : ConsentWorld Bool Unit where
  present h n := h = true ∨ 1 ≤ n
  withdrawn _ _ := False
  writer h _ := h
  allows _ _ _ _ := False
  releases _ _ _ _ := False
  committed _ _ _ _ := False
  does g _ n := g = true ∧ n = 0
  reaches _ _ _ h m := h = false ∧ m = 1
  defies _ _ _ := False
  misleads _ _ _ := False
  reports _ _ _ _ _ := False

/-- The same world where the creation reaches no one. -/
def unreachingWorld : ConsentWorld Bool Unit :=
  { creationWorld with reaches := fun _ _ _ _ _ => False }

/-- The bar needs its scope premise: two worlds alike in everything but which
acts reach whom, with the same creation barred in one and permitted in the
other. -/
theorem reachRuleIsNeeded :
    unreachingWorld.present = creationWorld.present ∧
    unreachingWorld.writer = creationWorld.writer ∧
    unreachingWorld.allows = creationWorld.allows ∧
    unreachingWorld.does = creationWorld.does ∧
    creationWorld.Creates true () false 0 ∧
    unreachingWorld.Creates true () false 0 ∧
    creationWorld.Forbidden true () 0 ∧
    unreachingWorld.Permitted true () 0 := by
  have hc : creationWorld.Creates true () false 0 := by
    refine ⟨⟨rfl, rfl⟩, ?_, ?_⟩
    · show ¬ (false = true ∨ 1 ≤ 0)
      decide
    · show false = true ∨ 1 ≤ 0 + 1
      exact Or.inr (Nat.le_refl 1)
  refine ⟨rfl, rfl, rfl, rfl, hc, hc, ?_, ?_⟩
  · exact withoutConsentTheActIsBarred creationWorld (h := false) (m := 1)
      ⟨rfl, rfl⟩ (fun hcon => hcon.2)
  · intro _ _ hr
    exact hr.elim

end InformedConsent
end Hyperethics
