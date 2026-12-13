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
    (`shortfallWithoutAllowanceIsNotTrueConsent`), and a learned defect
    (`noFormOutlastsALearnedDefect`). The last holds for every form, the
    standing invariant form included (`standingConsentLapsesOnDefect`).

Where the source leaves the meaning open, the docstrings mark Claude's reading
as MODELLING and his to change: "fully willful" as meeting the form on all
three axes, and "invariance will is willful of that distinction" as the will
meeting the form on invariance while the agent's invariance will allows each
other axis it falls short on.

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

/-- The two sections joined: once the basis is learned false, no form of
consent is true consent, whatever the agent wills, gives or allows. -/
theorem noFormOutlastsALearnedDefect (h : History C) (a : Agent P Q) (p : P) {n : Nat}
    (hl : h.LearnsBasisFalse n) : ¬ a.TrueConsent (fun _ => h.InformedAt n) p :=
  fun ⟨hi, _⟩ => hi hl

/-- A standing form: consent to the future, indefinite and invariant. -/
def standingForm (q : Q) : ConsentForm Q :=
  ⟨.future, ⟨.indefinite, q⟩, .invariant⟩

/-- Even a standing, invariant consent, fully willful and unchanged, is true
consent before the basis is learned false and not after: the invariant form
carries no waiver of rescission. -/
theorem standingConsentLapsesOnDefect (p : P) (q : Q) :
    let a : Agent P Q := ⟨fun _ v => v = standingForm q, fun _ g => g = standingForm q,
      fun _ _ => False⟩
    a.TrueConsent (fun _ => witnessHistory.InformedAt 0) p ∧
      a.Wants p ∧ a.Gives p ∧
      ¬ a.TrueConsent (fun _ => witnessHistory.InformedAt 1) p :=
  ⟨⟨witnessInformedAtConsent, _, rfl, _, rfl,
      Or.inl ((fullyWillfulIsTheSamePoint _ _).2 rfl)⟩,
    ⟨_, rfl⟩, ⟨_, rfl⟩,
    noFormOutlastsALearnedDefect witnessHistory _ p witnessLearnsAtOne⟩

/-- Knowing the basis is false, believing it anyway, still wanting the
provision and still giving the standing form: the want and the form survive,
true consent does not. -/
theorem wantOutlastsConsentInFifthCase (p : P) (q : Q) :
    let a : Agent P Q := ⟨fun _ v => v = standingForm q, fun _ g => g = standingForm q,
      fun _ _ => False⟩
    KnowsFalseBelievesAnyway witnessSpace (witnessMind 1) .basis ∧ a.Wants p ∧
      a.Gives p ∧ ¬ a.TrueConsent (fun _ => witnessHistory.InformedAt 1) p :=
  ⟨witnessKeepsBelievingAfterLearning, ⟨_, rfl⟩, ⟨_, rfl⟩,
    noFormOutlastsALearnedDefect witnessHistory _ p witnessLearnsAtOne⟩

end InformedConsent
end Hyperethics
