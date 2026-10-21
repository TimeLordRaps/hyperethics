/-
FORM: elementary inclusion results under explicitly defined predicates.
FRAME: reading affected-aspect inclusion as a degree of innocence.

No imports or hyperethics axioms. This does not prove psychological validity,
the truth of observations, or the Python uncertainty algorithm. Aspect meanings
and the adequacy of this comparison remain assumptions of its application.
-/

namespace Hyperethics.FormationOrder

/-- A profile is a predicate on declared aspects, not a scalar quantity. -/
def Included {α : Type u} (left right : α → Prop) : Prop :=
  ∀ aspect, left aspect → right aspect

theorem includedRefl {α : Type u} (profile : α → Prop) : Included profile profile :=
  fun _ h => h

theorem includedTrans {α : Type u} {a b c : α → Prop}
    (hab : Included a b) (hbc : Included b c) : Included a c :=
  fun aspect h => hbc aspect (hab aspect h)

theorem includedAntisymm {α : Type u} {a b : α → Prop}
    (hab : Included a b) (hba : Included b a) : a = b :=
  funext (fun aspect => propext ⟨hab aspect, hba aspect⟩)

def onlyFalse : Bool → Prop := fun aspect => aspect = false
def onlyTrue : Bool → Prop := fun aspect => aspect = true

theorem crossingLeftNotIncluded : ¬ Included onlyFalse onlyTrue := by
  intro h
  have impossible : false = true := h false rfl
  cases impossible

theorem crossingRightNotIncluded : ¬ Included onlyTrue onlyFalse := by
  intro h
  have impossible : true = false := h true rfl
  cases impossible

/-- Both profiles affect one named aspect; neither includes the other. -/
theorem inclusionIsNotTotal :
    ¬ (Included onlyFalse onlyTrue ∨ Included onlyTrue onlyFalse) := by
  intro h
  cases h with
  | inl h => exact crossingLeftNotIncluded h
  | inr h => exact crossingRightNotIncluded h

structure Profile (α : Type u) where
  exposure : α → Prop
  corruption : α → Prop

def exposedUncorrupted : Profile Bool := ⟨fun _ => True, fun _ => False⟩

theorem exposureDoesNotRequireCorruption :
    (∃ aspect, exposedUncorrupted.exposure aspect) ∧
    (∀ aspect, ¬ exposedUncorrupted.corruption aspect) :=
  ⟨⟨false, True.intro⟩, fun _ h => h⟩

/-- Local ordinal history is additional structure, not L3's unordered Index. -/
def WasCorrupted {α : Type u} (history : Nat → α → Prop) (cutoff : Nat) : Prop :=
  ∃ position, position ≤ cutoff ∧ ∃ aspect, history position aspect

theorem historicalWitnessPersists {α : Type u} {history : Nat → α → Prop}
    {earlier later : Nat} {aspect : α}
    (hle : earlier ≤ later) (h : history earlier aspect) : WasCorrupted history later :=
  ⟨earlier, hle, aspect, h⟩

def recoveredHistory : Nat → Bool → Prop := fun position _ => position = 0

theorem recoveryDoesNotEraseHistory :
    WasCorrupted recoveredHistory 1 ∧ (∀ aspect, ¬ recoveredHistory 1 aspect) := by
  constructor
  · exact ⟨0, by decide, false, rfl⟩
  · intro _ h
    cases h

/-- Predicate valuations preserve the declared relation; no cardinal utility. -/
def Preserves {α : Type u} (r : α → α → Prop) (v : α → Prop) : Prop :=
  ∀ a b, r a b → v a → v b

/-- All monotone predicates characterize any reflexive, transitive relation. -/
theorem robustIffRelated {α : Type u} (r : α → α → Prop)
    (hr : ∀ a, r a a) (ht : ∀ {a b c}, r a b → r b c → r a c) (x y : α) :
    r x y ↔ ∀ v, Preserves r v → v x → v y := by
  constructor
  · intro h v hv hx
    exact hv x y h hx
  · intro h
    exact h (fun z => r x z) (fun _ _ hab hx => ht hx hab) (hr x)

def ProductRel {ι : Type u} {α : ι → Type v}
    (r : ∀ i, α i → α i → Prop) (x y : ∀ i, α i) : Prop :=
  ∀ i, r i (x i) (y i)

theorem productRefl {ι : Type u} {α : ι → Type v}
    (r : ∀ i, α i → α i → Prop) (hr : ∀ i a, r i a a) (x : ∀ i, α i) :
    ProductRel r x x := fun i => hr i (x i)

theorem productTrans {ι : Type u} {α : ι → Type v}
    (r : ∀ i, α i → α i → Prop)
    (ht : ∀ i {a b c}, r i a b → r i b c → r i a c)
    {x y z : ∀ i, α i} (hxy : ProductRel r x y) (hyz : ProductRel r y z) :
    ProductRel r x z := fun i => ht i (hxy i) (hyz i)

theorem productRobustIff {ι : Type u} {α : ι → Type v}
    (r : ∀ i, α i → α i → Prop) (hr : ∀ i a, r i a a)
    (ht : ∀ i {a b c}, r i a b → r i b c → r i a c) (x y : ∀ i, α i) :
    ProductRel r x y ↔ ∀ f, Preserves (ProductRel r) f → f x → f y :=
  robustIffRelated (ProductRel r) (productRefl r hr) (productTrans r ht) x y

/-- Repeat one outcome under two labels. The labels have no physical unit. -/
def Repeated {α : Type u} (x : α) : Bool → α := fun _ => x

/-- Repeating an outcome with the same preference does not strengthen weak order. -/
theorem repeatedSameDirectionIff {α : Type u} (r : α → α → Prop) (x y : α) :
    ProductRel (fun _ : Bool => r) (Repeated x) (Repeated y) ↔ r x y := by
  constructor
  · intro h
    exact h false
  · intro h _
    exact h

/-- The second label reverses the supplied preference on the same outcome. -/
def OpposedRel {α : Type u} (r : α → α → Prop) (direction : Bool)
    (a b : α) : Prop := if direction then r b a else r a b

theorem repeatedOpposedIff {α : Type u} (r : α → α → Prop) (x y : α) :
    ProductRel (OpposedRel r) (Repeated x) (Repeated y) ↔
      r x y ∧ r y x := by
  constructor
  · intro h
    exact ⟨h false, h true⟩
  · intro h direction
    cases direction with
    | false => exact h.1
    | true => exact h.2

/-- Under antisymmetry, opposed preferences cannot yield a strict weak gain. -/
theorem opposedRepeatedForcesEquality {α : Type u} (r : α → α → Prop)
    (antisym : ∀ a b, r a b → r b a → a = b) (x y : α)
    (h : ProductRel (OpposedRel r) (Repeated x) (Repeated y)) : x = y := by
  exact antisym x y (h false) (h true)

/-- true prefers more members; false prefers fewer. The choice is supplied. -/
def OrientedIncluded {α : Type u} (more : Bool) (a b : α → Prop) : Prop :=
  if more then Included a b else Included b a

theorem orientedIncludedRefl {α : Type u} (more : Bool) (a : α → Prop) :
    OrientedIncluded more a a := by
  cases more <;> exact includedRefl a

theorem orientedIncludedTrans {α : Type u} (more : Bool) {a b c : α → Prop}
    (hab : OrientedIncluded more a b) (hbc : OrientedIncluded more b c) :
    OrientedIncluded more a c := by
  cases more with
  | false => exact includedTrans hbc hab
  | true => exact includedTrans hab hbc

theorem crossingSeparators {α : Type u} (r : α → α → Prop)
    (hr : ∀ a, r a a) (ht : ∀ {a b c}, r a b → r b c → r a c)
    (x y : α) (hxy : ¬ r x y) (hyx : ¬ r y x) :
    (∃ f, Preserves r f ∧ f x ∧ ¬ f y) ∧
    (∃ g, Preserves r g ∧ g y ∧ ¬ g x) :=
  ⟨⟨fun z => r x z, (fun _ _ hab hx => ht hx hab), hr x, hxy⟩,
   ⟨fun z => r y z, (fun _ _ hab hy => ht hy hab), hr y, hyx⟩⟩

theorem monotoneTieAlwaysExists {α : Type u} (r : α → α → Prop) (x y : α) :
    ∃ f, Preserves r f ∧ (f x ↔ f y) :=
  ⟨fun _ => True, (fun _ _ _ _ => True.intro), Iff.rfl⟩

end Hyperethics.FormationOrder
