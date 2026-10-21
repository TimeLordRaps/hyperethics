/-
Hyperethics.Countermodels
The two universal claims L0 conclusively refutes, and the separating model its
fifth derive requires.

Source: `L0_creation.hm`, Section V.

Like `Hyperethics.Independence`, this module imports `Hyperethics.FiniteModel`
and NOT `Hyperethics.L0Creation`, and for the same reason: a refutation proved
from the axioms would establish nothing about them. Every theorem here depends on
`propext` and `Quot.sound` alone.

WHAT A REFUTATION REQUIRES, AND WHY BOTH HALVES ARE STATED
-----------------------------------------------------------
A structure refutes a universal claim only when it satisfies EVERY axiom. A
failure inside a non-model shows nothing about the theory. The Python package
enforces this at runtime: `refuted_by` raises `NotAModel` rather than returning a
softer result. Here it is enforced by stating both halves as separate theorems
and pairing them -- `IsModel s` AND `Not (Claim s)` -- so that a reader cannot
take the second without the first.

CARRIER LEGEND.

  separating (3 realms):  0 = archetype   1 = rival    2 = world
  orbit      (3 realms):  0 = archetype   1 = first    2 = second
-/

import Hyperethics.FiniteModel

namespace Hyperethics
namespace Countermodels

-- ===========================================================================
-- nd-universal-immanence, and the separating model d-archetypal-is-inexemptible
-- requires.
-- ===========================================================================

/-- Satisfies every axiom and contains a second creator that is not immanent.

`rival` creates `world` and does not dwell in it. The axioms constrain the
archetype; they do not constrain arbitrary bearers. -/
abbrev separating : RealmModel 3 :=
  { archetype := 0
    create := mapOf 0 [2, 2, 2]
    other := relOf [(2, 0)]
    inhabits := relOf [(0, 0), (0, 2)]
    returnsOn := relOf [(2, 0), (2, 1), (2, 2)] }

theorem separatingIsModel : IsModel separating := by decide

/-- REFUTED: that EVERY bearer inhabits what it creates is not a consequence of
the L0 axioms.

Universal moral symmetry is NOT a theorem of this ground. Any later layer wanting
it must add it as an axiom and pay for it.

CONCLUSIVE: `separatingIsModel` shows the structure satisfies all four axioms, so
one failure settles the universal claim. -/
theorem separatingRefutesUniversalImmanence : ¬ UniversalImmanence separating := by decide

/-- The witness, named: `rival` creates `world` and does not inhabit it, while
the archetype inhabits everything it creates.

This is the separating model `d-archetypal-is-inexemptible` records as REQUIRED.
`Hyperethics.L0Creation.archetypeIsArchetypal` supplies the other half -- that
the archetype IS archetypal -- from the axioms. Neither half is available in the
other's module, which is the separation made structural. -/
theorem rivalIsNotArchetypal :
    separating.inhabits 1 (separating.create 1) = false ∧
      separating.inhabits separating.archetype (separating.create separating.archetype) = true := by
  decide

/-- The operant still holds here. A structure containing a non-self-contained
bearer is not thereby a structure in which the ARCHETYPE fails to be
self-contained, and conflating the two would misread the refutation. -/
theorem separatingKeepsOperant : OperantSelfConsistency separating := by decide

-- ===========================================================================
-- nd-transitive-exposure.
-- ===========================================================================

/-- Satisfies every axiom while the three-step orbit fails to return.

Creation cycles between `first` and `second`, so the two-step return that
`ax-return` supplies holds while the three-step return does not. -/
abbrev orbit : RealmModel 3 :=
  { archetype := 0
    create := mapOf 0 [1, 2, 1]
    other := relOf [(1, 0), (2, 0)]
    inhabits := relOf [(0, 0), (0, 1), (0, 2)]
    returnsOn := relOf [(2, 0), (1, 1), (2, 2)] }

theorem orbitIsModel : IsModel orbit := by decide

/-- The two-step return holds here, which is what `ax-return` supplies and all it
supplies. Stated so the next theorem cannot be read as a failure of `ax-return`. -/
theorem orbitKeepsDepthTwo : TransitiveExposure orbit 2 := by decide

/-- REFUTED: that exposure reaches depth three is not a consequence of the L0
axioms.

`d-authorship-exposure` is a TWO-STEP result. Any later layer treating exposure
as unbounded in depth must add an axiom and pay for it.

CONCLUSIVE: `orbitIsModel` shows the structure satisfies all four axioms. -/
theorem orbitRefutesDepthThree : ¬ TransitiveExposure orbit 3 := by decide

/-- The witness, named: the archetype's own three-step orbit does not return to
it. The failure is at the source, not at an incidental bearer. -/
theorem orbitWitnessIsArchetype :
    orbit.returnsOn (iterate orbit.create 3 orbit.archetype) orbit.archetype = false := by decide

/-- The archetype is still self-contained here: a BOUNDED exposure depth is not a
failure of self-consistency. The operant and the depth bound are independent
facts, and reading the refutation as a crack in the operant would be wrong. -/
theorem orbitKeepsOperant : OperantSelfConsistency orbit := by decide

-- ===========================================================================
-- The opaque predicates are not closed at L0.
-- ===========================================================================

/-- A model of all four axioms that reads `other` REFLEXIVELY.

`other` is opaque at L0. Reading it as nonidentity is an L2 semantic close, and
this structure shows the close is a real constraint that has not been imposed:
nothing in the four axioms rules this reading out.

This is the Lean form of the Python package's `other_is_nonidentity` check, and
it exists for the same reason -- so that "the opaque predicates have no semantic
close" is a demonstrated fact rather than a note. -/
abbrev reflexiveOther : RealmModel 2 :=
  { archetype := 0
    create := mapOf 0 [1, 1]
    other := relOf [(1, 0), (1, 1)]
    inhabits := relOf [(0, 0), (0, 1)]
    returnsOn := relOf [(1, 0), (1, 1)] }

theorem reflexiveOtherIsModel : IsModel reflexiveOther := by decide

/-- The axioms permit a realm to be `other` than itself. The L2 close is not an
L0 fact. -/
theorem reflexiveOtherIsNotNonidentity : ¬ OtherIsNonidentity reflexiveOther := by decide

-- ===========================================================================
-- The derives, exhibited in a model.
-- These CONFIRM NOTHING UNIVERSALLY and are not offered as evidence of
-- soundness. They are here because a derive that could not be exhibited in any
-- structure would be worth knowing about, and these show it is not the case.
-- The universal versions are proved from the axioms in Hyperethics.L0Creation.
-- ===========================================================================

theorem derivesHoldInSeparating :
    DNoExterior separating ∧ DAuthorshipExposure separating ∧ DTwoBearers separating := by decide

theorem derivesHoldInOrbit :
    DNoExterior orbit ∧ DAuthorshipExposure orbit ∧ DTwoBearers orbit := by decide

end Countermodels
end Hyperethics
