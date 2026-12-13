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
USER-DECLARED points (2026-12-13): learning the basis false need not end
consent when it was "a happenstance of misunderstanding and the true
understanding is still available for consent", with continuity through the
debasement chosen over revoking and reinstating; accepting the correction "does
not need to be permanent"; for deception "consent should retroactively be
withdrawn from the beginning of the thing being consented to"; "meta-consent is
structurally would you accept to this had you known the truth of consent ahead
of time, paired with a regret feature, but regret is not necessary for
withdrawal"; and "Hyper consent is the would you accept the system of consent
as defined by the authority of the system enabled to enforce it." Section II's
`Agent.TrueConsent` is used unchanged, with "informed" read as "the basis
stands": not known false, or carried through its being known false.

  * The right to withdraw is open at every step of every course, needs no
    regret, and ends consent from the step it is made.
    (`withdrawalIsAlwaysOpen`, `withdrawalNeedsNoRegret`)
  * An honest misunderstanding whose correction the invariance will accepts
    carries a consent through the debasement with no lapse and no
    reinstatement, and never voids anything back to the start. The acceptance
    can be revised; a later rejection ends the consent from then on.
    (`honestEndorsedConsentContinues`, `debasementWithContinuity`,
    `honestMistakeVoidsNothing`, `rejectedCorrectionIsProspective`)
  * A deception the agent would not have accepted knowing the truth voids the
    consent back to its start once learned, and stays voiding.
    (`deceptionVoidsFromTheStart`, `deceptionVoidsByDefault`,
    `deceptionReachesBackToTheStart`)
  * Meta-consent is the agent's will having backed the kind of manipulation had
    it known the truth. It carries a consent through manipulation of that kind,
    needs the invariance will to meet the game's form, covers only its own
    kinds, is voided by regret, can be left without regret, and never covers
    manipulation aimed at itself. (`metaConsentCarriesTheGame`,
    `metaConsentNeedsTheInvarianceWill`, `manipulationOfAnotherKindVoids`,
    `regretVoidsTheGame`, `theGameCanStillBeLeft`,
    `manipulationAgainstMetaConsentVoids`)
  * Under a cascade, nothing reinstates a lapsed consent by itself, short of a
    new act of will. (`trueConsentAtAntitone`, `lapsedConsentStaysLapsed`)
  * Hyper-consent is the will backing the system of consent an enabled
    authority defines. Nothing binds under an authority without it, and an
    authority's system can bind what this module does not count as consent;
    only an authority whose system is this module's binds exactly true
    consent. (`bindingNeedsHyperConsent`, `enforcedNeedNotBeTrueConsent`,
    `faithfulAuthorityBindsOnlyTrueConsent`)

This sharpens Section I. "Rescission must be open once the basis is known
false" is now read as the right to withdraw, which stays open throughout; it is
not an automatic lapse. A consent may continue past learning, but only while
something the agent wills carries it.

Where the source leaves the meaning open, the docstrings mark Claude's reading
as MODELLING and his to change: "fully willful" as meeting the form on all
three axes, and "invariance will is willful of that distinction" as the will
meeting the form on invariance while the agent's invariance will allows each
other axis it falls short on. In Section III the cause of a false basis,
whether rejecting a correction is prospective, the counterfactual and regret
of meta-consent, and what an authority is are marked the same way.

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
-- Section III: CONSENT THROUGH A DEBASEMENT, DECEPTION, META-CONSENT
-- ===========================================================================

/-- How the basis came to be false.

USER-DECLARED (Tyler Roost, 2026-12-13): "Withdrawal is not necessarily
guaranteed by having the basis become learned to be false, ie maybe they are
okay with having been mistaken, maybe it isnt a deceptive lie, but instead just
a happenstance of misunderstanding and the true understanding is still
available for consent"; asked whether to "allow continuity through the
debasement", he chose continuity. And: "Deception / manipulation still seems
like a reason to revoke, but idk some people are into manipulation", answered
with meta-consent.

MODELLING, Claude's reading (Tyler's to change): the cause is given with the
history, not derived from it. `misunderstanding` is a false basis nobody
caused; `manipulation k` is a false basis the other party caused, by a
manipulation of kind `k`; `againstMetaConsent` is manipulation aimed at the
meta-consent itself. What counts as "caused by the other party" is fixed by
which constructor a history carries, not by anything the mind knows. -/
inductive Cause (M : Type) where
  | misunderstanding
  | manipulation (kind : M)
  | againstMetaConsent

/-- A consent followed through time: the history of what the mind knows, how
the basis came to be false, the consenting agent, and the agent's stance after
the debasement.

  * `endorsesCorrected p n`: at step `n` the agent's invariance will accepts
    the consent to `p` under the corrected understanding. USER-DECLARED: "for
    accepting a correction does not need to be permanent, like you might think
    longer and harder and it turns out you didnt really want to give your
    consent." So it is indexed by step and can be revised. MODELLING, Claude's
    reading (Tyler's to change): a later rejection is PROSPECTIVE, ending the
    consent from that step, not voiding the steps it was accepted at.
  * `withdrawsAt p n`: the agent withdraws its consent to `p` at step `n`.
  * `game`, `regretsAt`, `gameWithdrawsAt`: the meta-consent. USER-DECLARED:
    "meta-consent is structurally would you accept to this had you known the
    truth of consent ahead of time, paired with a regret feature, but regret is
    not necessary for withdrawal obviously." The game is the provision `p`
    played with manipulation of kind `k`, the pair `(p, k)`. MODELLING,
    Claude's reading (Tyler's to change): "would you accept this had you known
    the truth" is the agent's will toward the game backing it on the will
    matrix (`Agent.Backs`), the will that would have consented knowing the
    truth; Lean has no counterfactual worlds here, so the counterfactual answer
    is given, not computed. Regret at a step is the agent's own finding that
    the answer was no, so it defeats the counterfactual from that step and, as
    the deception is then uncovered, voids the consent back to its start.
    Withdrawing from the game is prospective and needs no regret. -/
structure Course (C P Q M : Type) where
  history : History C
  cause : Cause M
  agent : Agent P Q
  endorsesCorrected : P → Nat → Prop
  withdrawsAt : P → Nat → Prop
  game : Agent (P × M) Q
  regretsAt : P → Nat → Prop
  gameWithdrawsAt : P × M → Nat → Prop

variable {M : Type}

/-- The agent has withdrawn its consent to `p` by step `n`. -/
def Course.WithdrawnBy (c : Course C P Q M) (p : P) (n : Nat) : Prop :=
  ∃ m, m ≤ n ∧ c.withdrawsAt p m

/-- As of step `n` the agent would have accepted manipulation of kind `k` in
`p` had it known the truth, and has not regretted it. -/
def Course.WouldHaveAccepted (c : Course C P Q M) (p : P) (k : M) (n : Nat) : Prop :=
  c.game.Backs (p, k) ∧ ¬ ∃ m, m ≤ n ∧ c.regretsAt p m

/-- At step `n` the meta-consent covers manipulation of kind `k` in `p`: the
agent would have accepted it and has not withdrawn from the game. -/
def Course.MetaCovers (c : Course C P Q M) (p : P) (k : M) (n : Nat) : Prop :=
  c.WouldHaveAccepted p k n ∧ ¬ ∃ m, m ≤ n ∧ c.gameWithdrawsAt (p, k) m

/-- What carries a consent once its basis is known false, by cause: the
agent's acceptance of the correction for a misunderstanding, the meta-consent
for a manipulation within its scope, nothing for a manipulation aimed at the
meta-consent. -/
def Course.Carries (c : Course C P Q M) (p : P) (n : Nat) : Cause M → Prop
  | .misunderstanding => c.endorsesCorrected p n
  | .manipulation k => c.MetaCovers p k n
  | .againstMetaConsent => False

/-- A deception no meta-consent answers for at step `n`: a manipulation the
agent would not have accepted knowing the truth, or one aimed at the
meta-consent. An honest misunderstanding is never one. -/
def Course.Unanswered (c : Course C P Q M) (p : P) (n : Nat) : Cause M → Prop
  | .misunderstanding => False
  | .manipulation k => ¬ c.WouldHaveAccepted p k n
  | .againstMetaConsent => True

/-- By step `t` the agent knows it was deceived in a way no meta-consent
answers for. -/
def Course.DeceivedBy (c : Course C P Q M) (p : P) (t : Nat) : Prop :=
  ∃ s, s ≤ t ∧ c.history.LearnsBasisFalse s ∧ c.Unanswered p s c.cause

/-- The basis stands at step `n`: it is not known false, or something carries
the consent through its being known false. -/
def Course.BasisStands (c : Course C P Q M) (p : P) (n : Nat) : Prop :=
  c.history.InformedAt n ∨ c.Carries p n c.cause

/-- True consent at step `n`, as it stood at `n`: not withdrawn, and true
consent in the sense of Section II with "informed" read as "the basis stands".
The will-matrix definition `Agent.TrueConsent` is used unchanged. -/
def Course.TrueConsentAt (c : Course C P Q M) (p : P) (n : Nat) : Prop :=
  ¬ c.WithdrawnBy p n ∧ c.agent.TrueConsent (fun q => c.BasisStands q n) p

/-- Whether there was true consent at step `n`, judged from step `t`:
USER-DECLARED, "For deception I think consent should retroactively be withdrawn
from the beginning of the thing being consented to." So a deception known by
`t` and answered by no meta-consent voids every step, the first included. -/
def Course.HeldAsOf (c : Course C P Q M) (p : P) (t n : Nat) : Prop :=
  ¬ c.DeceivedBy p t ∧ c.TrueConsentAt p n

/-- Withdrawal ends consent from the step it is made, whatever is known and
whatever carries the consent. -/
theorem withdrawalEndsConsent (c : Course C P Q M) (p : P) {m n : Nat}
    (hw : c.withdrawsAt p m) (hmn : m ≤ n) : ¬ c.TrueConsentAt p n :=
  fun h => h.1 ⟨m, hmn, hw⟩

/-- The right to withdraw is open at every step of every course: no cause, no
acceptance of a correction and no meta-consent closes it. -/
theorem withdrawalIsAlwaysOpen (c : Course C P Q M) (p : P) (n : Nat) :
    ¬ ({ c with withdrawsAt := fun q m => q = p ∧ m = n } : Course C P Q M).TrueConsentAt p n :=
  withdrawalEndsConsent _ p (m := n) ⟨rfl, rfl⟩ (Nat.le_refl n)

/-- Regret is not needed to withdraw: with no regret at any step, withdrawal
still ends consent. -/
theorem withdrawalNeedsNoRegret (c : Course C P Q M) (p : P) {m n : Nat}
    (_hr : ∀ j, ¬ c.regretsAt p j) (hw : c.withdrawsAt p m) (hmn : m ≤ n) :
    ¬ c.TrueConsentAt p n :=
  withdrawalEndsConsent c p hw hmn

/-- While the basis is not known false, the cause, the acceptance of a
correction and the meta-consent are idle: true consent is the will-matrix
consent, not withdrawn. -/
theorem causeIsIdleWhileInformed (c : Course C P Q M) (p : P) {n : Nat}
    (hi : c.history.InformedAt n) :
    c.TrueConsentAt p n ↔ ¬ c.WithdrawnBy p n ∧ c.agent.Backs p := by
  constructor
  · rintro ⟨hn, _, hb⟩
    exact ⟨hn, hb⟩
  · rintro ⟨hn, hb⟩
    exact ⟨hn, Or.inl hi, hb⟩

/-- Continuity through the debasement: an honest misunderstanding whose
correction the invariance will accepts at step `n` leaves a backed consent true
at `n`, before or after the basis is learned false. -/
theorem honestEndorsedConsentContinues (c : Course C P Q M) (p : P)
    (hc : c.cause = .misunderstanding) (hb : c.agent.Backs p) (n : Nat)
    (he : c.endorsesCorrected p n) (hn : ¬ c.WithdrawnBy p n) :
    c.TrueConsentAt p n := by
  refine ⟨hn, Or.inr ?_, hb⟩
  rw [hc]
  exact he

/-- Once the basis is learned false, an honest misunderstanding whose
correction the invariance will does not accept at that step lapses. -/
theorem unendorsedHonestConsentLapses (c : Course C P Q M) (p : P) {n : Nat}
    (hc : c.cause = .misunderstanding) (he : ¬ c.endorsesCorrected p n)
    (hl : c.history.LearnsBasisFalse n) : ¬ c.TrueConsentAt p n := by
  rintro ⟨_, hbs, _⟩
  rcases hbs with hi | hcar
  · exact hi hl
  · rw [hc] at hcar
    exact he hcar

/-- An honest misunderstanding is never a deception: it voids nothing back to
the start, whatever is later learned or rejected. -/
theorem honestMistakeVoidsNothing (c : Course C P Q M) (p : P)
    (hc : c.cause = .misunderstanding) (t : Nat) : ¬ c.DeceivedBy p t := by
  rintro ⟨s, _, _, hu⟩
  rw [hc] at hu
  exact hu

/-- Retroactive withdrawal: once a deception that no meta-consent answers for is
known, there was no consent at any step, the beginning of the thing consented to
included. -/
theorem deceptionVoidsFromTheStart (c : Course C P Q M) (p : P) {t : Nat}
    (hd : c.DeceivedBy p t) (n : Nat) : ¬ c.HeldAsOf p t n :=
  fun h => h.1 hd

/-- A known deception stays known: the voiding is never undone by time. -/
theorem deceptionStaysVoiding (c : Course C P Q M) (p : P) {t u : Nat}
    (htu : t ≤ u) (hd : c.DeceivedBy p t) : c.DeceivedBy p u :=
  let ⟨s, hs, hl, hu⟩ := hd
  ⟨s, Nat.le_trans hs htu, hl, hu⟩

/-- Deception the agent would not have accepted knowing the truth voids consent
once learned: retroactive withdrawal is the default. -/
theorem deceptionVoidsByDefault (c : Course C P Q M) (p : P) {k : M} {s : Nat}
    (hc : c.cause = .manipulation k) (hno : ¬ c.WouldHaveAccepted p k s)
    (hl : c.history.LearnsBasisFalse s) (n : Nat) : ¬ c.HeldAsOf p s n :=
  deceptionVoidsFromTheStart c p ⟨s, Nat.le_refl s, hl, by rw [hc]; exact hno⟩ n

/-- Manipulation aimed at the meta-consent voids consent once learned, whatever
the meta-consent says. -/
theorem manipulationAgainstMetaConsentVoids (c : Course C P Q M) (p : P) {s : Nat}
    (hc : c.cause = .againstMetaConsent) (hl : c.history.LearnsBasisFalse s) (n : Nat) :
    ¬ c.HeldAsOf p s n :=
  deceptionVoidsFromTheStart c p ⟨s, Nat.le_refl s, hl, by rw [hc]; exact trivial⟩ n

/-- Manipulation the meta-consent covers does not lapse consent: a backed
consent stays true at a step where the game is still accepted, unregretted and
not withdrawn from. -/
theorem manipulationWithinScopeContinues (c : Course C P Q M) (p : P) {k : M}
    (hc : c.cause = .manipulation k) (hb : c.agent.Backs p) (n : Nat)
    (hm : c.MetaCovers p k n) (hn : ¬ c.WithdrawnBy p n) : c.TrueConsentAt p n := by
  refine ⟨hn, Or.inr ?_, hb⟩
  rw [hc]
  exact hm

/-- A meta-consent that would have accepted anything has an invariance will
that meets the form of the game: the invariance will endorses the arrangement
itself. -/
theorem metaConsentNeedsTheInvarianceWill (c : Course C P Q M) (p : P) {k : M} {n : Nat}
    (hm : c.WouldHaveAccepted p k n) :
    ∃ f w, c.game.gives (p, k) f ∧ c.game.wills (p, k) w ∧ WillfulOn .invariance w f := by
  obtain ⟨⟨f, hf, w, hw, hfull | ⟨hinv, _⟩⟩, _⟩ := hm
  · exact ⟨f, w, hf, hw, hfull .invariance⟩
  · exact ⟨f, w, hf, hw, hinv⟩

/-- Withdrawing from the game is prospective: after the basis is learned false
it ends the consent from that step, without voiding earlier steps. -/
theorem gameWithdrawalEndsTheCover (c : Course C P Q M) (p : P) {k : M} {m n : Nat}
    (hc : c.cause = .manipulation k) (hw : c.gameWithdrawsAt (p, k) m) (hmn : m ≤ n)
    (hl : c.history.LearnsBasisFalse n) : ¬ c.TrueConsentAt p n := by
  rintro ⟨_, hbs, _⟩
  rcases hbs with hi | hcar
  · exact hi hl
  · rw [hc] at hcar
    exact hcar.2 ⟨m, hmn, hw⟩

/-- Regret after a covered manipulation is learned voids the consent back to its
start. -/
theorem regretVoidsTheGame (c : Course C P Q M) (p : P) {k : M} {s t : Nat}
    (hc : c.cause = .manipulation k) (hl : c.history.LearnsBasisFalse s)
    (hr : c.regretsAt p t) (hst : t ≤ s) (n : Nat) : ¬ c.HeldAsOf p s n :=
  deceptionVoidsByDefault c p hc (fun h => h.2 ⟨t, hst, hr⟩) hl n

/-- What carries a consent at a later step carried it at every earlier one,
provided the acceptance of a correction, where it is the carrier, was never
given anew after a rejection. -/
theorem carriesAntitone (c : Course C P Q M) (p : P) {m n : Nat} (hmn : m ≤ n)
    (hend : c.endorsesCorrected p n → c.endorsesCorrected p m) :
    ∀ x : Cause M, c.Carries p n x → c.Carries p m x := by
  intro x
  cases x with
  | misunderstanding => exact hend
  | manipulation k =>
    intro h
    obtain ⟨⟨hg, hnr⟩, hnw⟩ := (h : c.MetaCovers p k n)
    exact (⟨⟨hg, fun ⟨j, hj, hr⟩ => hnr ⟨j, Nat.le_trans hj hmn, hr⟩⟩,
      fun ⟨j, hj, hw⟩ => hnw ⟨j, Nat.le_trans hj hmn, hw⟩⟩ : c.MetaCovers p k m)
  | againstMetaConsent => exact id

/-- Under a cascade, true consent at a later step implies true consent at every
earlier step, unless the agent accepted a correction anew after rejecting it:
the definition contains no automatic reinstatement. -/
theorem trueConsentAtAntitone {E : C → C → Prop} {K : C → Prop}
    (c : Course C P Q M) (p : P) (hk : c.history.KnowledgeFrom E K) {m n : Nat}
    (hmn : m ≤ n) (hend : c.endorsesCorrected p n → c.endorsesCorrected p m)
    (h : c.TrueConsentAt p n) : c.TrueConsentAt p m := by
  obtain ⟨hnw, hbs, hb⟩ := h
  refine ⟨fun ⟨j, hj, hw⟩ => hnw ⟨j, Nat.le_trans hj hmn, hw⟩, ?_, hb⟩
  rcases hbs with hi | hcar
  · exact Or.inl (fun hl => hi (learnedDefectPersists c.history hk hmn hl))
  · exact Or.inr (carriesAntitone c p hmn hend _ hcar)

/-- Under a cascade, a lapsed consent stays lapsed: bringing it back takes a new
act of will, a new consent or a new acceptance of the correction, not the
passage of time. -/
theorem lapsedConsentStaysLapsed {E : C → C → Prop} {K : C → Prop}
    (c : Course C P Q M) (p : P) (hk : c.history.KnowledgeFrom E K) {m n : Nat}
    (hmn : m ≤ n) (hend : c.endorsesCorrected p n → c.endorsesCorrected p m)
    (hl : ¬ c.TrueConsentAt p m) : ¬ c.TrueConsentAt p n :=
  fun h => hl (trueConsentAtAntitone c p hk hmn hend h)

-- ---------------------------------------------------------------------------
-- Hyper-consent.
-- ---------------------------------------------------------------------------

/-- An authority over consent: the system of consent it defines, which says of
each course, provision and step whether consent held, and whether it is enabled
to enforce that system.

USER-DECLARED (Tyler Roost, 2026-12-13): "Hyper consent is the would you accept
the system of consent as defined by the authority of the system enabled to
enforce it."

MODELLING, Claude's reading (Tyler's to change): an authority is its rule and
one fact, that it is enabled to enforce it. Who the authority is, and what
enables it, are left outside the model. -/
structure Authority (C P Q M : Type) where
  rule : Course C P Q M → P → Nat → Prop
  enabled : Prop

/-- Hyper-consent: the authority is enabled, and the agent's will toward that
authority's system of consent backs it on the will matrix, informed about the
system. MODELLING, Claude's reading (Tyler's to change): "would you accept" is
read like meta-consent, as the will backing the system, here also informed;
hyper-consent is one standing fact, not indexed by step. -/
def HyperConsents (h : Agent (Authority C P Q M) Q) (knows : Authority C P Q M → Prop)
    (auth : Authority C P Q M) : Prop :=
  auth.enabled ∧ h.TrueConsent knows auth

/-- A course binds under an authority at step `n` when the agent hyper-consents
to that authority and the authority's system says consent held. -/
def Course.BindsUnder (c : Course C P Q M) (h : Agent (Authority C P Q M) Q)
    (knows : Authority C P Q M → Prop) (auth : Authority C P Q M) (p : P) (n : Nat) :
    Prop :=
  HyperConsents h knows auth ∧ auth.rule c p n

/-- The authority whose system is this module's: consent held at `n` as judged
at `n`. -/
def faithfulAuthority (enabled : Prop) : Authority C P Q M :=
  ⟨fun c p n => c.HeldAsOf p n n, enabled⟩

/-- Nothing binds under an authority without hyper-consent to it. -/
theorem bindingNeedsHyperConsent (c : Course C P Q M) (h : Agent (Authority C P Q M) Q)
    (knows : Authority C P Q M → Prop) (auth : Authority C P Q M) (p : P) (n : Nat)
    (hno : ¬ HyperConsents h knows auth) : ¬ c.BindsUnder h knows auth p n :=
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

/-- Under the faithful authority, what binds is exactly what this module counts
as consent, deception voiding and withdrawal included. -/
theorem faithfulAuthorityBindsOnlyTrueConsent (c : Course C P Q M)
    (h : Agent (Authority C P Q M) Q) (knows : Authority C P Q M → Prop) (e : Prop)
    (p : P) (n : Nat) (hb : c.BindsUnder h knows (faithfulAuthority e) p n) :
    c.HeldAsOf p n n :=
  hb.2

-- ---------------------------------------------------------------------------
-- Witnesses on the Section I history, where the basis is learned false at
-- step 1.
-- ---------------------------------------------------------------------------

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
  regretsAt := fun _ _ => False
  gameWithdrawsAt := fun _ _ => False

/-- The same, with the correction accepted at steps 0 and 1 and rejected on
thinking it over at step 2. -/
def reconsideredCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { honestCourse q with endorsesCorrected := fun _ n => n ≤ 1 }

/-- The same consent, with the false basis caused by the other party and no
meta-consent. -/
def deceivedCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { honestCourse q with cause := .manipulation () }

/-- The same deception, of a kind the agent would have accepted knowing the
truth. -/
def gameCourse (q : Q) : Course WitnessClaim P Q Unit :=
  { deceivedCourse q with game := standingAgent q }

/-- A meta-consent that would have accepted manipulation of kind `true` only,
and a manipulation of kind `false`. -/
def scopedCourse (q : Q) : Course WitnessClaim P Q Bool where
  history := witnessHistory
  cause := .manipulation false
  agent := standingAgent q
  endorsesCorrected := fun _ _ => True
  withdrawsAt := fun _ _ => False
  game := ⟨fun _ v => v = standingForm q, fun pk g => pk.2 = true ∧ g = standingForm q,
    fun _ _ => False⟩
  regretsAt := fun _ _ => False
  gameWithdrawsAt := fun _ _ => False

/-- Continuity through a real debasement: the basis is learned false at step 1,
is no longer informed there, and the honest, accepted standing consent holds at
every step, judged from any step. -/
theorem debasementWithContinuity (p : P) (q : Q) :
    witnessHistory.LearnsBasisFalse 1 ∧ ¬ witnessHistory.InformedAt 1 ∧
      ∀ t n, (honestCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n :=
  ⟨witnessLearnsAtOne, fun hi => hi witnessLearnsAtOne, fun t n =>
    ⟨honestMistakeVoidsNothing _ p rfl t,
      honestEndorsedConsentContinues _ p rfl (standingAgentBacks q p) n trivial
        (fun ⟨_, _, hw⟩ => hw)⟩⟩

/-- Accepting the correction is revisable: accepted at step 1, after the basis
is learned false, the consent holds there; rejected at step 2, it ends there;
and judged from step 2 the earlier steps still held. -/
theorem rejectedCorrectionIsProspective (p : P) (q : Q) :
    (reconsideredCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 2 0 ∧
      (reconsideredCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 2 1 ∧
      ¬ (reconsideredCourse q : Course WitnessClaim P Q Unit).TrueConsentAt p 2 := by
  refine ⟨⟨honestMistakeVoidsNothing _ p rfl 2,
      honestEndorsedConsentContinues _ p rfl (standingAgentBacks q p) 0
        (Nat.zero_le 1) (fun ⟨_, _, hw⟩ => hw)⟩,
    ⟨honestMistakeVoidsNothing _ p rfl 2,
      honestEndorsedConsentContinues _ p rfl (standingAgentBacks q p) 1
        (Nat.le_refl 1) (fun ⟨_, _, hw⟩ => hw)⟩, ?_⟩
  apply unendorsedHonestConsentLapses _ p rfl (fun h => absurd (h : 2 ≤ 1) (by decide))
  exact (witnessKnowsAfterConsent 1 _).2 (Or.inr rfl)

/-- The same consent under a deception with no meta-consent: it held at its
start as judged then, and judged from step 1 it never held, the start included. -/
theorem deceptionReachesBackToTheStart (p : P) (q : Q) :
    (deceivedCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 0 0 ∧
      ∀ t n, 1 ≤ t → ¬ (deceivedCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n := by
  refine ⟨⟨?_, fun ⟨_, _, hw⟩ => hw, Or.inl witnessInformedAtConsent,
      standingAgentBacks q p⟩, ?_⟩
  · rintro ⟨s, hs, hl, _⟩
    have : s = 0 := Nat.le_zero.1 hs
    subst this
    exact witnessInformedAtConsent hl
  · intro t n ht
    apply deceptionVoidsFromTheStart
    exact deceptionStaysVoiding _ p ht ⟨1, Nat.le_refl 1, witnessLearnsAtOne,
      fun h => h.1.elim (fun _ hf => hf.1)⟩

/-- The same deception, of a kind the agent would have accepted knowing the
truth: the consent holds at every step, judged from any step. -/
theorem metaConsentCarriesTheGame (p : P) (q : Q) :
    ∀ t n, (gameCourse q : Course WitnessClaim P Q Unit).HeldAsOf p t n := by
  intro t n
  refine ⟨?_, manipulationWithinScopeContinues (gameCourse q) p (k := ()) rfl
    (standingAgentBacks q p) n ⟨⟨standingAgentBacks q (p, ()), fun ⟨_, _, hr⟩ => hr⟩,
      fun ⟨_, _, hw⟩ => hw⟩ (fun ⟨_, _, hw⟩ => hw)⟩
  rintro ⟨s, _, _, hu⟩
  exact hu ⟨standingAgentBacks q (p, ()), fun ⟨_, _, hr⟩ => hr⟩

/-- Leaving the game is prospective and needs no regret: withdrawing from it at
step 2 ends the consent there, and judged from step 2 the consent still held at
steps 0 and 1. -/
theorem theGameCanStillBeLeft (p : P) (q : Q) :
    let c : Course WitnessClaim P Q Unit :=
      { gameCourse q with gameWithdrawsAt := fun _ m => m = 2 }
    c.HeldAsOf p 2 1 ∧ ¬ c.TrueConsentAt p 2 := by
  intro c
  have hacc : ∀ n, c.WouldHaveAccepted p () n :=
    fun _ => ⟨standingAgentBacks q (p, ()), fun ⟨_, _, hr⟩ => hr⟩
  refine ⟨⟨?_, manipulationWithinScopeContinues c p (k := ()) rfl (standingAgentBacks q p) 1
      ⟨hacc 1, fun ⟨m, hm, hw⟩ => absurd (hw ▸ hm : 2 ≤ 1) (by decide)⟩
      (fun ⟨_, _, hw⟩ => hw)⟩, ?_⟩
  · rintro ⟨s, _, _, hu⟩
    exact hu (hacc s)
  · exact gameWithdrawalEndsTheCover c p (k := ()) rfl (m := 2) rfl (Nat.le_refl 2)
      ((witnessKnowsAfterConsent 1 _).2 (Or.inr rfl))

/-- Regret voids a game: the same game regretted at step 1 never held, judged
from step 1, its start included. -/
theorem regrettedGameNeverHeld (p : P) (q : Q) (n : Nat) :
    ¬ ({ gameCourse q with regretsAt := fun _ m => m = 1 } :
      Course WitnessClaim P Q Unit).HeldAsOf p 1 n :=
  regretVoidsTheGame _ p (k := ()) rfl witnessLearnsAtOne (t := 1) rfl (Nat.le_refl 1) n

/-- A meta-consent covers only its scope: it would have accepted manipulation of
kind `true` at every step, yet a manipulation of kind `false` voids the
consent, judged from step 1. -/
theorem manipulationOfAnotherKindVoids (p : P) (q : Q) :
    (∀ n, (scopedCourse q : Course WitnessClaim P Q Bool).WouldHaveAccepted p true n) ∧
      ∀ n, ¬ (scopedCourse q : Course WitnessClaim P Q Bool).HeldAsOf p 1 n := by
  refine ⟨fun n => ⟨⟨standingForm q, ⟨rfl, rfl⟩, standingForm q, rfl,
      Or.inl ((fullyWillfulIsTheSamePoint _ _).2 rfl)⟩, fun ⟨_, _, hr⟩ => hr⟩, ?_⟩
  intro n
  apply deceptionVoidsByDefault _ p rfl _ witnessLearnsAtOne
  rintro ⟨⟨f, ⟨hk, _⟩, _⟩, _⟩
  cases hk

/-- An enabled authority whose system ignores withdrawal binds a withdrawn
consent under hyper-consent: what an authority enforces and what this module
counts as consent come apart, and only the faithful authority closes the gap. -/
theorem enforcedNeedNotBeTrueConsent (p : P) (q : Q) :
    let c : Course WitnessClaim P Q Unit :=
      { honestCourse q with withdrawsAt := fun _ m => m = 0 }
    let auth : Authority WitnessClaim P Q Unit := ⟨fun _ _ _ => True, True⟩
    c.BindsUnder (standingAgent q) (fun _ => True) auth p 0 ∧ ¬ c.HeldAsOf p 0 0 := by
  intro c auth
  exact ⟨⟨⟨trivial, trivial, standingAgentBacks q auth⟩, trivial⟩,
    fun h => withdrawalEndsConsent c p (m := 0) rfl (Nat.le_refl 0) h.2⟩

/-- Knowing the basis is false, believing it anyway, still wanting the
provision and still giving the standing form after a deception with no
meta-consent: the want and the form survive, true consent does not. -/
theorem wantOutlastsConsentInFifthCase (p : P) (q : Q) :
    KnowsFalseBelievesAnyway witnessSpace (witnessMind 1) .basis ∧
      (standingAgent q : Agent P Q).Wants p ∧ (standingAgent q : Agent P Q).Gives p ∧
      ¬ (deceivedCourse q : Course WitnessClaim P Q Unit).HeldAsOf p 1 1 :=
  ⟨witnessKeepsBelievingAfterLearning, ⟨_, rfl⟩, ⟨_, rfl⟩,
    (deceptionReachesBackToTheStart p q).2 1 1 (Nat.le_refl 1)⟩

end InformedConsent
end Hyperethics
