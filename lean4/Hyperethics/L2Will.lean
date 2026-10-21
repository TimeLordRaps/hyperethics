/-
Hyperethics.L2Will
Layer 2: Will. The tensor, its roles, and the moral-operator discriminator.

Source: `L2_will.hm`, Sections I-IV.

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
-- Section I: THE WILL TENSOR
-- Six declared components. USER-DECLARED decomposition.
-- ===========================================================================

/-- The six declared components of the will tensor.

USER-DECLARED (Tyler Roost): will splits into past, present, future, relational
(social relation to other agents), invariant, and variable.

The decomposition is DECLARED, not derived. No argument is offered here that six
is the right number or that these six are independent, and defining the type with
six constructors does not supply one -- it records the declaration in a form Lean
can compute with.

`«variable»` carries the source's own name for the sixth component. Lean reserves
`variable` as a command keyword, so the name is escaped rather than changed: a
package that renamed `SELF_INDUCED` to `SELF_SOURCED` to keep its vocabulary
honest should not quietly rename a component to appease a parser. -/
inductive Component where
  | past
  | present
  | future
  | relational
  | invariant
  | «variable»
deriving DecidableEq, Repr

/-- The six components in declaration order. -/
def components : List Component :=
  [.past, .present, .future, .relational, .invariant, .«variable»]

-- ===========================================================================
-- Section II: ROLES
-- ===========================================================================

/-- How a component enters a will: what a will is doing, how it responds, or
what it responds to.

The source declares `Role :: Type` as a primitive and then enumerates its
inhabitants in the same breath -- "state | coefficient | driving". The
translation therefore DEFINES the type rather than assuming it, which assumes
strictly less: an enumerated primitive is not an opaque one. -/
inductive Role where
  | state
  | coefficient
  | driving
deriving DecidableEq, Repr

/-- `ax-role-division`: the declared role of each component.

  state:       past, present, future   -- what a will is doing
  coefficient: relational, invariant   -- how it responds
  driving:     variable                -- what it responds to

DECLARED, NOT DERIVED, and writing it as a Lean function does not change that.
What the theorems below establish is that the declared division is COHERENT and
EXHAUSTIVE -- every component gets exactly one role, every role is occupied, and
the counts are three, two and one. What they do not and cannot establish is that
this is the RIGHT division or the ONLY possible one. GC-4 records that gap, and
defining a total function is stipulating the division, not arguing for it. -/
def roleOf : Component → Role
  | .past => .state
  | .present => .state
  | .future => .state
  | .relational => .coefficient
  | .invariant => .coefficient
  | .«variable» => .driving

/-- Every component playing a given role, in declaration order. -/
def componentsWithRole (r : Role) : List Component :=
  components.filter (fun c => roleOf c == r)

/-- The three roles in declaration order. -/
def roles : List Role := [.state, .coefficient, .driving]

/-- Every component has exactly one role. Immediate from `roleOf` being a
function, and stated so that the audit has a name to report: the claim is part of
what "the division is coherent" means, and a claim nobody states is a claim
nobody checks. -/
theorem everyComponentHasOneRole (c : Component) :
    ∀ r₁ r₂ : Role, roleOf c = r₁ → roleOf c = r₂ → r₁ = r₂ :=
  fun _ _ h₁ h₂ => h₁.symm.trans h₂

/-- Every role is occupied. A division leaving a role empty would be a different
division wearing this one's name. -/
theorem everyRoleIsOccupied : ∀ r : Role, (componentsWithRole r) ≠ [] := by
  intro r; cases r <;> decide

/-- The division is three states, two coefficients, one driving term.

This is the shape claim the source makes: three states, two dispositions and one
driving term. It is stated about will, and any field that reads it onto a driven
second-order system is BORROWING it, not supplying it. -/
theorem divisionIsThreeTwoOne :
    (componentsWithRole .state).length = 3 ∧
    (componentsWithRole .coefficient).length = 2 ∧
    (componentsWithRole .driving).length = 1 := by decide

/-- The three temporal components, in derivative order.

`d-temporal-chain`, the ORDER half. Past, present and future are ORDERED, not
merely listed, and this is the order.

THE OTHER HALF IS NOT PROVED HERE AND IS NOT PROVABLE HERE. That the present is
the rate at which the past accumulates and the future the rate at which the
present changes -- that the three are the derivatives of a single accumulating
quantity rather than three separate posits -- is a claim about what the
components MEAN. Lean can check that the list is this list. It cannot check a
reading of the terms, because nothing in this file makes a will a quantity that
has a rate. The claim is recorded unproved as
`Hyperethics.OpenObligations.temporalChainIsDerivativeOrderClaim`, and the audit
counts it there. -/
def temporalChain : List Component := [.past, .present, .future]

/-- The temporal chain is exactly the state components, in declaration order. -/
theorem temporalChainIsTheStates : componentsWithRole .state = temporalChain := by decide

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
field. It is not needed to state the distinction, so it is not used here. -/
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
