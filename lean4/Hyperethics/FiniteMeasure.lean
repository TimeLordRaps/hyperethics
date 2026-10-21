/-
FORM: finite nonnegative numerator sums, at any fixed positive denominator.
FRAME: assigning alternatives, masses, reachability and ethical interpretation.

The domain is an explicit finite enumeration. For a set interpretation its
entries must represent distinct alternatives; the algebra also holds when the
enumeration repeats entries, without claiming those repeats are distinct choices.
No hyperethics axiom or native Space/Direction bridge is imported.
-/
import Std.Tactic

namespace Hyperethics.FiniteMeasure

/-- One positive common denominator for exact nonnegative rational masses. -/
structure CommonScale where
  denominator : Nat
  positive : 0 < denominator

/-- Numerator sum; each selected entry contributes its nonnegative weight. -/
def mass {α : Type u} : List α → (α → Nat) → (α → Bool) → Nat
  | [], _, _ => 0
  | x :: xs, weight, selected =>
      (if selected x then weight x else 0) + mass xs weight selected

/-- Exact rational representation as numerator/positive common denominator.
No normalization or conversion to Python Fraction is asserted by this definition. -/
def scaledMass {α : Type u} (scale : CommonScale) (xs : List α)
    (weight : α → Nat) (selected : α → Bool) : Nat × Nat :=
  (mass xs weight selected, scale.denominator)

theorem massEmptyDomain {α : Type u} (weight : α → Nat) (p : α → Bool) :
    mass [] weight p = 0 := rfl

theorem massEmpty {α : Type u} (xs : List α) (weight : α → Nat) :
    mass xs weight (fun _ => false) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [mass, ih]

theorem massDisjointUnion {α : Type u} (xs : List α) (weight : α → Nat)
    (p q : α → Bool) (h : ∀ x, p x = true → q x = false) :
    mass xs weight (fun x => p x || q x) = mass xs weight p + mass xs weight q := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx := h x
    cases hp : p x <;> cases hq : q x <;>
      simp_all [mass, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

theorem massMono {α : Type u} (xs : List α) (weight : α → Nat)
    (p q : α → Bool) (h : ∀ x, p x = true → q x = true) :
    mass xs weight p ≤ mass xs weight q := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    have hx := h x
    cases hp : p x <;> cases hq : q x <;> simp_all [mass] <;> omega

theorem massPartition {α : Type u} (xs : List α) (weight : α → Nat)
    (p q : α → Bool) :
    mass xs weight p = mass xs weight (fun x => p x && q x) +
      mass xs weight (fun x => p x && !q x) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases hp : p x <;> cases hq : q x <;>
      simp_all [mass, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

/-- Positive numerator mass is exactly a selected, positive-weight occurrence.
The statement remains true for lists with repeated entries. -/
theorem massPositiveIff {α : Type u} (xs : List α) (weight : α → Nat)
    (selected : α → Bool) :
    0 < mass xs weight selected ↔
      ∃ x, x ∈ xs ∧ selected x = true ∧ 0 < weight x := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    cases hs : selected x with
    | false => simp [mass, hs, ih]
    | true =>
      have hsum : 0 < weight x + mass xs weight selected ↔
          0 < weight x ∨ 0 < mass xs weight selected := by omega
      simp [mass, hs, hsum, ih]

/-- Exact condition for positive gain in a declared finite enumeration. It
asserts no relation between these predicates and native Space or Direction. -/
theorem gainPositiveIff {α : Type u} (xs : List α) (weight : α → Nat)
    (before after : α → Bool) :
    0 < mass xs weight (fun x => !before x && after x) ↔
      ∃ x, x ∈ xs ∧ before x = false ∧ after x = true ∧ 0 < weight x := by
  rw [massPositiveIff]
  constructor
  · rintro ⟨x, hx, hselected, hw⟩
    have hb : before x = false := by cases h : before x <;> simp_all
    have ha : after x = true := by cases h : after x <;> simp_all
    exact ⟨x, hx, hb, ha, hw⟩
  · rintro ⟨x, hx, hb, ha, hw⟩
    exact ⟨x, hx, by simp [hb, ha], hw⟩

/-- Under a supplied inclusion relation, after mass is before mass plus gain.
Inclusion is a premise on reachability, not a property of native Space. -/
theorem includedMassBalance {α : Type u} (xs : List α) (weight : α → Nat)
    (before after : α → Bool)
    (included : ∀ x, x ∈ xs → before x = true → after x = true) :
    mass xs weight after = mass xs weight before +
      mass xs weight (fun x => !before x && after x) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx := included x (by simp)
    have tailIncluded : ∀ y, y ∈ xs → before y = true → after y = true := by
      intro y hy
      exact included y (by simp [hy])
    have tailBalance := ih tailIncluded
    cases hb : before x <;> cases ha : after x <;>
      simp_all [mass, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

/-- Strict total increase under inclusion is equivalent to some newly reachable
listed occurrence having positive weight. No ethical interpretation is entailed. -/
theorem includedStrictIncreaseIff {α : Type u} (xs : List α) (weight : α → Nat)
    (before after : α → Bool)
    (included : ∀ x, x ∈ xs → before x = true → after x = true) :
    mass xs weight before < mass xs weight after ↔
      ∃ x, x ∈ xs ∧ before x = false ∧ after x = true ∧ 0 < weight x := by
  have balance := includedMassBalance xs weight before after included
  have positive := gainPositiveIff xs weight before after
  constructor
  · intro increased
    apply positive.mp
    omega
  · intro witness
    have gained := positive.mpr witness
    omega

/-- Before + gain = after + loss; no cancellation as an ethical judgment. -/
theorem gainLossBalance {α : Type u} (xs : List α) (weight : α → Nat)
    (before after : α → Bool) :
    mass xs weight before + mass xs weight (fun x => !before x && after x) =
    mass xs weight after + mass xs weight (fun x => before x && !after x) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases hb : before x <;> cases ha : after x <;> simp_all [mass] <;> omega

/-- Every compatible completion lies inside the marginal gain envelope.
The lower/upper predicates are bounds on presence, not probabilities. -/
theorem gainBounds {α : Type u} (xs : List α) (weight : α → Nat)
    (before after beforeLo beforeHi afterLo afterHi : α → Bool)
    (hbLo : ∀ x, beforeLo x = true → before x = true)
    (hbHi : ∀ x, before x = true → beforeHi x = true)
    (haLo : ∀ x, afterLo x = true → after x = true)
    (haHi : ∀ x, after x = true → afterHi x = true) :
    mass xs weight (fun x => !beforeHi x && afterLo x) ≤
      mass xs weight (fun x => !before x && after x) ∧
    mass xs weight (fun x => !before x && after x) ≤
      mass xs weight (fun x => !beforeLo x && afterHi x) := by
  constructor
  · apply massMono
    intro x
    have hb := hbHi x
    have ha := haLo x
    cases h1 : before x <;> cases h2 : beforeHi x <;> cases h3 : after x <;> cases h4 : afterLo x <;>
      simp_all
  · apply massMono
    intro x
    have hb := hbLo x
    have ha := haHi x
    cases h1 : before x <;> cases h2 : beforeLo x <;> cases h3 : after x <;> cases h4 : afterHi x <;>
      simp_all

/-- Loss is gain with observations reversed; no simultaneous endpoint claim. -/
theorem lossBounds {α : Type u} (xs : List α) (weight : α → Nat)
    (before after beforeLo beforeHi afterLo afterHi : α → Bool)
    (hbLo : ∀ x, beforeLo x = true → before x = true)
    (hbHi : ∀ x, before x = true → beforeHi x = true)
    (haLo : ∀ x, afterLo x = true → after x = true)
    (haHi : ∀ x, after x = true → afterHi x = true) :
    mass xs weight (fun x => !afterHi x && beforeLo x) ≤
      mass xs weight (fun x => !after x && before x) ∧
    mass xs weight (fun x => !after x && before x) ≤
      mass xs weight (fun x => !afterLo x && beforeHi x) :=
  gainBounds xs weight after before afterLo afterHi beforeLo beforeHi haLo haHi hbLo hbHi

/-- Joint membership in the image of an admissibility relation. The domain of
alternatives is finitely enumerated; the relation itself need not be decidable. -/
def JointOutcome {α : Type u} (xs : List α) (weight : α → Nat)
    (relation : (α → Bool) → (α → Bool) → Prop) (gain loss : Nat) : Prop :=
  ∃ before after, relation before after ∧
    gain = mass xs weight (fun x => !before x && after x) ∧
    loss = mass xs weight (fun x => !after x && before x)

/-- Any admissible pair must respect the supplied observation bounds. -/
def RelationCompatible {α : Type u}
    (relation : (α → Bool) → (α → Bool) → Prop)
    (beforeLo beforeHi afterLo afterHi : α → Bool) : Prop :=
  ∀ before after, relation before after →
    (∀ x, beforeLo x = true → before x = true) ∧
    (∀ x, before x = true → beforeHi x = true) ∧
    (∀ x, afterLo x = true → after x = true) ∧
    (∀ x, after x = true → afterHi x = true)

/-- Containment is universal over joint outcomes; it does not assert feasibility. -/
theorem jointOutcomeContained {α : Type u} (xs : List α) (weight : α → Nat)
    (relation : (α → Bool) → (α → Bool) → Prop)
    (beforeLo beforeHi afterLo afterHi : α → Bool)
    (compatible : RelationCompatible relation beforeLo beforeHi afterLo afterHi)
    (gain loss : Nat) (outcome : JointOutcome xs weight relation gain loss) :
    (mass xs weight (fun x => !beforeHi x && afterLo x) ≤ gain ∧
      gain ≤ mass xs weight (fun x => !beforeLo x && afterHi x)) ∧
    (mass xs weight (fun x => !afterHi x && beforeLo x) ≤ loss ∧
      loss ≤ mass xs weight (fun x => !afterLo x && beforeHi x)) := by
  rcases outcome with ⟨before, after, hr, rfl, rfl⟩
  rcases compatible before after hr with ⟨hbLo, hbHi, haLo, haHi⟩
  exact ⟨gainBounds xs weight before after beforeLo beforeHi afterLo afterHi hbLo hbHi haLo haHi,
         lossBounds xs weight before after beforeLo beforeHi afterLo afterHi hbLo hbHi haLo haHi⟩

/-- Existence of an outcome requires and is supplied by an admissible witness. -/
theorem jointOutcomeExistsIff {α : Type u} (xs : List α) (weight : α → Nat)
    (relation : (α → Bool) → (α → Bool) → Prop) :
    (∃ gain loss, JointOutcome xs weight relation gain loss) ↔
      ∃ before after, relation before after := by
  constructor
  · rintro ⟨gain, loss, before, after, hr, _, _⟩
    exact ⟨before, after, hr⟩
  · rintro ⟨before, after, hr⟩
    exact ⟨_, _, before, after, hr, rfl, rfl⟩

/-- An empty relation supplies no outcome, including no automatic (0, 0). -/
theorem emptyRelationNoOutcome {α : Type u} (xs : List α) (weight : α → Nat)
    (gain loss : Nat) : ¬ JointOutcome xs weight (fun _ _ => False) gain loss := by
  rintro ⟨before, after, hr, _, _⟩
  exact hr

end Hyperethics.FiniteMeasure
