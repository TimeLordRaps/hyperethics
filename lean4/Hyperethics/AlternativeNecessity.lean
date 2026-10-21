/-
FORM: conditional logic of one viable alternative and incomplete searches.
FRAME: reading the supplied predicates as an authority's purpose-relative
alternative to unnecessary chaos. No hyperethics axiom, ethical preference,
empirical observation, actor standing or human intervention is inferred.

The Boolean examples use false and true as distinct candidate or burden IDs,
not physical quantities or moral scores. This module is not a refinement proof
for Python Evidence states or an equation for Episode.unnecessary.
-/

namespace Hyperethics.AlternativeNecessity

/-- Supplied propositions for one authority decision frame. -/
structure Frame (α : Type u) where
  chaosOccurred : Prop
  authorityContributed : Prop
  contextAligned : α → Prop
  purposePreserved : α → Prop
  feasible : α → Prop
  authorized : α → Prop
  choosable : α → Prop
  lessChaos : α → Prop
  otherBurdensNoWorse : α → Prop
  burdenScopeComplete : α → Prop
  comparisonValid : α → Prop

/-- A candidate satisfies every declared gate. Intent is not one of them. -/
def Witness {α : Type u} (frame : Frame α) (candidate : α) : Prop :=
  frame.chaosOccurred ∧ frame.authorityContributed ∧
  frame.contextAligned candidate ∧ frame.purposePreserved candidate ∧
  frame.feasible candidate ∧ frame.authorized candidate ∧
  frame.choosable candidate ∧ frame.lessChaos candidate ∧
  frame.otherBurdensNoWorse candidate ∧
  frame.burdenScopeComplete candidate ∧ frame.comparisonValid candidate

/-- Every candidate in this frame fails the declared witness; this is a
relative definition, not the episode's global ethical-necessity judgment. -/
def NecessaryRelative {α : Type u} (frame : Frame α) : Prop :=
  ∀ candidate, ¬ Witness frame candidate

/-- One supported candidate defeats relative necessity by definition. -/
theorem witnessRefutesRelativeNecessity {α : Type u} (frame : Frame α)
    (candidate : α) (h : Witness frame candidate) : ¬ NecessaryRelative frame := by
  intro necessary
  exact necessary candidate h

/-- The searched candidate set omits a viable alternative. -/
def searchedCandidate : Bool → Prop := fun candidate => candidate = false
def viableCandidate : Bool → Prop := fun candidate => candidate = true

/-- No witness among the searched IDs does not establish no witness globally. -/
theorem incompleteSearchCanMissWitness :
    (∀ candidate : Bool, searchedCandidate candidate → ¬ viableCandidate candidate) ∧
    (∃ candidate : Bool, viableCandidate candidate) := by
  constructor
  · intro candidate searched viable
    cases candidate with
    | false => cases viable
    | true => cases searched
  · exact ⟨true, rfl⟩

/-- A burden of the alternative must already be present in the actual route
on every assessed coordinate. Burden identity and scope are supplied. -/
def NoWorseOn {β : Type u} (scope actual alternative : β → Prop) : Prop :=
  ∀ burden, scope burden → alternative burden → actual burden

/-- Complete coverage is sufficient to lift scoped non-worsening to all
burden coordinates. It does not establish that coverage is true in a case. -/
theorem coveredNoWorseLifts {β : Type u}
    (scope actual alternative : β → Prop)
    (covered : ∀ burden, scope burden)
    (noWorse : NoWorseOn scope actual alternative) :
    NoWorseOn (fun _ => True) actual alternative := by
  intro burden _ alternativeBurden
  exact noWorse burden (covered burden) alternativeBurden

/-- false names disruption; true names a distinct practical-option burden. -/
def declaredBurdenScope : Bool → Prop := fun burden => burden = false
def actualBurden : Bool → Prop := fun burden => burden = false
def alternativeBurden : Bool → Prop := fun burden => burden = true

/-- The alternative removes the assessed disruption but adds an unassessed
option loss. Scoped non-worsening cannot be promoted without coverage. -/
theorem scopedNoWorseCanHideOutsideBurden :
    NoWorseOn declaredBurdenScope actualBurden alternativeBurden ∧
    ¬ NoWorseOn (fun _ => True) actualBurden alternativeBurden := by
  constructor
  · intro burden scope alternative
    cases burden with
    | false => cases alternative
    | true => cases scope
  · intro global
    have outside := global true trivial rfl
    cases outside

end Hyperethics.AlternativeNecessity
