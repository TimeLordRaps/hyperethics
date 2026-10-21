/-
Hyperethics.L0Creation
Layer 0: Creation. The abstract theory -- parameters, axioms, and derives.

Source: `L0_creation.hm`, Sections I-IV.

WHAT IS ASSUMED HERE, AND WHY IT IS ASSUMED WITH `axiom`
--------------------------------------------------------
Lean's `opaque` without a body requests an `Inhabited` default; it does not
declare an abstract parameter. Every uninterpreted primitive of the source is
therefore declared with `axiom`, which is what it actually is: something taken
rather than shown. `#print axioms` then reports it, and the audit counts it. This
is the same correction hypermath's translation records, made here from the start
rather than after a failed build.

The consequence is that `#print axioms` output mixes three kinds of name, and the
audit separates them rather than reporting one number:

  * Lean's own logical axioms -- `propext`, `Quot.sound`, `Classical.choice`.
    These are assumptions of Lean's logic, not of hyperethics.
  * Uninterpreted PARAMETERS -- `Realm`, `Norm`, `archetype`, `create`, the three
    norm formers, and `Borne`; and, since 2026-09-23, `Operation`, `Value`,
    `opCreate`, `normCreatesOperation` and `normCreatesValue`. These carry no
    content. Assuming them is assuming that the vocabulary denotes, not that
    anything is true of it. (The last two were `normHolds` and `normCreates`
    until later on 2026-09-23, when Tyler corrected the fifth axiom.)
  * Logical AXIOMS -- the four creation axioms of Section III, and since
    2026-09-23 the fifth, USER-DECLARED. These carry content, and every derive
    below is exactly as strong as the ones it names. One derive names the fifth,
    `dArchetypeCreatesCreate`, and it names no other. (THIS SAID "No derive
    names the fifth." UNTIL LATER ON 2026-09-23.)

TRANSLATION DECISION: `Norm` IS NOT COLLAPSED INTO `Prop`
---------------------------------------------------------
The source is explicit that `Norm :: Type` because "normative claims are
first-class objects here, not metalanguage". Rendering `norm-inhabits` as a
`Prop`-valued relation would make them metalanguage, which is the one thing
Section I rules out. So the norm formers are `Norm`-valued, exactly as declared,
and a separate predicate `Borne` says of a norm what the source says of it: that
it is BORNE rather than UNBORNE.

`Borne` HAS NO SOURCE DECLARATION. It is introduced by this translation to state
in Lean what the source states in prose, and the audit counts it as
translation-introduced rather than source-backed. It is the price of not
collapsing the two levels, and the price is recorded rather than absorbed.
BORNE does not mean true, justified, good, or obligatory. It means the claim's
subject is reached by what the claim concerns.

WHAT IS NOT HERE
----------------
No evaluative primitive. There is no `good`, `ought`, `prefer`, `value`, `harm`,
or `choose` in this file or anywhere in this translation, and the audit fails if
one appears. That is `nd-good-from-immanence` enforced rather than documented.

(NOTED 2026-09-23: the sentence above is no longer true of names, and was not
true of the whole translation once L4 declared `opGoodness`. This file now
declares `Value`, `normCreatesValue` and `axArchetypeCreatesOperationsAndValues`,
USER-DECLARED, and the audit admits exactly those names because it finds them in
`L0_creation.hm`. What the sentence protects still holds: nothing here ranks a
`Value`, compares two, or calls one good; one derive rests on the fifth axiom,
`dArchetypeCreatesCreate`, and it says the archetype creates `create`, not that
anything is good, and the audit checks against the kernel that no other derive
rests on it; and any other name containing an evaluative word still fails it.
THIS NOTE NAMED `axArchetypeValuesCreateOperations` AND SAID "no derive rests on
the fifth axiom" UNTIL LATER ON 2026-09-23, when Tyler corrected the axiom.)

No ordinal stage, no notation, no library. A foundation that needs a stage index
to state its ground is not a foundation.
-/

import Hyperethics.FiniteModel

namespace Hyperethics

-- ===========================================================================
-- Section I: PRIMITIVES
-- Two irreducibles. One operation. Nothing prior.
-- (Noted 2026-09-23: two carriers, `Operation` and `Value`, and one constant,
-- `opCreate`, follow `create`. It is still the one operation on realms.)
-- ===========================================================================

/-- The ground type. Every entity in this system is a Realm.

CRITICAL: creators and what they create share ONE type. There is no separate
`Creator` type. Immanence is not statable across two types -- a creator of a
different kind than its creation cannot be inside it. The co-typing IS the
structural precondition of the moral ground. -/
axiom Realm : Type

/-- The normative claim type. A Norm is a Realm-level claim that is either BORNE
or UNBORNE. `Norm` is not `Realm`: a Realm is a bearer, a Norm is a claim about
what reaches a bearer. -/
axiom Norm : Type

/-- That a norm is BORNE rather than UNBORNE.

TRANSLATION-INTRODUCED. The source names the BORNE/UNBORNE distinction in prose
and does not declare a predicate for it; stating the axioms in Lean requires one.
It carries no content of its own: nothing below says what being borne consists
in, and no axiom constrains `Borne` except through the four of Section III. -/
axiom Borne : Norm → Prop

/-- The archetypal creator. Itself a Realm, never a thing of another kind.

One irreducible in three structural roles: as creator, the source from which
realms are created; as inhabitant, a dweller within the realms it creates; as
bearer, the one that what it creates returns to. The roles are not three separate
things but three angles on one thing, and only their identity in one entity is a
moral ground. -/
axiom archetype : Realm

/-- The sole primitive operation. All normative structure derives from `create`
alone. In particular there is no primitive `good`, `ought`, `prefer`, `value`,
`harm`, or `choose`.

(NOTED 2026-09-23: still the only operation on realms, and the only thing here
that applies to anything. "Derives from `create` alone" is true of the four
creation axioms and of every derive but one, not of the fifth axiom, which is
declared, or of `dArchetypeCreatesCreate`, which rests on it. And there is now a
primitive `Value`: a carrier, which ranks nothing. THIS NOTE SAID "and the
derives" UNTIL LATER ON 2026-09-23, when the corrected fifth axiom gave a derive
of its own.) -/
axiom create : Realm → Realm

/-- The type of operations, named as objects. DECLARED 2026-09-23, USER-DECLARED
(Tyler Roost): "L0 needs operations and values for hyperethics".

`create` is one of them, as `opCreate`, and L4's seven are constants of this
type; L4 declared the type itself until this date. NOT a map on realms: nothing
takes an `Operation` to `Realm → Realm`, so naming `create` here adds no second
way to create. NOT `Realm` either, which is what the co-typing note on `Realm`
predicts the cost of: `normInhabits` cannot take one, and
`nd-immanence-in-operations` is NOT STATABLE.

What is said of an operation at L0 is one thing, an opaque norm former in
Section II: a realm can create it (`normCreatesOperation`). The fifth axiom says
the archetype creates every one. (Added later on 2026-09-23, with the corrected
axiom.) -/
axiom Operation : Type

/-- The type of values. DECLARED 2026-09-23, USER-DECLARED in the same sentence.

A carrier, not an ordering: nothing ranks two values, applies one to a realm, or
calls one good. What is said of a value at L0 is one thing, an opaque norm former
in Section II: a realm can create it (`normCreatesValue`). The fifth axiom says
the archetype creates every one. Creating a value is not valuing it, holding it,
or ranking it.

(THIS SAID "What a value does at L0 is exactly two things, both opaque norm
formers in Section II: a realm can hold it (`normHolds`), and it can create an
operation (`normCreates`)." UNTIL LATER ON 2026-09-23, when Tyler corrected the
fifth axiom and both formers were withdrawn with the reading they carried.) -/
axiom Value : Type

/-- `create`, named as an operation. The only `Operation` L0 names.

The name does not carry the map. `create` is a function on realms and `opCreate`
is an object of type `Operation`, and the only link between them is this
declaration saying the second names the first -- enough to state that the
archetype creates `create` (`dArchetypeCreatesCreate`), and not enough to apply
`opCreate` to a realm. (THIS SAID "enough to state that a value creates
`create`" UNTIL LATER ON 2026-09-23.) -/
axiom opCreate : Operation

-- ===========================================================================
-- Section II: OPAQUE NORMATIVE PREDICATES
-- Declared here. Their semantics are CLOSED by L2 -- and this translation
-- closes none of them, exactly as the source's L2 closes none of them.
-- ===========================================================================

/-- `normOther x y`: x is not the same bearer as y. Pre-evaluative: bearer
nonidentity, not a preference and not a harm relation. -/
axiom normOther : Realm → Realm → Norm

/-- `normInhabits x y`: x dwells within the realm y and is reached by what
happens in y.

THIS IS THE MORAL IRREDUCIBLE. Every normative consequence in hyperethics traces
to this predicate and to nothing else. It does not say dwelling is good,
deserved, or chosen; it says only that what occurs in y is not exterior to x.

OPEN (GC-5): that membership-with-exposure carries normative rather than merely
descriptive force is the load-bearing interpretive claim of the entire layer. It
is DECLARED, not derived, and nothing in this translation discharges it. See
`Hyperethics.OpenObligations`. -/
axiom normInhabits : Realm → Realm → Norm

/-- `normReturns x y`: x returns to bear on y. Closure of the authored sequence,
not blame: consequence-orbit membership, not causation, fault, desert, or
punishment. -/
axiom normReturns : Realm → Realm → Norm

/-- `normCreatesOperation x o`: the realm x creates the operation o. DECLARED
2026-09-23, with the corrected fifth axiom.

"Creates" is the USER-DECLARED verb and it is NOT `create`, which takes a realm
to a realm; an operation is not a realm. A second creating relation, and nothing
at L0 relates the two -- not even at `opCreate`, which names `create` without
carrying it. Pre-evaluative: that x creates o makes neither of them good. No L2
interpretation is written for it; L2 predates it. -/
axiom normCreatesOperation : Realm → Operation → Norm

/-- `normCreatesValue x v`: the realm x creates the value v. DECLARED 2026-09-23,
with the corrected fifth axiom.

A third creating relation, for the same reason as the second: a value is neither
a realm nor an operation. Pre-evaluative: that x creates v does not make v good,
or x's, or anything x ought to keep. Creating a value is not valuing it.

WITHDRAWN THE SAME DAY, AND RECORDED HERE. Until later on 2026-09-23 this
section declared `normHolds : Realm → Value → Norm` (the realm x holds v) and
`normCreates : Value → Operation → Norm` (v creates o), which carried the first
reading of the fifth axiom. Tyler corrected the axiom: the archetype itself
creates every operation and every value. Nothing is held in the corrected
sentence and no value creates anything, so both went with the reading. Two out
and two in: the count of parameters is unchanged. -/
axiom normCreatesValue : Realm → Value → Norm

-- ===========================================================================
-- Section III: AXIOMS
-- Four. Minimum necessary. No redundancy -- and "no redundancy" is not asserted
-- here but PROVED, in `Hyperethics.Independence`, by four finite structures.
-- (Noted 2026-09-23: four creation axioms, and a fifth, USER-DECLARED, after
-- them. The five are proved independent in `Hyperethics.OperationModels`, by
-- five finite structures, and every model of the four extends to one of all
-- five with its realms unchanged.)
-- ===========================================================================

/-- `ax-other`: creating produces a bearer other than the creator.

Without it, creation collapses into the creator: nothing is created, no second
bearer exists, and no norm has anything to range over. The system is morally
trivial -- not permissive, EMPTY. -/
axiom axOther : ∀ x : Realm, Borne (normOther (create x) archetype)

/-- `ax-immanence`: THE GROUNDING MORAL OPERATION. The archetypal creator is
within everything it creates.

Without it, the creator stands outside its creation, is reached by nothing it
authors, and the system has no normative force at any point. Every other axiom
would still hold and the result would be a bare generative calculus. This axiom,
alone, is the difference between hyperethics and a theory of production. -/
axiom axImmanence : ∀ x : Realm, Borne (normInhabits archetype (create x))

/-- `ax-return`: what is created by what is created returns to bear on the
original.

Without it, authored consequence drifts outward forever and never lands.
Immanence would place the creator inside a realm whose own products never reach
back, which is exposure in name only. -/
axiom axReturn : ∀ x : Realm, Borne (normReturns (create (create x)) x)

/-- `ax-archetype-self`: SELF-CONSISTENCY AT THE SOURCE. The archetype dwells
within itself.

`ax-immanence` places the archetype inside every member of the image of `create`.
It cannot place the archetype inside ITSELF, because the archetype is not given
as `create x` for any `x`. The archetype is therefore the one member of its own
creative orbit that immanence alone does not reach.

It is NOT a claim that the archetype made itself. Dwelling in oneself and
authoring oneself are different claims, and only the first is asserted. -/
axiom axArchetypeSelf : Borne (normInhabits archetype archetype)

/-- `ax-archetype-creates-operations-and-values`. USER-DECLARED (Tyler Roost),
2026-09-23, preserved exactly: "the archetype of creation creates all operations
and all values".

The archetype creates every operation, and it creates every value. Two
universals, stated apart because `Value` may be empty, and one pair of
quantifiers over both would then assert nothing about operations either. Read as
"every", not "only": nothing here says that no other realm creates an operation
or a value (`nd-only-the-archetype-creates`), and nothing says that every realm
does (`nd-every-realm-creates`). Both are refuted in
`Hyperethics.OperationModels`.

NOT `create`: `normCreatesOperation` and `normCreatesValue` are opaque relations
of Section II, so the archetype creating `opCreate` (`dArchetypeCreatesCreate`)
is not `create` applied to anything, and not the archetype creating itself. NOT
a claim that the archetype creates a realm by creating an operation, and NOT a
claim that any value it creates is good.

DECLARED AS A CORRECTION. Until later on 2026-09-23 this was
`axArchetypeValuesCreateOperations`,
`∃ v : Value, ∃ o : Operation, Borne (normHolds archetype v) ∧ Borne (normCreates v o)`,
on Claude's reading of Tyler's earlier sentence "the archetype values create
operations": SOME value the archetype holds creates SOME operation. Tyler's
reply, preserved exactly: "Your 5th axiom doesnt seem correct to me, I think its
actually the archetype of creation creates all operations and all values." -/
axiom axArchetypeCreatesOperationsAndValues :
    (∀ o : Operation, Borne (normCreatesOperation archetype o)) ∧
      (∀ v : Value, Borne (normCreatesValue archetype v))

-- ===========================================================================
-- Section IV: DERIVES
-- Each is a theorem. None is admitted, and none is stated with `sorry`.
-- ===========================================================================

/-- The creative orbit of a realm: `x`, `create x`, `create (create x)`, and so
on. Depth `k` names the k-th member.

The source states the orbit for a finite carrier, where it closes. This
translation states it over `Nat` and so proves the STRONGER claim: the archetype
dwells in the k-th orbit member for EVERY natural k, with no finiteness
assumption. Nothing is lost by the generalization and the finiteness premise is
not needed. -/
noncomputable abbrev orbit (k : Nat) (x : Realm) : Realm := iterate create k x

/-- Step 1 of `d-self-contained`: every orbit member AFTER the first has the form
`create y`, so `ax-immanence` places the archetype inside each of them.

Stated separately so that `#print axioms` shows this step uses `ax-immanence` and
NOT `ax-archetype-self`. That the two steps take different axioms is a claim the
source makes in prose; here the kernel reports it. -/
theorem orbitAfterFirst (k : Nat) : Borne (normInhabits archetype (orbit (k + 1) archetype)) :=
  axImmanence (orbit k archetype)

/-- Step 2 and 3 of `d-self-contained`: the first orbit member is the archetype
itself, which `ax-immanence` reaches only if the archetype is `create y` for some
y, and the axioms do not say whether it is. `ax-archetype-self` closes the one
remaining member either way.

(THIS SAID "WHICH `ax-immanence` DOES NOT REACH, SINCE THE ARCHETYPE IS NOT
`create y` FOR ANY y" UNTIL 2026-09-23. That holds in `minimal`, `separating` and
`orbit`, and it does not follow from the axioms: `Hyperethics.OneRealm.oneRealm`
creates its archetype. It follows once `other` is nonidentity of realms,
`Hyperethics.OneRealm.nonidentityKeepsTheArchetypeUncreated`. Nothing here used
it, and the proof below is unchanged.)

Stated separately so that `#print axioms` shows this step uses
`ax-archetype-self` and NOT `ax-immanence`. -/
theorem orbitFirst : Borne (normInhabits archetype (orbit 0 archetype)) :=
  axArchetypeSelf

/-- `d-self-contained`: THE NUMBER ONE OPERATIONAL OPERANT.

The archetype is a self-contained creator: it dwells in its entire creative
orbit, itself included. Nothing it generates, at any depth, escapes it.

DERIVED from `ax-immanence` and `ax-archetype-self` together. Neither alone
suffices: the successor case is `orbitAfterFirst` and needs immanence, the zero
case is `orbitFirst` and needs the self axiom. `#print axioms` on this theorem
names both and nothing else; `Hyperethics.Independence` exhibits the finite
structures in which dropping either one breaks the operant at a named realm.

Status: FORM structurally. FRAME interpretively -- self-containment is STATED
USING `normInhabits`, the very relation immanence supplies. That the operant is
consistent at the level of interpretation, and not only structurally closed, is
GC-6, and this theorem neither discharges it nor depends on it. -/
theorem dSelfContained : ∀ k : Nat, Borne (normInhabits archetype (orbit k archetype))
  | 0 => orbitFirst
  | k + 1 => orbitAfterFirst k

/-- `d-no-exterior`: there is no realm the archetype creates and does not inhabit.

Not a prohibition -- nothing here forbids anything. A structural impossibility:
there is no position from which the archetype creates a realm it is exempt from.

Stated over an arbitrary `w` with the premise `w = create x`, matching the
source's quantifier rather than the simpler `forall x` form, so that the shape of
the source claim survives translation. -/
theorem dNoExterior : ∀ w x : Realm, w = create x → Borne (normInhabits archetype w) := by
  intro w x h
  subst h
  exact axImmanence x

/-- `d-authorship-exposure`: authorship entails exposure.

This is the whole normative content of L0. Everything L1 and above calls
obligation is a refinement of this one structural fact.

FORM for the two-step reach, which is what `ax-return` supplies. Arbitrary-depth
reach is NOT established: `Hyperethics.Countermodels` refutes depth three with a
structure satisfying all four axioms. -/
theorem dAuthorshipExposure :
    ∀ x : Realm,
      Borne (normInhabits archetype (create x)) ∧ Borne (normReturns (create (create x)) x) :=
  fun x => ⟨axImmanence x, axReturn x⟩

/-- `d-two-bearers`: the realm has at least two distinct bearers.

Plurality is DERIVED, not assumed. A one-bearer moral system is ruled out by the
axioms rather than excluded by stipulation.

WHAT THE STATEMENT BELOW CARRIES, noted 2026-09-23. The theorem is
`normOther (create archetype) archetype`: the created and its creator, related by
`other`. That they are two distinct REALMS is the reading of `other` as
nonidentity, which `L0_creation.hm` Section II glosses and leaves to L2 to close.
The axioms do not impose it: `Hyperethics.OneRealm.oneRealm` satisfies all four
on one realm, and there this statement holds as `other archetype archetype`. So
the plurality derived here is plurality under that reading, and
`Hyperethics.OneRealm.nonidentityNeedsTwoRealms` is the finite form of the
dependence. -/
theorem dTwoBearers : Borne (normOther (create archetype) archetype) :=
  axOther archetype

/-- To be archetypal at L0: to create no realm one does not inhabit.

`create` is unary, so the realms a bearer creates are exactly `create b`, and the
definition is the whole of "no exempt realm" for that bearer. -/
def Archetypal (b : Realm) : Prop := Borne (normInhabits b (create b))

/-- `d-archetypal-is-inexemptible`, the half that follows from the axioms: the
archetype is archetypal.

The other half -- that an ARBITRARY bearer is not -- is not provable here and is
not asserted here. It requires a structure satisfying every axiom in which some
bearer creates a realm it does not inhabit, and that structure is
`Hyperethics.Countermodels.separating`. The source records the separating model
as REQUIRED for this derive; it is required because this file cannot supply it. -/
theorem archetypeIsArchetypal : Archetypal archetype :=
  axImmanence archetype

/-- `d-archetype-creates-create`: the archetype creates `create`. DECLARED
2026-09-23, with the corrected fifth axiom.

An instance of the fifth axiom's first half at `opCreate`, and nothing more.
`#print axioms` names the fifth axiom and none of the four creation axioms.

WHAT IT IS NOT. It is not `create` applied to anything: `opCreate` names `create`
without carrying it, and `normCreatesOperation` is not `create`. So it does not
say the archetype creates ITSELF. That is `create archetype = archetype`, a claim
about realms, which holds in `Hyperethics.OneRealm.oneRealm` and fails in
`Hyperethics.Independence.minimal`; the axioms do not decide it. -/
theorem dArchetypeCreatesCreate : Borne (normCreatesOperation archetype opCreate) :=
  axArchetypeCreatesOperationsAndValues.1 opCreate

end Hyperethics
