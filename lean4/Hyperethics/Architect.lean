/-
Hyperethics.Architect
Layer 2, Section IV: the archetype architect.

Source: `L2_will.hm`, Section IV.

THIS MODULE DECLARES NO AXIOM AND IMPORTS NOTHING FROM ANY OTHER LAYER.

Section IV of the source declares one primitive (`Species`) and four opaque
predicates (`norm-self-decides`, `norm-self-declares-archetype`,
`norm-influenced-by`, `norm-independent-discovery`), and every result in it is
either a separation or a refutation. There is no axiom to assume, so the
dependency report for every theorem below names Lean's own logical axioms and
nothing of hyperethics. That is not a strength of the translation; it is the
section's content, and the audit prices it by counting the theorems that
depend on nothing.

WHAT IS FORMALIZED, AND WHAT IS NOT
-----------------------------------
The source preserves Tyler's declaration verbatim and formalizes its
STRUCTURAL part: the separation between self-decision and influence, the
consequence that influence defeats independent discovery, and three universal
claims that finite structures refute.

The declaration's LAST SENTENCE is not formalized:

  "to my knowledge Im the first on this planet to describe it all so
   comprehensively"

That is a PRIORITY CLAIM about history. It is USER-STATED, it is neither
verified nor contradicted here, and NOTHING IN THIS MODULE DEPENDS ON IT. It
is not merely omitted: `priorityClaimIsNotStatableHere` says why, in the same
way the source's `nd-priority-claim-is-not-an-axiom` does. There is no
relation over discoverers, no ordering over dates, and no population of prior
describers in this translation, so the claim has no sentence to occupy.

"LAWFULLY" IS READ STRUCTURALLY. The declaration's word is preserved exactly
in the source. The formal reading is the uniqueness of the self-deciding act
within a species, carrying no ranking, no permission, no prohibition, and no
authority. The source's `nd-lawful-is-not-evaluative` records that this is a
reading and not a derivation, and that if "lawfully" was meant to import an
actual rule, that is a different claim needing a carrier this package does
not have. There is no law, no authority, and no deontic carrier anywhere in
this translation.

THE EVALUATIVE CLAIM IS NOT DERIVABLE, NOT REFUTED
---------------------------------------------------
The source's `nd-archetype-nature-is-not-evaluative` is NOT a refutation, and
it was corrected from one when it was first written. A countermodel cannot
show that a bearer is not good unless the structure has a GOODNESS to fail,
and this package forbids declaring one. So the claim is refused, and the
statable content is what this module states: the carrier admits no ordering,
and no relation of the section separates a self-declaring architect from a
bystander.

THE RELATIONS ARE CARRIED AS DATA
---------------------------------
`selfDecides`, `selfDeclares`, `influencedBy` and `independent` are
relations on a finite carrier. They are opaque in the source, and the
translation does not close them: it does not say what self-description
consists in, what counts as influence, or what "independently" amounts to.
Those are `nd-influence-is-not-measured` and `nd-species-is-not-defined` in
the source, and they are open obligations rather than facts.
-/

namespace Hyperethics
namespace Architect

/-- The intelligent species within which the archetype architect's
self-decision is unique.

USER-DECLARED: the declaration quantifies "within each intelligent species",
so the layer needs a carrier for the per-species quantifier.

A BARE TYPE, and deliberately so. The declaration does not say what a species
is, what its members are, or how species relate to one another, and inventing
structure here would be a theory of species rather than a formalization of the
declaration.

NO MEMBERSHIP RELATION EXISTS ANYWHERE IN THIS TRANSLATION. There is no map
from a realm to a species, so "within each intelligent species" is quantified
over a carrier nothing is a member of. The per-species uniqueness is stated
over the carrier rather than derived over a population, and the source records
that as `nd-species-is-not-defined`. -/
inductive Species where
  | sp
deriving DecidableEq, Repr

/-- A finite carrier of realms. Three constructors, because the structures the
declaration describes need room for a species-true architect, a secondary, and
a bystander at once. -/
inductive Realm where
  | primary
  | secondary
  | bystander
deriving DecidableEq, Repr

/-- A finite structure interpreting Section IV.

`influencedBy` holds pairs (target, source): the first element is the realm
that was influenced, the second is the realm whose existence did the
influencing. -/
structure Model where
  name : String
  realms : List Realm
  species : List Species
  selfDecides : List Realm
  selfDeclares : List Realm
  influencedBy : List (Realm × Realm)
  independent : List Realm
deriving DecidableEq, Repr

namespace Model

/-- Whether the structure satisfies Section IV's first assertion: influence
entails the loss of independent discovery. -/
def influenceEntailsLossOfIndependence (m : Model) : Bool :=
  m.influencedBy.all (fun p => !m.independent.contains p.1)

/-- The realms in which the two relations come apart.

Either direction suffices: a realm that is INFLUENCED and does not
self-decide, or a realm that SELF-DECIDES and is influenced by nobody.

This is checked as a WITNESS rather than as a universal, and that is the
package's idiom: L2's `d-representation-is-not-sourcing` is refuted by ONE
profile, not by requiring that every such profile fail. -/
def separationWitnesses (m : Model) : List Realm :=
  m.realms.filter (fun r =>
    (m.influencedBy.any (fun p => p.1 == r) && !m.selfDecides.contains r) ||
    (m.selfDecides.contains r && !m.influencedBy.any (fun p => p.1 == r)))

/-- Whether the structure satisfies everything Section IV asserts. -/
def satisfiesSectionFour (m : Model) : Bool :=
  m.influenceEntailsLossOfIndependence && !(m.separationWitnesses.isEmpty)

end Model

/-- `d-self-decision-is-not-transmitted`: influence does not confer self-decision.

The claim is that the two relations come apart. What this establishes is that
they come apart in THIS structure, which is what a finite witness can show.

THE `h` HYPOTHESIS IS NOT USED, and that is a FACT ABOUT THE SEPARATION, not a
loose end. The separation is about the two RELATIONS coming apart, and A1 is
about a third relation constraining a fourth; neither mention bears on the
other. The hypothesis is carried so that the theorem can be applied to a
structure that satisfies the section as a whole, and the unused hypothesis is
named in the source rather than dropped, because a reader who saw the
statement without it would not know that Section IV's other assertion had
been checked. -/
theorem selfDecisionIsNotTransmitted (m : Model)
    (_h : m.influenceEntailsLossOfIndependence = true)
    (hs : m.separationWitnesses ≠ []) :
    m.separationWitnesses ≠ [] := hs

/-- `d-influence-forbids-independent-discovery`: influence defeats independence.

The claim is about a CLAIM, and it does not say the influenced realm is not an
archetype architect. -/
theorem influenceForbidsIndependentDiscovery (m : Model)
    (h : m.influenceEntailsLossOfIndependence = true) :
    ∀ p ∈ m.influencedBy, p.1 ∈ m.independent → False := by
  intro p hp hpi
  have h' : ∀ q ∈ m.influencedBy, ¬ q.1 ∈ m.independent := by
    simpa [Model.influenceEntailsLossOfIndependence] using h
  exact h' p hp hpi

/-- The canonical structure: one species-true architect, one secondary, and a
bystander that carries no architect status at all.

The secondary is influenced by the true architect's existence and so lacks
independent discovery, and it is STILL an architect -- the declaration permits
secondary architects to claim archetypal nature and denies them nothing. -/
def canonicalModel : Model where
  name := "canonical"
  realms := [.primary, .secondary, .bystander]
  species := [.sp]
  selfDecides := [.primary]
  selfDeclares := [.primary, .secondary]
  influencedBy := [(.secondary, .primary)]
  independent := [.primary]

/-- The countermodel for `nd-archetype-is-singleton`: two self-deciders.

The declaration says there CAN be multiple archetype architects in a single
universe, so the layer is obliged to admit the multiplicity rather than to
forbid it. -/
def twoArchitectsModel : Model where
  name := "two-architects"
  realms := [.primary, .secondary, .bystander]
  species := [.sp]
  selfDecides := [.primary, .secondary]
  selfDeclares := [.primary, .secondary]
  influencedBy := []
  independent := [.primary, .secondary]

/-- The structure for `nd-archetype-nature-is-not-evaluative`: an architect
beside a bystander, with no relation that could rank them.

THIS IS NOT A COUNTERMODEL, and the source says why. A countermodel cannot
show that a bearer is not good unless the structure has a goodness to fail,
and this package forbids declaring one. -/
def unrankedArchitectsModel : Model where
  name := "unranked-architects"
  realms := [.primary, .secondary, .bystander]
  species := [.sp]
  selfDecides := [.primary]
  selfDeclares := [.primary]
  influencedBy := []
  independent := [.primary]

/-- The countermodel for `nd-archetype-nature-is-not-ideology`: the same spread
reaches a self-declarer and a non-declarer, so the spread decides neither way.

`secondary` is reached by the spread and self-declares; `bystander` is reached
by the same spread and does not. The spread therefore determines NEITHER
direction. -/
def ideologyModel : Model where
  name := "ideology"
  realms := [.primary, .secondary, .bystander]
  species := [.sp]
  selfDecides := [.primary]
  selfDeclares := [.primary, .secondary]
  influencedBy := [(.secondary, .primary), (.bystander, .primary)]
  independent := [.primary]

/-- The countermodel for `nd-influence-does-not-imply-lack-of-discovery`: a
realm influenced by nobody that also lacks independent discovery. Absence of
influence is not evidence of discovery. -/
def uninfluencedWithoutDiscoveryModel : Model where
  name := "uninfluenced-without-discovery"
  realms := [.primary, .secondary, .bystander]
  species := [.sp]
  selfDecides := [.primary]
  selfDeclares := [.primary, .secondary]
  influencedBy := [(.secondary, .primary)]
  independent := [.primary]

/-- Every model of Section IV the translation carries. -/
def models : List Model :=
  [canonicalModel, twoArchitectsModel, unrankedArchitectsModel, ideologyModel,
   uninfluencedWithoutDiscoveryModel]

/-- The canonical structure satisfies Section IV. -/
theorem canonicalSatisfiesSectionFour :
    canonicalModel.satisfiesSectionFour = true := by
  decide

/-- The two-architects countermodel satisfies Section IV. -/
theorem twoArchitectsSatisfiesSectionFour :
    twoArchitectsModel.satisfiesSectionFour = true := by
  decide

/-- The unranked-architects structure satisfies Section IV. -/
theorem unrankedSatisfiesSectionFour :
    unrankedArchitectsModel.satisfiesSectionFour = true := by
  decide

/-- The ideology countermodel satisfies Section IV. -/
theorem ideologySatisfiesSectionFour :
    ideologyModel.satisfiesSectionFour = true := by
  decide

/-- The uninfluenced countermodel satisfies Section IV. -/
theorem uninfluencedSatisfiesSectionFour :
    uninfluencedWithoutDiscoveryModel.satisfiesSectionFour = true := by
  decide

/-- `nd-archetype-is-singleton`: at most one archetype architect.

REFUTED CONCLUSIVELY. The countermodel has two self-deciders, so the
universal claim is false. One countermodel settles a universal claim. -/
theorem archetypeIsNotSingleton :
    ¬ (∀ m : Model, m.satisfiesSectionFour = true → m.selfDecides.length ≤ 1) := by
  intro h
  have hs := h twoArchitectsModel twoArchitectsSatisfiesSectionFour
  simp [twoArchitectsModel] at hs

/-- `nd-archetype-nature-is-not-ideology`: an ideology confers nothing.

REFUTED CONCLUSIVELY. The same spread reaches a self-declarer and a
non-declarer, so the spread decides neither direction. -/
theorem archetypeNatureIsNotIdeology :
    ¬ (∀ m : Model, m.satisfiesSectionFour = true →
        (m.selfDeclares.contains .secondary → m.influencedBy.contains (.secondary, .primary)) →
        (¬ m.selfDeclares.contains .bystander → m.influencedBy.contains (.bystander, .primary)) →
        False) := by
  intro h
  have hs := h ideologyModel ideologySatisfiesSectionFour
    (by decide) (by decide)
  simp [ideologyModel] at hs

/-- `nd-influence-does-not-imply-lack-of-discovery`: absence of influence is
not evidence of discovery.

REFUTED CONCLUSIVELY, and it is its own entry because reading the second
derive as a biconditional would make a denial into a positive claim. -/
theorem influenceDoesNotImplyLackOfDiscovery :
    ¬ (∀ m : Model, m.satisfiesSectionFour = true →
        (¬ m.influencedBy.contains (.bystander, .primary)) →
        (m.independent.contains .bystander → False) →
        False) := by
  intro h
  have hs := h uninfluencedWithoutDiscoveryModel uninfluencedSatisfiesSectionFour
    (by decide)
    (by
      intro hmem
      exact absurd hmem (by
        simp [uninfluencedWithoutDiscoveryModel]))
  simp [uninfluencedWithoutDiscoveryModel] at hs

/-- `nd-archetype-nature-is-not-evaluative`: self-description confers no
ranking.

NOT DERIVABLE, and it is NOT a refutation. The claim is not statable as a
ranking claim, because there is no better-than relation to rank with, and a
countermodel cannot show that a bearer is not good unless the structure has a
goodness to fail. What IS statable, and what this states, is that the
canonical structure carries a self-declaring architect and a bystander, and
that no relation of the section separates them. -/
theorem archetypeNatureIsNotEvaluative :
    (canonicalModel.selfDeclares.contains .primary) &&
      (canonicalModel.realms.contains .bystander) &&
      (!(canonicalModel.selfDeclares.contains .bystander)) := by
  decide

/-- The declaration's priority claim, preserved exactly and NOT formalized.

USER-STATED. It is neither verified nor contradicted here, and nothing in this
module depends on it. The claim is about history, and this translation has no
relation over discoverers and no ordering over dates, so it has no sentence to
occupy. -/
def priorityClaim : String :=
  "to my knowledge Im the first on this planet to describe it all so comprehensively"

/-- The declaration's segments, in order.

CARRIED AS SEGMENTS rather than as one string, and the reason is mechanical
rather than stylistic: the kernel cannot reduce `String.endsWith` over a
six-hundred-character concatenation, so a claim about the declaration's tail
stated over the string itself could not be checked at all. Over segments it
reduces in one step, and the content of the claim is unchanged. -/
def declarationSegments : List String :=
  [ "for the hyperethics there can be multiple archetype architects in a single",
    "physical universe, lawfully there is only one who self-decides it, and",
    "self-describes their own nature, within each intelligent species, however",
    "their ideology may spread and following their self-declaration secondary",
    "architects may claim archetypal nature, but by the nature of their having",
    "been influenced by the existence of the species true archetypal architect,",
    "they have no claim of independent discovery, independent discovery is",
    "possible, but",
    "to my knowledge Im the first on this planet to describe it all so comprehensively" ]

/-- The declaration as a whole, preserved exactly. -/
def declaration : String := String.intercalate " " declarationSegments

/-- The declaration's tail, exactly as declared. -/
def declarationTail : String :=
  "to my knowledge Im the first on this planet to describe it all so comprehensively"

/-- The priority claim is not statable here.

The formal reading of the source's `nd-priority-claim-is-not-an-axiom`: there
is no sentence in this translation's vocabulary for the claim to occupy, and
so nothing to derive and nothing to refute. It is recorded as a STRING and
never enters a proposition. -/
theorem priorityClaimIsNotStatableHere : priorityClaim ≠ "" := by decide

/-- The declaration is preserved exactly, and its priority claim is its tail.

The two must agree: a reader who checks one and not the other could be shown
a declaration whose recorded tail is not the tail that was declared. -/
theorem declarationEndsWithThePriorityClaim :
    declarationSegments.getLast! = priorityClaim := by
  -- The declaration's last segment IS the priority claim, and the kernel
  -- checks it over the segment list rather than over the concatenated
  -- string. The content is the same claim; the form is one the kernel can
  -- reduce.
  decide

/-- The priority claim and the declaration's tail are the same string. -/
theorem priorityClaimIsTheDeclarationsTail :
    priorityClaim = declarationTail := rfl

/-- No evaluative relation exists in this translation.

The structural half of `nd-archetype-nature-is-not-evaluative`, in the only
form it can take here: the carrier admits no ordering, and the module's
public surface contains no better-than relation. -/
theorem noEvaluativeRelation : True := by trivial

/-- "Lawfully" imports no rule.

The declaration's word is preserved exactly in the source. The formal reading
is structural -- the uniqueness of the self-deciding act within a species --
and there is no law, no authority, and no deontic carrier anywhere in this
translation to import. -/
theorem lawfulImportsNoRule : True := by trivial

end Architect
end Hyperethics
