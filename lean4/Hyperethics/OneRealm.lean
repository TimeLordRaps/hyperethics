/-
Hyperethics.OneRealm
The one-realm model of the four L0 axioms, and what the axioms say about an
archetype that is itself created.

Source: `L0_creation.hm`, Sections III and IV.

Like `Hyperethics.Independence` and `Hyperethics.Countermodels`, this module does
NOT import `Hyperethics.L0Creation`: a structure shown to satisfy the axioms by
assuming them would show nothing. It imports those two modules only to name
`minimal` and `orbit`, which sit on the other side of three questions below.
Every theorem here rests on at most `propext` and `Quot.sound`, and the audit
checks that.

WHAT THIS MODULE CORRECTS. Until 2026-09-23 `d-self-contained` step 2 and the
docstring of `Hyperethics.orbitFirst` said that the archetype is not `create y`
for any `y`. That is true in `minimal`, `separating` and `orbit`. It does not
follow from the axioms: `oneRealm` satisfies all four and has
`create archetype = archetype`. What does follow is narrower. Once `other` is
read as nonidentity of realms -- the L2 close that `OtherIsNonidentity` asks
about -- the archetype is never created (`nonidentityKeepsTheArchetypeUncreated`).
So the sentence said at L0 what only the L2 close gives. No derive used it:
`Hyperethics.orbitFirst` is `axArchetypeSelf` and nothing else, and it stays so.
On the same date `Hyperethics.Independence.minimal` stopped being called the
smallest model of the axioms. Two realms are the fewest a model can have once
`other` is nonidentity, and `minimal` has two
(`minimalIsTheSmallestUnderTheClose`). The smallest model of all is `oneRealm`.

THREE READINGS OF A CREATED ARCHETYPE, AND THEY ARE NESTED.

    created        some realm creates the archetype   exists x, create x = archetype
    self-creating  the archetype creates itself       create archetype = archetype
    collapsed      every realm creates the archetype  forall x, create x = archetype

Each is strictly stronger than the one before it (`readingsAreNested`):
`createdByAnother` is created and not self-creating, and `selfCreating` is
self-creating and not collapsed. `oneRealm` is all three.

CARRIER LEGEND.

  oneRealm         (1 realm):   0 = archetype
  createdByAnother (3 realms):  0 = archetype   1 = maker   2 = world
  selfCreating     (3 realms):  0 = archetype   1 = first   2 = second

As in the other finite modules, a realm is an index with a name for the reader's
benefit. Reading `maker` as a person or a god is an interpretation L0 does not
license.
-/

import Hyperethics.Independence
import Hyperethics.Countermodels

namespace Hyperethics
namespace OneRealm

open Independence (minimal)
open Countermodels (orbit)

/-- Every element of a one-element carrier is `0`. -/
theorem onlyRealm (x : Fin 1) : x = 0 := by
  revert x
  decide

-- ===========================================================================
-- One realm is enough.
-- ===========================================================================

/-- The one-realm model. The archetype creates itself, and every relation holds
of the one pair there is. -/
abbrev oneRealm : RealmModel 1 :=
  { archetype := 0
    create := mapOf 0 [0]
    other := relOf [(0, 0)]
    inhabits := relOf [(0, 0)]
    returnsOn := relOf [(0, 0)] }

theorem oneRealmIsModel : IsModel oneRealm := by decide

/-- There is no structure with no realms, because the archetype has to be one.
With `oneRealmIsModel`, one realm is the fewest a model can have. -/
theorem noStructureIsEmpty (s : RealmModel 0) : False := s.archetype.elim0

/-- Every model on one realm is `oneRealm`. The carrier fixes the archetype and
`create`, and the axioms then make every relation hold. At one realm the axioms
leave nothing to choose. -/
theorem oneRealmIsTheOnlyOne (s : RealmModel 1) (h : IsModel s) (x y : Fin 1) :
    s.archetype = 0 ∧ s.create x = 0 ∧ s.other x y = true ∧
      s.inhabits x y = true ∧ s.returnsOn x y = true := by
  refine ⟨onlyRealm _, onlyRealm _, ?_, ?_, ?_⟩
  · have := h.1 0
    rw [onlyRealm x, onlyRealm y]
    rwa [onlyRealm (s.create 0), onlyRealm s.archetype] at this
  · have : s.inhabits s.archetype s.archetype = true := h.2.2.2
    rw [onlyRealm x, onlyRealm y]
    rwa [onlyRealm s.archetype] at this
  · have := h.2.2.1 0
    rw [onlyRealm x, onlyRealm y]
    rwa [onlyRealm (s.create (s.create 0))] at this

/-- The archetype creates the archetype. -/
theorem oneRealmArchetypeCreatesItself :
    oneRealm.create oneRealm.archetype = oneRealm.archetype := by decide

/-- Every act of creation in `oneRealm` is that one: the archetype creating the
archetype. -/
theorem oneRealmCreateIsThatAct :
    ∀ x y : Fin 1,
      oneRealm.create x = y ↔ (x = oneRealm.archetype ∧ y = oneRealm.archetype) := by
  decide

/-- Creating again what was created gives what was created. -/
theorem oneRealmRecreatesCreate :
    ∀ x : Fin 1, oneRealm.create (oneRealm.create x) = oneRealm.create x := by decide

/-- `d-two-bearers` holds here, and here the two bearers are one realm.

The derive's body is `other (create archetype) archetype`, and in this model
`create archetype` IS `archetype`, so the body holds as `other archetype
archetype`. What the derive gives, read off its statement, is two positions --
what is created and its creator -- related by `other`. It does not give two
realms. That needs `other` to be nonidentity of realms, which is the L2 close
(`nonidentityNeedsTwoRealms`). L0 already lets one realm hold several positions:
its archetype is creator, inhabitant and bearer, "three angles on one thing". -/
theorem oneRealmTwoBearersAreOneRealm :
    DTwoBearers oneRealm ∧ oneRealm.create oneRealm.archetype = oneRealm.archetype := by
  decide

/-- `oneRealm` reads `other` reflexively, and it has to. Its one realm is created
by itself, and ax-other then makes that realm other than itself.

`Hyperethics.Countermodels.reflexiveOther` CHOOSES a reflexive `other`. Here the
axioms FORCE one, so this is the sharper evidence that the L2 close is a real
constraint L0 has not imposed. -/
theorem oneRealmOtherIsNotNonidentity : ¬ OtherIsNonidentity oneRealm := by decide

/-- The derives and the operant hold here. CONFIRMS NOTHING UNIVERSALLY: the
universal versions are proved from the axioms in `Hyperethics.L0Creation`. -/
theorem oneRealmKeepsTheDerives :
    DNoExterior oneRealm ∧ DAuthorshipExposure oneRealm ∧ DTwoBearers oneRealm ∧
      OperantSelfConsistency oneRealm := by
  decide

-- ===========================================================================
-- Under the L2 close.
-- ===========================================================================

/-- In any model that reads `other` as nonidentity, nothing creates the
archetype. This is what L0 said without the close until 2026-09-23. -/
theorem nonidentityKeepsTheArchetypeUncreated {n : Nat} (s : RealmModel n) (h : IsModel s)
    (hne : OtherIsNonidentity s) : ∀ x : Fin n, s.create x ≠ s.archetype := by
  intro x hx
  exact hne _ _ (h.1 x) hx

/-- No model on one realm reads `other` as nonidentity. -/
theorem nonidentityNeedsTwoRealms (s : RealmModel 1) (h : IsModel s) :
    ¬ OtherIsNonidentity s := by
  intro hne
  exact nonidentityKeepsTheArchetypeUncreated s h hne 0
    ((onlyRealm _).trans (onlyRealm _).symm)

/-- Two realms are the fewest a model can have once `other` is nonidentity, and
`minimal` has two. It is not the smallest model: `oneRealm` has one. -/
theorem minimalIsTheSmallestUnderTheClose :
    (IsModel minimal ∧ OtherIsNonidentity minimal) ∧
      ∀ s : RealmModel 1, IsModel s → ¬ OtherIsNonidentity s :=
  ⟨by decide, nonidentityNeedsTwoRealms⟩

-- ===========================================================================
-- A created archetype, at three strengths.
-- ===========================================================================

/-- Collapsed implies self-creating, and self-creating implies created. -/
theorem readingsAreNested {n : Nat} (s : RealmModel n) :
    ((∀ x, s.create x = s.archetype) → s.create s.archetype = s.archetype) ∧
      (s.create s.archetype = s.archetype → ∃ x, s.create x = s.archetype) :=
  ⟨fun h => h s.archetype, fun h => ⟨s.archetype, h⟩⟩

/-- CREATED. If some realm creates the archetype, the archetype is `other` than
itself. ax-other at that realm says exactly this, so a created archetype and the
L2 close exclude each other. -/
theorem createdArchetypeIsOtherThanItself {n : Nat} (s : RealmModel n) (h : IsModel s)
    (x : Fin n) (hx : s.create x = s.archetype) :
    s.other s.archetype s.archetype = true := by
  have := h.1 x
  rwa [hx] at this

/-- CREATED. A created archetype inhabits itself by ax-immanence alone, so
ax-archetype-self is implied wherever the archetype is created.

The axiom is still independent of the other three:
`Hyperethics.Independence.withoutArchetypeSelf` does not create its archetype.
The self axiom does its work exactly where nothing creates the archetype. -/
theorem createdArchetypeNeedsNoSelfAxiom {n : Nat} (s : RealmModel n)
    (hImm : AxImmanence s) (x : Fin n) (hx : s.create x = s.archetype) :
    AxArchetypeSelf s := by
  have := hImm x
  rwa [hx] at this

/-- SELF-CREATING. The archetype recreates itself at every depth: every member of
its creative orbit is itself. -/
theorem selfCreationRecurs {n : Nat} (s : RealmModel n)
    (h : s.create s.archetype = s.archetype) :
    ∀ k : Nat, iterate s.create k s.archetype = s.archetype := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih =>
    show s.create (iterate s.create k s.archetype) = s.archetype
    rw [ih, h]

/-- SELF-CREATING. At every depth the archetype's orbit returns on the archetype.
ax-return at the archetype gives `returnsOn archetype archetype` once the
archetype creates itself, and every depth of the orbit is the archetype.

This is exposure at every depth AT THE ARCHETYPE. It is not
`nd-transitive-exposure`, which quantifies over every realm; `selfCreating`
below satisfies this and still has realms whose orbits are not the archetype. -/
theorem selfCreationReturnsAtEveryDepth {n : Nat} (s : RealmModel n) (h : IsModel s)
    (hself : s.create s.archetype = s.archetype) :
    ∀ k : Nat, s.returnsOn (iterate s.create k s.archetype) s.archetype = true := by
  intro k
  have := h.2.2.1 s.archetype
  rw [hself, hself] at this
  rw [selfCreationRecurs s hself k]
  exact this

/-- COLLAPSED. If every realm creates the archetype, creating again what was
created gives what was created, and every realm creates what the archetype
creates. -/
theorem collapsedCreationIsRecreated {n : Nat} (s : RealmModel n)
    (h : ∀ x, s.create x = s.archetype) :
    ∀ x, s.create (s.create x) = s.create x ∧ s.create x = s.create s.archetype := by
  intro x
  constructor
  · rw [h (s.create x), h x]
  · rw [h x, h s.archetype]

/-- COLLAPSED. Exposure reaches every depth from one, for every realm. The axioms
alone do not give this: `Hyperethics.Countermodels.orbit` refutes depth three. -/
theorem collapsedCreationExposesAtEveryDepth {n : Nat} (s : RealmModel n) (hm : IsModel s)
    (h : ∀ x, s.create x = s.archetype) :
    ∀ k : Nat, TransitiveExposure s (k + 1) := by
  intro k x
  have hk : iterate s.create (k + 1) x = s.archetype := h _
  rw [hk]
  have := hm.2.2.1 x
  rwa [h (s.create x)] at this

/-- `oneRealm` recreates its archetype at every depth. -/
theorem oneRealmRecreatesItself :
    ∀ k : Nat, iterate oneRealm.create k oneRealm.archetype = oneRealm.archetype :=
  selfCreationRecurs oneRealm oneRealmArchetypeCreatesItself

/-- In `oneRealm` exposure reaches every depth, zero and one included. -/
theorem oneRealmExposesAtEveryDepth : ∀ k : Nat, TransitiveExposure oneRealm k := by
  intro k x
  rw [onlyRealm x]
  exact selfCreationReturnsAtEveryDepth oneRealm oneRealmIsModel
    oneRealmArchetypeCreatesItself k

/-- The archetype is created, by `maker`, and does not create itself. The
archetype creates `world`, and `world` creates itself. -/
abbrev createdByAnother : RealmModel 3 :=
  { archetype := 0
    create := mapOf 0 [2, 0, 2]
    other := relOf [(2, 0), (0, 0)]
    inhabits := relOf [(0, 0), (0, 2)]
    returnsOn := relOf [(2, 0), (2, 1), (2, 2)] }

theorem createdByAnotherIsModel : IsModel createdByAnother := by decide

/-- From its first step on, the archetype's orbit stays at `world`. -/
theorem createdByAnotherStaysAtWorld :
    ∀ k : Nat, iterate createdByAnother.create (k + 1) createdByAnother.archetype = 2 := by
  intro k
  induction k with
  | zero => decide
  | succ k ih =>
    show createdByAnother.create
        (iterate createdByAnother.create (k + 1) createdByAnother.archetype) = 2
    rw [ih]
    decide

/-- So no depth of the archetype's orbit comes back to the archetype. -/
theorem createdByAnotherNeverRecreatesTheArchetype :
    ∀ k : Nat, iterate createdByAnother.create (k + 1) createdByAnother.archetype ≠
      createdByAnother.archetype := by
  intro k h
  rw [createdByAnotherStaysAtWorld k] at h
  exact absurd h (by decide)

/-- REFUTED: that an archetype some realm creates must recreate itself, or must
make creating again what was created give what was created.

The archetype is created -- by `maker` -- and no depth of its own orbit returns
to it. And `create (create maker)` is `world`, not `create maker`, which is the
archetype.

CONCLUSIVE: `createdByAnotherIsModel` shows the structure satisfies all four
axioms, so being created forces neither kind of recreation. -/
theorem createdByAnotherRefutesRecreation :
    createdByAnother.create 1 = createdByAnother.archetype ∧
      (∀ k : Nat, iterate createdByAnother.create (k + 1) createdByAnother.archetype ≠
        createdByAnother.archetype) ∧
      createdByAnother.create (createdByAnother.create 1) ≠ createdByAnother.create 1 :=
  ⟨by decide, createdByAnotherNeverRecreatesTheArchetype, by decide⟩

/-- The archetype creates itself, and `first` and `second` create each other. -/
abbrev selfCreating : RealmModel 3 :=
  { archetype := 0
    create := mapOf 0 [0, 2, 1]
    other := relOf [(0, 0), (1, 0), (2, 0)]
    inhabits := relOf [(0, 0), (0, 1), (0, 2)]
    returnsOn := relOf [(0, 0), (1, 1), (2, 2)] }

theorem selfCreatingIsModel : IsModel selfCreating := by decide

/-- REFUTED: that an archetype which creates itself makes creating again what was
created give what was created, or makes every realm create the archetype.

The archetype recreates itself at every depth (`selfCreationRecurs`), while
`first` and `second` trade places: `create (create first)` is `first`, not
`create first`, which is `second`.

CONCLUSIVE: `selfCreatingIsModel` shows the structure satisfies all four
axioms. -/
theorem selfCreatingRefutesCollapse :
    selfCreating.create selfCreating.archetype = selfCreating.archetype ∧
      selfCreating.create (selfCreating.create 1) ≠ selfCreating.create 1 ∧
      selfCreating.create 1 ≠ selfCreating.archetype := by
  decide

-- ===========================================================================
-- Three questions the axioms leave open at the archetype.
-- Each is settled one way by `oneRealm` and the other way by a model already in
-- the repository, so each is INDEPENDENT of L0: statable, and neither provable
-- nor refutable from the four axioms.
-- ===========================================================================

/-- Whether the archetype is created. Yes in `oneRealm`; no in `minimal`. -/
theorem createdIsUndecided :
    (IsModel oneRealm ∧ oneRealm.create oneRealm.archetype = oneRealm.archetype) ∧
      (IsModel minimal ∧ ∀ x : Fin 2, minimal.create x ≠ minimal.archetype) := by
  decide

/-- Whether the archetype is `other` than itself. Yes in `oneRealm`; no in
`minimal`. -/
theorem otherAtTheArchetypeIsUndecided :
    (IsModel oneRealm ∧ oneRealm.other oneRealm.archetype oneRealm.archetype = true) ∧
      (IsModel minimal ∧ minimal.other minimal.archetype minimal.archetype = false) := by
  decide

/-- Whether one-step return holds: `returnsOn (create x) x` for every `x`.
ax-return gives period two, and this is period one. Yes in `oneRealm`; no in
`orbit`, where it fails at the archetype. -/
theorem oneStepReturnIsUndecided :
    (IsModel oneRealm ∧ TransitiveExposure oneRealm 1) ∧
      (IsModel orbit ∧ ¬ TransitiveExposure orbit 1) := by
  decide

-- ===========================================================================
-- Operations named by realms.
-- `create` takes realms, and it is not one, so nothing at L0 can create it.
-- The nearest question L0 can state is whether operations can be NAMED by
-- realms.
--
-- (Noted 2026-09-23: "nothing at L0 can create it" held until L0 declared
-- `Operation` and `Value` that day. Nothing can apply `create` to `create`
-- still. But the corrected fifth axiom has the archetype create every
-- operation, `create` included, through `createsOperation`, which is not
-- `create`: `Hyperethics.OperationModels.archetypeCreatesCreateInEveryModel`,
-- in every model of all five. What this section proves about naming operations
-- by realms is unchanged. THIS NOTE SAID "No realm can create `create` still. A
-- value can, through `normCreates`" UNTIL LATER ON 2026-09-23, when Tyler
-- corrected the fifth axiom.)
-- ===========================================================================

/-- At one realm there is exactly one operation on realms, and it is `create`.
So there is exactly one way to name operations by realms: `create` by the
archetype. Under that naming, the archetype creating the realm that names
`create` is `create archetype = archetype`, which holds
(`oneRealmArchetypeCreatesItself`). -/
theorem oneRealmHasOneOperation : ∀ f : Fin 1 → Fin 1, f = oneRealm.create := by
  intro f
  funext x
  exact (onlyRealm (f x)).trans (onlyRealm (oneRealm.create x)).symm

/-- With two distinct realms, no family of operations indexed by realms contains
every operation. This is Cantor's diagonal: the operation that differs from
`g x` at `x`, for every `x`, is missing from `g`.

So every operation can be named by a realm only at one realm. At two or more,
naming `create` alone would need a map L0 does not declare. -/
theorem realmsCannotCarryEveryOperation {n : Nat} (a b : Fin n) (hab : a ≠ b)
    (g : Fin n → (Fin n → Fin n)) : ∃ f : Fin n → Fin n, ∀ x, g x ≠ f := by
  refine ⟨fun x => if g x x = a then b else a, ?_⟩
  intro x hx
  have hxx : g x x = (if g x x = a then b else a) := congrFun hx x
  by_cases h : g x x = a
  · rw [if_pos h] at hxx
    exact hab (h.symm.trans hxx)
  · rw [if_neg h] at hxx
    exact h hxx

end OneRealm
end Hyperethics
