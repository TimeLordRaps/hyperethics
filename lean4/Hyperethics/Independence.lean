/-
Hyperethics.Independence
The four L0 axioms are mutually independent.

Source: `L0_creation.hm`, Section III ("Four. Minimum necessary. No redundancy.")
and Section VI, GC-4.

(Noted 2026-09-23. The four creation axioms. Section III has said "Five" since
that day, when the fifth, `ax-archetype-values-create-operations`, was
USER-DECLARED. The five are independent too:
`Hyperethics.OperationModels.fiveAxiomsAreIndependent` extends the four
structures below and adds one that fails the fifth alone.)

This module imports `Hyperethics.FiniteModel` and NOT `Hyperethics.L0Creation`.
The omission is the point. An independence result proved from the axioms it
claims to separate would establish nothing, so these theorems are proved about
concrete finite structures and depend on no axiom of hyperethics whatever.
`#print axioms` on each reports `propext` and `Quot.sound` -- Lean's own logical
axioms, reached through `Decidable.decide` -- and nothing else. The audit checks
that, and fails if a hyperethics axiom appears here.

Each structure below satisfies exactly three axioms and fails the fourth. One
countermodel settles the independence of one axiom, so this result is CONCLUSIVE
and does not depend on how many confirming models were examined.

CARRIER LEGEND. All four structures share the carrier of `minimal`:

    0 = archetype        1 = world

with `create` sending the archetype to `world` and `world` to itself. The three
relations are then varied one at a time. Reading realm `1` here as a person, a
world, an action, or an agent is an interpretation L0 does not license; it is an
index with a name for the reader's benefit.
-/

import Hyperethics.FiniteModel

namespace Hyperethics
namespace Independence

/-- A smallest structure satisfying all four axioms in which `other` is
nonidentity of realms.

Two realms. The archetype creates `world`; `world` creates itself. Note that
`world` creates a realm it does not inhabit, so this model contains a bearer that
is not self-contained.

(THIS SAID "THE SMALLEST STRUCTURE SATISFYING ALL FOUR AXIOMS" AND "EVEN THE
SMALLEST MODEL OF THE AXIOMS ALREADY CONTAINS A BEARER THAT IS NOT
SELF-CONTAINED" UNTIL 2026-09-23. Both were false. `Hyperethics.OneRealm.oneRealm`
satisfies all four axioms on one realm, and its one realm is the archetype,
which is self-contained. Two realms are the fewest once `other` is nonidentity,
`Hyperethics.OneRealm.minimalIsTheSmallestUnderTheClose`.) -/
abbrev minimal : RealmModel 2 :=
  { archetype := 0
    create := mapOf 0 [1, 1]
    other := relOf [(1, 0)]
    inhabits := relOf [(0, 0), (0, 1)]
    returnsOn := relOf [(1, 0), (1, 1)] }

theorem minimalIsModel : IsModel minimal := by decide

/-- The operant holds in `minimal`: the archetype dwells in its whole creative
orbit. (THIS SAID "IN THE SMALLEST MODEL" UNTIL 2026-09-23; see `minimal`.) -/
theorem minimalOperant : OperantSelfConsistency minimal := by decide

-- ===========================================================================
-- Independence: each structure fails exactly one axiom.
-- ===========================================================================

/-- Fails only `ax-other`: nothing created is recorded as other than the creator. -/
abbrev withoutOther : RealmModel 2 :=
  { minimal with other := relOf [] }

theorem withoutOtherFailsOther : ¬ AxOther withoutOther := by decide
theorem withoutOtherKeepsRest :
    AxImmanence withoutOther ∧ AxReturn withoutOther ∧ AxArchetypeSelf withoutOther := by decide

/-- Fails only `ax-immanence`: the creator stands outside what it creates.

This is the structure that shows the grounding moral operation is doing real
work. Everything generative still holds here. What is gone is the normative
force, and with it the operant: the archetype's orbit escapes it. -/
abbrev withoutImmanence : RealmModel 2 :=
  { minimal with inhabits := relOf [(0, 0)] }

theorem withoutImmanenceFailsImmanence : ¬ AxImmanence withoutImmanence := by decide
theorem withoutImmanenceKeepsRest :
    AxOther withoutImmanence ∧ AxReturn withoutImmanence ∧
      AxArchetypeSelf withoutImmanence := by decide

/-- Fails only `ax-return`: authored consequence never lands. -/
abbrev withoutReturn : RealmModel 2 :=
  { minimal with returnsOn := relOf [] }

theorem withoutReturnFailsReturn : ¬ AxReturn withoutReturn := by decide
theorem withoutReturnKeepsRest :
    AxOther withoutReturn ∧ AxImmanence withoutReturn ∧
      AxArchetypeSelf withoutReturn := by decide

/-- Fails only `ax-archetype-self`: the creator is not self-contained.

Immanence still reaches every created realm. The single point it cannot reach is
the archetype itself, because the archetype is not `create x` for any `x`. -/
abbrev withoutArchetypeSelf : RealmModel 2 :=
  { minimal with inhabits := relOf [(0, 1)] }

theorem withoutArchetypeSelfFailsSelf : ¬ AxArchetypeSelf withoutArchetypeSelf := by decide
theorem withoutArchetypeSelfKeepsRest :
    AxOther withoutArchetypeSelf ∧ AxImmanence withoutArchetypeSelf ∧
      AxReturn withoutArchetypeSelf := by decide

/-- No L0 axiom follows from the other three.

The conjunction of the eight theorems above, collected so that the audit can
report one name. This is what Section III's "no redundancy" line asserts, and it
is a genuine result with finite witnesses rather than a stylistic claim. -/
theorem axiomsAreIndependent :
    (¬ AxOther withoutOther ∧ AxImmanence withoutOther ∧ AxReturn withoutOther ∧
      AxArchetypeSelf withoutOther) ∧
    (¬ AxImmanence withoutImmanence ∧ AxOther withoutImmanence ∧ AxReturn withoutImmanence ∧
      AxArchetypeSelf withoutImmanence) ∧
    (¬ AxReturn withoutReturn ∧ AxOther withoutReturn ∧ AxImmanence withoutReturn ∧
      AxArchetypeSelf withoutReturn) ∧
    (¬ AxArchetypeSelf withoutArchetypeSelf ∧ AxOther withoutArchetypeSelf ∧
      AxImmanence withoutArchetypeSelf ∧ AxReturn withoutArchetypeSelf) := by decide

-- ===========================================================================
-- The operant needs BOTH ax-immanence and ax-archetype-self.
-- `Hyperethics.L0Creation.dSelfContained` proves the operant from those two.
-- These two theorems show that dropping either one breaks it, at a NAMED realm.
-- Together they are the executable form of "neither alone suffices".
-- ===========================================================================

/-- Drop immanence and the operant fails -- at `world`, the created realm. -/
theorem withoutImmanenceBreaksOperant : ¬ OperantSelfConsistency withoutImmanence := by decide

/-- The realm at which it fails: the archetype does not inhabit `world`. -/
theorem withoutImmanenceEscapesAtWorld :
    withoutImmanence.inhabits withoutImmanence.archetype 1 = false := by decide

/-- Drop the self axiom and the operant fails -- at the ARCHETYPE, and at exactly
one realm, which is the prediction `ax-archetype-self` makes about itself.

Immanence still reaches every created realm here: `withoutArchetypeSelfKeepsRest`
proves `AxImmanence` holds. So the failure is not a general collapse. It is the
single point immanence structurally cannot reach, and that is why the self axiom
is not a bookkeeping patch. -/
theorem withoutArchetypeSelfBreaksOperant :
    ¬ OperantSelfConsistency withoutArchetypeSelf := by decide

/-- The realm at which it fails: the archetype does not inhabit itself, while it
does inhabit everything it creates. -/
theorem withoutArchetypeSelfEscapesAtSource :
    withoutArchetypeSelf.inhabits withoutArchetypeSelf.archetype
        withoutArchetypeSelf.archetype = false ∧
      withoutArchetypeSelf.inhabits withoutArchetypeSelf.archetype 1 = true := by decide

end Independence
end Hyperethics
