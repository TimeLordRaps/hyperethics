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

Section II models USER-DECLARED (Tyler Roost, 2026-12-13): "an agent can want
something but not consent to it, this is based on the will matrix." The will
matrix is the will space of `Hyperethics.L2Will`, time × relation × invariance.
The source does not say which points of that space consent needs, so the
module states the result for EVERY reading first and fixes one reading after:

  * Wanting and consenting coincide exactly when consent asks nothing of the
    will point and nothing of information. Any reading that asks something
    separates them. (`wantingIsConsentingIff`)
  * MODELLING, Claude's reading, his to change: consent is a want held at the
    present point of the time axis while informed. Under it a want can fail to
    be consent on the time axis alone (`futureWantIsNotConsent`) or on
    information alone (`uninformedWantIsNotConsent`), and one unchanged want
    is consent before the basis is learned false and not after
    (`sameWantConsentsThenCannot`), while the mind keeps believing the basis
    in the fifth case of the cascade note (`wantOutlastsConsentInFifthCase`).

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
-- Section II: WANTING IS NOT CONSENTING
-- ===========================================================================

/-- An agent's wills toward provisions: which points of the will space it holds
toward each provision.

USER-DECLARED, the will space: "will is time × relation × invariance, and each
will is a point in that space" (`Hyperethics.L2Will`). Several points toward one
provision are allowed. -/
structure Agent (P Q : Type) where
  wills : P → Will.Point Q → Prop

variable {Q : Type}

/-- To want a provision is to hold some will toward it, at any point of the
will space. -/
def Agent.Wants (a : Agent P Q) (p : P) : Prop :=
  ∃ w, a.wills p w

/-- A reading of consent: which points of the will space a will must sit at to
be consent, and whether consent must also be informed.

The source fixes neither. This structure is the room Tyler has to say which. -/
structure ConsentReading (Q : Type) where
  region : Will.Point Q → Prop
  needsInformed : Bool

/-- Consent under a reading: a will toward the provision, inside the reading's
region, and informed if the reading asks for that. -/
def ConsentReading.Consents (κ : ConsentReading Q) (a : Agent P Q)
    (informed : P → Prop) (p : P) : Prop :=
  ∃ w, a.wills p w ∧ κ.region w ∧ (κ.needsInformed = true → informed p)

/-- Under every reading, consenting is a way of wanting. -/
theorem consentIsAWant (κ : ConsentReading Q) (a : Agent P Q) (informed : P → Prop)
    (p : P) (h : κ.Consents a informed p) : a.Wants p :=
  let ⟨w, hw, _⟩ := h
  ⟨w, hw⟩

/-- Wanting and consenting coincide exactly when the reading asks nothing of
the will point and nothing of information. So an agent can want and not consent
under every reading that asks for anything at all.

The provision `p0` and quality `q` only make the types inhabited. -/
theorem wantingIsConsentingIff (κ : ConsentReading Q) (p0 : P) (q : Q) :
    (∀ (a : Agent P Q) (informed : P → Prop) (p : P), a.Wants p → κ.Consents a informed p) ↔
      (∀ w, κ.region w) ∧ κ.needsInformed = false := by
  constructor
  · intro h
    refine ⟨fun w => ?_, ?_⟩
    · obtain ⟨w', hw', hr, _⟩ := h ⟨fun _ v => v = w⟩ (fun _ => True) p0 ⟨w, rfl⟩
      have hw'' : w' = w := hw'
      subst hw''
      exact hr
    · cases hk : κ.needsInformed with
      | false => rfl
      | true =>
        obtain ⟨_, _, _, hi⟩ := h ⟨fun _ _ => True⟩ (fun _ => False) p0
          ⟨⟨.present, ⟨.ephemeral, q⟩, .invariant⟩, trivial⟩
        exact (hi hk).elim
  · rintro ⟨hr, hk⟩ a informed p ⟨w, hw⟩
    exact ⟨w, hw, hr w, fun h => absurd (hk.symm.trans h) (by decide)⟩

/-- MODELLING, Claude's reading (Tyler's to change): consent is a want held at
the present point of the time axis, while informed. Relation and invariance
are left free. -/
def presentAndInformed (Q : Type) : ConsentReading Q :=
  ⟨fun w => w.time = .present, true⟩

/-- A will at the future point of the time axis. -/
def futurePoint (q : Q) : Will.Point Q :=
  ⟨.future, ⟨.ephemeral, q⟩, .invariant⟩

/-- A will at the present point of the time axis. -/
def presentPoint (q : Q) : Will.Point Q :=
  ⟨.present, ⟨.ephemeral, q⟩, .invariant⟩

/-- Under the reading, a want held only toward the future is not consent, even
when fully informed: the time axis alone separates them. -/
theorem futureWantIsNotConsent (p : P) (q : Q) (informed : P → Prop) :
    let a : Agent P Q := ⟨fun _ w => w = futurePoint q⟩
    a.Wants p ∧ ¬ (presentAndInformed Q).Consents a informed p := by
  refine ⟨⟨_, rfl⟩, ?_⟩
  rintro ⟨w, hw, hr, _⟩
  have hw' : w = futurePoint q := hw
  subst hw'
  exact absurd (show Will.TimeAxis.future = Will.TimeAxis.present from hr) (by decide)

/-- Under the reading, a present want without information is not consent:
information alone separates them. -/
theorem uninformedWantIsNotConsent (p : P) (q : Q) :
    let a : Agent P Q := ⟨fun _ w => w = presentPoint q⟩
    a.Wants p ∧ ¬ (presentAndInformed Q).Consents a (fun _ => False) p := by
  refine ⟨⟨_, rfl⟩, ?_⟩
  rintro ⟨_, _, _, hi⟩
  exact hi rfl

/-- The two sections joined: once the basis is learned false, no want toward
the provision is consent under the reading, whatever the agent wants. -/
theorem learnedDefectBlocksConsent (h : History C) (a : Agent P Q) (p : P) {n : Nat}
    (hl : h.LearnsBasisFalse n) :
    ¬ (presentAndInformed Q).Consents a (fun _ => h.InformedAt n) p := by
  rintro ⟨_, _, _, hi⟩
  exact hi rfl hl

/-- One unchanged want, consent before the basis is learned false and not
after. -/
theorem sameWantConsentsThenCannot (p : P) (q : Q) :
    let a : Agent P Q := ⟨fun _ w => w = presentPoint q⟩
    (presentAndInformed Q).Consents a (fun _ => witnessHistory.InformedAt 0) p ∧
      a.Wants p ∧
      ¬ (presentAndInformed Q).Consents a (fun _ => witnessHistory.InformedAt 1) p :=
  ⟨⟨presentPoint q, rfl, rfl, fun _ => witnessInformedAtConsent⟩, ⟨_, rfl⟩,
    learnedDefectBlocksConsent witnessHistory _ p witnessLearnsAtOne⟩

/-- Knowing the basis is false, believing it anyway, and still wanting the
provision: the want survives, consent does not. -/
theorem wantOutlastsConsentInFifthCase (p : P) (q : Q) :
    let a : Agent P Q := ⟨fun _ w => w = presentPoint q⟩
    KnowsFalseBelievesAnyway witnessSpace (witnessMind 1) .basis ∧ a.Wants p ∧
      ¬ (presentAndInformed Q).Consents a (fun _ => witnessHistory.InformedAt 1) p :=
  ⟨witnessKeepsBelievingAfterLearning, ⟨_, rfl⟩,
    learnedDefectBlocksConsent witnessHistory _ p witnessLearnsAtOne⟩

end InformedConsent
end Hyperethics
