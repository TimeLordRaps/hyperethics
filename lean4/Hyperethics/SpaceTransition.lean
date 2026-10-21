/-
FRAME: a proposed successor interface over the native L4 carriers.

This file adds no axiom to L4. `nativeFragment` specializes the generic
signature to exactly the existing Operation, Medium, Space and Direction types.
The extra relation is a proposal, not a derived native operation or an observed
event. Context can include local conditions and observation coordinates; no
particular context carrier, chronology or causal evidence is asserted here.

The two results are signature-level facts. They do not supply a successor law,
an order on Space, an option measure, or a Python-to-Lean refinement.
-/

import Hyperethics.L4Consent

namespace Hyperethics
namespace SpaceTransition

/-- The fragment of L4 relevant to the space question. `Direction` is opaque;
this signature assumes neither two exhaustive signs nor their distinctness. -/
structure NativeFragment (Operation Medium Space Direction : Type) where
  spaceOf : Medium → Space
  directionOf : Operation → Space → Direction

/-- Minimal relational extension: a target space may follow an operation on a
subject in a context. The source space is `native.spaceOf subject`. A relation
permits zero or multiple candidate targets; it asserts no actual occurrence. -/
structure SuccessorProposal (Operation Medium Space Direction Context : Type) where
  native : NativeFragment Operation Medium Space Direction
  successor : Operation → Medium → Context → Space → Prop

/-- One unconstrained assignment to the proposed relation: no target. -/
def noSuccessor {O M S D C : Type} (base : NativeFragment O M S D) :
    SuccessorProposal O M S D C :=
  { native := base, successor := fun _ _ _ _ => False }

/-- Another unconstrained assignment: every target. Neither assignment is an
empirical process model; together they expose the missing constraint. -/
def permissiveSuccessor {O M S D C : Type} (base : NativeFragment O M S D) :
    SuccessorProposal O M S D C :=
  { native := base, successor := fun _ _ _ _ => True }

/-- The whole native fragment, including direction, is identical while the
new relation disagrees at any supplied operation, subject, context and target.
Thus a sign alone cannot fix a successor without an added bridge law. -/
theorem sameFragmentDifferentSuccessor {O M S D C : Type}
    (base : NativeFragment O M S D) (o : O) (m : M) (c : C) (target : S) :
    (noSuccessor (C := C) base).native = (permissiveSuccessor (C := C) base).native ∧
    ¬ (noSuccessor (C := C) base).successor o m c target ∧
      (permissiveSuccessor (C := C) base).successor o m c target := by
  refine ⟨rfl, ?_, ?_⟩
  · intro h
    exact h
  · trivial

/-- Exact specialization of the fragment to L4's declared carriers and maps.
It does not choose a successor relation or change L4's inventory. -/
noncomputable def nativeFragment :
    NativeFragment Hyperethics.Operation Hyperethics.Mind.Medium
      Hyperethics.Consent.Space Hyperethics.Consent.Direction :=
  { spaceOf := Hyperethics.Consent.spaceOf
    directionOf := Hyperethics.Consent.directionOf }

/-- A finite context-sensitive option profile. The one space stays fixed; the
option is reachable in one context and unreachable in the other. -/
def contextualOption (_ : Unit) (context : Bool) (_ : Unit) : Prop :=
  context = true

/-- No context-free representation of that profile can use only the unchanged
space and option. Practical conditions can change without a new Space value. -/
theorem noStaticSpaceRepresentation :
    ¬ ∃ static : Unit → Unit → Prop,
      ∀ context : Bool, static () () ↔ contextualOption () context () := by
  intro h
  cases h with
  | intro static hrep =>
      have ht : static () () := (hrep true).mpr rfl
      have hf : contextualOption () false () := (hrep false).mp ht
      cases hf

end SpaceTransition
end Hyperethics
