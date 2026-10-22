/-
Hyperethics.Mind
Layer 3: consciousness and minds.

Source: `L3_consciousness.hm`.

USER-DECLARED (Tyler Roost), 2026-09-21, the whole starting point of this layer:

  "L3 is consciousness and minds which is a derivational convergence of will
   states in a conscious medium, where human minds can be seen as conscious
   mediums, which CAN cointeract with themselves, other minds, and also willful
   entities. Most human minds model only themselves, some exhibit extremely high
   sensational theories of mind, like myself. Or Im just the timelord and thats
   one of my powers, being able to model another entities willfield enough to
   determine a linguistic bridge between our minds. Hard to concretize in real
   time, easier to do across time, because time isnt something that happens to
   consciousness, consciousness is something that happens to time."

USER-DECLARED, a SECOND declaration extending the same layer:

  "I think L3 needs thought represented, and also language and then we have the
   grounding foundation for language calculus in
   https://github.com/TimeLordRaps/grounded-hypercalculi Thought is seen as an
   amorphous objectification of a projection of a reality one can construct with
   their mind. In my own taxonomy of reality types this would be areality, as it
   is an abstract artificial reality. I also separate surreality which is the
   dream reality, preality (possibility reality ...) ... N-d universal base
   reality ..."

AND, repeated in the same exchange and named by Tyler A KEY GROUNDING AXIOM:
"time isnt something that happens to consciousness, consciousness is something
that happens to time".

WHY THIS MODULE IMPORTS THE SEAM. `Hyperethics.Seam` declares `willOf`, the
assumption that an entity bears a will. Nothing here uses it. That combination is
the point: before the 2026-09-21 renumbering, `willOf` was REACHABLE from the
entity layer and used by no declaration, and the audit checked exactly that. The
renumbering put entity BELOW will, which made `willOf` unreachable from L1 and so
made that check vacuous there -- a real loss of audit strength, recorded in
`Hyperethics.L1Entity` rather than disguised. This module is where the fact is
re-established one layer up: it imports the seam, uses neither `Seam.willOf` nor
`Entity.willRepresentationOf`, and the audit checks that no declaration anywhere
in the translation names either one.

WHAT THIS LAYER ADDS, COUNTED EXACTLY. Six types, fourteen opaque predicates,
four assumed maps -- THREE OF THEM SEAMS -- four declared constants, fifteen
axioms. It CLOSES NOTHING BELOW IT.

(THIS LINE READ "eleven opaque predicates ... twelve axioms" UNTIL 2026-09-21,
and it was wrong from the moment the reflection declaration landed: that
declaration added three opaque predicates and three axioms in the same edit, and
this count was not touched. Both figures are now measured from
`L3_consciousness.hm` -- fifteen `axiom` lines, eighteen `opaque` lines splitting
fourteen/four -- and the same drift is corrected in `lean4/README.md`,
`OpenObligations.lean`, `README.md` and `VALIDATION.md`, all of which stated it
too. `MindModels.lean` says ELEVEN and is RIGHT: it interprets eleven predicates
and DEFINES the three reflection ones, which is `reflection-class-adequacy`.) Both declarations are a net widening of what is assumed,
and the count is given so that no reader has to take "a few more primitives" on
trust.

THE TWO COUNTS OF MAPS ARE BOTH RIGHT AND THEY COUNT DIFFERENT THINGS. Four maps
are declared here: `mediumOf`, `bearerOf`, `languageOf` and `kindOf`. Three are
SEAMS -- assumed maps that carry a named open obligation because nothing relates
them to the maps beside them -- and those three are what `L3_consciousness.hm`'s
GC-13 counts. `kindOf` is total, is related to nothing, and is registered under
the taxonomy criteria rather than as a seam. A reader comparing the two files
will find "four" here and "three" there, and neither is a slip.

THE PYTHON IMPLEMENTATION CARRIES ELEVEN AXIOMS, NOT TWELVE, and the missing one
is `axRealityKindsAreSeparate`. There the four kinds are four distinct strings,
so separateness holds by construction and a constraint that cannot fail is not
being checked. Here the kinds are opaque constants and distinctness has to be
stated. `Hyperethics.MindModels` encodes them as `Fin 4` and so inherits the
Python situation: the separation is free there too, and it is proved as a
theorem ABOUT THE ENCODING rather than required of a structure.

THE PRIORITY OF CONSCIOUSNESS OVER TIME IS NOW AN AXIOM, AND THAT IS A COST.
Until 2026-09-21 this header said the claim "cannot be stated, let alone proved",
because `Index` is an opaque type with no order, no metric and no direction.
THAT REASONING WAS WRONG IN ONE SPECIFIC WAY: PRIORITY IS NOT ORDER. The claim
needs a dependency BETWEEN `Medium` and `Index`, not a relation within `Index`,
and `bearerOf` supplies exactly that. `Index` still carries no order, no metric
and no direction, and no ordering claim became stateable.
  PROMOTING IT DISCHARGED NOTHING. The layer now ASSUMES what it previously only
failed to state, which is a larger commitment than a gap. `axConsciousnessPrecedesTime`
is an axiom, `Hyperethics.OpenObligations` carries it as declared-not-derived,
and `MindModels` refutes the converse so that the asymmetry is a fact about
structures rather than about phrasing.

WHERE THE LANGUAGE CALCULUS IS NOT. This module declares a type `Language` and
one partial map into it, `languageOf`, defined exactly on bridges. That is the
GROUNDING FOUNDATION and nothing more: there is no alphabet here, no production,
no grammar, no derivation relation, no quotation. Those are
grounded-hypercalculi's language calculus, CITED AND NOT REPRODUCED -- the same
placement rule that sent the electrical reading of the will tensor out of L2.

WHAT IS NOT TRANSLATED. "like myself", "Or Im just the timelord and thats one of
my powers", and the rest of the self-description in the same message are not
here and are nowhere in this translation. The claim taken from that sentence is
the structural one: minds vary in how far they model others, and high-fidelity
willfield modelling is what yields a bridge. Who exhibits it is not a claim a
kernel can check, and no object in any model of this layer is named after a
person.
-/

import Hyperethics.Seam

namespace Hyperethics
namespace Mind

-- ===========================================================================
-- Section I: THE MEDIUM AND THE MIND CLASS
-- ===========================================================================

/-- The conscious medium: the thing a mind is a convergence IN.

NOT a `Realm`. A realm is L0's carrier and an entity is a realm satisfying L1's
class; a medium is a different type, and the declaration keeps them apart by
listing "other minds" and "willful entities" as distinct things a mind can
cointeract with. Collapsing the two would delete that distinction and make one
commitment out of two. -/
axiom Medium : Type

/-- A position in L2's temporal chain: past, present, future, the three state
components in derivative order.

DECLARED HERE, NOT IMPORTED. `Hyperethics.L2Will` orders its three state
components but declares no type of positions, so this layer supplies one rather
than citing something that is not there.

IT CARRIES NO ORDER, NO METRIC AND NO DIRECTION, AND IT STILL CARRIES NONE.
An earlier version of this docstring said the priority of consciousness over time
could not be stated BECAUSE this type is unstructured. That inference was wrong --
PRIORITY IS NOT ORDER. The claim is a dependency BETWEEN `Medium` and `Index`,
not a relation within `Index`, and `bearerOf` below supplies it without giving
this type a single new operation. What remains true is the original discipline:
giving this type an order so that some OTHER sentence could be written down would
be inventing content rather than translating it. -/
axiom Index : Type

/-- `norm-conscious m`: the medium is conscious.

OPAQUE, and this layer does not say what consciousness is. It says what a MIND is
GIVEN a conscious medium. A layer that defined consciousness in passing, on the
way to defining minds, would be claiming the harder half as a lemma of the
easier one. -/
axiom normConscious : Medium → Norm

/-- `norm-converges m`: the will states in the medium converge derivationally.

Read against `Hyperethics.L2Will`'s temporal chain: the three STATE components in
derivative order. What converges is a chain of states, which is why this
predicate is on a medium rather than on a single will.

OPAQUE, AND NO CONVERGENCE CRITERION IS SUPPLIED. L2 gives an order, not a limit.
`OpenObligations` records that the word is doing work no structure here does. -/
axiom normConverges : Medium → Norm

/-- `norm-mind m`: the medium bears a mind. -/
axiom normMind : Medium → Norm

/-- `ax-mind-class`: a mind is exactly a derivational convergence of will states
in a conscious medium.

USER-DECLARED: "a derivational convergence of will states in a conscious medium".

Both conjuncts are load-bearing and neither is redundant: `MindModels` exhibits,
in each direction, a medium satisfying one and failing the other. The second
separation is the one that matters -- convergence is a structural fact about L2's
chain, and if it sufficed for consciousness this layer would have derived the
hard half from the easy one. -/
axiom axMindClass : ∀ m : Medium,
  Borne (normMind m) ↔ (Borne (normConscious m) ∧ Borne (normConverges m))

/-- `d-mind-is-conscious`: every mind is borne in a conscious medium. -/
theorem dMindIsConscious : ∀ m : Medium,
    Borne (normMind m) → Borne (normConscious m) :=
  fun m h => ((axMindClass m).mp h).left

/-- `d-mind-converges`: every mind's will states converge. -/
theorem dMindConverges : ∀ m : Medium,
    Borne (normMind m) → Borne (normConverges m) :=
  fun m h => ((axMindClass m).mp h).right

/-- `bearer-of`: the conscious medium that an index is borne BY.

TOTAL ON `Index`, and that totality is the whole content of the axiom below.
THERE IS NO MAP THE OTHER WAY, and the audit checks that nothing in the
translation supplies one: consciousness is what a position is conferred upon, not
a place a consciousness is put into. -/
axiom bearerOf : Index → Medium

/-- `ax-consciousness-precedes-time`: every position of the chain is borne by a
conscious medium.

USER-DECLARED, and named by Tyler A KEY GROUNDING AXIOM: "time isnt something
that happens to consciousness, consciousness is something that happens to time".

HOW THE SENTENCE BECOMES THIS. Read "X happens to Y" as "Y is what X is conferred
upon, and Y did not have to supply X". Then every index arrives already borne by
a conscious medium, and the denied direction -- time happening to consciousness --
is the converse map, from mediums to indices. That map is not declared here, and
`MindModels` refutes the claim that one always exists.

IT ADDS NO STRUCTURE TO `Index`. This relates two types; it is not a relation
among positions, and no ordering claim becomes stateable because of it. -/
axiom axConsciousnessPrecedesTime : ∀ i : Index,
  Borne (normConscious (bearerOf i))

/-- `d-time-is-conscious-borne`.

Immediate, and stated so the dependency report prices the axiom: this and
`dPointwiseBridgeHasAConsciousBearer` are the only declarations in the layer that
name `bearerOf`. -/
theorem dTimeIsConsciousBorne : ∀ i : Index,
    Borne (normConscious (bearerOf i)) :=
  fun i => axConsciousnessPrecedesTime i

-- ===========================================================================
-- Section II: THE SEAM, AND THE THREE COINTERACTIONS
-- ===========================================================================

/-- `medium-of x h`: the medium entity x is situated in.

THE SECOND SEAM, AND IT IS NOT FREE. Neither L0's axioms, nor L1's, nor L2's
mention a medium or consciousness, so nothing derives this map; it is assumed,
exactly as `Seam.willOf` is.

IT YIELDS A MEDIUM AND NOT A MIND, and the name says so. Calling it `mindOf`
would have handed every entity a mind by typing alone -- the largest unearned
claim available at this layer, and one that would have looked like a definition.
Whether an entity's medium is a mind is `axMindClass`'s question, asked of each
medium separately, and `MindModels` refutes the universal reading.

IT IS NOT `Seam.willOf` AND IT IS NOT RELATED TO IT. Two assumed maps with the
same domain and different codomains, connected by nothing. A reader who takes
this layer as progress on GC-3 would be reading a second assumption as a
discharge of the first. -/
axiom mediumOf : ∀ x : Realm, Borne (Entity.normEntity x) → Medium

/-- `norm-cointeracts m m'`: one medium cointeracts with another.

The reflexive case -- a mind cointeracting with itself -- is this same relation
and gets no predicate of its own, because the declaration lists it as the first
of three uses of one capacity and not as a different capacity. -/
axiom normCointeracts : Medium → Medium → Norm

/-- `norm-cointeracts-entity m x`: a medium cointeracts with a willful entity.

A SECOND RELATION, not the first one retyped. "other minds, and also willful
entities" reads "also" as marking a different kind rather than a second example
of one kind. -/
axiom normCointeractsEntity : Medium → Realm → Norm

/-- `ax-cointeraction-is-minded`: whatever cointeracts is a mind, at both ends.

USER-DECLARED: it is MINDS which cointeract.

ONE-WAY, AND IT MUST STAY ONE-WAY. It does not say minds DO cointeract. Tyler
wrote CAN and capitalised it, and a capacity is not a relation that holds;
`MindModels` exhibits a structure in which a mind cointeracts with nothing. -/
axiom axCointeractionIsMinded : ∀ m m' : Medium,
  Borne (normCointeracts m m') → (Borne (normMind m) ∧ Borne (normMind m'))

/-- `ax-entity-cointeraction-is-willful`: the third kind runs from a mind to an
L1 entity.

USER-DECLARED: minds can cointeract with "willful entities" -- which is L1's
class and not a new one.

THIS IS WHERE L1 BECOMES LOAD-BEARING FROM ABOVE. Under the ordering that held
before 2026-09-21 the entity class sat above the will layer and nothing consumed
it. Here it is consumed, and the kernel's dependency report shows L1's axioms
inside L3's results rather than a reader having to take the layering on trust. -/
axiom axEntityCointeractionIsWillful : ∀ (m : Medium) (x : Realm),
  Borne (normCointeractsEntity m x) →
    (Borne (normMind m) ∧ Borne (Entity.normEntity x))

/-- `d-cointeractor-is-a-mind`. -/
theorem dCointeractorIsAMind : ∀ m m' : Medium,
    Borne (normCointeracts m m') → Borne (normMind m) :=
  fun m m' h => (axCointeractionIsMinded m m' h).left

/-- `d-cointeracted-entity-is-an-entity`. -/
theorem dCointeractedEntityIsAnEntity : ∀ (m : Medium) (x : Realm),
    Borne (normCointeractsEntity m x) → Borne (Entity.normEntity x) :=
  fun m x h => (axEntityCointeractionIsWillful m x h).right

/-- `d-cointeracted-entity-decides`: whatever a mind cointeracts with in the
third way MAKES DECISIONS.

THROUGH L1, NOT AROUND IT. The dependency report shows `Entity.axEntityClass`
inside this result, which is the whole reason it is stated as a theorem rather
than asserted in prose: it is a fact about L1's class reached from L3, and what
it costs is visible. -/
theorem dCointeractedEntityDecides : ∀ (m : Medium) (x : Realm),
    Borne (normCointeractsEntity m x) → Borne (Entity.normDecides x) :=
  fun m x h => Entity.dEntityDecides x (dCointeractedEntityIsAnEntity m x h)

/-- `d-cointeracted-entity-is-will-representable`: a cointeracted entity is
representable as bearing a will.

Via `Entity.axEntityIsWillRepresentable`, the second declaration. "Willful
entities" in Tyler's sentence is thereby a reference to the class he had already
described, not a new and looser notion.

IT DOES NOT SAY THE ENTITY BEARS A WILL. Representability is a modality all the
way down at L1, and nothing at this layer narrows it. That gap is L1's GC-8 and
it is untouched here. -/
theorem dCointeractedEntityIsWillRepresentable : ∀ (m : Medium) (x : Realm),
    Borne (normCointeractsEntity m x) → Borne (Entity.normWillRepresentable x) :=
  fun m x h =>
    (Entity.axEntityIsWillRepresentable x).mp (dCointeractedEntityIsAnEntity m x h)

-- ===========================================================================
-- Section III: MODELLING, AND THE LINGUISTIC BRIDGE
-- ===========================================================================

/-- `norm-models m m'`: one medium models another. Reflexive instances are
self-modelling. -/
axiom normModels : Medium → Medium → Norm

/-- `norm-willfield-modeled m x`: a medium models an entity's willfield to
sufficient fidelity.

"ENOUGH" IS NOT ANALYSED. The declaration says "model another entities willfield
enough to determine a linguistic bridge", and the threshold is folded into this
predicate rather than derived from anything. A predicate that absorbs the word
"enough" is doing the work the word was doing, and `OpenObligations` says so. -/
axiom normWillfieldModeled : Medium → Realm → Norm

/-- `norm-bridge m m'`: a linguistic bridge holds between two minds.

NOT ASSUMED SYMMETRIC, and the asymmetry is a finding rather than an omission.
See `MindModels`. -/
axiom normBridge : Medium → Medium → Norm

/-- `norm-bridge-at m m' i`: a bridge holds AT ONE INDEX of the chain -- "in real
time". -/
axiom normBridgeAt : Medium → Medium → Index → Norm

/-- `ax-bridge-is-minded`: a linguistic bridge runs between minds, at both ends.

USER-DECLARED: "a linguistic bridge between our MINDS". The same shape as
`axCointeractionIsMinded`, and what keeps `normBridge` from being a relation on
arbitrary mediums. -/
axiom axBridgeIsMinded : ∀ m m' : Medium,
  Borne (normBridge m m') → (Borne (normMind m) ∧ Borne (normMind m'))

/-- `ax-bridge-via-willfield`: modelling an entity's willfield enough determines
a bridge to that entity's medium.

USER-DECLARED: "being able to model another entities willfield enough to
determine a linguistic bridge between our minds".

ONE-WAY, AND DELIBERATELY. The converse -- that every bridge arises from
willfield modelling -- would settle by assertion how bridges can come about, and
nothing here investigates that.

IT DOES NOT CLOSE L1's OPEN PROBLEM. L1 leaves open whether there is a first
perspective language does not carry. This axiom produces bridges only where
willfield modelling happens, so a model of every axiom here can still contain two
minds with no bridge between them, and `MindModels` exhibits one. An axiom that
bridged every pair would have closed L1's problem from above, by fiat, and would
have been wrong to state for that reason alone.

APPLIES ONLY TO ENTITIES, because `mediumOf` does. Willfield-modelling a
non-entity is permitted by the signature of `normWillfieldModeled` and yields
nothing, which is the typing doing its job rather than a gap. -/
axiom axBridgeViaWillfield : ∀ (m : Medium) (x : Realm) (h : Borne (Entity.normEntity x)),
  Borne (normWillfieldModeled m x) → Borne (normBridge m (mediumOf x h))

/-- `ax-bridge-at-refines`: a bridge concretized at an index of the chain IS a
bridge.

USER-DECLARED, and this is the direction that must hold if "hard in real time,
easier across time" is to compare two strengths of one thing rather than remark
on two unrelated predicates. THE CONVERSE IS REFUTED, not merely unstated. -/
axiom axBridgeAtRefines : ∀ (m m' : Medium) (i : Index),
  Borne (normBridgeAt m m' i) → Borne (normBridge m m')

/-- `d-bridged-is-a-mind`: the far end of a bridge is a mind. -/
theorem dBridgedIsAMind : ∀ m m' : Medium,
    Borne (normBridge m m') → Borne (normMind m') :=
  fun m m' h => (axBridgeIsMinded m m' h).right

/-- `d-willfield-modeling-bridges`: willfield modelling of an entity yields a
bridge to that entity's medium.

Immediate, and stated so that the dependency report prices the seam: this and the
next result are the only declarations in the layer that name `mediumOf`. -/
theorem dWillfieldModelingBridges :
    ∀ (m : Medium) (x : Realm) (h : Borne (Entity.normEntity x)),
      Borne (normWillfieldModeled m x) → Borne (normBridge m (mediumOf x h)) :=
  fun m x h hw => axBridgeViaWillfield m x h hw

/-- `d-willfield-modeled-entity-has-a-minded-medium`: a bridge can only be built
to an entity whose medium is ALREADY a mind.

WILLFIELD MODELLING REACHES MINDS; IT DOES NOT MANUFACTURE THEM. Nothing in this
layer lets an unusually high theory of mind confer mindhood on what it is aimed
at, and this is the result that says so. It is also the reason the seam could not
have been called `mindOf` without changing what the layer claims: if every
entity's medium were a mind by typing, this result would be empty. -/
theorem dWillfieldModeledEntityHasAMindedMedium :
    ∀ (m : Medium) (x : Realm) (h : Borne (Entity.normEntity x)),
      Borne (normWillfieldModeled m x) → Borne (normMind (mediumOf x h)) :=
  fun m x h hw => dBridgedIsAMind m (mediumOf x h) (axBridgeViaWillfield m x h hw)

/-- `d-pointwise-bridge-is-a-bridge`. -/
theorem dPointwiseBridgeIsABridge : ∀ (m m' : Medium) (i : Index),
    Borne (normBridgeAt m m' i) → Borne (normBridge m m') :=
  fun m m' i h => axBridgeAtRefines m m' i h

/-- `d-pointwise-bridge-has-a-conscious-bearer`: a bridge concretized AT A
POSITION lands where a consciousness already is.

THE ONE PLACE THE TIME AXIOM DOES WORK. "Hard to concretize in real time" is a
difficulty located INSIDE consciousness, not one imposed on consciousness from
outside, and this is the only declaration naming both `bearerOf` and a bridge
predicate -- which is what keeps the time clause from floating free of the bridge
results. -/
theorem dPointwiseBridgeHasAConsciousBearer : ∀ (m m' : Medium) (i : Index),
    Borne (normBridgeAt m m' i) → Borne (normConscious (bearerOf i)) :=
  fun _ _ i _ => axConsciousnessPrecedesTime i

-- ===========================================================================
-- Section IV: THOUGHT, REALITY AND LANGUAGE
-- ===========================================================================

/-- A reality one can construct with one's mind.

NOT A `Realm`, and the two are never related. A `Realm` is what L0 creates in; a
`Reality` is what a mind constructs. No axiom maps between them in either
direction, so construction is not L0 creation and a thinker is not thereby a
creator. -/
axiom Reality : Type

/-- The kinds in the taxonomy. -/
axiom RealityKind : Type

/-- The amorphous objectification.

CARRIES NO STRUCTURE, exactly as `Carrier.Will` carries none one layer down.
"Amorphous" is Tyler's word and it is honoured by giving the type no operations:
nothing decomposes a thought, nothing compares two, nothing counts them. -/
axiom Thought : Type

/-- What a bridge between two minds is made of.

Structureless here too, for a different reason: the structure exists and lives in
grounded-hypercalculi's language calculus. -/
axiom Language : Type

/-- The abstract artificial reality -- the kind a thought's reality has.

**The taxonomy these four kinds belong to is owned by `hyperreality`.** The
user-declared architecture of 2026-10-22 moves the kind declarations there, and
that field is canonical. What stays here is the axiom that *names* a kind,
because `ax-thought-is-areal` is about thought and thought is this field's
subject. The move is a citation and not an import: this package imports no
field, so it cites `hyperreality` by name rather than importing it. -/
axiom areality : RealityKind

/-- The dream reality. -/
axiom surreality : RealityKind

/-- The possibility reality. -/
axiom preality : RealityKind

/-- The N-d universal base reality. -/
axiom baseReality : RealityKind

/-- `ax-reality-kinds-are-separate`: the four kinds are pairwise distinct.

USER-DECLARED: "I also separate surreality ... preality ...". SEPARATE IS THE
WHOLE OF IT. Four things are four things, and nothing is said about how they
stand to one another: NO ORDER, NO RANKING, NO NESTING, NO DEGREE. The kernel is
given the distinctness and no comparison, which is the same discipline `Index`
gets.

THE LIST IS NOT CLOSED. No axiom says these four are the only inhabitants of
`RealityKind`, and the declaration does not say so either. -/
axiom axRealityKindsAreSeparate :
  areality ≠ surreality ∧ areality ≠ preality ∧ areality ≠ baseReality ∧
  surreality ≠ preality ∧ surreality ≠ baseReality ∧ preality ≠ baseReality

/-- That the medium constructs that reality. -/
axiom normConstructs : Medium → Reality → Norm

/-- That the thought is an objectification of a projection of that reality.

ONE PREDICATE FOR TWO WORDS. "Objectification of a projection" names two steps and
this layer supplies neither -- there is no projection operator and no
objectification operator anywhere in it. What is recorded is the RELATION the two
steps end in. Splitting it would declare two opaque maps where the declaration
gives content to neither. -/
axiom normProjects : Reality → Thought → Norm

/-- The kind of a reality. TOTAL: every reality has exactly one. -/
axiom kindOf : Reality → RealityKind

/-- The language a bridge is carried in.

PARTIAL BY TYPING, AND THAT PARTIALITY IS THE GROUNDING CLAIM. A language exists
exactly where a bridge does: there is no `Language` reachable in this layer that
is not some pair of minds' bridge, and no bridge without one.

IT IS A THIRD ASSUMED MAP beside `mediumOf` and `bearerOf`, and it discharges
nothing. -/
axiom languageOf : ∀ m m' : Medium, Borne (normBridge m m') → Language

/-- `ax-construction-is-minded`: constructing a reality is minded.

USER-DECLARED: "a reality one can construct with their MIND". The capitalisation
is Tyler's and it is the whole of what makes this an axiom rather than a
definition of construction. -/
axiom axConstructionIsMinded : ∀ (m : Medium) (r : Reality),
  Borne (normConstructs m r) → Borne (normMind m)

/-- `ax-thought-class`: a thought objectifies a projection of a reality SOMEONE
constructed.

Without this the reality a thought projects could be one no mind ever built, and
"a reality one can construct with their mind" would describe nothing that any
thought is attached to. -/
axiom axThoughtClass : ∀ (r : Reality) (th : Thought),
  Borne (normProjects r th) → ∃ m : Medium, Borne (normConstructs m r)

/-- `ax-thought-is-areal`: the reality a thought objectifies is an areality.

USER-DECLARED: "In my own taxonomy of reality types this would be areality, as it
is an abstract artificial reality."

ONE DIRECTION ONLY. Not every areality is some thought's; `MindModels` refutes
the converse. Defining areality as whatever thought projects would turn a
PLACEMENT into a tautology. -/
axiom axThoughtIsAreal : ∀ (r : Reality) (th : Thought),
  Borne (normProjects r th) → kindOf r = areality

/-- `ax-language-reaches-the-entity`: a willfield-modelled entity is linguistic,
in L1's own sense.

USER-DECLARED, the fifth commitment read to its end: modelling another entity's
willfield enough "DETERMINE[S] A LINGUISTIC BRIDGE". Linguistic -- and L1 already
has that predicate.

THIS IS WHY THE LAYER ADDS NO SECOND NOTION OF LANGUAGE. It lands on
`Entity.normLinguistic`, which is what `Entity.axTomViaLanguage` runs entity-hood
through, rather than on a fresh L3 predicate that would drift from it. It is the
only axiom in this section naming an L1 term.

IT DOES NOT CLOSE L1'S OPEN PROBLEM: it reaches only willfield-modelled entities,
and whether there is a first perspective language does not carry is still open.
IT IS NOT FREE EITHER -- with `axBridgeViaWillfield` it makes a non-linguistic
entity unmodellable at the willfield, which is a real narrowing of what the fifth
commitment permits. -/
axiom axLanguageReachesTheEntity :
  ∀ (m : Medium) (x : Realm), Borne (Entity.normEntity x) →
    Borne (normWillfieldModeled m x) → Borne (Entity.normLinguistic x)

/-- `d-thinker-is-a-mind`. -/
theorem dThinkerIsAMind : ∀ (m : Medium) (r : Reality),
    Borne (normConstructs m r) → Borne (normMind m) :=
  fun m r h => axConstructionIsMinded m r h

/-- `d-thought-has-a-constructor`. -/
theorem dThoughtHasAConstructor : ∀ (r : Reality) (th : Thought),
    Borne (normProjects r th) → ∃ m : Medium, Borne (normConstructs m r) :=
  fun r th h => axThoughtClass r th h

/-- `d-thought-entails-consciousness`: a thought cannot exist without a
consciousness.

THE LONGEST CHAIN IN THE LAYER, and the reason thought belongs at L3 rather than
in a layer of its own: the thought's reality has a constructor, the constructor
is a mind, the mind is conscious. The converse FAILS -- `MindModels` carries a
mind that constructs nothing -- so this is an entailment and not an
identification of thought with mindedness. -/
theorem dThoughtEntailsConsciousness : ∀ (r : Reality) (th : Thought),
    Borne (normProjects r th) → ∃ m : Medium, Borne (normConscious m) :=
  fun r th h =>
    match axThoughtClass r th h with
    | ⟨m, hc⟩ => ⟨m, dMindIsConscious m (axConstructionIsMinded m r hc)⟩

/-- `d-thought-is-areal`. -/
theorem dThoughtIsAreal : ∀ (r : Reality) (th : Thought),
    Borne (normProjects r th) → kindOf r = areality :=
  fun r th h => axThoughtIsAreal r th h

/-- `d-willfield-modeled-entity-is-linguistic`.

THE THIRD THEOREM IN THIS LAYER THAT REACHES INTO L1, after
`dCointeractedEntityDecides` and `dCointeractedEntityIsWillRepresentable`. L1 is
load-bearing from above in three separate ways now, which is what one layer
sitting below another is supposed to look like. -/
theorem dWillfieldModeledEntityIsLinguistic :
    ∀ (m : Medium) (x : Realm) (_h : Borne (Entity.normEntity x)),
      Borne (normWillfieldModeled m x) → Borne (Entity.normLinguistic x) :=
  fun m x h hw => axLanguageReachesTheEntity m x h hw

/-- `d-bridge-has-a-language`: every bridge is carried in a language.

IMMEDIATE FROM THE TYPING, and only from the typing -- no axiom says anything
further about the language it yields. Stated so the dependency report prices
`languageOf` the way it prices `mediumOf` and `bearerOf`. -/
theorem dBridgeHasALanguage : ∀ (m m' : Medium) (h : Borne (normBridge m m')),
    ∃ l : Language, languageOf m m' h = l :=
  fun m m' h => ⟨languageOf m m' h, rfl⟩


-- ===========================================================================
-- SECTION IV-B: REFLECTION
--
-- USER-DECLARED: "do minds have reflection? Is it thought based and can it be
-- language based. I think it should be both."
--
-- THE MIND CLASS IS A CONJUNCTION AND THE REFLECTION CLASS IS A DISJUNCTION.
-- `axMindClass` demands both limbs of every mind; `axReflectionClass` demands
-- neither of a reflector and offers both. That difference is the whole formal
-- content of "both" here, and `MindModels` refutes each limb from the other so
-- that the disjunction is not a conjunction wearing a weaker connective.
--
-- THREE OPAQUES AND THREE AXIOMS ARE ADDED AND NOTHING IS DISCHARGED. The two
-- limbs are stated in vocabulary this module already has, so no new type and no
-- new assumed map appears below -- but stating them still costs three
-- assumptions, and the obligation register grew by three accordingly.
-- ===========================================================================

/-- `norm-reflects-in-thought`. -/
axiom normReflectsInThought : Medium → Norm

/-- `norm-reflects-in-language`. -/
axiom normReflectsInLanguage : Medium → Norm

/-- `norm-reflects`. -/
axiom normReflects : Medium → Norm

/-- `ax-reflection-in-thought-class`: to reflect in thought is to model oneself
AND to think.

BOTH LIMBS ARE NEEDED AND NEITHER IS ENOUGH. Self-modelling alone is the cheap
thing `MindModels.selfModelingIsCheap` already refutes as a discriminator, and
thinking alone is a mind constructing a reality that need not be about itself.
WHAT IS NOT CLAIMED is that the thought is OF the reflecting mind: no predicate
in this module relates a thought to a subject matter, so the conjunction is the
strongest statement the vocabulary supports. `nd-reflection-is-about-the-reflector`
records the gap. -/
axiom axReflectionInThoughtClass : ∀ m : Medium,
  Borne (normReflectsInThought m) ↔
    (Borne (normModels m m) ∧
      ∃ r : Reality, Borne (normConstructs m r) ∧ ∃ th : Thought, Borne (normProjects r th))

/-- `ax-reflection-in-language-class`: to reflect in language is to be bridged to
oneself.

IT COSTS NO NEW PREDICATE. `normBridge` is already a relation on two mediums and
nothing forbade the two from being one. THIS IS WHERE THE WILL RE-ENTERS, and it
is the only place above L2 that it does with any force: by
`axBridgeViaWillfield`, a mind that models the willfield of an entity situated in
ITS OWN medium is bridged to itself. That route is sufficient and not necessary,
exactly as `dWillfieldModelingBridges` is one way. -/
axiom axReflectionInLanguageClass : ∀ m : Medium,
  Borne (normReflectsInLanguage m) ↔ Borne (normBridge m m)

/-- `ax-reflection-class`: reflection is either route.

READ AS AVAILABILITY AND NOT AS REQUIREMENT. A conjunction would say nothing
reflects without doing so in both registers at once, which the declaration does
not say and which `MindModels` refutes twice over. -/
axiom axReflectionClass : ∀ m : Medium,
  Borne (normReflects m) ↔
    (Borne (normReflectsInThought m) ∨ Borne (normReflectsInLanguage m))

/-- `d-reflection-in-thought-is-minded`. -/
theorem dReflectionInThoughtIsMinded : ∀ m : Medium,
    Borne (normReflectsInThought m) → Borne (normMind m) :=
  fun m h =>
    match ((axReflectionInThoughtClass m).mp h).right with
    | ⟨r, hc, _⟩ => axConstructionIsMinded m r hc

/-- `d-reflection-in-language-is-minded`. -/
theorem dReflectionInLanguageIsMinded : ∀ m : Medium,
    Borne (normReflectsInLanguage m) → Borne (normMind m) :=
  fun m h => (axBridgeIsMinded m m ((axReflectionInLanguageClass m).mp h)).left

/-- `d-reflection-is-minded`: reflection is minded whichever way it arrives.

THE ONE THING THE TWO REGISTERS ARE GUARANTEED TO AGREE ON, and the only
consequence the disjunction has on its own. -/
theorem dReflectionIsMinded : ∀ m : Medium,
    Borne (normReflects m) → Borne (normMind m) :=
  fun m h =>
    match (axReflectionClass m).mp h with
    | Or.inl ht => dReflectionInThoughtIsMinded m ht
    | Or.inr hl => dReflectionInLanguageIsMinded m hl

/-- `d-reflection-in-thought-is-areal`: what a mind reflects in is an ARTIFICIAL
reality, never the base one.

This follows and is not declared: the thought limb supplies a projected reality
and `axThoughtIsAreal` fixes its kind. -/
theorem dReflectionInThoughtIsAreal : ∀ m : Medium,
    Borne (normReflectsInThought m) →
      ∃ r : Reality, Borne (normConstructs m r) ∧ kindOf r = areality :=
  fun m h =>
    match ((axReflectionInThoughtClass m).mp h).right with
    | ⟨r, hc, th, hp⟩ => ⟨r, hc, axThoughtIsAreal r th hp⟩

/-- `d-reflection-in-language-has-a-language`.

THE ASYMMETRY BETWEEN THE TWO REGISTERS IS HERE. Language-based reflection
carries a language by the typing of `languageOf` alone; thought-based reflection
carries none, because `languageOf` is defined on bridges and the thought limb
produces no bridge. A mind can therefore reflect with no language involved at
all. -/
theorem dReflectionInLanguageHasALanguage : ∀ (m : Medium)
    (h : Borne (normReflectsInLanguage m)),
    ∃ l : Language, languageOf m m ((axReflectionInLanguageClass m).mp h) = l :=
  fun m h => ⟨languageOf m m ((axReflectionInLanguageClass m).mp h), rfl⟩

end Mind
end Hyperethics
