/-
Hyperethics.FiniteModel
Finite realm models, and the L0 axioms as decidable predicates over them.

THIS MODULE DECLARES NO AXIOM AND IMPORTS NONE. That is its entire point, and it
is the reason it is a separate file from `Hyperethics.L0Creation`.

Every result proved against these structures is a result about a concrete finite
object. It holds whether or not the four L0 axioms are consistent, because it
never assumes them: it computes with a structure that either satisfies them or
does not. `#print axioms` on any theorem in the modules that build on this one
reports only Lean's own logical axioms -- `propext` and `Quot.sound`, which
arrive through `Decidable.decide` -- and never `Hyperethics.axImmanence` or any
of its siblings. The audit checks exactly that, because an independence result
proved from the axioms it claims to separate would be worthless.

THE EPISTEMIC CONTRACT, which the Python package carries in its return types and
which this file carries in its theorem statements:

  Model checking CONFIRMS NOTHING UNIVERSALLY. A single countermodel REFUTES
  CONCLUSIVELY.

So a theorem here of the form `IsModel s` is not evidence that the axioms are
sound, and nothing in this translation reads it as such. A theorem of the form
`IsModel s` together with `Not (Claim s)` IS conclusive against `Claim`, because
a structure satisfying every axiom while failing the claim shows the claim does
not follow from the axioms. The asymmetry is not stylistic; it is why both shapes
appear below and why only the second is ever called a refutation.

(Noted 2026-09-23. "The four L0 axioms", here and throughout this translation,
means the four creation axioms. The fifth, USER-DECLARED that day, is
`AxArchetypeCreatesOperationsAndValues` at the end of this file, over the
`OperationModel` structure; `Hyperethics.OperationModels` proves every model of
the four extends to a model of all five with its realms unchanged. It was
`AxArchetypeValuesCreateOperations` until Tyler corrected the axiom later the
same day.)

Source: `L0_creation.hm`, Sections I-V.
-/

namespace Hyperethics

/-- A finite structure interpreting the L0 primitives and opaque predicates.

The carrier is `Fin n`, so `create` is total by construction -- a Lean function
cannot be partial here, which removes the totality check the Python
implementation performs at runtime.

The three relations interpret the OPAQUE predicates of Section II and are
deliberately unconstrained beyond being relations on the carrier. In particular
`other` is not required to be irreflexive: reading it as nonidentity is an L2
semantic close, not an L0 fact, and imposing it here would smuggle that close
into the foundation. `OtherIsNonidentity` below asks the L2 question explicitly
instead.

`returnsOn` translates the source's `norm-returns`. It is not spelled `returns`
because that is a reserved token in Lean 4 term syntax. -/
structure RealmModel (n : Nat) where
  /-- The archetypal creator. A realm, never a thing of another kind: an element
  of the same carrier as everything it creates. The co-typing IS the structural
  precondition of the moral ground, and in this encoding it is not something one
  could fail to arrange. -/
  archetype : Fin n
  /-- The sole primitive operation. (Noted 2026-09-23: still the only operation
  on realms. `OperationModel.opCreate` names it as an operation and carries no
  map.) -/
  create : Fin n → Fin n
  /-- `other x y`: x is not the same bearer as y. Pre-evaluative. -/
  other : Fin n → Fin n → Bool
  /-- `inhabits x y`: x dwells within y and is reached by what happens in y.
  THE moral irreducible. Every normative consequence traces to this and to
  nothing else. -/
  inhabits : Fin n → Fin n → Bool
  /-- `returnsOn x y`: x returns to bear on y. Consequence-orbit membership, not
  causation, fault, desert, or punishment. -/
  returnsOn : Fin n → Fin n → Bool

/-- A relation given as an explicit list of ordered pairs. -/
abbrev relOf {n : Nat} (ps : List (Fin n × Fin n)) : Fin n → Fin n → Bool :=
  fun a b => ps.contains (a, b)

/-- A total map on the carrier given as the list of images, indexed by realm.
`fallback` is never selected when the list carries one entry per realm, and every
model below is stated that way. -/
abbrev mapOf {n : Nat} (fallback : Fin n) (images : List (Fin n)) : Fin n → Fin n :=
  fun i => images.getD i.val fallback

-- ===========================================================================
-- Section III: the four axioms, as decidable predicates.
-- ===========================================================================

/-- `ax-other`: creating produces a bearer other than the creator. -/
abbrev AxOther {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n, s.other (s.create x) s.archetype = true

/-- `ax-immanence`: THE GROUNDING MORAL OPERATION. The archetypal creator is
within everything it creates. -/
abbrev AxImmanence {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n, s.inhabits s.archetype (s.create x) = true

/-- `ax-return`: what is created by what is created returns to bear on the
original. -/
abbrev AxReturn {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n, s.returnsOn (s.create (s.create x)) x = true

/-- `ax-archetype-self`: the archetype dwells within itself.

Not a claim that the archetype made itself. Dwelling in oneself and authoring
oneself are different claims, and only the first is asserted. -/
abbrev AxArchetypeSelf {n : Nat} (s : RealmModel n) : Prop :=
  s.inhabits s.archetype s.archetype = true

/-- The structure satisfies every L0 axiom. This is the precondition for a
refutation: a failure inside a non-model shows nothing about the theory.

(Noted 2026-09-23: every creation axiom, which until that day was every L0
axiom. `IsL0Model` below adds the fifth. A refutation stated with `IsModel`
stands under all five, by `Hyperethics.OperationModels.transfer`.) -/
abbrev IsModel {n : Nat} (s : RealmModel n) : Prop :=
  AxOther s ∧ AxImmanence s ∧ AxReturn s ∧ AxArchetypeSelf s

-- ===========================================================================
-- Section IV: the derives, as decidable predicates over a finite structure.
-- ===========================================================================

/-- Iterated creation. Defined explicitly rather than taken from core so the
recursion associates the way the induction in `Hyperethics.L0Creation` needs. -/
def iterate {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | k + 1, x => f (iterate f k x)

/-- `d-no-exterior`: there is no realm the archetype creates and does not
inhabit. Quantified over the image of `create`, which in a finite carrier is
exactly the set of created realms. -/
abbrev DNoExterior {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n, s.inhabits s.archetype (s.create x) = true

/-- `d-authorship-exposure`: authorship entails exposure, at the two-step depth
`ax-return` supplies and no deeper. -/
abbrev DAuthorshipExposure {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n,
    s.inhabits s.archetype (s.create x) = true ∧
    s.returnsOn (s.create (s.create x)) x = true

/-- `d-two-bearers`: plurality, derived rather than assumed. It holds on one realm
too, as `other archetype archetype`; that the two bearers are two realms needs
`OtherIsNonidentity`. -/
abbrev DTwoBearers {n : Nat} (s : RealmModel n) : Prop :=
  s.other (s.create s.archetype) s.archetype = true

/-- A bearer inhabits its entire creative orbit, itself included.

`d : Fin n` suffices to reach every distinct orbit member. The carrier has `n`
elements and `create` is total, so the walk from a bearer must revisit a realm
within `n` steps; every distinct member therefore appears at some depth in
`0` to `n-1`. Checking the `Fin n` depths is exhaustive, not a sample. -/
abbrev SelfContained {n : Nat} (s : RealmModel n) (bearer : Fin n) : Prop :=
  ∀ d : Fin n, s.inhabits bearer (iterate s.create d.val bearer) = true

/-- THE NUMBER ONE OPERATIONAL OPERANT: self-consistency of the moral operator.

The grounding moral OPERATION is immanence. The OPERANT it must satisfy to run at
all is this. If it fails, the operator has generated something outside its own
creator: immanence would hold of created realms while the creator still had an
exterior, and the ground would be inconsistent with its own operation. -/
abbrev OperantSelfConsistency {n : Nat} (s : RealmModel n) : Prop :=
  SelfContained s s.archetype

-- ===========================================================================
-- Section V: the non-derives, as decidable predicates.
-- Stated so that a later layer cannot quietly assume them.
-- ===========================================================================

/-- `nd-universal-immanence`: EVERY bearer inhabits what it creates. NOT an L0
theorem -- the axioms constrain the archetype, not arbitrary bearers. -/
abbrev UniversalImmanence {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x : Fin n, s.inhabits x (s.create x) = true

/-- `nd-transitive-exposure`: exposure reaches to the given depth. `ax-return`
closes the TWO-step orbit and gives no three-step or n-step return. -/
abbrev TransitiveExposure {n : Nat} (s : RealmModel n) (depth : Nat) : Prop :=
  ∀ x : Fin n, s.returnsOn (iterate s.create depth x) x = true

/-- Whether this structure reads `other` as nonidentity. An L2 question, asked at
L0 so that the answer is on the record.

A failure here is NOT a defect. `other` is opaque at L0, and a model may
interpret it in a way L2 would later reject. -/
abbrev OtherIsNonidentity {n : Nat} (s : RealmModel n) : Prop :=
  ∀ x y : Fin n, s.other x y = true → x ≠ y

-- ===========================================================================
-- Operations and values. DECLARED 2026-09-23, USER-DECLARED (Tyler Roost):
-- "L0 needs operations and values for hyperethics", and then the fifth axiom.
-- ===========================================================================

-- (Until later on 2026-09-23 an instance deciding an existential over `Fin n`
-- stood here, because the first reading of the fifth axiom was an existential.
-- The corrected axiom is two universals, which core Lean decides, and nothing
-- else in the translation decides an existential, so the instance went with
-- the reading.)

/-- A finite structure interpreting all of L0: a `RealmModel` on `Fin n`, with
`nv` values and `no` operations.

`opCreate` names `create` as an operation and carries nothing. No field maps an
operation to `Fin n → Fin n`, exactly as the source declares no map from
`Operation` to `Realm -> Realm`; nothing here applies an operation to a realm.
`createsOperation` and `createsValue` interpret the two opaque predicates of the
corrected fifth axiom and, like the three before them, are unconstrained beyond
being relations. Neither carrier is `Fin n`, which is the source's typing: an
operation or a value is not a realm.

(Until later on 2026-09-23 the two relations were `holds : Fin n → Fin nv →
Bool` and `creates : Fin nv → Fin no → Bool`, for `norm-holds` and
`norm-creates`, which the source withdrew with the first reading.) -/
structure OperationModel (n nv no : Nat) extends RealmModel n where
  /-- `op-create`: `create`, named as an operation. -/
  opCreate : Fin no
  /-- `createsOperation x o`: the realm `x` creates the operation `o`. A second
  creating relation, NOT the primitive `create`, which takes a realm to a
  realm. -/
  createsOperation : Fin n → Fin no → Bool
  /-- `createsValue x v`: the realm `x` creates the value `v`. Pre-evaluative:
  not that `v` is good, or that `x` holds it. -/
  createsValue : Fin n → Fin nv → Bool

/-- `ax-archetype-creates-operations-and-values`, USER-DECLARED 2026-09-23 as
"the archetype of creation creates all operations and all values": the
archetype creates every operation, and it creates every value. Two universals,
because `Fin nv` may be empty. The name is the declaration's own words, which is
why the audit's evaluative guard admits it by name.

(Until later on 2026-09-23 this was `AxArchetypeValuesCreateOperations`, SOME
value the archetype holds creates SOME operation, on Claude's reading of an
earlier sentence. Tyler corrected it.) -/
abbrev AxArchetypeCreatesOperationsAndValues {n nv no : Nat}
    (s : OperationModel n nv no) : Prop :=
  (∀ o : Fin no, s.createsOperation s.archetype o = true) ∧
    (∀ v : Fin nv, s.createsValue s.archetype v = true)

/-- The structure satisfies every L0 axiom: the four creation axioms, on its
realm part, and the fifth. -/
abbrev IsL0Model {n nv no : Nat} (s : OperationModel n nv no) : Prop :=
  IsModel s.toRealmModel ∧ AxArchetypeCreatesOperationsAndValues s

/-- `d-archetype-creates-create`: the archetype creates `create`. A consequence
of the fifth axiom, and stated here so the finite side can check it. -/
abbrev ArchetypeCreatesCreate {n nv no : Nat} (s : OperationModel n nv no) : Prop :=
  s.createsOperation s.archetype s.opCreate = true

/-- `nd-only-the-archetype-creates`: nothing but the archetype creates an
operation or a value. NOT an L0 theorem; forced on one realm. -/
abbrev OnlyTheArchetypeCreates {n nv no : Nat} (s : OperationModel n nv no) : Prop :=
  (∀ x : Fin n, ∀ o : Fin no, s.createsOperation x o = true → x = s.archetype) ∧
    (∀ x : Fin n, ∀ v : Fin nv, s.createsValue x v = true → x = s.archetype)

/-- `nd-every-realm-creates`: every realm creates every operation and every
value. NOT an L0 theorem; forced on one realm. -/
abbrev EveryRealmCreates {n nv no : Nat} (s : OperationModel n nv no) : Prop :=
  (∀ x : Fin n, ∀ o : Fin no, s.createsOperation x o = true) ∧
    (∀ x : Fin n, ∀ v : Fin nv, s.createsValue x v = true)

end Hyperethics
