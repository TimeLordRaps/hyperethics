/-
Hyperethics.OperationModels
Operations and values at L0, and the fifth L0 axiom, over finite structures.

Source: `L0_creation.hm`, Sections I-V, as declared on 2026-09-23: USER-DECLARED
(Tyler Roost), "L0 needs operations and values for hyperethics", and then, as a
correction later the same day, "the archetype of creation creates all operations
and all values".

Like `Hyperethics.Independence` and `Hyperethics.OneRealm`, this module does NOT
import `Hyperethics.L0Creation`: a structure shown to satisfy the axioms by
assuming them would show nothing. Every theorem here rests on at most `propext`
and `Quot.sound`, and the audit checks that.

THE AXIOM. The archetype creates every operation, and it creates every value
(`AxArchetypeCreatesOperationsAndValues`): two universals, one per carrier.
"Creates" is read as two relations of its own, `createsOperation` and
`createsValue`, and not as `create`, which takes a realm to a realm. "All" is
read as every, not as only. Both readings are Claude's; the sentence is Tyler's.

(THIS MODULE PROVED THINGS ABOUT ANOTHER AXIOM UNTIL LATER ON 2026-09-23. The
first reading of "the archetype values create operations" was that SOME value
the archetype holds creates SOME operation, and three stronger forms of it were
refuted here. Tyler corrected the axiom, and the three forms, their
countermodels and the theorems relating them went with the reading.
`L0_creation.hm` records what they said.)

WHAT IS PROVED.

  1. The fifth axiom says nothing about realms. Every model of the four creation
     axioms extends to a model of all five with its realms unchanged
     (`withOperationsIsL0Model`), so every refutation stated with `IsModel` in
     `Hyperethics.Independence`, `Hyperethics.Countermodels` and
     `Hyperethics.OneRealm` stands under all five (`transfer`).

  2. THE ARCHETYPE CREATES `create` in every model of all five
     (`archetypeCreatesCreateInEveryModel`), the finite form of
     `d-archetype-creates-create`, and the four alone do not give it
     (`theFourDoNotGiveTheDerive`).

  3. THE ONE-ELEMENT MODEL. One realm, one value, one operation. It satisfies all
     five axioms and nothing else on those carriers does
     (`oneElementIsTheOnlyOne`). In it the archetype creates itself, by `create`,
     and creates `create`, by `createsOperation`
     (`everyOneElementModelCreatesItselfAndCreate`). The two have different
     sources: the second holds in every model of the five, and the first fails
     on `minimal` (`theTwoHalvesComeApart`).

  4. ONLY, AND EVERY. Neither `nd-only-the-archetype-creates` nor
     `nd-every-realm-creates` follows. Wherever a model of the four has a realm
     besides the archetype, its realms extend both to a model of all five in
     which only the archetype creates and to one in which every realm does
     (`realmsDecideNeither`). On one realm both are forced
     (`oneRealmForcesBoth`).

  5. The five are independent (`fiveAxiomsAreIndependent`); the fifth is
     independent of the four on the realms of EVERY model of them
     (`realmsDoNotDecideTheFifth`); and neither half of the fifth follows from
     the other (`theHalvesOfTheFifthAreIndependent`). Stated under one pair of
     quantifiers, the two halves would assert nothing where there is no value
     (`whyTheHalvesAreStatedApart`).

WHAT IS NOT STATABLE HERE. That the archetype is immanent in an operation or in
a value. `inhabits` relates realms, and neither is one; the source records this
as `nd-immanence-in-operations`. Nor does anything here apply an operation to a
realm: `opCreate` names `create` and carries no map, and `createsOperation` is
not `create`.

CARRIER LEGEND. Realms, values and operations are three separate carriers,
`Fin n`, `Fin nv` and `Fin no`. Every structure below keeps the realms of `r`
and has one operation, `create`, as operation `0`, and one value, `0` -- except
`nothingCreatedOnEmpty r`, which has no value at all.

  withOperations r          every realm creates operation 0 and value 0
  archetypeAlone r          the archetype creates both, and no other realm does
  firstHalfOnly r           every realm creates operation 0, and none value 0
  secondHalfOnly r          every realm creates value 0, and none operation 0
  noneCreated r             nothing creates anything
  nothingCreatedOnEmpty r   nothing creates anything, and there is no value

A value or an operation is an index with a name for the reader's benefit.
Reading value `0` as a particular good is an interpretation L0 does not license.
-/

import Hyperethics.OneRealm

namespace Hyperethics
namespace OperationModels

open Independence (minimal withoutOther withoutImmanence withoutReturn withoutArchetypeSelf)
open OneRealm (oneRealm onlyRealm)

-- ===========================================================================
-- The fifth axiom says nothing about realms.
-- ===========================================================================

/-- Any realm structure, with one value and one operation, `create`: every realm
creates both. -/
abbrev withOperations {n : Nat} (r : RealmModel n) : OperationModel n 1 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun _ _ => true
    createsValue := fun _ _ => true }

/-- The extension leaves the realms as they were. -/
theorem withOperationsKeepsTheRealms {n : Nat} (r : RealmModel n) :
    (withOperations r).toRealmModel = r := rfl

/-- Every model of the four creation axioms extends to a model of all five. -/
theorem withOperationsIsL0Model {n : Nat} (r : RealmModel n) (h : IsModel r) :
    IsL0Model (withOperations r) :=
  ⟨h, fun _ => rfl, fun _ => rfl⟩

/-- TRANSFER. A claim about realms that some model of the four creation axioms
refutes is refuted by a model of all five, on the same realms. So every
refutation in this translation stated with `IsModel` stands under the fifth
axiom, and none needs restating. -/
theorem transfer {n : Nat} (claim : RealmModel n → Prop) (r : RealmModel n)
    (h : IsModel r) (hc : ¬ claim r) :
    ∃ s : OperationModel n 1 1, IsL0Model s ∧ s.toRealmModel = r ∧ ¬ claim s.toRealmModel :=
  ⟨withOperations r, withOperationsIsL0Model r h, rfl, hc⟩

-- ===========================================================================
-- What the fifth axiom gives.
-- ===========================================================================

/-- `d-archetype-creates-create`, in every finite model of all five: the
archetype creates `create`. The first half of the fifth axiom at `opCreate`,
with no appeal to the realms or to how many operations there are. -/
theorem archetypeCreatesCreateInEveryModel {n nv no : Nat} (s : OperationModel n nv no)
    (h : IsL0Model s) : ArchetypeCreatesCreate s :=
  h.2.1 s.opCreate

/-- Any realm structure, with one value and one operation, and nothing created.
Fails the fifth axiom alone. -/
abbrev noneCreated {n : Nat} (r : RealmModel n) : OperationModel n 1 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun _ _ => false
    createsValue := fun _ _ => false }

/-- The four creation axioms do not give `d-archetype-creates-create`: on the
realms of every model of them, `noneCreated r` keeps the four and the archetype
does not create `create`. The finite half of what the audit reads off the
kernel, that the derive rests on the fifth axiom and on none of the four. -/
theorem theFourDoNotGiveTheDerive {n : Nat} (r : RealmModel n) (h : IsModel r) :
    IsModel (noneCreated r).toRealmModel ∧ ¬ ArchetypeCreatesCreate (noneCreated r) :=
  ⟨h, fun hc => absurd (show false = true from hc) (by decide)⟩

-- ===========================================================================
-- The one-element model.
-- ===========================================================================

/-- One realm, one value, one operation: `oneRealm`, with operations. The
archetype creates itself, and creates `create` and the one value. -/
abbrev oneElement : OperationModel 1 1 1 := withOperations oneRealm

theorem oneElementIsL0Model : IsL0Model oneElement := by decide

/-- Every structure on one realm, one value and one operation that satisfies all
five axioms is `oneElement`. The four fix the realms, as in
`Hyperethics.OneRealm.oneRealmIsTheOnlyOne`, and the fifth then makes the one
realm create the one operation and the one value. The axioms leave nothing to
choose. -/
theorem oneElementIsTheOnlyOne (s : OperationModel 1 1 1) (h : IsL0Model s) :
    s.opCreate = 0 ∧ s.createsOperation 0 0 = true ∧ s.createsValue 0 0 = true ∧
      ∀ x y : Fin 1, s.archetype = 0 ∧ s.create x = 0 ∧ s.other x y = true ∧
        s.inhabits x y = true ∧ s.returnsOn x y = true := by
  obtain ⟨hm, ho, hv⟩ := h
  have ea : s.archetype = 0 := onlyRealm s.archetype
  have hc := ho 0
  have hw := hv 0
  rw [ea] at hc hw
  exact ⟨onlyRealm _, hc, hw, OneRealm.oneRealmIsTheOnlyOne s.toRealmModel hm⟩

/-- The archetype creates the archetype, by `create`, and creates `create`, by
`createsOperation`. -/
theorem oneElementCreatesItselfAndCreate :
    oneElement.create oneElement.archetype = oneElement.archetype ∧
      ArchetypeCreatesCreate oneElement := by
  decide

/-- The same of every structure that satisfies all five on one realm, one value
and one operation. The first half is the one realm. The second is the fifth
axiom, and holds on any carriers (`archetypeCreatesCreateInEveryModel`). -/
theorem everyOneElementModelCreatesItselfAndCreate (s : OperationModel 1 1 1)
    (h : IsL0Model s) : s.create s.archetype = s.archetype ∧ ArchetypeCreatesCreate s :=
  ⟨(onlyRealm _).trans (onlyRealm _).symm, archetypeCreatesCreateInEveryModel s h⟩

/-- The two halves of the one-element result have different sources. The
archetype creates `create` in `oneElement` and in `minimal` extended, as in
every model of the five; it creates itself in `oneElement` and not in `minimal`,
where nothing creates the archetype. The fifth axiom gives the second half
everywhere, and only the one realm gives the first.

(THIS SAID, UNTIL LATER ON 2026-09-23, that one operation forces the second
half and one realm the first, and that neither forces the other. That was true
of the first reading of the fifth axiom, in which a value the archetype holds
creates `create`.) -/
theorem theTwoHalvesComeApart :
    (IsL0Model oneElement ∧
      oneElement.create oneElement.archetype = oneElement.archetype ∧
      ArchetypeCreatesCreate oneElement) ∧
    (IsL0Model (withOperations minimal) ∧
      minimal.create minimal.archetype ≠ minimal.archetype ∧
      ArchetypeCreatesCreate (withOperations minimal)) := by
  decide

-- ===========================================================================
-- Only the archetype, or every realm.
-- ===========================================================================

/-- Any realm structure, with one value and one operation, `create`, both
created by the archetype and by no other realm. -/
abbrev archetypeAlone {n : Nat} (r : RealmModel n) : OperationModel n 1 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun x _ => x == r.archetype
    createsValue := fun x _ => x == r.archetype }

/-- REFUTED, both `nd-only-the-archetype-creates` and `nd-every-realm-creates`,
and THE REALMS DECIDE NEITHER. Take any model of the four creation axioms with a
realm `x` besides the archetype. `withOperations r` satisfies all five and has
`x` creating `create`, so it is not only the archetype that creates;
`archetypeAlone r` satisfies all five and has `x` creating nothing, so it is not
every realm.

CONCLUSIVE: each failing structure satisfies all five axioms. On `minimal`,
realm `1` is such an `x`. -/
theorem realmsDecideNeither {n : Nat} (r : RealmModel n) (h : IsModel r)
    (x : Fin n) (hx : x ≠ r.archetype) :
    (IsL0Model (withOperations r) ∧ EveryRealmCreates (withOperations r) ∧
      ¬ OnlyTheArchetypeCreates (withOperations r)) ∧
    (IsL0Model (archetypeAlone r) ∧ OnlyTheArchetypeCreates (archetypeAlone r) ∧
      ¬ EveryRealmCreates (archetypeAlone r)) := by
  refine ⟨⟨withOperationsIsL0Model r h, ⟨fun _ _ => rfl, fun _ _ => rfl⟩, ?_⟩,
    ⟨⟨h, fun _ => beq_self_eq_true _, fun _ => beq_self_eq_true _⟩,
      ⟨fun _ _ hy => eq_of_beq hy, fun _ _ hy => eq_of_beq hy⟩, ?_⟩⟩
  · intro hon
    exact hx (hon.1 x 0 rfl)
  · intro hall
    exact hx (eq_of_beq (hall.1 x 0))

/-- On one realm both are forced. Its only realm is the archetype, so what the
archetype creates, every realm creates, and nothing but the archetype could
create anything. -/
theorem oneRealmForcesBoth {nv no : Nat} (s : OperationModel 1 nv no) (h : IsL0Model s) :
    OnlyTheArchetypeCreates s ∧ EveryRealmCreates s := by
  have ex : ∀ x : Fin 1, x = s.archetype := fun x => (onlyRealm x).trans (onlyRealm _).symm
  refine ⟨⟨fun x _ _ => ex x, fun x _ _ => ex x⟩, ⟨fun x o => ?_, fun x v => ?_⟩⟩
  · rw [ex x]
    exact h.2.1 o
  · rw [ex x]
    exact h.2.2 v

-- ===========================================================================
-- Independence.
-- ===========================================================================

/-- The fifth axiom is independent of the four on the realms of EVERY model of
them: it holds in `withOperations r` and fails in `noneCreated r`. -/
theorem realmsDoNotDecideTheFifth {n : Nat} (r : RealmModel n) (h : IsModel r) :
    IsL0Model (withOperations r) ∧
      IsModel (noneCreated r).toRealmModel ∧
      ¬ AxArchetypeCreatesOperationsAndValues (noneCreated r) :=
  ⟨withOperationsIsL0Model r h, h,
    fun hf => absurd (show false = true from hf.1 0) (by decide)⟩

/-- Every realm creates every operation, and no realm creates the value. -/
abbrev firstHalfOnly {n : Nat} (r : RealmModel n) : OperationModel n 1 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun _ _ => true
    createsValue := fun _ _ => false }

/-- Every realm creates the value, and no realm creates `create`. -/
abbrev secondHalfOnly {n : Nat} (r : RealmModel n) : OperationModel n 1 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun _ _ => false
    createsValue := fun _ _ => true }

/-- Neither half of the fifth axiom follows from the other and the four, on the
realms of any model of the four. -/
theorem theHalvesOfTheFifthAreIndependent {n : Nat} (r : RealmModel n) (h : IsModel r) :
    (IsModel (firstHalfOnly r).toRealmModel ∧
      (∀ o : Fin 1,
        (firstHalfOnly r).createsOperation (firstHalfOnly r).archetype o = true) ∧
      ¬ ∀ v : Fin 1,
        (firstHalfOnly r).createsValue (firstHalfOnly r).archetype v = true) ∧
    (IsModel (secondHalfOnly r).toRealmModel ∧
      (∀ v : Fin 1,
        (secondHalfOnly r).createsValue (secondHalfOnly r).archetype v = true) ∧
      ¬ ∀ o : Fin 1,
        (secondHalfOnly r).createsOperation (secondHalfOnly r).archetype o = true) :=
  ⟨⟨h, fun _ => rfl, fun hv => absurd (show false = true from hv 0) (by decide)⟩,
    ⟨h, fun _ => rfl, fun ho => absurd (show false = true from ho 0) (by decide)⟩⟩

/-- Any realm structure, with one operation, `create`, no value at all, and
nothing created. -/
abbrev nothingCreatedOnEmpty {n : Nat} (r : RealmModel n) : OperationModel n 0 1 :=
  { toRealmModel := r
    opCreate := 0
    createsOperation := fun _ _ => false
    createsValue := fun _ _ => false }

/-- WHY THE TWO HALVES ARE STATED APART. Under one pair of quantifiers -- for
every operation and every value, both are created -- the axiom would hold of
`nothingCreatedOnEmpty r`, where the archetype creates nothing, because with no
value there is nothing for the pair to range over. The axiom as declared fails
there, at `create`. -/
theorem whyTheHalvesAreStatedApart {n : Nat} (r : RealmModel n) (h : IsModel r) :
    IsModel (nothingCreatedOnEmpty r).toRealmModel ∧
      (∀ o : Fin 1, ∀ v : Fin 0,
        (nothingCreatedOnEmpty r).createsOperation
            (nothingCreatedOnEmpty r).archetype o = true ∧
          (nothingCreatedOnEmpty r).createsValue
            (nothingCreatedOnEmpty r).archetype v = true) ∧
      ¬ AxArchetypeCreatesOperationsAndValues (nothingCreatedOnEmpty r) :=
  ⟨h, fun _ v => v.elim0, fun hf => absurd (show false = true from hf.1 0) (by decide)⟩

/-- No L0 axiom follows from the other four. Each structure of
`Hyperethics.Independence`, extended by `withOperations`, fails its one creation
axiom and keeps the other three and the fifth; `noneCreated minimal` keeps the
four and fails the fifth. -/
theorem fiveAxiomsAreIndependent :
    (¬ AxOther (withOperations withoutOther).toRealmModel ∧
      AxImmanence (withOperations withoutOther).toRealmModel ∧
      AxReturn (withOperations withoutOther).toRealmModel ∧
      AxArchetypeSelf (withOperations withoutOther).toRealmModel ∧
      AxArchetypeCreatesOperationsAndValues (withOperations withoutOther)) ∧
    (¬ AxImmanence (withOperations withoutImmanence).toRealmModel ∧
      AxOther (withOperations withoutImmanence).toRealmModel ∧
      AxReturn (withOperations withoutImmanence).toRealmModel ∧
      AxArchetypeSelf (withOperations withoutImmanence).toRealmModel ∧
      AxArchetypeCreatesOperationsAndValues (withOperations withoutImmanence)) ∧
    (¬ AxReturn (withOperations withoutReturn).toRealmModel ∧
      AxOther (withOperations withoutReturn).toRealmModel ∧
      AxImmanence (withOperations withoutReturn).toRealmModel ∧
      AxArchetypeSelf (withOperations withoutReturn).toRealmModel ∧
      AxArchetypeCreatesOperationsAndValues (withOperations withoutReturn)) ∧
    (¬ AxArchetypeSelf (withOperations withoutArchetypeSelf).toRealmModel ∧
      AxOther (withOperations withoutArchetypeSelf).toRealmModel ∧
      AxImmanence (withOperations withoutArchetypeSelf).toRealmModel ∧
      AxReturn (withOperations withoutArchetypeSelf).toRealmModel ∧
      AxArchetypeCreatesOperationsAndValues (withOperations withoutArchetypeSelf)) ∧
    (IsModel (noneCreated minimal).toRealmModel ∧
      ¬ AxArchetypeCreatesOperationsAndValues (noneCreated minimal)) := by
  decide

end OperationModels
end Hyperethics
