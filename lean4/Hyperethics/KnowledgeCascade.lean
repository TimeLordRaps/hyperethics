/-
Hyperethics.KnowledgeCascade
Knowing and believing, ideas, decisions, will as time × relation × invariance,
and knowledge cascades.

Source: the working note "Knowledge cascades and will in hyperethics"
(Tyler Roost, 2026-12-12). It is not yet a `.hm` declaration, so nothing here is
counted among the layer axioms, and this module DECLARES NO AXIOM. Every result
below is about concrete or universally quantified data, and the audit holds each
one to Lean's own logical axioms and nothing of hyperethics.

THREE KINDS OF STATEMENT, AND THE DOCSTRINGS SAY WHICH IS WHICH.

  USER-DECLARED   Tyler's own statement, recorded as he made it.
  MODELLING       A choice this translation made to state the declaration in
                  Lean. Each one is a place the model could be wrong about what
                  Tyler meant, and is listed in `lean4/README.md`.
  CONJECTURE      A proposal the note marks as Claude's, not Tyler's. It is
                  stated as a PROPERTY an update rule may or may not have, never
                  as a theorem, and nothing below assumes it except where a
                  result names it as a hypothesis.

NAMING. The audit's `nd-good-from-immanence` guard forbids evaluative words in
declaration names unless `L0_creation.hm` or `L4_consent.hm` declares them. The
note's "good or bad" therefore appears as `Worth.worthy` / `Worth.unworthy`, and
its "values, preferences and goals" as the single field `weights`. The words are
Tyler's; only the identifiers are neutral.
-/

import Hyperethics.L2Will

namespace Hyperethics
namespace KnowledgeCascade

-- ===========================================================================
-- Section I: ONE CLAIM, THREE INGREDIENTS
-- ===========================================================================

/-- One mind's stance toward one claim.

USER-DECLARED: "Two things are tracked for any claim: whether it is true, and
whether you hold it. A third ingredient separates knowing from merely believing
correctly: first-person access, meaning you can see from your own frame that the
claim is true."

MODELLING: each ingredient is all-or-nothing. The note leaves open whether
first-person access can be partial; a `Bool` answers "no" for now. -/
structure Stance where
  truth : Bool
  held : Bool
  seen : Bool
deriving DecidableEq, Repr

/-- A stance is admissible when what is seen as true from the first-person frame
is true and held.

MODELLING: "see from your own frame that the claim is true" is read as factive
(nothing false is seen as true) and as lying inside belief (the one row of the
note's table with access also has belief). Both readings come from the note's
wording and table; neither is stated by Tyler as a rule. -/
def Stance.Admissible (s : Stance) : Prop :=
  s.seen = true → s.truth = true ∧ s.held = true

/-- The cases of one claim.

USER-DECLARED: the first four, by name and by row, from the note's table.

MODELLING: `unheldFalsehood` (false and not held) is the fifth admissible row of
the same space. The note's table does not name it; it is added because without it
the cases would not cover the space. Tyler's own fifth case, knowing a claim is
false and believing it anyway, is NOT a row here: it relates two claims and two
channels, and is `KnowsFalseBelievesAnyway` in Section II. -/
inductive Case where
  | known
  | trueUnknownBelief
  | unheldTruth
  | falseBelief
  | unheldFalsehood
deriving DecidableEq, Repr

/-- Read a stance's case off its ingredients. -/
def classify (s : Stance) : Case :=
  match s.truth, s.held, s.seen with
  | true, true, true => .known
  | true, true, false => .trueUnknownBelief
  | true, false, _ => .unheldTruth
  | false, true, _ => .falseBelief
  | false, false, _ => .unheldFalsehood

/-- The row of the table that defines each case. -/
def rowOf : Case → Stance
  | .known => ⟨true, true, true⟩
  | .trueUnknownBelief => ⟨true, true, false⟩
  | .unheldTruth => ⟨true, false, false⟩
  | .falseBelief => ⟨false, true, false⟩
  | .unheldFalsehood => ⟨false, false, false⟩

/-- Every case's defining row is admissible, so every case occurs. -/
theorem rowsAreAdmissible : ∀ k : Case, (rowOf k).Admissible := by
  intro k
  cases k <;> intro h <;> first | exact ⟨rfl, rfl⟩ | exact absurd h (by decide)

/-- Classifying a case's row returns that case. -/
theorem classifyRecoversRow : ∀ k : Case, classify (rowOf k) = k := by
  intro k; cases k <;> rfl

/-- Every admissible stance IS the row of its case. With the two results above,
`classify` and `rowOf` are inverse bijections between the admissible stances and
the five cases: the cases partition the admissible space, and each block holds
exactly one stance. The three inadmissible stances are the ones seen as true
without being true and held. -/
theorem admissibleStanceIsItsRow : ∀ s : Stance, s.Admissible → s = rowOf (classify s) := by
  intro s h
  cases s with
  | mk t b a =>
    cases t <;> cases b <;> cases a <;>
      first
      | rfl
      | (have h' := h rfl; exact absurd h' (by decide))

/-- Two admissible stances in the same case are the same stance. -/
theorem sameCaseSameStance (s s' : Stance) (hs : s.Admissible) (hs' : s'.Admissible)
    (h : classify s = classify s') : s = s' := by
  rw [admissibleStanceIsItsRow s hs, admissibleStanceIsItsRow s' hs', h]

/-- A stance is classified as known exactly when it is true, held and seen. -/
theorem knownIffAllThree (s : Stance) :
    classify s = .known ↔ s.truth = true ∧ s.held = true ∧ s.seen = true := by
  cases s with
  | mk t b a => cases t <;> cases b <;> cases a <;> decide

/-- Known implies true and believed. -/
theorem knownImpliesTrueAndHeld (s : Stance) (h : classify s = .known) :
    s.truth = true ∧ s.held = true :=
  let ⟨ht, hb, _⟩ := (knownIffAllThree s).1 h
  ⟨ht, hb⟩

/-- First-person access is what separates knowing from a true belief: the two
rows agree on truth and on holding and differ only in being seen. -/
theorem accessSeparatesKnowingFromLuck :
    (rowOf .known).truth = (rowOf .trueUnknownBelief).truth ∧
      (rowOf .known).held = (rowOf .trueUnknownBelief).held ∧
      (rowOf .known).seen ≠ (rowOf .trueUnknownBelief).seen := by decide

/-- In an admissible stance a false claim is never seen as true. -/
theorem falseIsNeverSeen (s : Stance) (hs : s.Admissible) (hf : s.truth = false) :
    s.seen = false := by
  cases ha : s.seen with
  | false => rfl
  | true =>
    have ht := (hs ha).1
    rw [hf] at ht
    exact absurd ht (by decide)

-- ===========================================================================
-- Section II: TWO CHANNELS, AND KNOWING FALSE WHILE BELIEVING ANYWAY
-- ===========================================================================

/-- Claims with a negation, and a world that settles their truth.

MODELLING: one world, two-valued truth, and a negation that flips it. -/
structure ClaimSpace (C : Type) where
  neg : C → C
  truth : C → Bool
  truthNeg : ∀ c, truth (neg c) = !truth c

/-- What one channel holds and what it sees as true. -/
structure View (C : Type) where
  held : C → Bool
  seen : C → Bool

variable {C : Type}

/-- A view's stance toward one claim. -/
def View.stance (S : ClaimSpace C) (v : View C) (c : C) : Stance :=
  ⟨S.truth c, v.held c, v.seen c⟩

/-- Every stance the view takes is admissible. -/
def View.Admissible (S : ClaimSpace C) (v : View C) : Prop :=
  ∀ c, (v.stance S c).Admissible

/-- The view never holds a claim together with its negation.

Stated over a bare negation rather than a `ClaimSpace` so that the same
discipline applies to ideas in Section III, which sit on a worth axis and carry
no truth. -/
def View.Consistent (neg : C → C) (v : View C) : Prop :=
  ∀ c, ¬ (v.held c = true ∧ v.held (neg c) = true)

/-- The view knows the claim: true, held and seen. -/
def View.Knows (S : ClaimSpace C) (v : View C) (c : C) : Prop :=
  classify (v.stance S c) = .known

/-- Where an attitude comes from.

USER-DECLARED, from the example: "knowledge (reasoned from the outcome) and
belief (anchored in direct experience) come from different sources, and neither
overrides the other."

MODELLING: exactly two channels. The note names these two sources; it does not
say there are no others. -/
inductive Channel where
  | experience
  | reasoning
deriving DecidableEq, Repr

/-- A mind: one view per channel, over the same world. -/
structure Mind (C : Type) where
  view : Channel → View C

/-- Some channel knows the claim. -/
def Mind.Knows (S : ClaimSpace C) (m : Mind C) (c : C) : Prop :=
  ∃ ch, (m.view ch).Knows S c

/-- Some channel holds the claim. -/
def Mind.Believes (m : Mind C) (c : C) : Prop :=
  ∃ ch, (m.view ch).held c = true

/-- USER-DECLARED: "You can know something is not true and believe it anyway."

The mind knows the claim's negation and believes the claim. -/
def KnowsFalseBelievesAnyway (S : ClaimSpace C) (m : Mind C) (c : C) : Prop :=
  m.Knows S (S.neg c) ∧ m.Believes c

/-- A consistent channel cannot both know a claim is false and hold the claim.

This is where the hypothesis does the work: knowing the negation means holding
the negation, and consistency forbids holding both. -/
theorem oneChannelCannotKnowFalseAndBelieve (S : ClaimSpace C) (v : View C)
    (hv : v.Consistent S.neg) (c : C) :
    ¬ (v.Knows S (S.neg c) ∧ v.held c = true) := by
  intro ⟨hk, hb⟩
  have hn : v.held (S.neg c) = true := ((knownIffAllThree _).1 hk).2.1
  exact hv c ⟨hb, hn⟩

/-- When every channel is consistent, the fifth case puts the knowing and the
believing in DIFFERENT channels. -/
theorem fifthCaseSplitsChannels (S : ClaimSpace C) (m : Mind C)
    (hm : ∀ ch, (m.view ch).Consistent S.neg) (c : C)
    (h : KnowsFalseBelievesAnyway S m c) :
    ∃ k b, k ≠ b ∧ (m.view k).Knows S (S.neg c) ∧ (m.view b).held c = true := by
  obtain ⟨⟨k, hk⟩, ⟨b, hb⟩⟩ := h
  refine ⟨k, b, ?_, hk, hb⟩
  intro hkb
  subst hkb
  exact oneChannelCannotKnowFalseAndBelieve S (m.view k) (hm k) c ⟨hk, hb⟩

/-- Collapse the two channels into one consistent view and the fifth case
becomes impossible. -/
theorem collapsedMindExcludesFifthCase (S : ClaimSpace C) (m : Mind C) (v : View C)
    (hcollapse : ∀ ch, m.view ch = v) (hv : v.Consistent S.neg) (c : C) :
    ¬ KnowsFalseBelievesAnyway S m c := by
  intro ⟨⟨k, hk⟩, ⟨b, hb⟩⟩
  rw [hcollapse k] at hk
  rw [hcollapse b] at hb
  exact oneChannelCannotKnowFalseAndBelieve S v hv c ⟨hk, hb⟩

/-- In the fifth case the believed claim is false. -/
theorem fifthCaseClaimIsFalse (S : ClaimSpace C) (m : Mind C) (c : C)
    (h : KnowsFalseBelievesAnyway S m c) : S.truth c = false := by
  obtain ⟨⟨k, hk⟩, _⟩ := h
  have ht : S.truth (S.neg c) = true := ((knownIffAllThree _).1 hk).1
  rw [S.truthNeg] at ht
  cases hc : S.truth c with
  | false => rfl
  | true => rw [hc] at ht; exact absurd ht (by decide)

/-- In the fifth case the believing channel's stance is a false belief: the
fifth case refines the table's fourth row rather than escaping the table. -/
theorem fifthCaseBeliefIsAFalseBelief (S : ClaimSpace C) (m : Mind C) (c : C)
    (h : KnowsFalseBelievesAnyway S m c) :
    ∃ b, classify ((m.view b).stance S c) = .falseBelief := by
  have hf := fifthCaseClaimIsFalse S m c h
  obtain ⟨_, ⟨b, hb⟩⟩ := h
  refine ⟨b, ?_⟩
  simp [classify, View.stance, hf, hb]

/-- The two claims of Tyler's example. -/
inductive TreeClaim where
  | passedThrough
  | couldNotHavePassedThrough
deriving DecidableEq, Repr

/-- Each tree claim negates the other. -/
def TreeClaim.neg : TreeClaim → TreeClaim
  | .passedThrough => .couldNotHavePassedThrough
  | .couldNotHavePassedThrough => .passedThrough

/-- MODELLING: knowledge is factive, so a model in which the reasoning channel
KNOWS the passage was impossible must make "passed through" false. This settles
nothing about what happened; it is what the note's word "knowing" costs in this
model. -/
def treeSpace : ClaimSpace TreeClaim where
  neg := TreeClaim.neg
  truth
    | .passedThrough => false
    | .couldNotHavePassedThrough => true
  truthNeg := by intro c; cases c <;> rfl

/-- Tyler's example as a mind: experience holds what was seen, reasoning holds
and sees the impossibility. -/
def treeMind : Mind TreeClaim where
  view
    | .experience =>
      { held := fun c => c == .passedThrough, seen := fun _ => false }
    | .reasoning =>
      { held := fun c => c == .couldNotHavePassedThrough,
        seen := fun c => c == .couldNotHavePassedThrough }

/-- Both channels of the example are admissible and consistent. -/
theorem treeMindIsAdmissibleAndConsistent :
    ∀ ch, (treeMind.view ch).Admissible treeSpace ∧
      (treeMind.view ch).Consistent treeSpace.neg := by
  intro ch
  cases ch <;> refine ⟨?_, ?_⟩ <;> intro c <;> cases c <;>
    (try unfold Stance.Admissible) <;> decide

/-- And the example is an instance of the fifth case. -/
theorem treeMindKnowsFalseBelievesAnyway :
    KnowsFalseBelievesAnyway treeSpace treeMind .passedThrough :=
  ⟨⟨.reasoning, by unfold View.Knows; decide⟩, ⟨.experience, by decide⟩⟩

/-- THE CENTRAL RESULT OF THIS SECTION.

The fifth case is consistent, with every channel admissible and consistent, and
it is consistent only because experience and reasoning are separate channels:
any single consistent view excludes it. Belief is not a weaker form of
knowledge here; it can stand against it, from another source. -/
theorem fifthCaseIsConsistentOnlyAcrossChannels :
    (∃ (S : ClaimSpace TreeClaim) (m : Mind TreeClaim),
        (∀ ch, (m.view ch).Admissible S ∧ (m.view ch).Consistent S.neg) ∧
        KnowsFalseBelievesAnyway S m .passedThrough) ∧
      (∀ (D : Type) (S : ClaimSpace D) (v : View D) (d : D),
        v.Consistent S.neg → ¬ (v.Knows S (S.neg d) ∧ v.held d = true)) :=
  ⟨⟨treeSpace, treeMind, treeMindIsAdmissibleAndConsistent, treeMindKnowsFalseBelievesAnyway⟩,
    fun _ S v d hv => oneChannelCannotKnowFalseAndBelieve S v hv d⟩

-- ===========================================================================
-- Section III: IDEAS
-- ===========================================================================

/-- USER-DECLARED: "Ideas sit on a value axis rather than a truth axis. An idea
is something you can believe is good or bad." The two directions of worth. -/
inductive Worth where
  | worthy
  | unworthy
deriving DecidableEq, Repr

/-- The opposite worth. -/
def Worth.flip : Worth → Worth
  | .worthy => .unworthy
  | .unworthy => .worthy

/-- What a channel believes about the worth of ideas. No truth assignment: the
worth axis is not the truth axis. -/
structure IdeaView (I : Type) where
  holds : I → Worth → Bool

variable {I : Type}

/-- USER-DECLARED: "holding an idea means holding a belief about its worth." -/
def IdeaView.HoldsIdea (v : IdeaView I) (i : I) : Prop :=
  ∃ w, v.holds i w = true

/-- Never both worthy and unworthy. -/
def IdeaView.Consistent (v : IdeaView I) : Prop :=
  ∀ i, ¬ (v.holds i .worthy = true ∧ v.holds i .unworthy = true)

/-- The rating a view gives an idea, if any. -/
def IdeaView.rating (v : IdeaView I) (i : I) : Option Worth :=
  if v.holds i .worthy then some .worthy
  else if v.holds i .unworthy then some .unworthy
  else none

/-- Ideas as beliefs: an idea view is a view over worth-claims, and seeing plays
no part because worth carries no truth. -/
def IdeaView.asView (v : IdeaView I) : View (I × Worth) :=
  ⟨fun p => v.holds p.1 p.2, fun _ => false⟩

/-- Holding ideas obeys the same consistency discipline as holding beliefs, with
flipping worth in place of negation. -/
theorem ideaConsistencyIsBeliefConsistency (v : IdeaView I) :
    v.Consistent ↔ v.asView.Consistent (fun p => (p.1, p.2.flip)) := by
  constructor
  · intro hv ⟨i, w⟩ h
    cases w with
    | worthy => exact hv i h
    | unworthy => exact hv i ⟨h.2, h.1⟩
  · intro hv i h
    exact hv (i, .worthy) h

/-- An idea is held exactly when it is rated. -/
theorem holdsIdeaIffRated (v : IdeaView I) (i : I) :
    v.HoldsIdea i ↔ (v.rating i).isSome = true := by
  unfold IdeaView.HoldsIdea IdeaView.rating
  cases h1 : v.holds i .worthy <;> cases h2 : v.holds i .unworthy <;> simp
  · intro w; cases w <;> simp_all
  · exact ⟨.unworthy, h2⟩
  · exact ⟨.worthy, h1⟩
  · exact ⟨.worthy, h1⟩

/-- In a consistent view the rating says exactly what is held. -/
theorem ratingFaithful (v : IdeaView I) (hv : v.Consistent) (i : I) (w : Worth) :
    v.rating i = some w ↔ v.holds i w = true := by
  unfold IdeaView.rating
  have hc := hv i
  cases h1 : v.holds i .worthy <;> cases h2 : v.holds i .unworthy <;> cases w <;>
    simp_all

/-- Without consistency the rating can hide a held worth-belief, so the
hypothesis above is needed. -/
theorem ratingNeedsConsistency :
    ∃ v : IdeaView Unit, v.holds () .unworthy = true ∧ v.rating () ≠ some .unworthy :=
  ⟨⟨fun _ _ => true⟩, rfl, by decide⟩

-- ===========================================================================
-- Section IV: WILL AS TIME × RELATION × INVARIANCE
-- ===========================================================================

/-- USER-DECLARED: "Time: past, present and future." -/
inductive TimeAxis where
  | past
  | present
  | future
deriving DecidableEq, Repr

/-- USER-DECLARED: "A relation can progress indefinitely, ephemerally, or with
some frequency."

MODELLING: a frequency is a natural number in an unstated unit. -/
inductive Progression where
  | ephemeral
  | indefinite
  | periodic (frequency : Nat)
deriving DecidableEq, Repr

/-- USER-DECLARED: "how a will relates to its object over time ... and it has
qualities such as coherence and resonance."

MODELLING: the qualities are a type parameter `Q`. The note leaves open which
qualities belong here beyond frequency, coherence and resonance, so no structure
is imposed on them. -/
structure Relation (Q : Type) where
  progression : Progression
  qualities : Q

/-- USER-DECLARED: "Invariance: whether a will holds steady or varies."

MODELLING: two-valued. The source's own name `variable` is escaped, as in
`Hyperethics.Will.Component`. -/
inductive Invariance where
  | invariant
  | «variable»
deriving DecidableEq, Repr

/-- USER-DECLARED: "will is time × relation × invariance, and each will is a
point in that space." -/
structure WillPoint (Q : Type) where
  time : TimeAxis
  relation : Relation Q
  invariance : Invariance

/-- The point's three coordinates. -/
def WillPoint.toTriple {Q : Type} (w : WillPoint Q) : TimeAxis × Relation Q × Invariance :=
  (w.time, w.relation, w.invariance)

/-- The point at three coordinates. -/
def WillPoint.ofTriple {Q : Type} (t : TimeAxis × Relation Q × Invariance) : WillPoint Q :=
  ⟨t.1, t.2.1, t.2.2⟩

/-- A will is exactly its three coordinates: nothing more, nothing fewer. -/
theorem willIsTheProduct (Q : Type) :
    (∀ w : WillPoint Q, WillPoint.ofTriple w.toTriple = w) ∧
      (∀ t : TimeAxis × Relation Q × Invariance, (WillPoint.ofTriple t).toTriple = t) :=
  ⟨fun ⟨_, _, _⟩ => rfl, fun ⟨_, _, _⟩ => rfl⟩

/-- The three axes do not collapse: invariance is not a function of time and
relation. Tyler stated three axes; this is the check that the model keeps three. -/
theorem invarianceIsNotFixedByTimeAndRelation {Q : Type} (q : Q) :
    ¬ ∃ f : TimeAxis → Relation Q → Invariance,
      ∀ w : WillPoint Q, w.invariance = f w.time w.relation := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.present, ⟨.ephemeral, q⟩, .invariant⟩
  have h2 := hf ⟨.present, ⟨.ephemeral, q⟩, .«variable»⟩
  have h : Invariance.invariant = Invariance.«variable» := h1.trans h2.symm
  exact absurd h (by decide)

/-- Nor is time a function of relation and invariance. -/
theorem timeIsNotFixedByRelationAndInvariance {Q : Type} (q : Q) :
    ¬ ∃ f : Relation Q → Invariance → TimeAxis,
      ∀ w : WillPoint Q, w.time = f w.relation w.invariance := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.past, ⟨.indefinite, q⟩, .invariant⟩
  have h2 := hf ⟨.future, ⟨.indefinite, q⟩, .invariant⟩
  have h : TimeAxis.past = TimeAxis.future := h1.trans h2.symm
  exact absurd h (by decide)

/-- Nor is a relation's progression a function of time and invariance. -/
theorem progressionIsNotFixedByTimeAndInvariance {Q : Type} (q : Q) :
    ¬ ∃ f : TimeAxis → Invariance → Progression,
      ∀ w : WillPoint Q, w.relation.progression = f w.time w.invariance := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.present, ⟨.ephemeral, q⟩, .«variable»⟩
  have h2 := hf ⟨.present, ⟨.indefinite, q⟩, .«variable»⟩
  have h : Progression.ephemeral = Progression.indefinite := h1.trans h2.symm
  exact absurd h (by decide)

/-- USER-DECLARED illustration: "A lifelong vow: anchored in the past,
indefinite, invariant." Read as a region of the space, not a single point,
because the illustration fixes no qualities. -/
def IsLifelongVow {Q : Type} (w : WillPoint Q) : Prop :=
  w.time = .past ∧ w.relation.progression = .indefinite ∧ w.invariance = .invariant

/-- USER-DECLARED illustration: "A passing mood: present, ephemeral, variable." -/
def IsPassingMood {Q : Type} (w : WillPoint Q) : Prop :=
  w.time = .present ∧ w.relation.progression = .ephemeral ∧ w.invariance = .«variable»

/-- USER-DECLARED illustration: "A habit: periodic, either steady or drifting."
The illustration fixes no time, so neither does the region. -/
def IsHabit {Q : Type} (w : WillPoint Q) : Prop :=
  ∃ f, w.relation.progression = .periodic f

/-- A vow and a mood differ on every one of the three axes. -/
theorem vowAndMoodDifferOnEveryAxis {Q : Type} (v m : WillPoint Q)
    (hv : IsLifelongVow v) (hm : IsPassingMood m) :
    v.time ≠ m.time ∧ v.relation.progression ≠ m.relation.progression ∧
      v.invariance ≠ m.invariance := by
  obtain ⟨vt, vp, vi⟩ := hv
  obtain ⟨mt, mp, mi⟩ := hm
  rw [vt, vp, vi, mt, mp, mi]
  decide

/-- A habit is neither a vow nor a mood: it differs from both on the relation
axis. -/
theorem habitIsNeitherVowNorMood {Q : Type} (w : WillPoint Q) (h : IsHabit w) :
    ¬ IsLifelongVow w ∧ ¬ IsPassingMood w := by
  obtain ⟨f, hf⟩ := h
  refine ⟨fun ⟨_, hp, _⟩ => ?_, fun ⟨_, hp, _⟩ => ?_⟩
  · rw [hf] at hp; exact Progression.noConfusion hp
  · rw [hf] at hp; exact Progression.noConfusion hp

/-- "Either steady or drifting": the habit region meets both ends of the
invariance axis. -/
theorem habitSpansInvariance {Q : Type} (q : Q) (f : Nat) :
    ∃ s d : WillPoint Q, IsHabit s ∧ IsHabit d ∧
      s.invariance = .invariant ∧ d.invariance = .«variable» :=
  ⟨⟨.present, ⟨.periodic f, q⟩, .invariant⟩, ⟨.present, ⟨.periodic f, q⟩, .«variable»⟩,
    ⟨f, rfl⟩, ⟨f, rfl⟩, rfl, rfl⟩

-- ---------------------------------------------------------------------------
-- The bridge to Layer 2's six components
-- ---------------------------------------------------------------------------

/-- The three axes, as names. -/
inductive Axis where
  | time
  | relation
  | invariance
deriving DecidableEq, Repr

/-- MODELLING: which axis each of L2's six USER-DECLARED components lies on. The
three temporal components lie on time, `relational` on relation, and `invariant`
and `variable` on invariance. -/
def axisOf : Will.Component → Axis
  | .past => .time
  | .present => .time
  | .future => .time
  | .relational => .relation
  | .invariant => .invariance
  | .«variable» => .invariance

/-- The time axis is exactly L2's temporal chain, in order. -/
theorem timeAxisIsTheTemporalChain :
    Will.components.filter (fun c => axisOf c == .time) = Will.temporalChain := by decide

/-- The other two axes hold `relational` and the invariant/variable pair. -/
theorem relationAndInvarianceComponents :
    Will.components.filter (fun c => axisOf c == .relation) = [.relational] ∧
      Will.components.filter (fun c => axisOf c == .invariance) =
        [.invariant, .«variable»] := by decide

/-- The three axes do NOT refine L2's role division. `relational` and
`invariant` share a role (coefficient) but lie on different axes, while
`invariant` and `variable` share an axis but have different roles (coefficient
and driving). The two decompositions cut across each other, so neither can be
read off the other. -/
theorem axesCutAcrossRoles :
    (Will.roleOf .relational = Will.roleOf .invariant ∧
        axisOf .relational ≠ axisOf .invariant) ∧
      (axisOf .invariant = axisOf .«variable» ∧
        Will.roleOf .invariant ≠ Will.roleOf .«variable») := by decide

-- ===========================================================================
-- Section V: DECISIONS
-- ===========================================================================

/-- USER-DECLARED: "Decisions draw on knowledge, beliefs and ideas, weighted by
four further inputs: values, preferences, goals and will."

MODELLING: `weights` carries values, preferences and goals together; will is its
own field. The note leaves open how they interact with will's three axes, so a
decision rule is any function of these inputs. -/
structure DecisionInputs (K B R W Q : Type) where
  knowledge : K
  beliefs : B
  ideas : R
  weights : W
  will : WillPoint Q

-- ===========================================================================
-- Section VI: KNOWLEDGE CASCADES
-- ===========================================================================

/-- What a cascade can reach from a seed of new knowledge, following the links
"learning this makes that knowable".

MODELLING: a cascade is the closure of the seed under a link relation `E`. -/
inductive Reach (E : C → C → Prop) (K : C → Prop) : C → Prop where
  | seed {c : C} : K c → Reach E K c
  | link {c d : C} : Reach E K c → E c d → Reach E K d

/-- One step of a cascade: keep what is known, add what one link reaches. -/
def step (E : C → C → Prop) (K : C → Prop) : C → Prop :=
  fun d => K d ∨ ∃ c, K c ∧ E c d

/-- The cascade after `n` steps.

MODELLING: an AGGREGATING cascade, which adds and never retracts. The note says
new knowledge "changes what you can believe"; retraction is not modelled here,
and `retractionNeedsNonMonotoneStages` shows where it would enter. -/
def cascade (E : C → C → Prop) (K : C → Prop) : Nat → C → Prop
  | 0 => K
  | n + 1 => step E (cascade E K n)

/-- A longer cascade reaches at least what a shorter one did. -/
theorem cascadeMonotoneInSteps {E : C → C → Prop} {K : C → Prop} {n m : Nat}
    (h : n ≤ m) : ∀ d, cascade E K n d → cascade E K m d := by
  induction h with
  | refl => exact fun _ hd => hd
  | step _ ih => exact fun d hd => Or.inl (ih d hd)

/-- Learning more never makes a cascade reach less. -/
theorem cascadeMonotoneInSeed {E : C → C → Prop} {K K' : C → Prop}
    (hK : ∀ c, K c → K' c) : ∀ n d, cascade E K n d → cascade E K' n d
  | 0, d, h => hK d h
  | n + 1, d, h => by
    rcases h with h | ⟨c, hc, hcd⟩
    · exact Or.inl (cascadeMonotoneInSeed hK n d h)
    · exact Or.inr ⟨c, cascadeMonotoneInSeed hK n c hc, hcd⟩

/-- Everything a cascade reaches is reachable from the seed. -/
theorem cascadeSound {E : C → C → Prop} {K : C → Prop} :
    ∀ n d, cascade E K n d → Reach E K d
  | 0, _, h => Reach.seed h
  | n + 1, d, h => by
    rcases h with h | ⟨c, hc, hcd⟩
    · exact cascadeSound n d h
    · exact Reach.link (cascadeSound n c hc) hcd

/-- Everything reachable from the seed is reached by some finite cascade. With
`cascadeSound`, the step-indexed cascade converges to reachability. -/
theorem cascadeComplete {E : C → C → Prop} {K : C → Prop} {d : C}
    (h : Reach E K d) : ∃ n, cascade E K n d := by
  induction h with
  | seed hc => exact ⟨0, hc⟩
  | link _ hcd ih =>
    obtain ⟨n, hn⟩ := ih
    exact ⟨n + 1, Or.inr ⟨_, hn, hcd⟩⟩

/-- Every link stays within its layer. -/
def LayerPreserving {L : Type} (layer : C → L) (E : C → C → Prop) : Prop :=
  ∀ a b, E a b → layer a = layer b

/-- Every reached claim either shares a layer with some seed claim, or the
cascade used a link between layers. -/
theorem reachTracesLayer {L : Type} [DecidableEq L] (layer : C → L)
    {E : C → C → Prop} {K : C → Prop} {d : C} (h : Reach E K d) :
    (∃ c, K c ∧ layer c = layer d) ∨ ∃ a b, E a b ∧ layer a ≠ layer b := by
  induction h with
  | seed hc => exact Or.inl ⟨_, hc, rfl⟩
  | @link c d _ hcd ih =>
    rcases ih with ⟨c0, hc0, hl⟩ | hx
    · by_cases hcdL : layer c = layer d
      · exact Or.inl ⟨c0, hc0, hl.trans hcdL⟩
      · exact Or.inr ⟨c, d, hcd, hcdL⟩
    · exact Or.inr hx

/-- With only within-layer links, a cascade stays on its seed's layers. -/
theorem layerConfinement {L : Type} [DecidableEq L] (layer : C → L)
    {E : C → C → Prop} {K : C → Prop} (hE : LayerPreserving layer E) {d : C}
    (h : Reach E K d) : ∃ c, K c ∧ layer c = layer d :=
  (reachTracesLayer layer h).elim id (fun ⟨a, b, hab, hne⟩ => absurd (hE a b hab) hne)

/-- USER-DECLARED: "In a hyperfield the cascade passes between layers rather than
staying within one." A cascade that reaches a layer none of its seed lies on has
crossed a link between layers. -/
theorem crossingLayersNeedsACrossLink {L : Type} [DecidableEq L] (layer : C → L)
    {E : C → C → Prop} {K : C → Prop} {d : C} (h : Reach E K d)
    (hfar : ∀ c, K c → layer c ≠ layer d) : ∃ a b, E a b ∧ layer a ≠ layer b :=
  (reachTracesLayer layer h).elim (fun ⟨c, hc, hl⟩ => absurd hl (hfar c hc)) id

/-- And cascades do cross layers when such a link exists: a two-layer model in
which a seed on one layer reaches the other. -/
theorem cascadesCanCrossLayers :
    ∃ (E : Bool → Bool → Prop) (K : Bool → Prop),
      Reach E K true ∧ ∀ c, K c → c ≠ true :=
  ⟨fun a b => a = false ∧ b = true, fun c => c = false,
    Reach.link (Reach.seed rfl) ⟨rfl, rfl⟩,
    fun c hc => by rw [hc]; decide⟩

/-- The downstream stages of a cascade: new knowledge changes what can be
believed, which re-rates ideas.

USER-DECLARED: "New knowledge changes what you can believe, which re-rates your
ideas, which moves your decisions." -/
structure Pipeline (C B I : Type) where
  believable : (C → Prop) → B → Prop
  rerate : (B → Prop) → I → Prop

/-- The ideas a body of knowledge leads to. -/
def Pipeline.ideasOf {B : Type} (P : Pipeline C B I) (K : C → Prop) : I → Prop :=
  P.rerate (P.believable K)

/-- Both stages are monotone: more input never yields less output.

MODELLING: a CONDITION, not a law. The note does not say stages are monotone. -/
def Pipeline.StagesMonotone {B : Type} (P : Pipeline C B I) : Prop :=
  (∀ K K' : C → Prop, (∀ c, K c → K' c) → ∀ b, P.believable K b → P.believable K' b) ∧
    (∀ X Y : B → Prop, (∀ b, X b → Y b) → ∀ i, P.rerate X i → P.rerate Y i)

/-- Cascade monotonicity, under the stated condition: with monotone stages, a
longer cascade never drops an idea a shorter one rated. -/
theorem longerCascadeKeepsRatedIdeas {B : Type} (P : Pipeline C B I)
    (hP : P.StagesMonotone) {E : C → C → Prop} {K : C → Prop} {n m : Nat}
    (h : n ≤ m) : ∀ i, P.ideasOf (cascade E K n) i → P.ideasOf (cascade E K m) i :=
  hP.2 _ _ (hP.1 _ _ (cascadeMonotoneInSteps h))

/-- The condition is needed: with a non-monotone belief stage a longer cascade
can drop a rated idea. This is where revision, which the aggregating cascade
does not model, would enter. -/
theorem retractionNeedsNonMonotoneStages :
    ∃ (P : Pipeline Bool Bool Bool) (E : Bool → Bool → Prop) (K : Bool → Prop),
      P.ideasOf (cascade E K 0) true ∧ ¬ P.ideasOf (cascade E K 1) true := by
  refine ⟨⟨fun K _ => ¬ K true, fun X i => X i⟩,
    fun a b => a = false ∧ b = true, fun c => c = false, ?_, ?_⟩
  · intro h
    exact absurd (show true = false from h) (by decide)
  · intro h
    exact h (Or.inr ⟨false, rfl, rfl, rfl⟩)

-- ---------------------------------------------------------------------------
-- The invariance conjecture
-- ---------------------------------------------------------------------------

/-- CONJECTURE, marked in the note as Claude's and NOT Tyler's: "A will's
position on the invariance axis plausibly sets how far a cascade can move it: an
invariant will resists the cascade, a variable one follows it."

Stated as a property of an update rule `move`, which says how a cascade event
moves a will. It is never assumed below except as a named hypothesis. -/
def InvariantWillsHold {Q S : Type} (move : WillPoint Q → S → WillPoint Q) : Prop :=
  ∀ w s, w.invariance = .invariant → move w s = w

/-- A will after a sequence of cascade events. -/
def moveAll {Q S : Type} (move : WillPoint Q → S → WillPoint Q) (w : WillPoint Q)
    (ss : List S) : WillPoint Q :=
  ss.foldl move w

/-- IF the conjecture holds, an invariant will is unchanged by any sequence of
cascade events. -/
theorem invariantWillSurvivesAnyCascade {Q S : Type} {move : WillPoint Q → S → WillPoint Q}
    (h : InvariantWillsHold move) :
    ∀ (ss : List S) (w : WillPoint Q), w.invariance = .invariant → moveAll move w ss = w
  | [], _, _ => rfl
  | s :: ss, w, hw => by
    show List.foldl move (move w s) ss = w
    rw [h w s hw]
    exact invariantWillSurvivesAnyCascade h ss w hw

/-- IF the conjecture holds, a cascade moves an invariant-willed decision only
through knowledge, beliefs, ideas or weights, never through the will. -/
theorem invariantWillLeavesDecisionToOtherInputs {K B R W Q S D : Type}
    {move : WillPoint Q → S → WillPoint Q} (h : InvariantWillsHold move)
    (settle : DecisionInputs K B R W Q → D) (x : DecisionInputs K B R W Q)
    (hx : x.will.invariance = .invariant) (ss : List S) :
    settle { x with will := moveAll move x.will ss } = settle x := by
  rw [invariantWillSurvivesAnyCascade h ss x.will hx]

/-- The conjecture is a real constraint: some update rules break it. -/
theorem conjectureIsNotForced :
    ∃ move : WillPoint Unit → Unit → WillPoint Unit, ¬ InvariantWillsHold move := by
  refine ⟨fun w _ => { w with invariance := .«variable» }, ?_⟩
  intro h
  have h' := congrArg WillPoint.invariance (h ⟨.past, ⟨.indefinite, ()⟩, .invariant⟩ () rfl)
  exact absurd h' (by decide)

/-- And it does not freeze every will: a rule can satisfy it while moving a
variable will. -/
theorem conjectureAllowsMovingVariableWills :
    ∃ move : WillPoint Unit → Unit → WillPoint Unit,
      InvariantWillsHold move ∧ ∃ w s, move w s ≠ w := by
  refine ⟨fun w _ => match w.invariance with
      | .invariant => w
      | .«variable» => { w with time := .future }, ?_, ?_⟩
  · intro w s hw
    show (match w.invariance with
      | .invariant => w
      | .«variable» => { w with time := .future }) = w
    rw [hw]
  · refine ⟨⟨.present, ⟨.ephemeral, ()⟩, .«variable»⟩, (), ?_⟩
    intro h
    have h' := congrArg WillPoint.time h
    exact absurd h' (by decide)

end KnowledgeCascade
end Hyperethics
