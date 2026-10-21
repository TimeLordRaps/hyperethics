/-
Hyperethics.MindModels
Finite structures for L3, and the separations they settle.

Source: `L3_consciousness.hm`, Section V; `src/hyperethics/consciousness.py`.

THIS MODULE IMPORTS ONE THING, AND IT IS NOT AN AXIOM MODULE. It imports
`Hyperethics.EntityModels`, which itself imports nothing and declares no axiom.
So `#print axioms` on every result below reports Lean's own logical axioms --
`propext` and `Quot.sound`, arriving through `Decidable.decide` -- and no
hyperethics axiom at all, exactly as at L0 and L1. The audit checks that, because
an independence result proved FROM the axioms it separates would establish
nothing.

WHY IT IMPORTS EVEN THAT MUCH. L3's third cointeraction runs from a medium to an
L1 ENTITY, so a finite structure for this layer has to carry a finite structure
for L1 -- `MindModel.base` below, the same field the Python implementation
carries. Declaring a private copy of `EntityModel` here instead would have let the
two drift silently, and the point of `base` is that they cannot.

The epistemic contract is L0's, unchanged:

  MODEL CHECKING CONFIRMS NOTHING UNIVERSALLY. A claim that holds in a structure
  has been checked against one structure.

  A SINGLE COUNTERMODEL REFUTES CONCLUSIVELY, provided the structure satisfies
  every axiom -- L3's ELEVEN AND L1's FOUR, since `IsMindModel` requires both.
  `canonicalIsModel` and `solitaryIsModel` are what make the refutations below
  conclusive rather than decorative, and they are proved first for that reason.

  IT WAS SIX AND FOUR UNTIL 2026-09-21. The five L3 axioms added by the second
  declaration make every refutation below a STRONGER result than it was, because
  each countermodel now satisfies more and still refutes.

MEDIUM LEGEND. Four mediums, matching `consciousness.py`'s canonical model:

  0  self-modeling-mind      conscious, converges  -> MIND, models only itself
  1  high-tom-mind           conscious, converges  -> MIND, models the other
  2  unconverged-medium      conscious             -> not a mind
  3  converged-nonconscious  converges             -> not a mind

REALM LEGEND is `Hyperethics.EntityModels`', unchanged: 0 deciding-program,
1 opaque-decider, 2 inert-subject, 3 nonlinguistic-subject, with 0 and 3 the
entities. Only 0 is linguistic there, which is what `withoutLanguageReachesTheEntity`
turns on.

REALITY LEGEND. Five realities, matching `consciousness.py`:

  0  thought-reality        areality      -> constructed, and projected
  1  unprojected-areality   areality      -> areal and projected by nothing
  2  dream-reality          surreality
  3  possible-reality       preality
  4  ground-reality         base-reality

Reality 1 is the whole of `arealityIsNotThought`: `ax-thought-is-areal` runs one
way, and an areality no thought reaches is what says so. ONE THOUGHT, index 0.

NAMING IS NOT INTERPRETATION. No medium is called a person, a human, an animal or
a machine, and none should be. `high-tom-mind` is named for a capacity and not
for anyone who has it; the declaration this layer translates names a person who
claims that capacity, and that attribution is not a claim a kernel can check and
appears nowhere in this translation.

TWO HONEST EXCESSES IN THE ENCODING, AND NEITHER IS READ.

`Fin 3` carries an order and the abstract `Hyperethics.Mind.Index` carries none.
No predicate below reads it: `<`, `≤` and `Fin.succ` appear in no statement in
this file, and the three positions are only ever compared for equality.

`Fin 4` makes the four reality kinds distinct for free, where
`Hyperethics.Mind.axRealityKindsAreSeparate` has to assume it. That is why
`theFourKindsAreDistinct` is a theorem here and NOT a conjunct of `IsMindModel`:
a constraint no structure can fail is not being checked. `Fin 4`'s order is read
by no predicate either, so the kinds are separated here exactly as they are
there, and ranked here no more than there.

WHAT CHANGED ON 2026-09-21. This header used to say the priority of consciousness
over time "cannot be stated" one layer down, and that was wrong for a specific
reason -- PRIORITY IS NOT ORDER. It is now `AxConsciousnessPrecedesTime`, stated
via `bearerOf` and checked in every structure here, and `consciousnessIsNotTimed`
refutes the direction it denies. `Hyperethics.OpenObligations` still carries it,
because it is DECLARED AND NOT DERIVED, which is a larger commitment than a gap
and not a smaller one.
-/

import Hyperethics.EntityModels

namespace Hyperethics
namespace MindModels

/-- A finite structure interpreting L3's eleven opaque predicates and its maps,
over `Fin m` mediums and the `Fin n` realms of a carried L1 structure.

`minds` IS CARRIED AS DATA AND NOT COMPUTED, for L1's reason: computing the class
from `conscious && converges` would make `AxMindClass` true in every structure,
and a constraint that cannot fail is not being checked.

`mediumOf` IS TOTAL HERE AND PARTIAL THERE. The abstract seam takes a proof that
its argument is an entity; a Lean function on `Fin n` cannot. Every predicate
below therefore guards on `base.entities x = true`, so the images at non-entities
are never read, and they are set to an image already in use so that no reader
mistakes a fresh value for a claim. -/
structure MindModel (m n r k : Nat) where
  conscious : Fin m → Bool
  converges : Fin m → Bool
  minds : Fin m → Bool
  models : Fin m → Fin m → Bool
  cointeracts : Fin m → Fin m → Bool
  cointeractsEntity : Fin m → Fin n → Bool
  willfieldModeled : Fin m → Fin n → Bool
  bridge : Fin m → Fin m → Bool
  bridgeAt : Fin m → Fin m → Fin 3 → Bool
  mediumOf : Fin n → Fin m
  bearerOf : Fin 3 → Fin m
  kindOf : Fin r → Fin 4
  constructs : Fin m → Fin r → Bool
  projects : Fin r → Fin k → Bool
  languageOf : Fin m → Fin m → Fin 4
  base : EntityModels.EntityModel n

/-- A unary predicate given by listing its members. `abbrev` so that `decide`
reduces through it; a `def` here leaves the `Decidable` instance stuck. -/
abbrev memberOf {m : Nat} (members : List (Fin m)) : Fin m → Bool :=
  fun i => members.contains i

/-- A relation given as an explicit list of ordered pairs. -/
abbrev relOf {m k : Nat} (ps : List (Fin m × Fin k)) : Fin m → Fin k → Bool :=
  fun a b => ps.contains (a, b)

/-- An indexed relation given as an explicit list of triples. -/
abbrev tripleOf {m : Nat} (ts : List (Fin m × Fin m × Fin 3)) :
    Fin m → Fin m → Fin 3 → Bool :=
  fun a b i => ts.contains (a, b, i)

/-- A total map, given as the list of images indexed by source. `fallback` is
never selected when the list carries one image per object, and every structure
below is stated that way. -/
abbrev mapOf {n m : Nat} (fallback : Fin m) (images : List (Fin m)) : Fin n → Fin m :=
  fun i => images.getD i.val fallback

/-- The three positions of L2's temporal chain, in derivative order.

They are COMPARED ONLY FOR EQUALITY anywhere below. See the note on the honest
excess in the header. -/
abbrev past : Fin 3 := 0
/-- See `past`. -/
abbrev present : Fin 3 := 1
/-- See `past`. -/
abbrev future : Fin 3 := 2

/-- Every element of `Fin 4`, listed.

Lean 4.14 core supplies neither `List.finRange` nor a decidable existential over
`Fin`, so the three searches in this file -- for a bridge's index, for a
cointeraction partner, and for a modelled other -- walk a list that is given
rather than derived. `every4IsComplete` and its siblings prove the lists are
exhaustive, so "checked every case" is a theorem here and not a remark. -/
def every4 : List (Fin 4) := [0, 1, 2, 3]
/-- See `every4`. -/
def every3 : List (Fin 3) := [0, 1, 2]
/-- See `every4`. -/
def every2 : List (Fin 2) := [0, 1]

theorem every4IsComplete : ∀ i : Fin 4, every4.contains i = true := by decide
theorem every3IsComplete : ∀ i : Fin 3, every3.contains i = true := by decide
theorem every2IsComplete : ∀ i : Fin 2, every2.contains i = true := by decide

/-- See `every4`. -/
def every1 : List (Fin 1) := [0]
theorem every1IsComplete : ∀ i : Fin 1, every1.contains i = true := by decide

/-- See `every4`. -/
def every5 : List (Fin 5) := [0, 1, 2, 3, 4]
theorem every5IsComplete : ∀ i : Fin 5, every5.contains i = true := by decide

/-- The abstract artificial reality. -/
abbrev areality : Fin 4 := 0
/-- The dream reality. -/
abbrev surreality : Fin 4 := 1
/-- The possibility reality. -/
abbrev preality : Fin 4 := 2
/-- The N-d universal base reality. -/
abbrev baseReality : Fin 4 := 3

/-- The four kinds are pairwise distinct.

THE SECOND HONEST EXCESS IN THE ENCODING. `Hyperethics.Mind.axRealityKindsAreSeparate`
has to be ASSUMED there, because the kinds are opaque constants of an opaque type
and nothing makes four opaque constants four things. Here they are four elements
of `Fin 4` and the separation is free. So this is a theorem ABOUT THE ENCODING
and it is deliberately NOT a conjunct of `IsMindModel`: a constraint no structure
can fail is not being checked, and listing it would inflate the apparent strength
of every model result below.

WHAT IS STILL CHECKED is everything the abstract layer says beyond distinctness,
which is nothing -- there is no order, no containment and no degree among the
kinds there, and `Fin 4`'s order is read by no predicate in this file. -/
theorem theFourKindsAreDistinct :
    areality ≠ surreality ∧ areality ≠ preality ∧ areality ≠ baseReality ∧
    surreality ≠ preality ∧ surreality ≠ baseReality ∧ preality ≠ baseReality := by
  decide

-- ===========================================================================
-- The eleven finite axioms, as decidable properties of a finite structure.
-- It is eleven and not twelve: `ax-reality-kinds-are-separate` holds by
-- construction in `Fin 4`, so it is proved as a theorem about the encoding
-- rather than required of a structure. A constraint that cannot fail is not
-- being checked.
-- ===========================================================================

/-- `ax-mind-class`: a mind is exactly a derivational convergence of will states
in a conscious medium. -/
abbrev AxMindClass {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, s.minds a = (s.conscious a && s.converges a)

/-- `ax-cointeraction-is-minded`: whatever cointeracts is a mind, at both ends. -/
abbrev AxCointeractionIsMinded {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.cointeracts a b = true → (s.minds a = true ∧ s.minds b = true)

/-- `ax-entity-cointeraction-is-willful`: the third kind runs from a mind to an
L1 entity. THE AXIOM THAT MAKES L1 LOAD-BEARING FROM ABOVE. -/
abbrev AxEntityCointeractionIsWillful {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.cointeractsEntity a x = true → (s.minds a = true ∧ s.base.entities x = true)

/-- `ax-bridge-is-minded`: a linguistic bridge runs between minds, at both ends. -/
abbrev AxBridgeIsMinded {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.bridge a b = true → (s.minds a = true ∧ s.minds b = true)

/-- `ax-bridge-via-willfield`: modelling an entity's willfield enough determines
a bridge to that entity's medium. -/
abbrev AxBridgeViaWillfield {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.base.entities x = true → s.willfieldModeled a x = true →
      s.bridge a (s.mediumOf x) = true

/-- `ax-bridge-at-refines`: a bridge concretized at an index of the chain IS a
bridge. -/
abbrev AxBridgeAtRefines {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a b : Fin m) (i : Fin 3), s.bridgeAt a b i = true → s.bridge a b = true

/-- `ax-consciousness-precedes-time`: every position of the chain is borne by a
conscious medium.

THE MAP IS TOTAL AND ITS CONVERSE IS NOT DECLARED, which is the whole rendering
of "time isnt something that happens to consciousness, consciousness is something
that happens to time". `consciousnessIsTimed` below is the direction it denies,
and it is refuted. -/
abbrev AxConsciousnessPrecedesTime {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ i : Fin 3, s.conscious (s.bearerOf i) = true

/-- `ax-construction-is-minded`: constructing a reality is minded. -/
abbrev AxConstructionIsMinded {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin r), s.constructs a x = true → s.minds a = true

/-- `ax-thought-class`: a thought objectifies a projection of a reality SOMEONE
constructed. -/
abbrev AxThoughtClass {m n r k : Nat} (s : MindModel m n r k) (mediums : List (Fin m)) :
    Prop :=
  ∀ (x : Fin r) (th : Fin k),
    s.projects x th = true → (mediums.any (fun a => s.constructs a x)) = true

/-- `ax-thought-is-areal`: the reality a thought objectifies is an areality. -/
abbrev AxThoughtIsAreal {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (x : Fin r) (th : Fin k), s.projects x th = true → s.kindOf x = areality

/-- `ax-language-reaches-the-entity`: a willfield-modelled entity is linguistic,
in L1's OWN sense -- `base.linguistic`, the predicate L1's own
`AxTomViaLanguage` runs entity-hood through. -/
abbrev AxLanguageReachesTheEntity {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.base.entities x = true → s.willfieldModeled a x = true →
      s.base.linguistic x = true

/-- A structure satisfying every L3 axiom AND every L1 axiom of its base.

THE CONJUNCT ON THE BASE IS NOT DECORATION. L3 reaches through L1's axioms --
`dCointeractedEntityDecides` costs `Entity.axEntityClass` in the kernel's
dependency report -- so a structure whose base failed L1 could refute an L3 claim
for an L1 reason. Requiring both is what keeps the refutations below about this
layer. The Python implementation's `is_model` requires the same two things. -/
abbrev IsMindModel {m n r k : Nat} (s : MindModel m n r k) (mediums : List (Fin m)) :
    Prop :=
  AxMindClass s ∧ AxCointeractionIsMinded s ∧ AxEntityCointeractionIsWillful s ∧
    AxBridgeIsMinded s ∧ AxBridgeViaWillfield s ∧ AxBridgeAtRefines s ∧
    AxConsciousnessPrecedesTime s ∧ AxConstructionIsMinded s ∧
    AxThoughtClass s mediums ∧ AxThoughtIsAreal s ∧ AxLanguageReachesTheEntity s ∧
    EntityModels.IsEntityModel s.base

-- ===========================================================================
-- The ten derives, in finite form.
-- ===========================================================================

/-- `d-mind-is-conscious`. -/
abbrev DMindIsConscious {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, s.minds a = true → s.conscious a = true

/-- `d-mind-converges`. -/
abbrev DMindConverges {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, s.minds a = true → s.converges a = true

/-- `d-cointeractor-is-a-mind`. -/
abbrev DCointeractorIsAMind {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.cointeracts a b = true → s.minds a = true

/-- `d-cointeracted-entity-is-an-entity`. -/
abbrev DCointeractedEntityIsAnEntity {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n), s.cointeractsEntity a x = true → s.base.entities x = true

/-- `d-cointeracted-entity-decides`. Reaches through L1's class. -/
abbrev DCointeractedEntityDecides {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n), s.cointeractsEntity a x = true → s.base.decides x = true

/-- `d-cointeracted-entity-is-will-representable`. Reaches through the second
declaration. It does NOT say the entity bears a will. -/
abbrev DCointeractedEntityIsWillRepresentable {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.cointeractsEntity a x = true → s.base.willRepresentable x = true

/-- `d-bridged-is-a-mind`. -/
abbrev DBridgedIsAMind {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.bridge a b = true → s.minds b = true

/-- `d-willfield-modeling-bridges`. -/
abbrev DWillfieldModelingBridges {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.base.entities x = true → s.willfieldModeled a x = true →
      s.bridge a (s.mediumOf x) = true

/-- `d-willfield-modeled-entity-has-a-minded-medium`: willfield modelling REACHES
minds and does not MANUFACTURE them. -/
abbrev DWillfieldModeledEntityHasAMindedMedium {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.base.entities x = true → s.willfieldModeled a x = true →
      s.minds (s.mediumOf x) = true

/-- `d-pointwise-bridge-is-a-bridge`. -/
abbrev DPointwiseBridgeIsABridge {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a b : Fin m) (i : Fin 3), s.bridgeAt a b i = true → s.bridge a b = true

/-- `d-time-is-conscious-borne`. -/
abbrev DTimeIsConsciousBorne {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ i : Fin 3, s.conscious (s.bearerOf i) = true

/-- `d-pointwise-bridge-has-a-conscious-bearer`: a bridge concretized AT A
POSITION lands where a consciousness already is. -/
abbrev DPointwiseBridgeHasAConsciousBearer {m n r k : Nat} (s : MindModel m n r k) :
    Prop :=
  ∀ (a b : Fin m) (i : Fin 3),
    s.bridgeAt a b i = true → s.conscious (s.bearerOf i) = true

/-- `d-thinker-is-a-mind`. -/
abbrev DThinkerIsAMind {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (a : Fin m) (x : Fin r), s.constructs a x = true → s.minds a = true

/-- `d-thought-entails-consciousness`: a thought cannot exist without a
consciousness. THE LONGEST CHAIN IN THE LAYER. -/
abbrev DThoughtEntailsConsciousness {m n r k : Nat}
    (s : MindModel m n r k) (mediums : List (Fin m)) : Prop :=
  ∀ (x : Fin r) (th : Fin k),
    s.projects x th = true →
      (mediums.any (fun a => s.constructs a x && s.conscious a)) = true

/-- `d-thought-is-areal`. -/
abbrev DThoughtIsAreal {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ (x : Fin r) (th : Fin k), s.projects x th = true → s.kindOf x = areality

/-- `d-willfield-modeled-entity-is-linguistic`. Reaches into L1 a third time. -/
abbrev DWillfieldModeledEntityIsLinguistic {m n r k : Nat} (s : MindModel m n r k) :
    Prop :=
  ∀ (a : Fin m) (x : Fin n),
    s.base.entities x = true → s.willfieldModeled a x = true →
      s.base.linguistic x = true

/-- All sixteen derives at once, so a structure can be checked against the
layer's results in a single statement.

IT WAS TEN BEFORE THE SECOND L3 DECLARATION. `d-thought-has-a-constructor` and
`d-bridge-has-a-language` are not listed: the first IS `AxThoughtClass` restated,
and the second is immediate from the abstract typing of `languageOf`, which a
total `Fin m → Fin m → Fin 4` here cannot fail. Listing either would report a
check this encoding does not perform. -/
abbrev KeepsTheDerives {m n r k : Nat} (s : MindModel m n r k) (mediums : List (Fin m)) :
    Prop :=
  DMindIsConscious s ∧ DMindConverges s ∧ DCointeractorIsAMind s ∧
    DCointeractedEntityIsAnEntity s ∧ DCointeractedEntityDecides s ∧
    DCointeractedEntityIsWillRepresentable s ∧ DBridgedIsAMind s ∧
    DWillfieldModelingBridges s ∧ DWillfieldModeledEntityHasAMindedMedium s ∧
    DPointwiseBridgeIsABridge s ∧ DTimeIsConsciousBorne s ∧
    DPointwiseBridgeHasAConsciousBearer s ∧ DThinkerIsAMind s ∧
    DThoughtEntailsConsciousness s mediums ∧ DThoughtIsAreal s ∧
    DWillfieldModeledEntityIsLinguistic s

-- ===========================================================================
-- The non-derives, as decidable predicates.
-- Stated so that a later layer cannot quietly assume them.
-- ===========================================================================

/-- Being conscious entails that the will states converge. NOT an L3 theorem. -/
abbrev ConsciousConverges {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, s.conscious a = true → s.converges a = true

/-- Converging will states entail consciousness. NOT an L3 theorem, and THE
SEPARATION THAT MATTERS: convergence is a structural fact about L2's chain, and
if it sufficed for consciousness this layer would have derived the hard half from
the easy one. -/
abbrev ConvergenceIsConscious {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, s.converges a = true → s.conscious a = true

/-- A mind that models itself models something else. NOT an L3 theorem.

The formal content of "Most human minds model only themselves, some exhibit
extremely high sensational theories of mind". -/
abbrev SelfModelingIsOtherModeling {m n r k : Nat}
    (s : MindModel m n r k) (mediums : List (Fin m)) : Prop :=
  ∀ a : Fin m,
    s.models a a = true → (mediums.any (fun b => b != a && s.models a b)) = true

/-- Every bridge holds at some index of the chain. NOT an L3 theorem. THE TIME
RESULT. -/
abbrev BridgeIsPointwise {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.bridge a b = true → (every3.any (fun i => s.bridgeAt a b i)) = true

/-- A bridge holds back the way it came. NOT an L3 theorem, and a finding rather
than an omission. -/
abbrev BridgeIsSymmetric {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m, s.bridge a b = true → s.bridge b a = true

/-- Every entity is situated in a medium that bears a mind. NOT an L3 theorem,
and the reason the seam is called `mediumOf`. -/
abbrev EveryEntityIsMinded {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ x : Fin n, s.base.entities x = true → s.minds (s.mediumOf x) = true

/-- Any two distinct minds have a bridge between them, in one direction or the
other. NOT an L3 theorem, and that is what keeps L1's open problem open. -/
abbrev EveryMindPairIsBridged {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a b : Fin m,
    s.minds a = true → s.minds b = true → a ≠ b → (s.bridge a b || s.bridge b a) = true

/-- Every conscious medium bears a position of the chain. NOT an L3 theorem, and
THE DIRECTION THE TIME AXIOM DENIES.

"Consciousness is something that happens to time" is the map `bearerOf`. "Time is
something that happens to consciousness" would be its converse, total the other
way, and this is that converse. Refuting it is what makes the asymmetry a fact
about structures rather than about phrasing. -/
abbrev ConsciousnessIsTimed {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m,
    s.conscious a = true → (every3.any (fun i => s.bearerOf i == a)) = true

/-- Every mind constructs a reality. NOT an L3 theorem.

THINKING IS A CAPACITY, the same CAN that cointeraction gets. A consciousness can
exist without a thought; a thought cannot exist without a consciousness. -/
abbrev EveryMindThinks {m n r k : Nat}
    (s : MindModel m n r k) (realities : List (Fin r)) : Prop :=
  ∀ a : Fin m, s.minds a = true → (realities.any (fun x => s.constructs a x)) = true

/-- Every areality is projected by some thought. NOT an L3 theorem.

`ax-thought-is-areal` runs ONE WAY. Reading it back would define areality as
whatever thought projects and turn a placement into a tautology. -/
abbrev ArealityIsThought {m n r k : Nat}
    (s : MindModel m n r k) (thoughts : List (Fin k)) : Prop :=
  ∀ x : Fin r, s.kindOf x = areality → (thoughts.any (fun th => s.projects x th)) = true

/-- Every mind cointeracts with something -- itself, another mind, or a willful
entity. NOT an L3 theorem, deliberately: Tyler wrote CAN and capitalised it, and
a capacity is not a relation that holds. -/
abbrev CointeractionIsForced {m n r k : Nat}
    (s : MindModel m n r k) (mediums : List (Fin m)) (realms : List (Fin n)) : Prop :=
  ∀ a : Fin m, s.minds a = true →
    (mediums.any (fun b => s.cointeracts a b || s.cointeracts b a)
      || realms.any (fun x => s.cointeractsEntity a x)) = true

-- ===========================================================================
-- The canonical structure.
-- ===========================================================================

/-- The four mediums L3 is about, over L1's canonical entity structure.

Medium 0 self-models and models nothing else -- the cheapness witness. Medium 1
models itself AND medium 0, models entity 0's willfield, and is thereby bridged
to medium 0. Mediums 2 and 3 separate the two conjuncts of the mind class in
opposite directions.

THE SEAM LANDS AS FOLLOWS: entity 0 (deciding-program) is situated in medium 0,
which IS a mind; entity 3 (nonlinguistic-subject) is situated in medium 3, which
is NOT. The second is `everyEntityIsNotMinded` below, and it is why the seam
could not have been called `mindOf`. -/
abbrev canonical : MindModel 4 4 5 1 :=
  { conscious := memberOf [0, 1, 2]
    converges := memberOf [0, 1, 3]
    minds := memberOf [0, 1]
    models := relOf [(0, 0), (1, 1), (1, 0)]
    cointeracts := relOf [(0, 0), (1, 0)]
    cointeractsEntity := relOf [(1, 0)]
    willfieldModeled := relOf [(1, 0)]
    bridge := relOf [(1, 0)]
    bridgeAt := tripleOf []
    mediumOf := mapOf 3 [0, 3, 3, 3]
    bearerOf := mapOf 0 [0, 1, 0]
    kindOf := mapOf areality [areality, areality, surreality, preality, baseReality]
    constructs := relOf [(1, 0)]
    projects := relOf [(0, 0)]
    languageOf := fun _ _ => 0
    base := EntityModels.canonical }

theorem canonicalIsModel : IsMindModel canonical every4 := by decide

theorem canonicalKeepsTheDerives : KeepsTheDerives canonical every4 := by decide

/-- The same structure with the bridge landed at one index of the chain.

Every axiom still holds, and `BridgeIsPointwise` now holds too. That pair --
`canonical` and this -- is the whole formal content of the sixth commitment. -/
abbrev concretized : MindModel 4 4 5 1 :=
  { canonical with bridgeAt := tripleOf [(1, 0, present)] }

theorem concretizedIsModel : IsMindModel concretized every4 := by decide

theorem concretizedKeepsTheDerives : KeepsTheDerives concretized every4 := by decide

/-- Two minds, neither cointeracting with anything, neither bridged to the other.

The structure that prices the two universals `canonical` cannot reach: minds that
cointeract with nothing, and a pair of minds with no bridge in either direction.
-/
abbrev solitary : MindModel 2 4 1 1 :=
  { conscious := memberOf [0, 1]
    converges := memberOf [0, 1]
    minds := memberOf [0, 1]
    models := relOf [(0, 0), (1, 1)]
    cointeracts := relOf []
    cointeractsEntity := relOf []
    willfieldModeled := relOf []
    bridge := relOf []
    bridgeAt := tripleOf []
    mediumOf := mapOf 0 [0, 0, 0, 1]
    bearerOf := mapOf 0 [0, 0, 1]
    kindOf := mapOf areality [areality]
    constructs := relOf [(0, 0)]
    projects := relOf [(0, 0)]
    languageOf := fun _ _ => 0
    base := EntityModels.canonical }

theorem solitaryIsModel : IsMindModel solitary every2 := by decide

theorem solitaryKeepsTheDerives : KeepsTheDerives solitary every2 := by decide

-- ===========================================================================
-- Counts, republished from the translation rather than retyped by a person.
-- ===========================================================================

/-- How many of the four mediums are conscious. -/
def consciousCount : Nat := (every4.filter (fun i => canonical.conscious i)).length

/-- How many converge. -/
def convergesCount : Nat := (every4.filter (fun i => canonical.converges i)).length

/-- How many are minds. STRICTLY FEWER THAN BOTH, and that pair of gaps is the
two limbs of the class biting. -/
def mindCount : Nat := (every4.filter (fun i => canonical.minds i)).length

/-- How many mediums model themselves. -/
def selfModelerCount : Nat := (every4.filter (fun i => canonical.models i i)).length

/-- How many model something other than themselves. STRICTLY FEWER. -/
def otherModelerCount : Nat :=
  (every4.filter (fun a => every4.any (fun b => b != a && canonical.models a b))).length

/-- BOTH LIMBS OF THE MIND CLASS BITE, in counts. -/
theorem theCountsShowBothLimbsBite :
    mindCount < consciousCount ∧ mindCount < convergesCount := by decide

/-- Most model only themselves; fewer model another. The declaration's sentence,
in the only form a finite structure can carry it.

WHAT THIS IS NOT. It is not evidence about minds. The structure was built to have
this shape, so the count reports the structure and nothing else. What it does is
make the shape checkable rather than asserted, and make an edit that quietly
removed the gap fail a proof. -/
theorem mostModelOnlyThemselves : otherModelerCount < selfModelerCount := by decide

-- ===========================================================================
-- The conclusive separations.
-- ===========================================================================

/-- BOTH LIMBS OF THE MIND CLASS ARE LOAD-BEARING. Neither conjunct implies the
other, so the class is properly narrower than each.

CONCLUSIVE: `canonical` satisfies all six L3 axioms and all four L1 axioms, so
one witness settles each universal. -/
theorem bothLimbsAreLoadBearing :
    ¬ ConsciousConverges canonical ∧ ¬ ConvergenceIsConscious canonical := by decide

/-- The two witnesses, exhibited: a conscious medium whose will states do not
converge, and a converged medium that is not conscious. Neither is a mind. -/
theorem theLimbWitnesses :
    (canonical.conscious 2 = true ∧ canonical.converges 2 = false ∧
      canonical.minds 2 = false) ∧
    (canonical.converges 3 = true ∧ canonical.conscious 3 = false ∧
      canonical.minds 3 = false) := by decide

/-- THE CHEAPNESS RESULT AT L3. Self-modelling does NOT entail other-modelling.

THE FAMILY, now four deep:
  L0  creation is cheap         -- `rival` creates a realm it does not inhabit
  L1  deciding is cheap         -- `opaque-decider` decides and cannot be
                                   occupied from the inside
  L2  self-ascription is cheap  -- `defaultFunctionalEntity` represents as
                                   creator with an externally sourced invariant
  L3  SELF-MODELLING IS CHEAP   -- `self-modeling-mind` models itself and reaches
                                   nothing else
Each layer's discriminator survives because the obvious candidate is available to
things that do not qualify. That the family has a fourth member is evidence the
shape is real. It is not evidence that any of the four is true. -/
theorem selfModelingIsCheap : ¬ SelfModelingIsOtherModeling canonical every4 := by decide

/-- The witness: it models itself, and models neither of the other two mediums
nor the one that models it. -/
theorem selfModelingMindIsTheWitness :
    canonical.models 0 0 = true ∧ canonical.models 0 1 = false ∧
      canonical.models 0 2 = false ∧ canonical.models 0 3 = false := by decide

/-- THE TIME RESULT. A structure satisfying every axiom can carry a bridge that
lands at no index of the chain, and a structure satisfying every axiom can carry
one that lands. THE AXIOMS DO NOT CHOOSE.

DIFFICULTY IS NOT A PREDICATE ANYWHERE IN THIS LAYER, so nothing here ranks the
two structures against each other, and nothing here says that consciousness is
prior to time. `Hyperethics.OpenObligations` carries that claim as owed. -/
theorem theAxiomsDoNotSettleWhereABridgeLands :
    ¬ BridgeIsPointwise canonical ∧ BridgeIsPointwise concretized := by decide

/-- The witness on each side: the same bridge, landing nowhere and landing at the
present. -/
theorem theBridgeWitnesses :
    canonical.bridge 1 0 = true ∧
      (every3.any (fun i => canonical.bridgeAt 1 0 i)) = false ∧
      concretized.bridge 1 0 = true ∧
      concretized.bridgeAt 1 0 present = true := by decide

/-- THE BRIDGE IS NOT SYMMETRIC, and this is a finding.

A bridge is produced by one medium modelling one entity's willfield, and nothing
gives the entity's medium a return path. An unusually high theory of mind comes
out as an ASYMMETRIC capacity: the modelling mind reaches the other, and the
other is not thereby given a way back. The declaration's "between our minds"
reads symmetric; this formalization is deliberately weaker, and says so. -/
theorem theBridgeIsNotSymmetric : ¬ BridgeIsSymmetric canonical := by decide

/-- The witness: the bridge runs from `high-tom-mind` to `self-modeling-mind` and
not back, although both are minds. -/
theorem theAsymmetricBridgeIsTheWitness :
    canonical.bridge 1 0 = true ∧ canonical.bridge 0 1 = false ∧
      canonical.minds 0 = true ∧ canonical.minds 1 = true := by decide

/-- AN ENTITY IS NOT THEREBY MINDED.

Handing every entity a mind is the largest unearned claim available at this layer
and the cheapest to make: a single rename of the seam, from `mediumOf` to
`mindOf`, would have made it true by typing. It is refused, and refuted, because
L1's class is a decision-making class and nothing in L0, L1 or L2 mentions
consciousness. -/
theorem everyEntityIsNotMinded : ¬ EveryEntityIsMinded canonical := by decide

/-- The witness: an L1 entity whose medium converges and is not conscious, and so
is not a mind. -/
theorem nonlinguisticSubjectIsSituatedInANonMind :
    canonical.base.entities 3 = true ∧
      canonical.mediumOf 3 = 3 ∧
      canonical.minds 3 = false := by decide

/-- L1's OPEN PROBLEM IS STILL OPEN. Two minds, no bridge in either direction,
in a structure satisfying every axiom.

L1 leaves open whether there is a first perspective language does not carry. A
layer above that bridged every pair of minds linguistically would have answered
that question by assertion, from a layer with no better access to it. This is the
check that this layer did not. -/
theorem everyMindPairIsNotBridged : ¬ EveryMindPairIsBridged solitary := by decide

/-- COINTERACTION IS A CAPACITY AND NOT A RELATION THAT HOLDS.

`canonical` exhibits all three kinds -- a mind cointeracting with itself, with
another mind, and with a willful entity -- and `solitary` exhibits a mind doing
none of the three. Both satisfy every axiom. The axioms admit all three and force
none, which is the correct rendering of Tyler's capitalised CAN. -/
theorem cointeractionIsNotForced :
    ¬ CointeractionIsForced solitary every2 every4 := by decide

/-- All three kinds, exhibited in one structure. -/
theorem allThreeCointeractionsAreAdmitted :
    canonical.cointeracts 0 0 = true ∧
      canonical.cointeracts 1 0 = true ∧
      canonical.cointeractsEntity 1 0 = true := by decide

/-- TIME DOES NOT HAPPEN BACK. Every position of the chain is borne by a conscious
medium, and a conscious medium need bear no position.

The axiom is a total map from positions to conscious mediums. Its converse would
be a total map the other way, and this refutes it in a structure satisfying every
axiom. THE ASYMMETRY IS THEREFORE A FACT ABOUT STRUCTURES and not about how the
sentence is phrased -- which is the only thing a finite check can contribute to a
claim of priority. -/
theorem consciousnessIsNotTimed : ¬ ConsciousnessIsTimed canonical := by decide

/-- The witness: `unconverged-medium` is conscious and bears no position, while
all three positions are borne by conscious mediums. -/
theorem theUnborneConsciousMediumIsTheWitness :
    canonical.conscious 2 = true ∧
      canonical.bearerOf past ≠ 2 ∧ canonical.bearerOf present ≠ 2 ∧
      canonical.bearerOf future ≠ 2 ∧
      canonical.conscious (canonical.bearerOf past) = true ∧
      canonical.conscious (canonical.bearerOf present) = true ∧
      canonical.conscious (canonical.bearerOf future) = true := by decide

/-- THINKING IS A CAPACITY, NOT A REQUIREMENT. A mind that constructs no reality
satisfies every axiom.

The same capitalised CAN that cointeraction gets. Paired with
`aThoughtCannotExistWithoutAConsciousness` below, this is the whole reason thought
sits at this layer instead of getting one of its own: the entailment runs one way,
so thought is downstream of mindedness rather than beside it. -/
theorem everyMindDoesNotThink : ¬ EveryMindThinks canonical every5 := by decide

/-- The witness: `self-modeling-mind` is a mind and constructs none of the five
realities. -/
theorem theNonThinkingMindIsTheWitness :
    canonical.minds 0 = true ∧
      (every5.any (fun x => canonical.constructs 0 x)) = false := by decide

/-- A THOUGHT CANNOT EXIST WITHOUT A CONSCIOUSNESS, and the chain is exhibited
rather than asserted: the thought's reality, the medium that constructed it, and
that medium's consciousness. -/
theorem aThoughtCannotExistWithoutAConsciousness :
    canonical.projects 0 0 = true ∧
      canonical.constructs 1 0 = true ∧
      canonical.minds 1 = true ∧
      canonical.conscious 1 = true := by decide

/-- AREALITY IS NOT WHATEVER THOUGHT PROJECTS. `ax-thought-is-areal` runs one way
and the converse is refuted.

Reading it back would make areality DEFINED as thought's reality, and the
taxonomy would stop being a placement and become a tautology. -/
theorem arealityIsNotThought : ¬ ArealityIsThought canonical every1 := by decide

/-- The witness: `unprojected-areality` is an areality and no thought projects
it. -/
theorem theUnprojectedArealityIsTheWitness :
    canonical.kindOf 1 = areality ∧
      (every1.any (fun th => canonical.projects 1 th)) = false := by decide

/-- THE FOUR KINDS ARE SEPARATED AND NOT RANKED, exhibited: one reality of each
kind, in a structure satisfying every axiom.

Nothing below compares two kinds. `Fin 4`'s order is read by no predicate in this
file, and the abstract layer has no order on `RealityKind` at all. -/
theorem allFourKindsAreInhabited :
    canonical.kindOf 0 = areality ∧ canonical.kindOf 2 = surreality ∧
      canonical.kindOf 3 = preality ∧ canonical.kindOf 4 = baseReality := by decide

/-- A THOUGHT IS NOT THEREBY IN A LANGUAGE. A structure with a thought and no
bridge satisfies every axiom.

A LANGUAGE EXISTS EXACTLY WHERE A BRIDGE DOES, and this is what keeps that
grounding from being free: if thinking were linguistic by fiat, the grounding
would ground nothing. `solitary` is a mind that constructs a reality, projects a
thought from it, and reaches no one. -/
theorem thoughtIsNotLinguistic :
    solitary.projects 0 0 = true ∧
      solitary.constructs 0 0 = true ∧
      (every2.any (fun a => every2.any (fun b => solitary.bridge a b))) = false := by
  decide

/-- The bridge lands on L1's OWN notion of language, not on a second one declared
here.

`base.linguistic` is the predicate `Entity.axTomViaLanguage` runs entity-hood
through one layer down. The willfield-modelled entity in `canonical` is entity 0,
and entity 0 is linguistic there. -/
theorem theBridgeLandsOnL1sLanguage :
    canonical.willfieldModeled 1 0 = true ∧
      canonical.base.entities 0 = true ∧
      canonical.base.linguistic 0 = true := by decide

/-- IT DOES NOT CLOSE L1'S OPEN PROBLEM. A non-linguistic entity survives in the
same structure, because no mind models its willfield. -/
theorem aNonLinguisticEntitySurvives :
    canonical.base.entities 3 = true ∧
      canonical.base.linguistic 3 = false ∧
      (every4.any (fun a => canonical.willfieldModeled a 3)) = false := by decide

-- ===========================================================================
-- Independence: each axiom is priced by a structure that drops exactly it.
-- ===========================================================================

/-- `unconverged-medium` declared a mind without its will states converging. -/
abbrev withoutMindClass : MindModel 4 4 5 1 :=
  { canonical with minds := memberOf [0, 1, 2] }

/-- `unconverged-medium` cointeracting though it is not a mind. -/
abbrev withoutCointeractionIsMinded : MindModel 4 4 5 1 :=
  { canonical with cointeracts := relOf [(0, 0), (1, 0), (2, 0)] }

/-- A mind cointeracting with `opaque-decider`, which decides and is no entity.

THE STRUCTURE THAT PRICES L1 FROM ABOVE. See
`droppingTheEntityRequirementKeepsDecidingAndLosesTheRest`. -/
abbrev withoutEntityCointeractionIsWillful : MindModel 4 4 5 1 :=
  { canonical with cointeractsEntity := relOf [(1, 0), (1, 1)] }

/-- `unconverged-medium` at the near end of a bridge, though it is not a mind. -/
abbrev withoutBridgeIsMinded : MindModel 4 4 5 1 :=
  { canonical with bridge := relOf [(1, 0), (2, 0)] }

/-- `self-modeling-mind` modelling `deciding-program`'s willfield with no bridge
to that entity's medium.

THE WITNESS IS A LINGUISTIC ENTITY, AND HAS TO BE. An earlier version pointed at
`nonlinguistic-subject`, and after `ax-language-reaches-the-entity` arrived that
structure failed TWO axioms instead of one, which is not an independence result.
Entity 0 is linguistic, so only the bridge requirement is dropped here. -/
abbrev withoutBridgeViaWillfield : MindModel 4 4 5 1 :=
  { canonical with willfieldModeled := relOf [(1, 0), (0, 0)] }

/-- A bridge landed at the present between two mediums that are not bridged. -/
abbrev withoutBridgeAtRefines : MindModel 4 4 5 1 :=
  { canonical with bridgeAt := tripleOf [(0, 1, present)] }

/-- The future borne by `converged-nonconscious`. -/
abbrev withoutConsciousnessPrecedesTime : MindModel 4 4 5 1 :=
  { canonical with bearerOf := mapOf 0 [0, 1, 3] }

/-- `unconverged-medium` constructing a reality though it is not a mind. -/
abbrev withoutConstructionIsMinded : MindModel 4 4 5 1 :=
  { canonical with constructs := relOf [(1, 0), (2, 0)] }

/-- A thought objectifying a projection of `unprojected-areality`, which no
medium constructed. -/
abbrev withoutThoughtClass : MindModel 4 4 5 1 :=
  { canonical with projects := relOf [(0, 0), (1, 0)] }

/-- A thought objectifying a projection of `dream-reality`, whose kind is
surreality and not areality.

IT HAS TO GIVE THE DREAM A CONSTRUCTOR TOO, or `ax-thought-class` would fail
alongside the axiom being priced. That is the axioms interlocking, not a defect:
the structure says what dropping ONLY the areality placement costs. -/
abbrev withoutThoughtIsAreal : MindModel 4 4 5 1 :=
  { canonical with constructs := relOf [(1, 0), (1, 2)]
                   projects := relOf [(0, 0), (2, 0)] }

/-- `high-tom-mind` modelling `nonlinguistic-subject`'s willfield, with that
entity situated in a mind so that the bridge requirement is still met.

THE SEAM HAS TO MOVE TO PRICE THIS AXIOM, and that is itself a finding.
`ax-bridge-is-minded` and `ax-bridge-via-willfield` together already forbid the
cheap witness: modelling a non-linguistic entity whose medium is not a mind
breaks the bridge axioms before it reaches the language one. The only structure
that isolates the language axiom is one where a non-linguistic entity is situated
in a MIND -- so what this axiom adds, beyond what the bridge axioms already say,
is exactly the claim that being reached does not make an entity linguistic by
itself. -/
abbrev withoutLanguageReachesTheEntity : MindModel 4 4 5 1 :=
  { canonical with mediumOf := mapOf 3 [0, 3, 3, 0]
                   willfieldModeled := relOf [(1, 0), (1, 3)] }

theorem withoutMindClassFailsItsOwn : ¬ AxMindClass withoutMindClass := by decide

theorem withoutCointeractionIsMindedFailsItsOwn :
    ¬ AxCointeractionIsMinded withoutCointeractionIsMinded := by decide

theorem withoutEntityCointeractionIsWillfulFailsItsOwn :
    ¬ AxEntityCointeractionIsWillful withoutEntityCointeractionIsWillful := by decide

theorem withoutBridgeIsMindedFailsItsOwn :
    ¬ AxBridgeIsMinded withoutBridgeIsMinded := by decide

theorem withoutBridgeViaWillfieldFailsItsOwn :
    ¬ AxBridgeViaWillfield withoutBridgeViaWillfield := by decide

theorem withoutBridgeAtRefinesFailsItsOwn :
    ¬ AxBridgeAtRefines withoutBridgeAtRefines := by decide

theorem withoutConsciousnessPrecedesTimeFailsItsOwn :
    ¬ AxConsciousnessPrecedesTime withoutConsciousnessPrecedesTime := by decide

theorem withoutConstructionIsMindedFailsItsOwn :
    ¬ AxConstructionIsMinded withoutConstructionIsMinded := by decide

theorem withoutThoughtClassFailsItsOwn :
    ¬ AxThoughtClass withoutThoughtClass every4 := by decide

theorem withoutThoughtIsArealFailsItsOwn :
    ¬ AxThoughtIsAreal withoutThoughtIsAreal := by decide

theorem withoutLanguageReachesTheEntityFailsItsOwn :
    ¬ AxLanguageReachesTheEntity withoutLanguageReachesTheEntity := by decide

-- The statements below are wide enough that instance synthesis hits its default
-- size bound before `decide` is ever reached. The bound is raised for them and
-- for nothing else; no proof in this file uses `native_decide`, and raising a
-- synthesis budget does not weaken what the kernel then checks.
--
-- ELEVEN STRUCTURES, ONE PER AXIOM, EACH CHECKED AGAINST ALL ELEVEN. They are
-- stated one structure at a time rather than as a single 121-conjunct goal,
-- because a goal that large elaborates slowly and reads worse, and because a
-- failure should name the structure that caused it.

set_option synthInstance.maxSize 512 in
/-- `withoutMindClass` fails `AxMindClass` and keeps the other ten. -/
theorem withoutMindClassIsolatesItsOwn :
      ¬ AxMindClass withoutMindClass ∧
      AxCointeractionIsMinded withoutMindClass ∧
      AxEntityCointeractionIsWillful withoutMindClass ∧
      AxBridgeIsMinded withoutMindClass ∧
      AxBridgeViaWillfield withoutMindClass ∧
      AxBridgeAtRefines withoutMindClass ∧
      AxConsciousnessPrecedesTime withoutMindClass ∧
      AxConstructionIsMinded withoutMindClass ∧
      AxThoughtClass withoutMindClass every4 ∧
      AxThoughtIsAreal withoutMindClass ∧
      AxLanguageReachesTheEntity withoutMindClass := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutCointeractionIsMinded` fails `AxCointeractionIsMinded` and keeps the other ten. -/
theorem withoutCointeractionIsMindedIsolatesItsOwn :
      AxMindClass withoutCointeractionIsMinded ∧
      ¬ AxCointeractionIsMinded withoutCointeractionIsMinded ∧
      AxEntityCointeractionIsWillful withoutCointeractionIsMinded ∧
      AxBridgeIsMinded withoutCointeractionIsMinded ∧
      AxBridgeViaWillfield withoutCointeractionIsMinded ∧
      AxBridgeAtRefines withoutCointeractionIsMinded ∧
      AxConsciousnessPrecedesTime withoutCointeractionIsMinded ∧
      AxConstructionIsMinded withoutCointeractionIsMinded ∧
      AxThoughtClass withoutCointeractionIsMinded every4 ∧
      AxThoughtIsAreal withoutCointeractionIsMinded ∧
      AxLanguageReachesTheEntity withoutCointeractionIsMinded := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutEntityCointeractionIsWillful` fails `AxEntityCointeractionIsWillful` and keeps the other ten. -/
theorem withoutEntityCointeractionIsWillfulIsolatesItsOwn :
      AxMindClass withoutEntityCointeractionIsWillful ∧
      AxCointeractionIsMinded withoutEntityCointeractionIsWillful ∧
      ¬ AxEntityCointeractionIsWillful withoutEntityCointeractionIsWillful ∧
      AxBridgeIsMinded withoutEntityCointeractionIsWillful ∧
      AxBridgeViaWillfield withoutEntityCointeractionIsWillful ∧
      AxBridgeAtRefines withoutEntityCointeractionIsWillful ∧
      AxConsciousnessPrecedesTime withoutEntityCointeractionIsWillful ∧
      AxConstructionIsMinded withoutEntityCointeractionIsWillful ∧
      AxThoughtClass withoutEntityCointeractionIsWillful every4 ∧
      AxThoughtIsAreal withoutEntityCointeractionIsWillful ∧
      AxLanguageReachesTheEntity withoutEntityCointeractionIsWillful := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutBridgeIsMinded` fails `AxBridgeIsMinded` and keeps the other ten. -/
theorem withoutBridgeIsMindedIsolatesItsOwn :
      AxMindClass withoutBridgeIsMinded ∧
      AxCointeractionIsMinded withoutBridgeIsMinded ∧
      AxEntityCointeractionIsWillful withoutBridgeIsMinded ∧
      ¬ AxBridgeIsMinded withoutBridgeIsMinded ∧
      AxBridgeViaWillfield withoutBridgeIsMinded ∧
      AxBridgeAtRefines withoutBridgeIsMinded ∧
      AxConsciousnessPrecedesTime withoutBridgeIsMinded ∧
      AxConstructionIsMinded withoutBridgeIsMinded ∧
      AxThoughtClass withoutBridgeIsMinded every4 ∧
      AxThoughtIsAreal withoutBridgeIsMinded ∧
      AxLanguageReachesTheEntity withoutBridgeIsMinded := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutBridgeViaWillfield` fails `AxBridgeViaWillfield` and keeps the other ten. -/
theorem withoutBridgeViaWillfieldIsolatesItsOwn :
      AxMindClass withoutBridgeViaWillfield ∧
      AxCointeractionIsMinded withoutBridgeViaWillfield ∧
      AxEntityCointeractionIsWillful withoutBridgeViaWillfield ∧
      AxBridgeIsMinded withoutBridgeViaWillfield ∧
      ¬ AxBridgeViaWillfield withoutBridgeViaWillfield ∧
      AxBridgeAtRefines withoutBridgeViaWillfield ∧
      AxConsciousnessPrecedesTime withoutBridgeViaWillfield ∧
      AxConstructionIsMinded withoutBridgeViaWillfield ∧
      AxThoughtClass withoutBridgeViaWillfield every4 ∧
      AxThoughtIsAreal withoutBridgeViaWillfield ∧
      AxLanguageReachesTheEntity withoutBridgeViaWillfield := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutBridgeAtRefines` fails `AxBridgeAtRefines` and keeps the other ten. -/
theorem withoutBridgeAtRefinesIsolatesItsOwn :
      AxMindClass withoutBridgeAtRefines ∧
      AxCointeractionIsMinded withoutBridgeAtRefines ∧
      AxEntityCointeractionIsWillful withoutBridgeAtRefines ∧
      AxBridgeIsMinded withoutBridgeAtRefines ∧
      AxBridgeViaWillfield withoutBridgeAtRefines ∧
      ¬ AxBridgeAtRefines withoutBridgeAtRefines ∧
      AxConsciousnessPrecedesTime withoutBridgeAtRefines ∧
      AxConstructionIsMinded withoutBridgeAtRefines ∧
      AxThoughtClass withoutBridgeAtRefines every4 ∧
      AxThoughtIsAreal withoutBridgeAtRefines ∧
      AxLanguageReachesTheEntity withoutBridgeAtRefines := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutConsciousnessPrecedesTime` fails `AxConsciousnessPrecedesTime` and keeps the other ten. -/
theorem withoutConsciousnessPrecedesTimeIsolatesItsOwn :
      AxMindClass withoutConsciousnessPrecedesTime ∧
      AxCointeractionIsMinded withoutConsciousnessPrecedesTime ∧
      AxEntityCointeractionIsWillful withoutConsciousnessPrecedesTime ∧
      AxBridgeIsMinded withoutConsciousnessPrecedesTime ∧
      AxBridgeViaWillfield withoutConsciousnessPrecedesTime ∧
      AxBridgeAtRefines withoutConsciousnessPrecedesTime ∧
      ¬ AxConsciousnessPrecedesTime withoutConsciousnessPrecedesTime ∧
      AxConstructionIsMinded withoutConsciousnessPrecedesTime ∧
      AxThoughtClass withoutConsciousnessPrecedesTime every4 ∧
      AxThoughtIsAreal withoutConsciousnessPrecedesTime ∧
      AxLanguageReachesTheEntity withoutConsciousnessPrecedesTime := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutConstructionIsMinded` fails `AxConstructionIsMinded` and keeps the other ten. -/
theorem withoutConstructionIsMindedIsolatesItsOwn :
      AxMindClass withoutConstructionIsMinded ∧
      AxCointeractionIsMinded withoutConstructionIsMinded ∧
      AxEntityCointeractionIsWillful withoutConstructionIsMinded ∧
      AxBridgeIsMinded withoutConstructionIsMinded ∧
      AxBridgeViaWillfield withoutConstructionIsMinded ∧
      AxBridgeAtRefines withoutConstructionIsMinded ∧
      AxConsciousnessPrecedesTime withoutConstructionIsMinded ∧
      ¬ AxConstructionIsMinded withoutConstructionIsMinded ∧
      AxThoughtClass withoutConstructionIsMinded every4 ∧
      AxThoughtIsAreal withoutConstructionIsMinded ∧
      AxLanguageReachesTheEntity withoutConstructionIsMinded := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutThoughtClass` fails `AxThoughtClass` and keeps the other ten. -/
theorem withoutThoughtClassIsolatesItsOwn :
      AxMindClass withoutThoughtClass ∧
      AxCointeractionIsMinded withoutThoughtClass ∧
      AxEntityCointeractionIsWillful withoutThoughtClass ∧
      AxBridgeIsMinded withoutThoughtClass ∧
      AxBridgeViaWillfield withoutThoughtClass ∧
      AxBridgeAtRefines withoutThoughtClass ∧
      AxConsciousnessPrecedesTime withoutThoughtClass ∧
      AxConstructionIsMinded withoutThoughtClass ∧
      ¬ AxThoughtClass withoutThoughtClass every4 ∧
      AxThoughtIsAreal withoutThoughtClass ∧
      AxLanguageReachesTheEntity withoutThoughtClass := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutThoughtIsAreal` fails `AxThoughtIsAreal` and keeps the other ten. -/
theorem withoutThoughtIsArealIsolatesItsOwn :
      AxMindClass withoutThoughtIsAreal ∧
      AxCointeractionIsMinded withoutThoughtIsAreal ∧
      AxEntityCointeractionIsWillful withoutThoughtIsAreal ∧
      AxBridgeIsMinded withoutThoughtIsAreal ∧
      AxBridgeViaWillfield withoutThoughtIsAreal ∧
      AxBridgeAtRefines withoutThoughtIsAreal ∧
      AxConsciousnessPrecedesTime withoutThoughtIsAreal ∧
      AxConstructionIsMinded withoutThoughtIsAreal ∧
      AxThoughtClass withoutThoughtIsAreal every4 ∧
      ¬ AxThoughtIsAreal withoutThoughtIsAreal ∧
      AxLanguageReachesTheEntity withoutThoughtIsAreal := by decide

set_option synthInstance.maxSize 512 in
/-- `withoutLanguageReachesTheEntity` fails `AxLanguageReachesTheEntity` and keeps the other ten. -/
theorem withoutLanguageReachesTheEntityIsolatesItsOwn :
      AxMindClass withoutLanguageReachesTheEntity ∧
      AxCointeractionIsMinded withoutLanguageReachesTheEntity ∧
      AxEntityCointeractionIsWillful withoutLanguageReachesTheEntity ∧
      AxBridgeIsMinded withoutLanguageReachesTheEntity ∧
      AxBridgeViaWillfield withoutLanguageReachesTheEntity ∧
      AxBridgeAtRefines withoutLanguageReachesTheEntity ∧
      AxConsciousnessPrecedesTime withoutLanguageReachesTheEntity ∧
      AxConstructionIsMinded withoutLanguageReachesTheEntity ∧
      AxThoughtClass withoutLanguageReachesTheEntity every4 ∧
      AxThoughtIsAreal withoutLanguageReachesTheEntity ∧
      ¬ AxLanguageReachesTheEntity withoutLanguageReachesTheEntity := by decide

/-- THE ELEVEN AXIOMS ARE INDEPENDENT. Each structure fails exactly one and keeps
the other ten, so no axiom is a consequence of the others and none is a spare.

IT WAS SIX BEFORE THE SECOND L3 DECLARATION. The five that arrived with it are
the priority of consciousness over time, that construction is minded, the thought
class, the areal placement of a thought's reality, and that a willfield-modelled
entity is linguistic.

Every base is `EntityModels.canonical`, which models all four L1 axioms, so each
failure is an L3 failure and not an L1 one leaking upward. -/
theorem theAxiomsAreIndependent :
    (¬ AxMindClass withoutMindClass ∧
       AxCointeractionIsMinded withoutMindClass ∧
       AxEntityCointeractionIsWillful withoutMindClass ∧
       AxBridgeIsMinded withoutMindClass ∧
       AxBridgeViaWillfield withoutMindClass ∧
       AxBridgeAtRefines withoutMindClass ∧
       AxConsciousnessPrecedesTime withoutMindClass ∧
       AxConstructionIsMinded withoutMindClass ∧
       AxThoughtClass withoutMindClass every4 ∧
       AxThoughtIsAreal withoutMindClass ∧
       AxLanguageReachesTheEntity withoutMindClass) ∧
    (AxMindClass withoutCointeractionIsMinded ∧
       ¬ AxCointeractionIsMinded withoutCointeractionIsMinded ∧
       AxEntityCointeractionIsWillful withoutCointeractionIsMinded ∧
       AxBridgeIsMinded withoutCointeractionIsMinded ∧
       AxBridgeViaWillfield withoutCointeractionIsMinded ∧
       AxBridgeAtRefines withoutCointeractionIsMinded ∧
       AxConsciousnessPrecedesTime withoutCointeractionIsMinded ∧
       AxConstructionIsMinded withoutCointeractionIsMinded ∧
       AxThoughtClass withoutCointeractionIsMinded every4 ∧
       AxThoughtIsAreal withoutCointeractionIsMinded ∧
       AxLanguageReachesTheEntity withoutCointeractionIsMinded) ∧
    (AxMindClass withoutEntityCointeractionIsWillful ∧
       AxCointeractionIsMinded withoutEntityCointeractionIsWillful ∧
       ¬ AxEntityCointeractionIsWillful withoutEntityCointeractionIsWillful ∧
       AxBridgeIsMinded withoutEntityCointeractionIsWillful ∧
       AxBridgeViaWillfield withoutEntityCointeractionIsWillful ∧
       AxBridgeAtRefines withoutEntityCointeractionIsWillful ∧
       AxConsciousnessPrecedesTime withoutEntityCointeractionIsWillful ∧
       AxConstructionIsMinded withoutEntityCointeractionIsWillful ∧
       AxThoughtClass withoutEntityCointeractionIsWillful every4 ∧
       AxThoughtIsAreal withoutEntityCointeractionIsWillful ∧
       AxLanguageReachesTheEntity withoutEntityCointeractionIsWillful) ∧
    (AxMindClass withoutBridgeIsMinded ∧
       AxCointeractionIsMinded withoutBridgeIsMinded ∧
       AxEntityCointeractionIsWillful withoutBridgeIsMinded ∧
       ¬ AxBridgeIsMinded withoutBridgeIsMinded ∧
       AxBridgeViaWillfield withoutBridgeIsMinded ∧
       AxBridgeAtRefines withoutBridgeIsMinded ∧
       AxConsciousnessPrecedesTime withoutBridgeIsMinded ∧
       AxConstructionIsMinded withoutBridgeIsMinded ∧
       AxThoughtClass withoutBridgeIsMinded every4 ∧
       AxThoughtIsAreal withoutBridgeIsMinded ∧
       AxLanguageReachesTheEntity withoutBridgeIsMinded) ∧
    (AxMindClass withoutBridgeViaWillfield ∧
       AxCointeractionIsMinded withoutBridgeViaWillfield ∧
       AxEntityCointeractionIsWillful withoutBridgeViaWillfield ∧
       AxBridgeIsMinded withoutBridgeViaWillfield ∧
       ¬ AxBridgeViaWillfield withoutBridgeViaWillfield ∧
       AxBridgeAtRefines withoutBridgeViaWillfield ∧
       AxConsciousnessPrecedesTime withoutBridgeViaWillfield ∧
       AxConstructionIsMinded withoutBridgeViaWillfield ∧
       AxThoughtClass withoutBridgeViaWillfield every4 ∧
       AxThoughtIsAreal withoutBridgeViaWillfield ∧
       AxLanguageReachesTheEntity withoutBridgeViaWillfield) ∧
    (AxMindClass withoutBridgeAtRefines ∧
       AxCointeractionIsMinded withoutBridgeAtRefines ∧
       AxEntityCointeractionIsWillful withoutBridgeAtRefines ∧
       AxBridgeIsMinded withoutBridgeAtRefines ∧
       AxBridgeViaWillfield withoutBridgeAtRefines ∧
       ¬ AxBridgeAtRefines withoutBridgeAtRefines ∧
       AxConsciousnessPrecedesTime withoutBridgeAtRefines ∧
       AxConstructionIsMinded withoutBridgeAtRefines ∧
       AxThoughtClass withoutBridgeAtRefines every4 ∧
       AxThoughtIsAreal withoutBridgeAtRefines ∧
       AxLanguageReachesTheEntity withoutBridgeAtRefines) ∧
    (AxMindClass withoutConsciousnessPrecedesTime ∧
       AxCointeractionIsMinded withoutConsciousnessPrecedesTime ∧
       AxEntityCointeractionIsWillful withoutConsciousnessPrecedesTime ∧
       AxBridgeIsMinded withoutConsciousnessPrecedesTime ∧
       AxBridgeViaWillfield withoutConsciousnessPrecedesTime ∧
       AxBridgeAtRefines withoutConsciousnessPrecedesTime ∧
       ¬ AxConsciousnessPrecedesTime withoutConsciousnessPrecedesTime ∧
       AxConstructionIsMinded withoutConsciousnessPrecedesTime ∧
       AxThoughtClass withoutConsciousnessPrecedesTime every4 ∧
       AxThoughtIsAreal withoutConsciousnessPrecedesTime ∧
       AxLanguageReachesTheEntity withoutConsciousnessPrecedesTime) ∧
    (AxMindClass withoutConstructionIsMinded ∧
       AxCointeractionIsMinded withoutConstructionIsMinded ∧
       AxEntityCointeractionIsWillful withoutConstructionIsMinded ∧
       AxBridgeIsMinded withoutConstructionIsMinded ∧
       AxBridgeViaWillfield withoutConstructionIsMinded ∧
       AxBridgeAtRefines withoutConstructionIsMinded ∧
       AxConsciousnessPrecedesTime withoutConstructionIsMinded ∧
       ¬ AxConstructionIsMinded withoutConstructionIsMinded ∧
       AxThoughtClass withoutConstructionIsMinded every4 ∧
       AxThoughtIsAreal withoutConstructionIsMinded ∧
       AxLanguageReachesTheEntity withoutConstructionIsMinded) ∧
    (AxMindClass withoutThoughtClass ∧
       AxCointeractionIsMinded withoutThoughtClass ∧
       AxEntityCointeractionIsWillful withoutThoughtClass ∧
       AxBridgeIsMinded withoutThoughtClass ∧
       AxBridgeViaWillfield withoutThoughtClass ∧
       AxBridgeAtRefines withoutThoughtClass ∧
       AxConsciousnessPrecedesTime withoutThoughtClass ∧
       AxConstructionIsMinded withoutThoughtClass ∧
       ¬ AxThoughtClass withoutThoughtClass every4 ∧
       AxThoughtIsAreal withoutThoughtClass ∧
       AxLanguageReachesTheEntity withoutThoughtClass) ∧
    (AxMindClass withoutThoughtIsAreal ∧
       AxCointeractionIsMinded withoutThoughtIsAreal ∧
       AxEntityCointeractionIsWillful withoutThoughtIsAreal ∧
       AxBridgeIsMinded withoutThoughtIsAreal ∧
       AxBridgeViaWillfield withoutThoughtIsAreal ∧
       AxBridgeAtRefines withoutThoughtIsAreal ∧
       AxConsciousnessPrecedesTime withoutThoughtIsAreal ∧
       AxConstructionIsMinded withoutThoughtIsAreal ∧
       AxThoughtClass withoutThoughtIsAreal every4 ∧
       ¬ AxThoughtIsAreal withoutThoughtIsAreal ∧
       AxLanguageReachesTheEntity withoutThoughtIsAreal) ∧
    (AxMindClass withoutLanguageReachesTheEntity ∧
       AxCointeractionIsMinded withoutLanguageReachesTheEntity ∧
       AxEntityCointeractionIsWillful withoutLanguageReachesTheEntity ∧
       AxBridgeIsMinded withoutLanguageReachesTheEntity ∧
       AxBridgeViaWillfield withoutLanguageReachesTheEntity ∧
       AxBridgeAtRefines withoutLanguageReachesTheEntity ∧
       AxConsciousnessPrecedesTime withoutLanguageReachesTheEntity ∧
       AxConstructionIsMinded withoutLanguageReachesTheEntity ∧
       AxThoughtClass withoutLanguageReachesTheEntity every4 ∧
       AxThoughtIsAreal withoutLanguageReachesTheEntity ∧
       ¬ AxLanguageReachesTheEntity withoutLanguageReachesTheEntity) :=
  ⟨withoutMindClassIsolatesItsOwn,
   withoutCointeractionIsMindedIsolatesItsOwn,
   withoutEntityCointeractionIsWillfulIsolatesItsOwn,
   withoutBridgeIsMindedIsolatesItsOwn,
   withoutBridgeViaWillfieldIsolatesItsOwn,
   withoutBridgeAtRefinesIsolatesItsOwn,
   withoutConsciousnessPrecedesTimeIsolatesItsOwn,
   withoutConstructionIsMindedIsolatesItsOwn,
   withoutThoughtClassIsolatesItsOwn,
   withoutThoughtIsArealIsolatesItsOwn,
   withoutLanguageReachesTheEntityIsolatesItsOwn⟩

set_option synthInstance.maxSize 512 in
/-- Every independence structure keeps L1 intact, so none of the eleven failures
above is an L1 failure wearing an L3 name. -/
theorem theIndependenceStructuresKeepL1 :
    EntityModels.IsEntityModel withoutMindClass.base ∧
      EntityModels.IsEntityModel withoutCointeractionIsMinded.base ∧
      EntityModels.IsEntityModel withoutEntityCointeractionIsWillful.base ∧
      EntityModels.IsEntityModel withoutBridgeIsMinded.base ∧
      EntityModels.IsEntityModel withoutBridgeViaWillfield.base ∧
      EntityModels.IsEntityModel withoutBridgeAtRefines.base ∧
      EntityModels.IsEntityModel withoutConsciousnessPrecedesTime.base ∧
      EntityModels.IsEntityModel withoutConstructionIsMinded.base ∧
      EntityModels.IsEntityModel withoutThoughtClass.base ∧
      EntityModels.IsEntityModel withoutThoughtIsAreal.base ∧
      EntityModels.IsEntityModel withoutLanguageReachesTheEntity.base := by decide

/-- DROPPING THE ENTITY REQUIREMENT KEEPS ONE DERIVE AND LOSES TWO, and the split
is the whole reason the axiom names L1's class rather than "something that
decides".

`opaque-decider` DECIDES, so `dCointeractedEntityDecides` survives -- a reader
checking only that result would see nothing wrong. It is not an entity and is not
representable as bearing a will, so the other two fail. The axiom is buying the
second and third, not the first. -/
theorem droppingTheEntityRequirementKeepsDecidingAndLosesTheRest :
    DCointeractedEntityDecides withoutEntityCointeractionIsWillful ∧
      ¬ DCointeractedEntityIsAnEntity withoutEntityCointeractionIsWillful ∧
      ¬ DCointeractedEntityIsWillRepresentable withoutEntityCointeractionIsWillful := by
  decide

/-- DROPPING THE WILLFIELD ROUTE LOSES THE BRIDGE, and loses it at exactly the
object the axiom was about.

This is the only service a mechanization can perform for an assumption it cannot
defend: show what goes with it, and where. -/
theorem droppingTheWillfieldRouteLosesTheBridge :
    withoutBridgeViaWillfield.base.entities 0 = true ∧
      withoutBridgeViaWillfield.base.linguistic 0 = true ∧
      withoutBridgeViaWillfield.willfieldModeled 0 0 = true ∧
      withoutBridgeViaWillfield.bridge 0 (withoutBridgeViaWillfield.mediumOf 0) = false
      := by decide


-- ===========================================================================
-- SECTION IV-B: REFLECTION, IN FINITE FORM.
--
-- WHAT THIS SECTION DOES NOT CHECK, SAID FIRST. `L3Consciousness` states three
-- new axioms; the three predicates below are DEFINITIONS, so those axioms hold
-- here by construction and no structure can fail them. This is exactly the
-- situation `theFourKindsAreDistinct` is in, and it is recorded rather than
-- hidden: the reflection axioms are STIPULATED by this encoding, not tested by
-- it. `reflection-class-adequacy` in `OpenObligations` carries the debt.
--
-- WHAT IT DOES CHECK is everything the definitions do not settle: that the four
-- derives hold of structures satisfying every axiom, and that the two limbs are
-- INDEPENDENT IN BOTH DIRECTIONS. The second is the whole reason the class is a
-- disjunction, and it is the part that could have come out the other way.
-- ===========================================================================

/-- A medium thinks: it constructs a reality from which some thought is
projected. The right limb of `ax-reflection-in-thought-class`, and the finite
form of the existential pair in it. -/
abbrev thinks {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) (a : Fin m) : Bool :=
  realities.any (fun x => s.constructs a x && thoughts.any (fun th => s.projects x th))

/-- `norm-reflects-in-thought`: models itself AND thinks. -/
abbrev reflectsInThought {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) (a : Fin m) : Bool :=
  s.models a a && thinks s realities thoughts a

/-- `norm-reflects-in-language`: bridged to itself.

NO NEW FIELD. The self-bridge was always expressible and no axiom excluded it;
naming it is the whole of the language limb. -/
abbrev reflectsInLanguage {m n r k : Nat} (s : MindModel m n r k) (a : Fin m) : Bool :=
  s.bridge a a

/-- `norm-reflects`: either route. THE DISJUNCTION, against the mind class's
conjunction. -/
abbrev reflects {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) (a : Fin m) : Bool :=
  reflectsInThought s realities thoughts a || reflectsInLanguage s a

/-- `d-reflection-in-thought-is-minded`. -/
abbrev DReflectionInThoughtIsMinded {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, reflectsInThought s realities thoughts a = true → s.minds a = true

/-- `d-reflection-in-language-is-minded`. -/
abbrev DReflectionInLanguageIsMinded {m n r k : Nat} (s : MindModel m n r k) : Prop :=
  ∀ a : Fin m, reflectsInLanguage s a = true → s.minds a = true

/-- `d-reflection-is-minded`. -/
abbrev DReflectionIsMinded {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, reflects s realities thoughts a = true → s.minds a = true

/-- `d-reflection-in-thought-is-areal`: the reality reflected in is an areality. -/
abbrev DReflectionInThoughtIsAreal {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, reflectsInThought s realities thoughts a = true →
    (realities.any (fun x => s.constructs a x && s.kindOf x == areality)) = true

/-- The four reflection derives at once. SEPARATE FROM `KeepsTheDerives` on
purpose: that bundle is quoted by name outside this repository, and silently
widening it would change what an old citation means. -/
abbrev KeepsTheReflectionDerives {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  DReflectionInThoughtIsMinded s realities thoughts ∧
    DReflectionInLanguageIsMinded s ∧
    DReflectionIsMinded s realities thoughts ∧
    DReflectionInThoughtIsAreal s realities thoughts

/-- A medium that reflects in thought reflects in language. NOT an L3 theorem,
and THE LIMB THAT MAKES "BOTH" MEAN SOMETHING: if this held, the language limb
would be redundant and the class could have been stated with thought alone. -/
abbrev ThoughtReflectionIsLinguistic {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, reflectsInThought s realities thoughts a = true →
    reflectsInLanguage s a = true

/-- A medium that reflects in language reflects in thought. NOT an L3 theorem,
and the other half of the same fact. -/
abbrev LanguageReflectionIsThoughtful {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, reflectsInLanguage s a = true →
    reflectsInThought s realities thoughts a = true

/-- A medium that models itself reflects. NOT an L3 theorem. Self-modelling was
already cheap, and this says the cheapness survives the new class. -/
abbrev SelfModelingIsReflection {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, s.models a a = true → reflects s realities thoughts a = true

/-- Every mind reflects. NOT an L3 theorem, and the same shape as
`EveryMindThinks`: this layer keeps declining to make its interesting predicates
universal on the mind class. -/
abbrev EveryMindReflects {m n r k : Nat} (s : MindModel m n r k)
    (realities : List (Fin r)) (thoughts : List (Fin k)) : Prop :=
  ∀ a : Fin m, s.minds a = true → reflects s realities thoughts a = true

/-- `solitary` with medium 1 bridged to ITSELF.

The first structure in this module carrying a self-bridge, and it exists because
no previous one did: `canonical`'s single bridge runs between two distinct
mediums, so the language limb of reflection was uninhabited in every structure
here until now. Medium 1 constructs nothing, which is what makes it the witness
below. Medium 0 still constructs reality 0, so `AxThoughtClass` survives. -/
abbrev selfBridged : MindModel 2 4 1 1 :=
  { solitary with bridge := relOf [(1, 1)] }

theorem selfBridgedIsModel : IsMindModel selfBridged every2 := by decide

theorem selfBridgedKeepsTheDerives : KeepsTheDerives selfBridged every2 := by decide

/-- `canonical` with `high-tom-mind` additionally bridged to itself.

THE JOINTLY-REFLECTING STRUCTURE. A disjunction is satisfied by either disjunct
and that does not make the two CO-satisfiable; this is the structure that shows
they are, and without it "both" would be a claim about availability with no
witness that anything ever takes both routes. -/
abbrev reflective : MindModel 4 4 5 1 :=
  { canonical with bridge := relOf [(1, 0), (1, 1)] }

theorem reflectiveIsModel : IsMindModel reflective every4 := by decide

theorem reflectiveKeepsTheDerives : KeepsTheDerives reflective every4 := by decide

theorem canonicalKeepsTheReflectionDerives :
    KeepsTheReflectionDerives canonical every5 every1 := by decide

theorem selfBridgedKeepsTheReflectionDerives :
    KeepsTheReflectionDerives selfBridged every1 every1 := by decide

theorem reflectiveKeepsTheReflectionDerives :
    KeepsTheReflectionDerives reflective every5 every1 := by decide

/-- REFLECTION IN THOUGHT DOES NOT ENTAIL REFLECTION IN LANGUAGE.
`nd-thought-reflection-is-linguistic`, refuted conclusively. -/
theorem thoughtReflectionIsNotLinguistic :
    ¬ ThoughtReflectionIsLinguistic canonical every5 every1 := by decide

/-- The witness: `high-tom-mind` models itself, constructs reality 0, a thought
is projected from it, and it is bridged to medium 0 and NOT to itself. -/
theorem theThoughtOnlyReflectorIsTheWitness :
    reflectsInThought canonical every5 every1 1 = true ∧
      reflectsInLanguage canonical 1 = false ∧ canonical.bridge 1 0 = true := by decide

/-- REFLECTION IN LANGUAGE DOES NOT ENTAIL REFLECTION IN THOUGHT.
`nd-language-reflection-is-thoughtful`, refuted conclusively. -/
theorem languageReflectionIsNotThoughtful :
    ¬ LanguageReflectionIsThoughtful selfBridged every1 every1 := by decide

/-- The witness: a mind bridged to itself that constructs no reality at all. -/
theorem theLanguageOnlyReflectorIsTheWitness :
    reflectsInLanguage selfBridged 1 = true ∧
      reflectsInThought selfBridged every1 every1 1 = false ∧
        selfBridged.constructs 1 0 = false := by decide

/-- THE TWO LIMBS ARE INDEPENDENT IN BOTH DIRECTIONS, and this pair of results is
what earns the disjunction in `ax-reflection-class`. -/
theorem theTwoRegistersAreIndependent :
    ¬ ThoughtReflectionIsLinguistic canonical every5 every1 ∧
      ¬ LanguageReflectionIsThoughtful selfBridged every1 every1 := by decide

/-- AND THEY ARE STILL JOINTLY SATISFIABLE. Independence is not exclusivity, and
`reflective` is the structure that says so. -/
theorem bothRegistersAtOnce :
    reflectsInThought reflective every5 every1 1 = true ∧
      reflectsInLanguage reflective 1 = true := by decide

/-- SELF-MODELLING IS NOT REFLECTION. `nd-self-modeling-is-reflection`, refuted
conclusively -- so naming reflection did not rename something the layer already
had. -/
theorem selfModelingIsNotReflection :
    ¬ SelfModelingIsReflection canonical every5 every1 := by decide

/-- The witness: `self-modeling-mind` models itself, constructs nothing, and has
no self-bridge. It is the SAME medium `selfModelingIsCheap` turns on, which is
why reflection is strictly stronger than the cheap thing rather than a rename of
it. -/
theorem theCheapSelfModelerDoesNotReflect :
    canonical.models 0 0 = true ∧ reflects canonical every5 every1 0 = false := by decide

/-- NOT EVERY MIND REFLECTS. `nd-every-mind-reflects`, refuted conclusively.
Reflection is a capacity some minds exercise, exactly as thinking is. -/
theorem everyMindDoesNotReflect :
    ¬ EveryMindReflects canonical every5 every1 := by decide

/-- The witness is that same medium, now read as a mind that reflects in neither
register. -/
theorem theNonReflectingMindIsTheWitness :
    canonical.minds 0 = true ∧ reflects canonical every5 every1 0 = false := by decide

/-- How many of the four mediums reflect. -/
def reflectorCount : Nat :=
  (every4.filter (fun i => reflects canonical every5 every1 i)).length

/-- STRICTLY FEWER MEDIUMS REFLECT THAN ARE MINDS, in counts rather than in
prose -- the same shape as `theCountsShowBothLimbsBite`. -/
theorem fewerReflectThanAreMinds : reflectorCount < mindCount := by decide

end MindModels
end Hyperethics
