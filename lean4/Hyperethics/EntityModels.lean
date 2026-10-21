/-
Hyperethics.EntityModels
Finite structures for L1, and the separations they settle.

Source: `L1_entity.hm`, Section IV; `src/hyperethics/entity.py`.

THIS MODULE IMPORTS NOTHING. Not `Hyperethics.L1Entity`, not
`Hyperethics.L0Creation`, not `Hyperethics.FiniteModel`. Every result below is
about concrete `Fin n` data, so `#print axioms` reports Lean's own logical axioms
and no hyperethics axiom at all -- and that is the point rather than an economy.
An independence result proved FROM the axioms it separates would establish
nothing, and the only way to make that unfalsifiable is to put the separations
where the axioms cannot be reached.

The epistemic contract is L0's, unchanged:

  MODEL CHECKING CONFIRMS NOTHING UNIVERSALLY. A claim that holds in a structure
  has been checked against one structure.

  A SINGLE COUNTERMODEL REFUTES CONCLUSIVELY, provided the structure satisfies
  every axiom. `canonicalIsModel` and `linguisticIsModel` are what make the
  refutations below conclusive rather than decorative, and they are proved first
  for that reason.

CARRIER LEGEND. Four objects, matching `entity.py`'s canonical model exactly:

  0  deciding-program       decides, representable, linguistic  -> ENTITY
  1  opaque-decider         decides only                        -> not an entity
  2  inert-subject          subjectifiable only                 -> not an entity
  3  nonlinguistic-subject  decides, subjectifiable, no ToM     -> ENTITY

NAMING IS NOT INTERPRETATION. No object is called a person, an animal or a
machine, and none should be. L1 licenses no reading of its carrier, exactly as L0
licenses no reading of a realm as a person or a world.
-/

namespace Hyperethics
namespace EntityModels

/-- A finite structure interpreting the five L1 opaque predicates over `Fin n`.

`entities` IS CARRIED AS DATA AND NOT COMPUTED, which is the whole reason
`AxEntityClass` is a checkable constraint rather than a tautology. Computing the
class from its definition would make the class definition unfalsifiable in every
structure, and a constraint that cannot fail is not being checked. -/
structure EntityModel (n : Nat) where
  decides : Fin n → Bool
  subjectifiable : Fin n → Bool
  tomRepresentable : Fin n → Bool
  linguistic : Fin n → Bool
  entities : Fin n → Bool
  willRepresentable : Fin n → Bool

/-- A unary predicate given by listing its members. `abbrev` so that `decide`
reduces through it; a `def` here leaves the `Decidable` instance stuck. -/
abbrev memberOf {n : Nat} (members : List (Fin n)) : Fin n → Bool :=
  fun i => members.contains i

-- ===========================================================================
-- The four axioms, as decidable properties of a finite structure.
-- ===========================================================================

/-- `ax-entity-class`: an entity is exactly a decision-making object that can be
subjectified. -/
abbrev AxEntityClass {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.entities x = (s.decides x && s.subjectifiable x)

/-- `ax-subjectify-via-tom`: deciding plus representability suffices.
SUFFICIENT, NOT NECESSARY -- the converse is stated nowhere, which is what keeps
`theClassIsNotLanguageBound` available. -/
abbrev AxSubjectifyViaTom {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.decides x = true → s.tomRepresentable x = true → s.subjectifiable x = true

/-- `ax-tom-via-language`: representability is carried by language. -/
abbrev AxTomViaLanguage {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.tomRepresentable x = true → s.linguistic x = true

/-- `ax-entity-is-will-representable`: the entities are exactly the objects
representable as bearing a will. Checked in BOTH directions, because a one-way
reading is a different claim. -/
abbrev AxEntityIsWillRepresentable {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.entities x = s.willRepresentable x

/-- A structure satisfying every L1 axiom. Only such a structure can refute. -/
abbrev IsEntityModel {n : Nat} (s : EntityModel n) : Prop :=
  AxEntityClass s ∧ AxSubjectifyViaTom s ∧ AxTomViaLanguage s ∧
    AxEntityIsWillRepresentable s

/-- `d-will-representable-decides` in finite form. -/
abbrev WillRepresentableDecides {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.willRepresentable x = true → s.decides x = true

/-- Whether every SUBJECTIFIABLE object is will-representable.

FALSE in `canonical`, and the failure is informative rather than a defect: the
coextension is stated on the CLASS, so a subjectifiable non-decider is outside
it. This is the finite form of the alternative reading the source records and
does not take. -/
abbrev SubjectifiableIsWillRepresentable {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.subjectifiable x = true → s.willRepresentable x = true

-- ===========================================================================
-- Claims checked against the structures.
-- ===========================================================================

/-- The theory-of-mind ROUTE is language-bound: `d-entity-via-tom-is-linguistic`
in finite form. -/
abbrev RouteIsLinguistic {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.decides x = true → s.tomRepresentable x = true → s.linguistic x = true

/-- The CLASS is language-bound. A strictly stronger claim, and NOT a consequence
of the axioms -- see `theClassIsNotLanguageBound`. -/
abbrev ClassIsLinguistic {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.entities x = true → s.linguistic x = true

/-- Deciding suffices for subjectifiability. NOT an L1 theorem. -/
abbrev DecidingIsSubjectification {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.decides x = true → s.subjectifiable x = true

/-- Subjectifiability suffices for deciding. NOT an L1 theorem, in the other
direction. -/
abbrev SubjectifiableDecides {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.subjectifiable x = true → s.decides x = true

/-- A representable decider is an entity: `d-tom-decider-is-entity` in finite
form. -/
abbrev TomDeciderIsEntity {n : Nat} (s : EntityModel n) : Prop :=
  ∀ x : Fin n, s.decides x = true → s.tomRepresentable x = true → s.entities x = true

-- ===========================================================================
-- The canonical structure.
-- ===========================================================================

/-- The four objects L1 is about, in one structure satisfying all four axioms.

The first is Tyler's program case. The second and third are the countermodels
that separate the conjuncts of `ax-entity-class`. THE FOURTH IS THE ONE THAT
KEEPS THE OPEN PROBLEM OPEN: an entity the theory-of-mind route does not reach,
so nothing makes it linguistic. -/
abbrev canonical : EntityModel 4 :=
  { decides := memberOf [0, 1, 3]
    subjectifiable := memberOf [0, 2, 3]
    tomRepresentable := memberOf [0]
    linguistic := memberOf [0]
    entities := memberOf [0, 3]
    willRepresentable := memberOf [0, 3] }

theorem canonicalIsModel : IsEntityModel canonical := by decide

/-- `d-tom-decider-is-entity` and the four derives' finite shadow, checked. -/
theorem canonicalKeepsTheDerives :
    TomDeciderIsEntity canonical ∧ RouteIsLinguistic canonical := by decide

/-- The canonical structure with the non-linguistic entity removed.

Every entity here IS linguistic, and both structures satisfy all four axioms.
The difference between them is the difference between a theory that binds its
CLASS to language and one that binds only the ROUTE, and the axioms do not choose
between them. That undecidedness is nd-nonlinguistic-subjectification seen from
the model side. -/
abbrev linguisticOnly : EntityModel 3 :=
  { decides := memberOf [0, 1]
    subjectifiable := memberOf [0, 2]
    tomRepresentable := memberOf [0]
    linguistic := memberOf [0]
    entities := memberOf [0]
    willRepresentable := memberOf [0] }

theorem linguisticOnlyIsModel : IsEntityModel linguisticOnly := by decide

/-- The carrier of `canonical`, listed so the audit can republish counts that
come from the translation rather than from a person retyping them. -/
def carrier : List (Fin 4) := [0, 1, 2, 3]

/-- How many of the four objects are entities. -/
def entityCount : Nat := (carrier.filter (fun i => canonical.entities i)).length

/-- How many of the four objects decide. STRICTLY MORE THAN `entityCount`, and
that gap is `decidingIsCheap`. -/
def deciderCount : Nat := (carrier.filter (fun i => canonical.decides i)).length

/-- How many entities are linguistic. STRICTLY FEWER THAN `entityCount`, and that
gap is `theClassIsNotLanguageBound`. -/
def linguisticEntityCount : Nat :=
  (carrier.filter (fun i => canonical.entities i && canonical.linguistic i)).length

/-- How many objects are representable as bearing a will. Equal to `entityCount`
in every model of the axioms, by the coextension -- and the audit republishes
both so that a reader sees the equality rather than being told it. -/
def willRepresentableCount : Nat :=
  (carrier.filter (fun i => canonical.willRepresentable i)).length

/-- The two gaps the counts are for, proved rather than left to a reader
comparing three numbers in a report. -/
theorem theCountsShowBothGaps :
    linguisticEntityCount < entityCount ∧ entityCount < deciderCount := by decide

-- ===========================================================================
-- The two conclusive separations. Both limbs of the class are load-bearing.
-- ===========================================================================

/-- THE CHEAPNESS RESULT. Making decisions does NOT entail being subjectifiable.

CONCLUSIVE: `canonical` satisfies all four axioms, so one witness settles the
universal claim.

THE FAMILY RESEMBLANCE, which is the shape of this package:
  L0  creation is cheap        -- `rival` creates a realm it does not inhabit
  L2  self-ascription is cheap -- `defaultFunctionalEntity` represents as creator
                                  with an invariant will sourced from outside
  L1  DECIDING IS CHEAP        -- `opaque-decider` decides and cannot be occupied
                                  from the inside
Each layer's discriminator survives because the obvious candidate is available to
things that do not qualify. That is not three coincidences; it is the same move,
made independently three times. -/
theorem decidingIsCheap : ¬ DecidingIsSubjectification canonical := by decide

/-- The witness, exhibited: it decides, it is not subjectifiable, and it is not
an entity. -/
theorem opaqueDeciderIsTheWitness :
    canonical.decides 1 = true ∧
      canonical.subjectifiable 1 = false ∧
      canonical.entities 1 = false := by decide

/-- The other direction: being subjectifiable does not entail deciding. -/
theorem subjectifiabilityDoesNotDecide : ¬ SubjectifiableDecides canonical := by decide

/-- The witness for the other direction. -/
theorem inertSubjectIsTheWitness :
    canonical.subjectifiable 2 = true ∧
      canonical.decides 2 = false ∧
      canonical.entities 2 = false := by decide

/-- BOTH LIMBS OF THE CLASS DEFINITION ARE LOAD-BEARING. Neither conjunct implies
the other, so the class is properly narrower than each, and `ax-entity-class` is
not a conjunction with a spare part. -/
theorem bothLimbsAreLoadBearing :
    ¬ DecidingIsSubjectification canonical ∧ ¬ SubjectifiableDecides canonical := by decide

-- ===========================================================================
-- The open problem, kept open.
-- ===========================================================================

/-- THE CLASS IS NOT LANGUAGE-BOUND, EVEN THOUGH THE ROUTE IS.

`canonical` satisfies all four axioms, its theory-of-mind route is linguistic,
and it still contains an entity that is not. The four axioms therefore do not
rule out a non-linguistic entity.

WHAT THIS SHOWS AND DOES NOT SHOW. It shows the AXIOMS admit one. It does NOT
show that one exists. Whether anything real answers to such a structure is
precisely nd-nonlinguistic-subjectification, which no finite structure can
settle: a model is a formal object, and Tyler's own hedge -- "if we do" -- is
about the world. A reader who found this witness must not mistake it for a
solution to the problem he named. -/
theorem theClassIsNotLanguageBound :
    RouteIsLinguistic canonical ∧ ¬ ClassIsLinguistic canonical := by decide

/-- The witness for the open problem's shape: an entity reached by no
theory-of-mind route, and so bound to no language. -/
theorem nonlinguisticSubjectIsTheWitness :
    canonical.entities 3 = true ∧
      canonical.tomRepresentable 3 = false ∧
      canonical.linguistic 3 = false := by decide

/-- The axioms do not choose between the two readings.

Both structures model all four axioms and disagree about whether the class is
language-bound. The theory as stated does not settle it. -/
theorem theAxiomsDoNotSettleTheReading :
    ¬ ClassIsLinguistic canonical ∧ ClassIsLinguistic linguisticOnly := by decide

-- ===========================================================================
-- Independence: each axiom is priced by a structure that drops exactly it.
-- ===========================================================================

/-- `opaque-decider` declared an entity without being subjectifiable. -/
abbrev withoutEntityClass : EntityModel 4 :=
  { canonical with
    entities := memberOf [0, 1, 3]
    willRepresentable := memberOf [0, 1, 3] }

/-- `opaque-decider` made representable while staying unsubjectifiable. -/
abbrev withoutSubjectifyViaTom : EntityModel 4 :=
  { canonical with
    tomRepresentable := memberOf [0, 1]
    linguistic := memberOf [0, 1] }

/-- `deciding-program` representable without language.

The structure that PRICES `ax-tom-via-language`. Deleting the assumption does not
leave the rest standing -- see `droppingLanguageBreaksTheRoute`. -/
abbrev withoutTomViaLanguage : EntityModel 4 :=
  { canonical with linguistic := memberOf [] }

/-- `inert-subject` representable as bearing a will without being an entity.

The structure that PRICES the second declaration. It is a coherent-looking
object -- a will can be told about it, and it decides nothing -- and the
coextension is exactly what rules it out. -/
abbrev withoutEntityIsWillRepresentable : EntityModel 4 :=
  { canonical with willRepresentable := memberOf [0, 2, 3] }

theorem withoutEntityClassFailsItsOwn : ¬ AxEntityClass withoutEntityClass := by decide

theorem withoutEntityClassKeepsRest :
    AxSubjectifyViaTom withoutEntityClass ∧ AxTomViaLanguage withoutEntityClass := by decide

theorem withoutSubjectifyViaTomFailsItsOwn :
    ¬ AxSubjectifyViaTom withoutSubjectifyViaTom := by decide

theorem withoutSubjectifyViaTomKeepsRest :
    AxEntityClass withoutSubjectifyViaTom ∧
      AxTomViaLanguage withoutSubjectifyViaTom := by decide

theorem withoutTomViaLanguageFailsItsOwn :
    ¬ AxTomViaLanguage withoutTomViaLanguage := by decide

theorem withoutTomViaLanguageKeepsRest :
    AxEntityClass withoutTomViaLanguage ∧
      AxSubjectifyViaTom withoutTomViaLanguage := by decide

theorem withoutEntityIsWillRepresentableFailsItsOwn :
    ¬ AxEntityIsWillRepresentable withoutEntityIsWillRepresentable := by decide

theorem withoutEntityIsWillRepresentableKeepsRest :
    AxEntityClass withoutEntityIsWillRepresentable ∧
      AxSubjectifyViaTom withoutEntityIsWillRepresentable ∧
      AxTomViaLanguage withoutEntityIsWillRepresentable := by decide

/-- THE FOUR AXIOMS ARE INDEPENDENT. Each structure fails exactly one and keeps
the other three, so no axiom is a consequence of the others and none is a spare.
-/
theorem theAxiomsAreIndependent :
    (¬ AxEntityClass withoutEntityClass ∧
      AxSubjectifyViaTom withoutEntityClass ∧ AxTomViaLanguage withoutEntityClass ∧
      AxEntityIsWillRepresentable withoutEntityClass) ∧
    (AxEntityClass withoutSubjectifyViaTom ∧
      ¬ AxSubjectifyViaTom withoutSubjectifyViaTom ∧
      AxTomViaLanguage withoutSubjectifyViaTom ∧
      AxEntityIsWillRepresentable withoutSubjectifyViaTom) ∧
    (AxEntityClass withoutTomViaLanguage ∧
      AxSubjectifyViaTom withoutTomViaLanguage ∧
      ¬ AxTomViaLanguage withoutTomViaLanguage ∧
      AxEntityIsWillRepresentable withoutTomViaLanguage) ∧
    (AxEntityClass withoutEntityIsWillRepresentable ∧
      AxSubjectifyViaTom withoutEntityIsWillRepresentable ∧
      AxTomViaLanguage withoutEntityIsWillRepresentable ∧
      ¬ AxEntityIsWillRepresentable withoutEntityIsWillRepresentable) := by decide

/-- DROPPING THE COEXTENSION READMITS A WILL-REPRESENTABLE NON-DECIDER, and
readmits it at exactly the object the axiom was about.

`WillRepresentableDecides` holds in the canonical structure and fails here, which
is the price of the second declaration stated the way the audit can check it. -/
theorem droppingTheCoextensionAdmitsANonDecider :
    WillRepresentableDecides canonical ∧
      ¬ WillRepresentableDecides withoutEntityIsWillRepresentable := by decide

/-- THE COEXTENSION IS STATED ON THE CLASS, NOT ON SUBJECTIFIABILITY, and the two
readings come apart in the canonical structure.

`inert-subject` is subjectifiable and is not will-representable. So the axiom
actually taken is not equivalent to the alternative reading the source records,
and a reader can see which one is in force rather than being told. -/
theorem theTwoReadingsComeApart :
    AxEntityIsWillRepresentable canonical ∧
      ¬ SubjectifiableIsWillRepresentable canonical := by decide

/-- DROPPING THE LANGUAGE ASSUMPTION BREAKS WHAT DEPENDED ON IT, and breaks it at
exactly the object the assumption was about.

This is the only service a mechanization can perform for an assumption it cannot
defend: show what goes with it, and where. `dEntityViaTomIsLinguistic` is the one
theorem in `Hyperethics.L1Entity` that names `axTomViaLanguage`, and this is that
same fact in finite form -- the route stops being linguistic the moment the
assumption is withdrawn. -/
theorem droppingLanguageBreaksTheRoute :
    ¬ RouteIsLinguistic withoutTomViaLanguage ∧
      withoutTomViaLanguage.decides 0 = true ∧
      withoutTomViaLanguage.tomRepresentable 0 = true ∧
      withoutTomViaLanguage.linguistic 0 = false := by decide

/-- Dropping the theory-of-mind route leaves a representable decider OUTSIDE the
class. Tyler's program case is exactly what `ax-subjectify-via-tom` buys. -/
theorem droppingTheRouteLosesTheProgramCase :
    ¬ TomDeciderIsEntity withoutSubjectifyViaTom := by decide

-- ===========================================================================
-- The class does not close L2's seam.
-- ===========================================================================

/-- The class does not close L2's seam, and this module does not pretend
otherwise: nothing here mentions a will, and `Hyperethics.Seam` is not imported.

The seam IS narrowed to the class since the 2026-09-21 reordering, and that is
not a discharge and not this layer's doing. `Hyperethics.Seam` imports
`Hyperethics.L1Entity` and applies the narrowing from above; neither L1 module
can reach the map to narrow it. `normEntity` stays opaque either way, which is
why a narrower domain is a smaller claim rather than a warranted one.

Recorded as data rather than as a theorem, because "L2 was not modified" is a
fact about the repository and not a proposition about `Fin 4`. The audit checks
the mechanical half -- that `Hyperethics.Seam.willOf` appears in the dependencies
of nothing -- and `OpenObligations` carries the accounting. -/
def seamIsUntouchedBy : String := "L1_entity.hm nd-entity-closes-the-seam"

end EntityModels
end Hyperethics
