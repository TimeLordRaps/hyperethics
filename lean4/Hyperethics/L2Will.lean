/-
Hyperethics.L2Will
Layer 2: Will. Will as time × relation × invariance, and the moral-operator
discriminator.

Source: `L2_will.hm`, Section III, and Tyler Roost's note *Knowledge cascades
and will in hyperethics* (2026-12-12) for the shape of a will, which replaced
the six-component tensor of `L2_will.hm` Sections I-II on 2026-12-13.

THIS MODULE DECLARES NO AXIOM AND IMPORTS NEITHER `Hyperethics.L0Creation` NOR
`Hyperethics.FiniteModel`, and that fact is itself a result worth stating
plainly: every theorem in this layer is about concrete data, so `#print axioms`
reports Lean's own logical axioms and nothing of hyperethics -- not the four L0
axioms, and not the seam `willOf`.

That is the seam made visible. The source records as GC-3 that an L0 bearer
having a will AT ALL is an addition to L0 rather than a consequence of it, and
this translation cannot hide the addition even if it wanted to: nothing in this
file can reach an L0 realm, and `Hyperethics.Seam` -- which can -- proves nothing
from the connection. A reader who wants to know how much of L2 rests on L0 can
read the answer off the dependency report: none of it does. That is not a
strength. It is the seam, priced.

WHAT IS NOT HERE, AND WHERE IT WENT
------------------------------------
USER-DECLARED PLACEMENT (Tyler Roost):

  "Electricity hyperphysics should go in hyperphysics, underlying will
   foundations in hyperethics, and then their combination field of will
   electrophysics is in metamathethicology."

The electrical reading of the tensor -- the correspondence to resistance,
inductance, voltage and charge, the termformers, constant will, and the equations
formed from them -- is therefore NOT here. It lives in
`metamathethicology.will_electrophysics`, whose `Rule` refuses to construct a
cross-domain inference without a named bridge.

That reading was built on the six-component tensor this module no longer
states. Its three-two-one shape -- three states, two coefficients, one driving
term -- has no counterpart on the three axes below, so nothing here should be
read as supplying or preserving it.

The vocabulary below is correspondingly will-native, and the audit holds it to
that: it fails if any declaration name in this translation contains `induct`,
`ohm`, `henry`, `farad`, `volt`, `capacit`, or `resist`, which is the same check
`tests/test_will.py` applies to the Python package. A borrowing hides in names
long after it has been removed from imports.

THE SIMULATION CLAIM IS NOT ADJUDICATED. Nothing in this module depends on
whether any universe is a simulation. Self-simulation is a structural property of
a will profile, which is well-defined either way.
-/

namespace Hyperethics
namespace Will

-- ===========================================================================
-- Section I: WILL AS TIME × RELATION × INVARIANCE
-- USER-DECLARED (Tyler Roost, 2026-12-12; adopted for this layer 2026-12-13).
-- ===========================================================================

/-
WHAT THIS SECTION REPLACED. Until 2026-12-13 this section enumerated six
components -- past, present, future, relational, invariant, variable -- and
Section II gave each a role (state, coefficient, driving). On 2026-12-13 Tyler
directed that the six-component vector be REPLACED by the spectrum dimensions of
his note *Knowledge cascades and will in hyperethics*: "will is time × relation ×
invariance, and each will is a point in that space."

The replacement is not a renaming. Five of the six old components become
positions on two of the new axes (past, present and future on time; invariant
and variable on invariance), and `relational` becomes an axis with structure of
its own. The role division has no home in the new space, and the translation no
longer states it: the old coefficient pair (relational, invariant) now lies on
two different axes, and the invariance axis holds both a coefficient (invariant)
and the driving term (variable), so no role can be read off an axis.
`Hyperethics.OpenObligations` records this under GC-4.

`L2_will.hm` and the Python package `hyperethics.will` still declare the six
components and the role division. This module now departs from that source on
purpose, and says so here so that nobody mistakes the departure for drift.
-/

/-- USER-DECLARED: "Time: past, present and future." -/
inductive TimeAxis where
  | past
  | present
  | future
deriving DecidableEq, Repr

/-- USER-DECLARED: "A relation can progress indefinitely, ephemerally, or with
some frequency."

MODELLING: a frequency is a natural number in an unstated unit. -/
inductive Progression where
  | ephemeral
  | indefinite
  | periodic (frequency : Nat)
deriving DecidableEq, Repr

/-- USER-DECLARED: "how a will relates to its object over time ... and it has
qualities such as coherence and resonance."

MODELLING: the qualities are a type parameter `Q`. The note leaves open which
qualities belong here beyond frequency, coherence and resonance, so no structure
is imposed on them. -/
structure Relation (Q : Type) where
  progression : Progression
  qualities : Q

/-- USER-DECLARED: "Invariance: whether a will holds steady or varies."

MODELLING: two-valued. The note does not say whether invariance is graded.

`«variable»` keeps the source's own name. Lean reserves `variable` as a command
keyword, so the name is escaped rather than changed: a package that renamed
`SELF_INDUCED` to `SELF_SOURCED` to keep its vocabulary honest should not quietly
rename a coordinate to appease a parser. -/
inductive Invariance where
  | invariant
  | «variable»
deriving DecidableEq, Repr

/-- USER-DECLARED: "will is time × relation × invariance, and each will is a
point in that space." -/
structure Point (Q : Type) where
  time : TimeAxis
  relation : Relation Q
  invariance : Invariance

/-- The point's three coordinates. -/
def Point.toTriple {Q : Type} (w : Point Q) : TimeAxis × Relation Q × Invariance :=
  (w.time, w.relation, w.invariance)

/-- The point at three coordinates. -/
def Point.ofTriple {Q : Type} (t : TimeAxis × Relation Q × Invariance) : Point Q :=
  ⟨t.1, t.2.1, t.2.2⟩

/-- The three axes, as names. -/
inductive Axis where
  | time
  | relation
  | invariance
deriving DecidableEq, Repr

/-- The three axes in the order Tyler states them. -/
def axes : List Axis := [.time, .relation, .invariance]

/-- The positions on the invariance axis. -/
def invariances : List Invariance := [.invariant, .«variable»]

/-- The time axis, in order: past, present, future.

`d-temporal-chain`, the ORDER half, now stated on the time axis rather than on
three of six components. That the present is the rate at which the past
accumulates and the future the rate at which the present changes is a claim
about what the positions MEAN, and nothing here makes a will a quantity that has
a rate. The claim is recorded unproved as
`Hyperethics.OpenObligations` entry `d-temporal-chain`. -/
def temporalChain : List TimeAxis := [.past, .present, .future]

/-- A will is exactly its three coordinates: nothing more, nothing fewer. -/
theorem willIsTheProduct (Q : Type) :
    (∀ w : Point Q, Point.ofTriple w.toTriple = w) ∧
      (∀ t : TimeAxis × Relation Q × Invariance, (Point.ofTriple t).toTriple = t) :=
  ⟨fun ⟨_, _, _⟩ => rfl, fun ⟨_, _, _⟩ => rfl⟩

/-- The temporal chain lists every position on the time axis, each once. -/
theorem temporalChainIsTheTimeAxis :
    (∀ t : TimeAxis, t ∈ temporalChain) ∧ temporalChain.length = 3 ∧
      temporalChain.eraseDups = temporalChain := by
  refine ⟨fun t => ?_, by decide, by decide⟩
  cases t <;> decide

/-- The three axes do not collapse: invariance is not a function of time and
relation. Tyler stated three axes; this is the check that the model keeps three.

The hypothesis `q` matters: with no qualities at all there are no points, and
every function would vacuously fit. -/
theorem invarianceIsNotFixedByTimeAndRelation {Q : Type} (q : Q) :
    ¬ ∃ f : TimeAxis → Relation Q → Invariance,
      ∀ w : Point Q, w.invariance = f w.time w.relation := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.present, ⟨.ephemeral, q⟩, .invariant⟩
  have h2 := hf ⟨.present, ⟨.ephemeral, q⟩, .«variable»⟩
  have h : Invariance.invariant = Invariance.«variable» := h1.trans h2.symm
  exact absurd h (by decide)

/-- Nor is time a function of relation and invariance. -/
theorem timeIsNotFixedByRelationAndInvariance {Q : Type} (q : Q) :
    ¬ ∃ f : Relation Q → Invariance → TimeAxis,
      ∀ w : Point Q, w.time = f w.relation w.invariance := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.past, ⟨.indefinite, q⟩, .invariant⟩
  have h2 := hf ⟨.future, ⟨.indefinite, q⟩, .invariant⟩
  have h : TimeAxis.past = TimeAxis.future := h1.trans h2.symm
  exact absurd h (by decide)

/-- Nor is a relation's progression a function of time and invariance. -/
theorem progressionIsNotFixedByTimeAndInvariance {Q : Type} (q : Q) :
    ¬ ∃ f : TimeAxis → Invariance → Progression,
      ∀ w : Point Q, w.relation.progression = f w.time w.invariance := by
  intro ⟨f, hf⟩
  have h1 := hf ⟨.present, ⟨.ephemeral, q⟩, .«variable»⟩
  have h2 := hf ⟨.present, ⟨.indefinite, q⟩, .«variable»⟩
  have h : Progression.ephemeral = Progression.indefinite := h1.trans h2.symm
  exact absurd h (by decide)

-- ===========================================================================
-- Section II: THE ILLUSTRATIONS
-- Vow, mood and habit, as regions of the space. USER-DECLARED.
-- ===========================================================================

/-- USER-DECLARED illustration: "A lifelong vow: anchored in the past,
indefinite, invariant." Read as a region of the space, not a single point,
because the illustration fixes no qualities. -/
def IsLifelongVow {Q : Type} (w : Point Q) : Prop :=
  w.time = .past ∧ w.relation.progression = .indefinite ∧ w.invariance = .invariant

/-- USER-DECLARED illustration: "A passing mood: present, ephemeral, variable." -/
def IsPassingMood {Q : Type} (w : Point Q) : Prop :=
  w.time = .present ∧ w.relation.progression = .ephemeral ∧ w.invariance = .«variable»

/-- USER-DECLARED illustration: "A habit: periodic, either steady or drifting."
The illustration fixes no time, so neither does the region. -/
def IsHabit {Q : Type} (w : Point Q) : Prop :=
  ∃ f, w.relation.progression = .periodic f

/-- A vow and a mood differ on every one of the three axes. -/
theorem vowAndMoodDifferOnEveryAxis {Q : Type} (v m : Point Q)
    (hv : IsLifelongVow v) (hm : IsPassingMood m) :
    v.time ≠ m.time ∧ v.relation.progression ≠ m.relation.progression ∧
      v.invariance ≠ m.invariance := by
  obtain ⟨vt, vp, vi⟩ := hv
  obtain ⟨mt, mp, mi⟩ := hm
  rw [vt, vp, vi, mt, mp, mi]
  decide

/-- A habit is neither a vow nor a mood: it differs from both on the relation
axis. -/
theorem habitIsNeitherVowNorMood {Q : Type} (w : Point Q) (h : IsHabit w) :
    ¬ IsLifelongVow w ∧ ¬ IsPassingMood w := by
  obtain ⟨f, hf⟩ := h
  refine ⟨fun ⟨_, hp, _⟩ => ?_, fun ⟨_, hp, _⟩ => ?_⟩
  · rw [hf] at hp; exact Progression.noConfusion hp
  · rw [hf] at hp; exact Progression.noConfusion hp

/-- "Either steady or drifting": the habit region meets both ends of the
invariance axis. -/
theorem habitSpansInvariance {Q : Type} (q : Q) (f : Nat) :
    ∃ s d : Point Q, IsHabit s ∧ IsHabit d ∧
      s.invariance = .invariant ∧ d.invariance = .«variable» :=
  ⟨⟨.present, ⟨.periodic f, q⟩, .invariant⟩, ⟨.present, ⟨.periodic f, q⟩, .«variable»⟩,
    ⟨f, rfl⟩, ⟨f, rfl⟩, rfl, rfl⟩

-- ===========================================================================
-- Section III: THE MORAL-OPERATOR DISCRIMINATOR
-- ===========================================================================

/-- Where a profile's invariant will arises: from its own changing willing, from
another's, or nowhere.

The first two are structurally identical FROM THE INSIDE. They differ only in
whose change does the sourcing, which is exactly why the distinction cannot be
read off anything the entity does or says and must be carried as DATA rather than
computed from behaviour. That is the whole reason this is an enumeration and not
a predicate over conduct.

VOCABULARY NOTE: an earlier draft of the source wrote self-induced and
externally-induced, borrowing self- and mutual inductance to name the
distinction. The electrical reading is real and is stated in the combination
field. It is not needed to state the distinction, so it is not used here.

Since 2026-12-13 "invariant will" names the invariant end of the invariance axis
of Section I. The discriminator below is unchanged by that: it reads where such
a will comes from, which no coordinate of a `Point` records. -/
inductive InvariantSource where
  | selfSourced
  | externallySourced
  | absent
deriving DecidableEq, Repr

/-- An entity's self-representation and the source of its invariant will. -/
structure Profile where
  entity : String
  invariantSource : InvariantSource
  representsAsCreator : Bool
deriving DecidableEq, Repr

/-- Whether the profile's free will is tied to self-simulation.

The test is the SOURCE of the invariant will. It is never the
self-representation, and never a numeric quantity derived from the invariant. -/
def isTrueMoralOperator (p : Profile) : Bool :=
  p.invariantSource == InvariantSource.selfSourced

/-- The near-universal default case Tyler names: an entity that takes itself to
be the creator while its invariant will is sourced entirely from outside. -/
def defaultFunctionalEntity : Profile :=
  { entity := "default-functional-entity"
    invariantSource := .externallySourced
    representsAsCreator := true }

/-- Canonical profiles, matching the Python package's `PROFILES`. -/
def profiles : List Profile :=
  [ { entity := "true-moral-operator",
      invariantSource := .selfSourced, representsAsCreator := true },
    defaultFunctionalEntity,
    { entity := "non-representing-bearer",
      invariantSource := .externallySourced, representsAsCreator := false },
    { entity := "will-less-bearer",
      invariantSource := .absent, representsAsCreator := false } ]

/-- `d-representation-is-not-sourcing`: THE CENTRAL RESULT OF THIS LAYER.

Self-representation as creator does NOT entail a self-sourced invariant will. A
profile may take itself to be the creator while its invariant will is sourced
entirely from outside.

CONCLUSIVE: one countermodel settles a universal claim. Sincerity is not a
qualification.

This is L2's counterpart to L0's separating model, where `rival` creates a realm
it does not inhabit. Cheap creation at L0; cheap self-ascription at L2. -/
theorem representationDoesNotEntailSourcing :
    ¬ (∀ p : Profile, p.representsAsCreator = true → isTrueMoralOperator p = true) := by
  intro h
  exact absurd (h defaultFunctionalEntity rfl) (by decide)

/-- The witness, exhibited: it represents as creator and is not a true moral
operator. -/
theorem defaultEntityIsTheWitness :
    defaultFunctionalEntity.representsAsCreator = true ∧
      isTrueMoralOperator defaultFunctionalEntity = false := by decide

/-- The discriminator reads the source and NOTHING ELSE.

Two profiles differing in nothing but `invariantSource` receive opposite
verdicts, including in the self-representation flag -- the one that intuitively
ought to matter and does not. -/
theorem onlyTheSourceDecides :
    isTrueMoralOperator
        { entity := "x", invariantSource := .selfSourced, representsAsCreator := false } = true ∧
      isTrueMoralOperator
        { entity := "x", invariantSource := .externallySourced,
          representsAsCreator := true } = false := by decide

/-- Self-representation spans both verdicts, and exactly one canonical profile is
a true moral operator. -/
theorem exactlyOneCanonicalOperator :
    (profiles.filter (fun p => isTrueMoralOperator p)).length = 1 := by decide

end Will
end Hyperethics
