/-
Hyperethics.L1Entity
Layer 1: Entity. The class, the theory-of-mind route, and the language binding.

Source: `L1_entity.hm`, Sections I-III.

USER-DECLARED (Tyler Roost), the whole starting point of the layer:

  "I think hyperethics needs an entity class, an entity is any decision making
   object which can be seen from first perspective from. If a program makes
   decisions but the thinking behind that program is theory of mind
   representable, has to be because language, once we break free from language,
   if we do thats a separate problem, but for entities they are objects that can
   be subjectified"

THIS MODULE DECLARES ELEVEN AXIOMS: six uninterpreted predicates, one
uninterpreted partial map, and four logical axioms of the theory.

IT IMPORTS `Hyperethics.WillCarrier` AND NOT `Hyperethics.Seam`, and after the
2026-09-21 renumbering it CANNOT import the seam: entity is L1, the seam runs
from L1 to L2, and `Hyperethics.Seam` imports this module. What the carrier
brings is the type `Will` alone -- the type the second declaration talks about --
with no map from anything to it.

THAT IS A LOSS OF AUDIT STRENGTH, recorded rather than disguised. While entity
was L2 and imported the seam, `willOf` was REACHABLE from this layer and used by
nothing, which is stronger than unused-because-unreachable. It is unreachable
from here again. The fact is preserved one layer up: `Hyperethics.L3Consciousness`
imports the seam, uses neither `willOf` nor `willRepresentationOf`, and the audit
checks it there.

No L0 axiom is used below either, and the kernel's dependency report is where
both claims can be checked rather than believed.

WHAT THE DEPENDENCY REPORT IS FOR HERE. The eight derives use the four axioms in
six different combinations, and the combinations are the layer's content:

  dEntityDecides                    axEntityClass
  dEntitySubjectifiable             axEntityClass
  dTomDeciderIsEntity               axEntityClass, axSubjectifyViaTom
  dEntityViaTomIsLinguistic         axEntityClass, axSubjectifyViaTom,
                                    axTomViaLanguage
  dWillRepresentableDecides         axEntityClass, axEntityIsWillRepresentable
  dWillRepresentableIsSubjectifiable  axEntityClass, axEntityIsWillRepresentable
  dEntityHasAWillRepresentation     axEntityIsWillRepresentable,
                                    willRepresentationOf
  dTomDeciderHasAWillRepresentation axEntityClass, axSubjectifyViaTom,
                                    axEntityIsWillRepresentable,
                                    willRepresentationOf

Only `dEntityViaTomIsLinguistic` needs `axTomViaLanguage`. That is the whole
claim of d-entity-via-tom-is-linguistic stated as a fact about dependencies: the
language binding is what the CENTRAL RESULT costs and what nothing else costs, so
a reader who rejects the language assumption knows exactly which result they lose
and which seven they keep. THE TWO CROSSINGS INTO L2 MUST NOT COST IT, and the
audit fails rather than reports if they ever do: a will-representation is earned
by class membership by whatever route membership was reached. A docstring saying so would be a claim. `#print axioms`
saying so is the kernel's report.

NOTHING HERE IS EVALUATIVE. No declaration below ranks anything, and the class
confers no standing: `L1_entity.hm`'s nd-entity-is-evaluative refuses that move
and the audit enforces the vocabulary half of the refusal on these names.

THE CLASS IS A DOMAIN, NOT A CREDENTIAL. Entity-hood is not L2's discriminator.
`Hyperethics.Will.defaultFunctionalEntity` is called an entity throughout that
layer and is not a true moral operator, and nothing below changes that.
-/

import Hyperethics.L0Creation
import Hyperethics.WillCarrier

namespace Hyperethics
namespace Entity

-- ===========================================================================
-- Section I: PRIMITIVES
-- Five opaque predicates. No new type: an entity is a REALM under a condition,
-- not a new kind of thing.
-- ===========================================================================

/-- `norm-decides x`: x makes decisions.

PRE-EVALUATIVE AND DELIBERATELY SO. This is not choosing well, choosing badly,
or choosing at all in any sense that ranks options. There is no better-than
relation in this translation and no axiom below introduces one. A thermostat
decides; so does a sorting routine. The cheapness is the point -- it is what
makes `EntityModels.decidingIsCheap` a result rather than a restatement of a
definition. -/
axiom normDecides : Realm → Norm

/-- `norm-subjectifiable x`: x can be seen from a first perspective.

USER-DECLARED: "objects that can be subjectified".

Note the modality. The claim is that a first perspective CAN be taken on x, not
that one IS taken, and not that x takes one on itself. An entity nobody has ever
regarded from the inside is still an entity, which is why this is a predicate on
x and not a relation between x and an observer: an observer-relative reading
would make entity-hood depend on who happens to be looking. -/
axiom normSubjectifiable : Realm → Norm

/-- `norm-tom-representable x`: the thinking behind x is theory-of-mind
representable -- there is a way of describing x as having beliefs, intentions
and a point of view, and the description tracks x.

USER-DECLARED: "the thinking behind that program is theory of mind
representable". The phrase "the thinking behind" is preserved rather than
flattened to "x thinks": what is representable may be the design, the training,
or the process that produced x's decisions, and the declaration does not settle
which. -/
axiom normTomRepresentable : Realm → Norm

/-- `norm-linguistic x`: x's theory-of-mind representability is carried by
language.

USER-DECLARED: "has to be because language".

This predicate exists so that the dependence on language is a NAMED assumption
that can be removed and watched to fail, rather than an unstated background
condition. `EntityModels.withoutTomViaLanguage` removes it and
`EntityModels.droppingLanguageBreaksTheRoute` watches it fail. -/
axiom normLinguistic : Realm → Norm

/-- `norm-entity x`: x is an entity. The class predicate.

OPAQUE, and that matters for the seam. `Hyperethics.Seam.willOf` was typed
`Realm → Will`, total on realms; since the 2026-09-21 renumbering its domain is
this predicate. Narrowing the domain of an assumed map to a class whose own
membership is unsettled RELOCATES the assumption and does not retire it, so
GC-3 stands exactly as L2 records it: the map says less and assumes no less.
`L1_entity.hm`'s nd-entity-closes-the-seam is the accounting.

THIS MODULE CANNOT SEE THE NARROWED MAP. `Hyperethics.Seam` imports THIS file,
so the dependency runs in the one direction the ordering allows, and the
narrowing is something done to this predicate from above rather than something
this layer reaches down to do. -/
axiom normEntity : Realm → Norm

/-- `norm-will-representable x`: x can be represented as bearing a Will.

USER-DECLARED: "entities are objects that can be represented as having wills,
while still being exactly how I originally described them".

THE MODALITY IS THE SAME ONE THE WHOLE LAYER USES. x CAN be represented as
bearing a will; x is not thereby said to bear one. `nd-will-representation-is-
will-possession` is the gap, and nothing below narrows it. -/
axiom normWillRepresentable : Realm → Norm

/-- `will-representation-of x h`: the Will that represents x, given that x can be
represented as bearing one.

PARTIAL BY CONSTRUCTION, and the partiality is the content. `Seam.willOf` is
`(x : Realm) → Borne (normEntity x) → Will`, warranted by nothing. This map is defined
only where a representation is said to exist, so its domain is EARNED by an
axiom that can be removed and watched to fail.

It is not `Seam.willOf`, it cannot reach it, and it does not say the Will it
yields is BORNE by x. Since the reordering the two maps have COEXTENSIVE
DOMAINS -- `axEntityIsWillRepresentable` makes the class and the representable
objects the same objects -- and they are earned in opposite ways: this one's
domain is where a representation is SAID TO EXIST, the seam's is where nothing
is said at all. Same domain and same codomain is not the same map, and no axiom
in this translation relates them. -/
axiom willRepresentationOf : ∀ x : Realm, Borne (normWillRepresentable x) → Carrier.Will

-- ===========================================================================
-- Section II: AXIOMS
-- Four. Two are the first declaration split at its natural joint, the first is
-- the class definition itself, and the fourth is the second declaration.
-- ===========================================================================

/-- `ax-entity-class`: an entity is exactly a decision-making object that can be
subjectified.

USER-DECLARED: "an entity is any decision making object which can be seen from
first perspective from".

Both conjuncts are load-bearing and neither is redundant: `EntityModels` exhibits,
in each direction, an object satisfying one and failing the other. A definition
whose conjuncts could not come apart would be a definition with a spare part. -/
axiom axEntityClass : ∀ x : Realm,
  Borne (normEntity x) ↔ (Borne (normDecides x) ∧ Borne (normSubjectifiable x))

/-- `ax-subjectify-via-tom`: deciding plus theory-of-mind representability
suffices for subjectifiability.

USER-DECLARED: "If a program makes decisions but the thinking behind that
program is theory of mind representable" -- the case is offered as one that
QUALIFIES, so representability is stated as sufficient given decision-making.

SUFFICIENT, NOT NECESSARY, and the asymmetry is deliberate. The converse would
say anything subjectifiable must be theory-of-mind representable, which through
`axTomViaLanguage` would make every first perspective linguistic -- closing
nd-nonlinguistic-subjectification by fiat, so that Tyler's separate problem
stopped being a problem because an axiom had asserted its answer. GC-5 records
that stating only the sufficient direction is a decision and not a derivation. -/
axiom axSubjectifyViaTom : ∀ x : Realm,
  Borne (normDecides x) → Borne (normTomRepresentable x) → Borne (normSubjectifiable x)

/-- `ax-tom-via-language`: theory-of-mind representability is carried by language.

USER-DECLARED: "has to be because language".

THE LAYER'S SUBSTANTIVE ASSUMPTION, and the one most worth attacking. It says
theory-of-mind representability is not free-standing: attributing beliefs and
intentions is done in a language, and what can be attributed is bounded by what
can be said.

Nothing here defends it. What a mechanization can do for an assumption it cannot
defend is show what depends on it, and the dependency report does exactly that:
this axiom is named by `dEntityViaTomIsLinguistic` and by nothing else. -/
axiom axTomViaLanguage : ∀ x : Realm,
  Borne (normTomRepresentable x) → Borne (normLinguistic x)

/-- `ax-entity-is-will-representable`: the entities are exactly the objects
representable as bearing a will.

USER-DECLARED: "entities are objects that can be represented as having wills,
while still being exactly how I originally described them".

A COEXTENSION, AND STATED ON THE CLASS. The guard clause is read as binding:
`axEntityClass` is untouched, both of its conjuncts remain load-bearing, and the
two countermodels separating them are unaffected. Reading the declaration as
`normSubjectifiable ↔ normWillRepresentable` would instead rewrite a limb of the
definition, which is not what "exactly how I originally described them"
preserves. That alternative is a one-axiom change.

REMOVABLE, AND THE COST IS THE REASON IT IS SEPARATE. A reader who rejects it
keeps the class, both separations, the theory-of-mind route and its language
binding, and loses only the crossing into L2. -/
axiom axEntityIsWillRepresentable : ∀ x : Realm,
  Borne (normEntity x) ↔ Borne (normWillRepresentable x)

-- ===========================================================================
-- Section III: DERIVES
-- ===========================================================================

/-- `d-entity-decides`: every entity makes decisions.

Immediate, and stated because a claim nobody states is a claim nobody checks.
The kernel is asked which axiom it uses; that it answers `axEntityClass` alone
is the check. -/
theorem dEntityDecides : ∀ x : Realm, Borne (normEntity x) → Borne (normDecides x) :=
  fun x h => ((axEntityClass x).mp h).left

/-- `d-entity-subjectifiable`: every entity can be seen from a first
perspective. -/
theorem dEntitySubjectifiable :
    ∀ x : Realm, Borne (normEntity x) → Borne (normSubjectifiable x) :=
  fun x h => ((axEntityClass x).mp h).right

/-- `d-tom-decider-is-entity`: a deciding object whose thinking is theory-of-mind
representable IS an entity.

Tyler's program case, DERIVED rather than carved out beside the class. Nothing
here asks whether the program is conscious, and nothing here asks what it is made
of.

It does NOT use `axTomViaLanguage`, and the omission is informative: a
representable decider is an entity whether or not the representability runs
through language. The language binding is a fact about the route, not an extra
condition on admission. -/
theorem dTomDeciderIsEntity : ∀ x : Realm,
    Borne (normDecides x) → Borne (normTomRepresentable x) → Borne (normEntity x) :=
  fun x hd ht => (axEntityClass x).mpr ⟨hd, axSubjectifyViaTom x hd ht⟩

/-- `d-entity-via-tom-is-linguistic`: THE CENTRAL RESULT OF THIS LAYER.

Entity-hood reached through theory of mind is LANGUAGE-BOUND. Every entity
admitted by that route is admitted by something language can carry.

STATED ABOUT THE ROUTE AND NOT ABOUT THE CLASS. Whether every entity is admitted
by that route is a different question, and the answer is no:
`EntityModels.theClassIsNotLanguageBound` exhibits a model of all four axioms
with an entity that is not linguistic. The class is wider than the route, which
is precisely what leaves nd-nonlinguistic-subjectification open.

This is the only theorem in the layer that names `axTomViaLanguage`. A reader who
rejects that assumption loses this and keeps the other three. -/
theorem dEntityViaTomIsLinguistic : ∀ x : Realm,
    Borne (normDecides x) → Borne (normTomRepresentable x) →
      Borne (normEntity x) ∧ Borne (normLinguistic x) :=
  fun x hd ht => ⟨dTomDeciderIsEntity x hd ht, axTomViaLanguage x ht⟩

/-- `d-will-representable-decides`: anything representable as bearing a will
makes decisions.

From the coextension and the class definition. Not a fact about wills in general:
drop `axEntityIsWillRepresentable` and this goes with it. -/
theorem dWillRepresentableDecides : ∀ x : Realm,
    Borne (normWillRepresentable x) → Borne (normDecides x) :=
  fun x h => ((axEntityClass x).mp ((axEntityIsWillRepresentable x).mpr h)).left

/-- `d-will-representable-is-subjectifiable`: anything representable as bearing a
will can be subjectified.

With the derive above, both conjuncts of the class are recovered from
will-representability alone. That is what makes the coextension a claim with
content rather than a relabelling. -/
theorem dWillRepresentableIsSubjectifiable : ∀ x : Realm,
    Borne (normWillRepresentable x) → Borne (normSubjectifiable x) :=
  fun x h => ((axEntityClass x).mp ((axEntityIsWillRepresentable x).mpr h)).right

/-- `d-entity-has-a-will-representation`: THE FIRST RESULT IN THIS TRANSLATION
THAT CROSSES FROM L1 INTO L2.

Every entity can be represented as bearing a will, so `willRepresentationOf`
applies and yields one.

A `def` AND NOT A `theorem`, because it is a CONSTRUCTION and not a proof. It
yields a Will; there is no proposition here to prove. The kernel's dependency
report treats it exactly the same way, so the axiom accounting is unaffected, but
the keyword is the honest one and is left visible.

WHAT IT IS NOT. It is not `Seam.willOf`, and it cannot reach it -- `willOf` is
declared above this layer, and appears in the dependencies of nothing anywhere,
which the audit checks at L3 where it IS reachable.
It does not say the Will it yields is the one x BEARS. That last step is
`nd-will-representation-is-will-possession`, and it is where this layer stops.

Note which axioms it does NOT need: not `axSubjectifyViaTom`, not
`axTomViaLanguage`. Membership in the class is what earns a representation, by
whatever route membership was reached. -/
noncomputable def dEntityHasAWillRepresentation : ∀ x : Realm,
    Borne (normEntity x) → Carrier.Will :=
  fun x h => willRepresentationOf x ((axEntityIsWillRepresentable x).mp h)

/-- `d-tom-decider-has-a-will-representation`: Tyler's program case, carried all
the way across into L2's vocabulary.

A deciding object whose thinking is theory-of-mind representable is an entity,
and therefore has a will-representation.

IT DOES NOT USE `axTomViaLanguage`, and that omission is the layer's shape in one
line: the program gets its representation whether or not its representability
runs through language. The language binding is a fact about the route into the
class and never about what membership yields. -/
noncomputable def dTomDeciderHasAWillRepresentation : ∀ x : Realm,
    Borne (normDecides x) → Borne (normTomRepresentable x) → Carrier.Will :=
  fun x hd ht => dEntityHasAWillRepresentation x (dTomDeciderIsEntity x hd ht)

end Entity
end Hyperethics
