/-
Hyperethics.OpenObligations
The register of what this translation does NOT establish.

Source: `L0_creation.hm` Section V and GC-5/GC-6; `L2_will.hm` Sections III-V and
GC-3/GC-4/GC-5; `L1_entity.hm` Section V; `L3_consciousness.hm` Section VI and
GC-5/GC-6/GC-7/GC-8/GC-13; `L4_consent.hm` Section VIII and
GC-2/GC-5/GC-6/GC-7/GC-8/GC-13; `VALIDATION.md`, "What the checks do not
establish". (L4's GC-13 is its own, added with Section V on 2026-09-22; the GC-13
above is L3's.)

WHY THIS IS DATA AND NOT `sorry`
---------------------------------
A `theorem foo : P := sorry` produces a usable `foo : P`. Downstream code can
apply it, a later reader can miss the admission, and the gap propagates while
looking like a result. Nothing in this translation is stated that way, and the
audit fails if anything ever is.

Open obligations are recorded here as DATA instead. An `Obligation` is a record
with a name, a status and a reason. It proves nothing, it can be applied to
nothing, and it is printed by the audit on every run. This is the pattern
hypermath's translation arrived at when it withdrew three admissions and kept
their propositions as inert `…Claim` declarations; it is adopted here from the
start rather than after a retraction.

THE POINT OF THE `notStatableHere` STATUS
------------------------------------------
Several of these obligations cannot be written down in this translation's
vocabulary at all, and saying so is more informative than a plausible-looking
formalization would be. GC-5 asks whether `norm-inhabits` carries NORMATIVE
rather than merely DESCRIPTIVE force. This translation has `Borne` and nothing
that distinguishes the two, so a Lean statement of GC-5 would have to introduce
the distinction -- which is asserting the claim, not checking it. A formalization
that smuggles in its own conclusion is worse than an honest blank, so the blank
is recorded with its reason.
-/

namespace Hyperethics
namespace OpenObligations

/-- What kind of gap an obligation is. No status here means "fine". -/
inductive Status where
  /-- Taken as an axiom in this translation. Nothing derives it. -/
  | assumedNotDerived
  /-- Fixed by a definition here. The definition records a declaration; it does
  not argue for it, and an alternative would be equally definable. -/
  | stipulatedNotDerived
  /-- Cannot be written in this translation's vocabulary without adding the very
  distinction the obligation is about. -/
  | notStatableHere
  /-- Asserted in the source and NOT reproduced here, with a reason. -/
  | notReproducedHere
  /-- Checked in another repository. NOTHING IN THIS TRANSLATION CHECKS IT. -/
  | provedElsewhere
  /-- Named open problem. Neither established nor refuted anywhere. -/
  | openProblem
deriving DecidableEq, Repr

def Status.label : Status → String
  | .assumedNotDerived => "ASSUMED_NOT_DERIVED"
  | .stipulatedNotDerived => "STIPULATED_NOT_DERIVED"
  | .notStatableHere => "NOT_STATABLE_HERE"
  | .notReproducedHere => "NOT_REPRODUCED_HERE"
  | .provedElsewhere => "PROVED_ELSEWHERE"
  | .openProblem => "OPEN_PROBLEM"

/-- One recorded gap. Inert: it is a record, not a proposition, and cannot be
used to prove anything. -/
structure Obligation where
  id : String
  layer : String
  summary : String
  status : Status
  reason : String
deriving Repr

/-- Every obligation this translation carries.

The audit prints this list on every run and counts it. A run that reported fewer
would be a run that had stopped telling the truth about the same theory. -/
def obligations : List Obligation :=
  [ { id := "GC-5"
      layer := "L0"
      summary := "norm-inhabits carries normative rather than merely descriptive force"
      status := .notStatableHere
      reason :=
        "The load-bearing interpretive claim of the entire layer, DECLARED and not " ++
        "derived. This translation has Borne and nothing that separates normative " ++
        "from descriptive bearing. Stating GC-5 in Lean would require introducing " ++
        "that separation, which asserts the claim instead of checking it. L1 WIDENS THIS: " ++
        "it adds six more predicates typed into Norm, so the same unanswered question " ++
        "now has six more places to be asked. Extending a problem is not progress on it." },
    { id := "GC-6"
      layer := "L0"
      summary := "Universal Consistency Self-Maintenance Paradox"
      status := .openProblem
      reason :=
        "A realm's self-maintenance of consistency appears to presuppose the very " ++
        "consistency relation being maintained, and immanence sharpens this rather " ++
        "than solving it: the archetype maintaining its realm's consistency is " ++
        "itself inside that realm. dSelfContained closes the creative orbit " ++
        "structurally while being stated using normInhabits, the relation immanence " ++
        "supplies. The derive neither resolves the paradox nor depends on its " ++
        "resolution. This is the principal open problem of hyperethics." },
    { id := "opaque-close"
      layer := "L0"
      summary := "the five opaque normative predicates have no semantic close"
      status := .openProblem
      reason :=
        "normOther, normInhabits and normReturns are declared at L0 and closed by " ++
        "no layer of this translation, exactly as no layer of the source closes " ++
        "them. This one is DEMONSTRATED open rather than merely asserted: " ++
        "Countermodels.reflexiveOtherIsNotNonidentity exhibits a model of all four " ++
        "axioms reading other reflexively, so the L2 close is a real constraint " ++
        "that has not been imposed. (THREE UNTIL 2026-09-23, when two were " ++
        "declared with Operation and Value: normCreatesOperation and " ++
        "normCreatesValue, since Tyler corrected the fifth axiom later that day, " ++
        "and normHolds and normCreates before that. Neither is closed either: " ++
        "what it is for a realm to create an operation or a value is said " ++
        "nowhere. The four creation axioms are meant above, and the model extends " ++
        "to all five by OperationModels.transfer.)" },
    { id := "model-adequacy"
      layer := "L0"
      summary := "finite realm models are adequate to the intended reading"
      status := .notStatableHere
      reason :=
        "Whether a finite interpretation of four primitives is adequate to an " ++
        "archetypal creator within its universe is not a claim about the " ++
        "structures. Reading a realm as a person, a world, an action or an agent " ++
        "is an interpretation L0 does not license, and Lean checks the structures, " ++
        "not the reading. (Six primitives since 2026-09-23, with Operation and " ++
        "Value. A value or an operation in OperationModels is an index as a realm " ++
        "is, and reading one as a particular good or a particular act is an " ++
        "interpretation L0 does not license either.)" },
    { id := "archetype-creates-reading"
      layer := "L0"
      summary := "how the USER-DECLARED \"the archetype of creation creates all operations and all values\" is read"
      status := .stipulatedNotDerived
      reason :=
        "Declared 2026-09-23 as Tyler's correction of an earlier fifth axiom, which " ++
        "Claude had read from \"the archetype values create operations\" as some " ++
        "value the archetype holds creating some operation. The correction settles " ++
        "what creates -- the archetype, not something it holds -- and how much: " ++
        "every operation and every value. THREE CHOICES REMAIN CLAUDE'S. \"The " ++
        "archetype of creation\" is read as the archetype. \"Creates\" is read as " ++
        "two opaque relations, normCreatesOperation and normCreatesValue, and not " ++
        "as create, which takes a realm to a realm; so the archetype creating " ++
        "opCreate is not create applied to anything. And \"all\" is read as every, " ++
        "not only: OperationModels.realmsDecideNeither refutes both that only the " ++
        "archetype creates and that every realm does, on the realms of every model " ++
        "of the four creation axioms with a realm besides the archetype. ONE DERIVE " ++
        "RESTS ON THE AXIOM, dArchetypeCreatesCreate, and the audit fails if " ++
        "another comes to. (This entry was archetype-values-reading, on the first " ++
        "reading, until later on 2026-09-23.)" },
    { id := "immanence-in-operations"
      layer := "L0"
      summary := "that the archetype is within operations and values as it is within realms"
      status := .notStatableHere
      reason :=
        "normInhabits relates realms, and an operation or a value is not a realm: " ++
        "Operation and Value are carriers of their own, and no map takes either " ++
        "to Realm. So immanence cannot be asked of what the archetype creates " ++
        "through the fifth axiom, and ax-immanence says nothing about operations " ++
        "or values. (\"of what a value creates\" until later on 2026-09-23, when " ++
        "the fifth axiom was corrected.) The typing is what makes this " ++
        "unstatable, and it was chosen: reading operations and values as kinds of " ++
        "realm would make it statable and was not taken. " ++
        "nd-good-from-immanence has the same shape, and gets the same treatment." },
    { id := "GC-3"
      layer := "L2"
      summary := "that an L0 bearer has a will at all -- the seam"
      status := .assumedNotDerived
      reason :=
        "Hyperethics.Seam.willOf is an axiom. L0's four axioms mention no will, so " ++
        "nothing derives it. L2 closed no L0 opaque predicate while adding this " ++
        "one. The audit verifies that willOf appears in the dependencies of no " ++
        "theorem, which is what an unused seam looks like from the kernel." },
    { id := "GC-4"
      layer := "L2"
      summary := "historical six-slot role division (retired on 2026-12-13)"
      status := .notStatableHere
      reason :=
        "Until 2026-12-13 Will.roleOf fixed the division by construction, and " ++
        "divisionIsThreeTwoOne proved it coherent and exhaustive but not right. " ++
        "On 2026-12-13 Tyler replaced the six components with will as time x " ++
        "relation x invariance, and the translation no longer has the six " ++
        "components to divide. The new axes do not inherit the division: the old " ++
        "coefficient pair, relational and invariant, now lies on two different " ++
        "axes, and the invariance axis holds both a coefficient (invariant) and " ++
        "the driving term (variable), so no role is a function of an axis. " ++
        "L2_will.hm and the Python package now agree; only the explicit legacy interface retains it. " ++
        "an electrical reading depends on, and nothing here now supplies it." },
    { id := "d-temporal-chain"
      layer := "L2"
      summary := "past, present and future are the three derivatives of one accumulating will"
      status := .notStatableHere
      reason :=
        "Will.temporalChainIsTheTimeAxis proves the ORDER half: the chain lists " ++
        "the time axis's three positions, past, present, future, each once. The " ++
        "derivative reading -- that the present is the rate at which the past " ++
        "accumulates and the future the rate at which the present changes -- is a " ++
        "claim about what the positions mean. Nothing in this translation makes a " ++
        "will a quantity that has a rate, so Lean checks the ordering and not the " ++
        "reading. The source calls this the layer's one non-stipulated structural " ++
        "claim; the mechanization reaches only its ordering." },
    { id := "nd-numeric-discriminator"
      layer := "L2"
      summary := "a different invariant will does not entail a different resonant rate"
      status := .provedElsewhere
      reason :=
        "Refuted in metamathethicology.will_electrophysics, where the transported " ++
        "numbers live. NOTHING IN THIS REPOSITORY CHECKS IT, and no run of this " ++
        "audit bears on it. It is recorded because L2's discriminator relies on it " ++
        "to close the numeric escape route, and a reliance nobody names is a " ++
        "reliance nobody checks." },
    { id := "d-self-sourcing-is-immanence"
      layer := "L2"
      summary := "the will layer agrees with L0 rather than telling a second, unrelated story"
      status := .notReproducedHere
      reason :=
        "L2_will.hm discharges GC-2 on this correspondence. The mechanization does " ++
        "NOT reproduce it, and the reason is structural rather than incidental: " ++
        "L0's dNoExterior is a statement about realms under create, L2's " ++
        "isTrueMoralOperator is a function on concrete profiles, and the two " ++
        "modules share no vocabulary -- the audit's own dependency report shows " ++
        "they share no axiom either. The correspondence is an argument about what " ++
        "the two results MEAN, and this translation records it without confirming " ++
        "it. This is a gap the Lean track found; it is not a defect the source " ++
        "concealed, and it does not show the source's discharge is wrong." },
    { id := "transport-obligations"
      layer := "L2"
      summary := "the warrant for the electrical transport, the charge-constant law, and units"
      status := .provedElsewhere
      reason :=
        "These left with the material they were about and are carried by " ++
        "metamathethicology.will_electrophysics. Moving material relocates an " ++
        "obligation; it does not retire it. hyperphysics records the general form " ++
        "of the warrant problem as its own GC-4, and no field in this family fills " ++
        "it." },
    { id := "ax-tom-via-language"
      layer := "L1"
      summary := "theory-of-mind representability is carried by language"
      status := .assumedNotDerived
      reason :=
        "THE LAYER'S SUBSTANTIVE ASSUMPTION, taken from Tyler's \"has to be because " ++
        "language\" and argued for nowhere. Nothing in this translation defends it. What " ++
        "the translation does instead is price it: Entity.dEntityViaTomIsLinguistic is " ++
        "the one theorem that names it, and EntityModels.withoutTomViaLanguage is a " ++
        "structure that drops it and watches the route stop being linguistic. Showing " ++
        "what an assumption costs is not the same as showing it is true." },
    { id := "GC-4"
      layer := "L1"
      summary := "non-linguistic subjectification -- a first perspective language does not carry"
      status := .openProblem
      reason :=
        "USER-DECLARED as a separate problem: \"once we break free from language, if we " ++
        "do thats a separate problem\". Neither established nor refuted here. " ++
        "ax-subjectify-via-tom is stated ONE-WAY precisely so this stays open; the " ++
        "converse would close it by fiat. EntityModels.theClassIsNotLanguageBound shows " ++
        "the four axioms ADMIT a non-linguistic entity, WHICH IS NOT THE SAME AS " ++
        "SHOWING ONE EXISTS. A model is a formal object and Tyler's hedge, \"if we do\", " ++
        "is about the world. A reader who found that witness must not mistake it for a " ++
        "solution." },
    { id := "GC-5"
      layer := "L1"
      summary := "theory-of-mind representability is the RIGHT sufficiency condition"
      status := .stipulatedNotDerived
      reason :=
        "ax-subjectify-via-tom is declared. No argument is offered that a deciding, " ++
        "representable object MUST be subjectifiable rather than merely describable AS " ++
        "IF it were, and the as-if reading is exactly what a sceptic would press. " ++
        "Writing the axiom in Lean records the declaration in a form the kernel can " ++
        "compute with; it does not supply the argument." },
    { id := "entity-seam-narrowing"
      layer := "L1"
      summary := "will-of is narrowed to entities, and the narrowing discharges nothing"
      status := .assumedNotDerived
      reason :=
        "L1_entity.hm's nd-entity-closes-the-seam states that with a class in hand the " ++
        "honest signature is willOf : (x : Realm) -> Entity x -> Will rather than " ++
        "Realm -> Will. THE NARROWING IS NOW APPLIED. Under the ordering that held " ++
        "before 2026-09-21 it was recorded and deliberately withheld, because " ++
        "narrowing a lower layer from above would have made the will layer's own " ++
        "graduation accounting describe a layer that no longer existed. Entity sits " ++
        "BELOW will now, so the narrowed signature is what the ordering supplies " ++
        "rather than a reach downward, and Hyperethics.Seam.willOf carries it. THIS " ++
        "IS THE ONLY THING THE RENUMBERING LICENSED, AND IT DISCHARGES NOTHING: " ++
        "normEntity is opaque, so narrowing an assumed map to a class whose " ++
        "membership is unsettled relocates the assumption rather than retiring it. " ++
        "GC-3 stands exactly where it stood. THE SECOND DECLARATION SHARPENS THIS AND " ++
        "DOES NOT CLOSE IT EITHER: axEntityIsWillRepresentable makes the domain " ++
        "exactly where a representation exists, so willRepresentationOf is total on " ++
        "its domain by the coextension rather than by assumption -- the domain is " ++
        "EARNED. What stays assumed is the last step alone, that the will " ++
        "representing x is the will borne by x. THE RENUMBERING ALSO COST A CHECK AT " ++
        "THIS LAYER: with entity below will, Hyperethics.Seam is no longer reachable " ++
        "from Hyperethics.L1Entity, so unused-at-L1 is now cheap. The fact is " ++
        "re-established one layer up instead, where Hyperethics.L3Consciousness " ++
        "imports the seam and names neither willOf nor willRepresentationOf, and the " ++
        "audit checks both that dependency and that import line. L1 CLOSED no opaque " ++
        "predicate while ADDING six." },
    { id := "GC-8"
      layer := "L1"
      summary := "a will-representation is a will-possession"
      status := .assumedNotDerived
      reason :=
        "THE LOAD-BEARING GAP OF THE SECOND DECLARATION. willRepresentationOf yields " ++
        "the Will that REPRESENTS x; nothing says that Will is borne BY x. The " ++
        "declaration is careful on this point -- \"can be represented as having " ++
        "wills\" -- and the modality is preserved rather than quietly dropped, because " ++
        "dropping it is how a representation becomes a possession without anyone " ++
        "deciding that it should. IT IS THE AS-IF PROBLEM AGAIN, reached from the " ++
        "other side: L1's GC-5 already asks whether a representable decider is " ++
        "subjectifiable rather than merely describable AS IF it were. Recognising two " ++
        "obligations as one is not progress on either, and no criterion at any layer " ++
        "of this package distinguishes a faithful representation from an accurate " ++
        "as-if description." },
    { id := "GC-7"
      layer := "L1"
      summary := "that entities are exactly the will-representable objects"
      status := .stipulatedNotDerived
      reason :=
        "axEntityIsWillRepresentable is a coextension of two independently stated " ++
        "classes, asserted and argued for nowhere. What the translation supplies is " ++
        "its price: it is named by four results and by nothing else, so a reader who " ++
        "rejects it keeps the class, both separations, the theory-of-mind route and " ++
        "its language binding, and loses only the crossing into L2. The alternative " ++
        "reading -- normSubjectifiable rather than normEntity on the left -- is " ++
        "recorded in the source and comes apart from the one taken; " ++
        "EntityModels.theTwoReadingsComeApart exhibits the difference." },
    { id := "norm-decides-is-normative"
      layer := "L1"
      summary := "norm-decides carries normative rather than merely descriptive force"
      status := .notStatableHere
      reason :=
        "The sharpest new case of L0's GC-5. \"x makes decisions\" reads as plainly " ++
        "descriptive, and typing it into Norm is a commitment this layer makes without " ++
        "arguing for it. normWillRepresentable is the same case reached again. The same " ++
        "Borne predicate that cannot separate normative from " ++
        "descriptive bearing at L0 cannot separate them here, so the question is " ++
        "unstatable for the same reason and is recorded rather than answered." },
    { id := "entity-model-adequacy"
      layer := "L1"
      summary := "finite entity models are adequate to the intended reading"
      status := .notStatableHere
      reason :=
        "Whether four objects carrying five Boolean predicates are adequate to \"objects " ++
        "that can be subjectified\" is not a claim about the structures. EntityModels " ++
        "deliberately names no object a person, an animal or a machine, and Lean checks " ++
        "the structures rather than the reading. This is L0's model-adequacy obligation " ++
        "at a layer where the temptation to read the carrier is stronger, not weaker." },
    { id := "GC-5"
      layer := "L3"
      summary := "the second seam -- that an entity is situated in a medium at all"
      status := .assumedNotDerived
      reason :=
        "Mind.mediumOf is an axiom. L0, L1 and L2 mention no medium and no " ++
        "consciousness, so nothing below derives it, and this layer closed no opaque " ++
        "predicate while adding nine plus this map and two types. IT IS A SECOND SEAM " ++
        "BESIDE Seam.willOf, RELATED TO IT BY NOTHING: two assumed maps with the same " ++
        "domain and different codomains, connected by no axiom. A reader who takes this " ++
        "layer as progress on L2's GC-3 would be reading a second assumption as a " ++
        "discharge of the first. It is called mediumOf and not mindOf on purpose -- the " ++
        "rename would have handed every entity a mind by typing alone, and " ++
        "MindModels.everyEntityIsNotMinded refutes that universal in a structure " ++
        "satisfying every axiom of L1 and L3 together." },
    { id := "GC-6"
      layer := "L3"
      summary := "consciousness is prior to time rather than the other way round"
      status := .assumedNotDerived
      reason :=
        "USER-DECLARED, and named a key grounding axiom: \"time isnt something that " ++
        "happens to consciousness, consciousness is something that happens to time\". " ++
        "Mind.axConsciousnessPrecedesTime states it via Mind.bearerOf, and nothing " ++
        "below L3 mentions consciousness, so nothing below yields it. THIS OBLIGATION " ++
        "GOT LARGER ON 2026-09-21, NOT SMALLER. It previously read notStatableHere, on " ++
        "the ground that Mind.Index carries no order -- and that ground was wrong, " ++
        "because PRIORITY IS NOT ORDER: the claim is a dependency between Medium and " ++
        "Index, not a relation inside Index. The layer now ASSUMES what it had merely " ++
        "failed to state, and an assumption is a larger commitment than a gap. A reader " ++
        "who counts the promotion as progress has counted backwards. WHAT IS " ++
        "DISCHARGED is narrower: that the asymmetry lives in the structures rather " ++
        "than in the phrasing. MindModels.consciousnessIsNotTimed refutes the converse " ++
        "in a structure satisfying every axiom, and Mind.Index still carries no order, " ++
        "no metric and no direction." },
    { id := "GC-7"
      layer := "L3"
      summary := "what \"enough\" means in willfield modelling"
      status := .stipulatedNotDerived
      reason :=
        "USER-DECLARED: \"model another entities willfield enough to determine a " ++
        "linguistic bridge\". The threshold is folded into the opaque predicate " ++
        "Mind.normWillfieldModeled rather than derived from anything. A predicate that " ++
        "absorbs the word \"enough\" is doing the work the word was doing. Whether it " ++
        "is a degree, and whether it is the same for every pair, is not asked here." },
    { id := "GC-8"
      layer := "L3"
      summary := "a convergence criterion for will states"
      status := .stipulatedNotDerived
      reason :=
        "Mind.normConverges is opaque, and the mind class is stated in terms of it. " ++
        "L2's temporal chain supplies an ORDER on the three state components and not a " ++
        "LIMIT, so the word convergence is doing work no structure in this package " ++
        "does. The class is checkable without it -- MindModels carries convergence as " ++
        "data -- which is exactly why a reader can mistake an unanalysed word for a " ++
        "defined one." },
    { id := "GC-13a"
      layer := "L3"
      summary := "the third seam -- that a bridge is carried in a language at all"
      status := .assumedNotDerived
      reason :=
        "Mind.languageOf is an axiom, exactly as Mind.mediumOf is. It is PARTIAL BY " ++
        "TYPING, defined on a proof that two mediums are bridged, and that partiality " ++
        "IS the grounding claim: a language exists exactly where a bridge does. What a " ++
        "language IS is not asked here, and no alphabet, production rule, grammar, " ++
        "derivation relation or quotation appears anywhere in this translation -- those " ++
        "are grounded-hypercalculi's language calculus, CITED AND NOT REPRODUCED. " ++
        "MindModels.thoughtIsNotLinguistic refutes the cheap route that would have made " ++
        "the grounding free. A THIRD ASSUMED MAP IS NOT PROGRESS ON THE FIRST TWO. " ++
        "THE SEAM IS NOW SPENT ABOVE L3 AS WELL, which the audit found and this " ++
        "sentence records: Consent.dConsentHasALanguage reads off the language its " ++
        "bridge carries, so it is the first result OUTSIDE L3 to name an assumed map " ++
        "of L3. A consent gets a language for exactly the reason a bridge does and for " ++
        "no reason of its own, and a reader who takes d-consent-has-a-language as " ++
        "evidence that consent is linguistic has bought THIS obligation one layer " ++
        "down. The price is three results now, and none of them pays it." },
    { id := "GC-13b"
      layer := "L3"
      summary := "the fourth seam -- that every position of time has a bearer"
      status := .assumedNotDerived
      reason :=
        "Mind.bearerOf is an axiom and total on Mind.Index. It is what makes GC-6 " ++
        "stateable, and it is the whole cost of stating it. NO MAP RUNS THE OTHER WAY " ++
        "and MindModels.consciousnessIsNotTimed refutes the claim that one always " ++
        "exists, which is the direction the declaration denies. This layer now carries " ++
        "FOUR assumed maps -- THREE OF THEM SEAMS, kind-of being the exception -- and " ++
        "closes none of them; the count of what it assumes grew " ++
        "faster than the count of what it settles, which is the honest shape of a layer " ++
        "extended by declaration." },
    { id := "GC-13c"
      layer := "L3"
      summary := "what a projection is, and what an objectification is"
      status := .stipulatedNotDerived
      reason :=
        "USER-DECLARED: thought is \"an amorphous objectification of a projection of a " ++
        "reality one can construct with their mind\". That names TWO STEPS and this " ++
        "translation supplies NEITHER: there is no projection operator and no " ++
        "objectification operator anywhere in it. Mind.normProjects is one opaque " ++
        "predicate recording the relation the two steps end in. Splitting it would " ++
        "declare two opaque maps where the declaration gives content to neither, so the " ++
        "debt is recorded here instead. Mind.Thought carries no structure either -- " ++
        "nothing decomposes a thought, compares two, or counts them -- which is " ++
        "\"amorphous\" honoured rather than analysed." },
    { id := "mind-model-adequacy"
      layer := "L3"
      summary := "finite mind models are adequate to the intended reading"
      status := .notStatableHere
      reason :=
        "Whether four mediums carrying Boolean predicates are adequate to " ++
        "consciousness is not a claim about the structures, and it is the sharpest " ++
        "case of L0's model-adequacy obligation in the package: the temptation to read " ++
        "a carrier as a person is strongest where the layer is about minds. MindModels " ++
        "names no medium a person, a human, an animal or a machine, and the Python " ++
        "package's tests check that mechanically. TWO FURTHER EXCESSES are recorded " ++
        "rather than hidden, and neither is read by any statement in MindModels: Fin 3 " ++
        "carries an order that Mind.Index does not, and Fin 4 makes the four reality " ++
        "kinds distinct for free where Mind.axRealityKindsAreSeparate has to assume it. " ++
        "The second is why MindModels.theFourKindsAreDistinct is a theorem there and " ++
        "NOT a conjunct of IsMindModel -- a constraint no structure can fail is not " ++
        "being checked." },
    { id := "reflection-class-adequacy"
      layer := "L3"
      summary := "the three reflection axioms are stipulated by both encodings, not tested"
      status := .stipulatedNotDerived
      reason :=
        "L3Consciousness states axReflectionInThoughtClass, axReflectionInLanguageClass " ++
        "and axReflectionClass as axioms. MindModels and consciousness.py DEFINE the " ++
        "three predicates instead, so in every finite structure the three axioms hold " ++
        "by construction and no structure can fail them -- a constraint that cannot " ++
        "fail is not being checked. The model checking below therefore tests the four " ++
        "reflection derives and the four reflection non-derives, and tests NOTHING " ++
        "about whether the class definitions are the right ones. An alternative pair " ++
        "of limbs would be equally definable. Same status as GC-13c, and the same " ++
        "reason." },
    { id := "GC-14"
      layer := "L3"
      summary := "what a reflection is ABOUT"
      status := .notStatableHere
      reason :=
        "axReflectionInThoughtClass demands that the medium model ITSELF and that it " ++
        "think, and it CANNOT demand that the two coincide: no predicate anywhere in " ++
        "this translation relates a Thought to a subject matter. So " ++
        "nd-reflection-is-about-the-reflector is not refuted here -- it is not " ++
        "statable here, which is the treatment nd-good-from-immanence gets at L0. A " ++
        "reader who wants reflection to mean self-DIRECTED thought is asking for an " ++
        "aboutness relation this layer does not have, and supplying one would be " ++
        "asserting the claim rather than checking it." },
    { id := "reflection-axiom-independence"
      layer := "L3"
      summary := "the independence result covers eleven axioms and there are now fifteen"
      status := .notReproducedHere
      reason :=
        "theAxiomsAreIndependent exhibits eleven structures, each failing exactly one " ++
        "L3 axiom. FOUR OF THE FIFTEEN ARE NOT AMONG THEM: the three reflection " ++
        "axioms and axRealityKindsAreSeparate, which Fin 4 makes true for free. " ++
        "The three reflection axioms are not among them, because IsMindModel " ++
        "does not require them -- see reflection-class-adequacy. NOTHING HERE SHOWS " ++
        "THAT THE THREE ARE INDEPENDENT OF THE ELEVEN OR OF EACH OTHER, and the " ++
        "package should not be read as saying it does. What IS shown is that the two " ++
        "LIMBS of the reflection class are independent of each other in both " ++
        "directions, by thoughtReflectionIsNotLinguistic and " ++
        "languageReflectionIsNotThoughtful, and that they are jointly satisfiable." },
    { id := "GC-2"
      layer := "L4"
      summary := "what follows from a rescission"
      status := .notStatableHere
      reason :=
        "Consent.axRescissionIsNeverCovered puts rescission outside every provision's " ++
        "coverage, and Consent.dConsentCannotBeWaived is what that buys: no provision " ++
        "covers the capacity to withdraw it. WHAT HAPPENS NEXT IS NOT SAID AND CANNOT " ++
        "BE SAID HERE. The declaration is that consent is a provision given and " ++
        "rescinded AT WILL, and 'after a rescission' is a temporal claim -- but " ++
        "Mind.Index carries no order, no metric and no direction, so this translation " ++
        "cannot express that one state follows another. Supplying an order to state " ++
        "the criterion would be inventing the very structure L3 deliberately withheld. " ++
        "Rescission is therefore held OUTSIDE the provisions and never applied to " ++
        "one, which is the strongest form of the right this layer can state and the " ++
        "weakest form of the obligation it can discharge." },
    { id := "GC-5"
      layer := "L4"
      summary := "the fifth seam -- that a mind has an exploration space at all"
      status := .assumedNotDerived
      reason :=
        "Consent.spaceOf is assumed. L0, L1, L2 and L3 mention no space, so nothing " ++
        "below derives it. THE PACKAGE'S SEAMS NOW NUMBER FIVE ACROSS THREE LAYERS -- " ++
        "Seam.willOf, Mind.mediumOf, Mind.bearerOf, Mind.languageOf, Consent.spaceOf " ++
        "-- and not one has been discharged by the layer that added it or by any layer " ++
        "since. This one is the cheapest to overlook because the operations read as " ++
        "though they act on something already there: every operation in this layer " ++
        "has a direction ON A SPACE, and the space is handed over by an assumption " ++
        "with nothing under it. L4 closed no opaque predicate below it while adding " ++
        "sixteen of its own, which is the same shape L1 and L3 have and no better. " ++
        "(Fourteen until 2026-09-22, when Section V added two.)" },
    { id := "GC-6"
      layer := "L4"
      summary := "what enough information amounts to, now owed twice"
      status := .stipulatedNotDerived
      reason :=
        "Consent.normSufficient is opaque and absorbs the same word L3's " ++
        "Mind.normWillfieldModeled absorbs. THE DEBT GOT LARGER RATHER THAN BEING " ++
        "CARRIED UNCHANGED: L3's GC-7 was already open, and this layer now owes the " ++
        "same unanalysed account in a second place, for a different purpose, with no " ++
        "statement anywhere relating the two. A reader counting a second appearance as " ++
        "neutral has counted wrong. Consent.axMetaConsentIsInformed requires " ++
        "sufficiency without saying what it is, so meta-consent's whole distinguishing " ++
        "feature -- that it is the response one WOULD give given enough information -- " ++
        "rests on a predicate that supplies none of the content of the word." },
    { id := "GC-7"
      layer := "L4"
      summary := "a measure for goodness and badness"
      status := .notStatableHere
      reason :=
        "The declaration says MEASURABLE goodness and MEASURABLE badness. This layer " ++
        "supplies a LOCATION for the quantity and a SIGN, and no magnitude, no order " ++
        "on Space, and no comparison of any two things. Consent.Direction has two " ++
        "named constants, without distinctness, exhaustiveness or order axioms; " ++
        "Consent.directionOf is total and returns a Direction. THE KERNEL PRICES " ++
        "THE GAP EXACTLY: Consent.dGoodAndBadAreOperations " ++
        "reports NO LOGICAL AXIOM AT ALL, because goodness and badness get a direction " ++
        "on every space from the totality of directionOf and from nothing else. What " ++
        "is NOT statable here is the offsetting claim and its denial alike: with no " ++
        "arithmetic anywhere, neither nd-benefit-outweighs nor its negation can be " ++
        "written, so the file refuses the claim in prose and this translation records " ++
        "that it cannot be written at all. Supplying a magnitude to state the " ++
        "criterion would be inventing the measure the criterion asks for. THIS IS THE " ++
        "LARGEST GAP IN THE LAYER." },
    { id := "GC-8"
      layer := "L4"
      summary := "applicability of the third limit"
      status := .assumedNotDerived
      reason :=
        "Consent.axUltimateBadIsCessation states the third limit and " ++
        "Consent.dUltimateBadIsGroundFailure follows from it alone, with NO L0 AXIOM " ++
        "in its dependencies -- a reader who wants L0 to ENTAIL the third limit will " ++
        "not find it here. Consent.continuationOf is opaque and total, so the limit is " ++
        "FULLY STATED AND ENTIRELY UNAPPLIED: nothing in this translation decides it " ++
        "for any actual realm, and nothing here bears on whether any realm has ceased " ++
        "or ever could. The criterion asks about applicability and an axiom supplies a " ++
        "statement rather than an instance." },
    { id := "GC-13"
      layer := "L4"
      summary := "what confers standing -- the route is named and not opened"
      status := .openProblem
      reason :=
        "Consent.axStandingIsFromResponsibility says that whatever has standing over a " ++
        "system bears responsibility for it, and Consent.dStandingHasOneSource rests on " ++
        "that axiom alone. It is a NECESSARY CONDITION AND NOT A SUFFICIENT ONE: no " ++
        "axiom has Consent.normStanding in its conclusion, so which authorities have " ++
        "standing is said nowhere, and a structure in which nothing has standing over " ++
        "anything satisfies every axiom. TWO SUPPLIES ARE MISSING. " ++
        "Consent.normResponsible is opaque, so the route is only as determinate as the " ++
        "word 'responsibility'; identifying it with Consent.opResponsibility or with " ++
        "L0's answerability would need an assumed map that nothing relates to the " ++
        "others, which would be a sixth seam. And no sufficient condition for standing " ++
        "is given: being the authority of a system, bearing responsibility for it, and " ++
        "the agreement reached inside it are each refuted as one in Python; " ++
        "ConsentModels.lean also kernel-checks the responsibility converse. See " ++
        "consent-models-absent for the remaining coverage gap. A reader who takes the axiom as a " ++
        "licence has read its converse." },
    { id := "consent-models-absent"
      layer := "L4"
      summary := "L4 Lean finite coverage is partial (formerly absent)"
      status := .notReproducedHere
      reason :=
        "Stable ID retained for history: ConsentModels.lean now checks all thirteen " ++
        "L4 conditions in one finite structure over MindModels.canonical and proves " ++
        "responsibility does not imply standing while standing is nonvacuous. The " ++
        "other eighteen conclusive non-derives and eleven individual axiom " ++
        "independence witnesses remain Python-only. All thirteen axioms now " ++
        "have Python independence witnesses: named operation denotations are " ++
        "model data rather than fixed values. Standing and operations-distinct " ++
        "each have separate finite " ++
        "independence witnesses in Lean. The structures also do " ++
        "not carry a joint L0/L2 model. The old absence claim is superseded, not " ++
        "the remaining reproduction obligation." },
    { id := "l4-axiom-independence"
      layer := "L4"
      summary := "the thirteen L4 axioms are not proved independent in Lean"
      status := .notReproducedHere
      reason :=
        "An earlier thirteenth axiom was WRITTEN AND REMOVED on being measured: " ++
        "ax-meta-consent-infers-on-a-system was an instance of " ++
        "Consent.axEverySystemIsAuthored whose statement was letter-for-letter " ++
        "Consent.dMetaConsentHasAnAuthority's. That is one redundancy found by " ++
        "measurement, and it is not an independence proof for the thirteen now " ++
        "present, the thirteenth of which -- Consent.axStandingIsFromResponsibility, " ++
        "added with Section V on 2026-09-22 -- is a different axiom. " ++
        "ConsentModels.lean verifies one structure satisfying all thirteen, " ++
        "one changing only standing, and one identifying two named operations. " ++
        "Each latter structure satisfies the other twelve conditions over the " ++
        "carried L3/L1 base. Thus standing and operations-distinct are separately " ++
        "independent in this finite interpretation. Python keeps the seven " ++
        "role labels fixed but now carries their denotations as model data, " ++
        "so it reproduces the latter violation. The remaining eleven lack " ++
        "Lean single-axiom countermodels; " ++
        "each has a Python witness. They could contain another redundancy " ++
        "and nothing here would report it." },
    { id := "preprint"
      layer := "repository"
      summary := "no preprint exists for this repository"
      status := .openProblem
      reason :=
        "None exists, none is drafted, and nothing in this audit bears on one. " ++
        "Recorded so a reader can tell 'not yet' from 'not needed': GC-5, GC-6 and " ++
        "GC-13 are what a manuscript would have to be about, and all are open." },
    { id := "l2-architect-influence-unmeasured"
      layer := "L2"
      summary := "what counts as being influenced by another realm's existence"
      status := .notStatableHere
      reason :=
        "Section IV's norm-influenced-by is OPAQUE, and an opaque predicate has " ++
        "no threshold. The declaration says a secondary architect lacks independent " ++
        "discovery 'by the nature of their having been influenced', and that is " ++
        "carried as a relation with no account of what makes it hold or how much " ++
        "of it is required. The discriminator reads a carried fact and nothing " ++
        "more: a structure in which nothing is influenced satisfies every " ++
        "assertion, and one in which everything is influenced does too. The layer " ++
        "states the SHAPE of the distinction and not its metric. What would change " ++
        "this: a criterion for influence, which is a later layer's work." },
    { id := "l2-architect-species-undefined"
      layer := "L2"
      summary := "what an intelligent species is, and which realms belong to one"
      status := .notStatableHere
      reason :=
        "Section IV's Species is a BARE TYPE. The declaration quantifies 'within " ++
        "each intelligent species', and NO MEMBERSHIP RELATION EXISTS anywhere in " ++
        "the translation: there is no map from a realm to a species. The " ++
        "per-species uniqueness is therefore stated over the carrier rather than " ++
        "derived over a population. A reader who wants the population must add a " ++
        "membership relation, and that would be an addition, not a reading. " ++
        "Inventing structure here would be a theory of species rather than a " ++
        "formalization of the declaration, which does not say what a species is." },
    { id := "l2-architect-priority-claim"
      layer := "L2"
      summary := "the declaration's priority claim is not formalized and not adjudicated"
      status := .notStatableHere
      reason :=
        "The declaration ends 'to my knowledge Im the first on this planet to " ++
        "describe it all so comprehensively'. That is a PRIORITY CLAIM about " ++
        "history, and it is USER-STATED: Tyler states it, it is preserved exactly, " ++
        "and it is neither verified nor contradicted anywhere in this repository. " ++
        "It is NOT an axiom, and the reason is structural rather than diplomatic: " ++
        "there is no relation over discoverers, no ordering over dates, and no " ++
        "population of prior describers, so the claim has no sentence to occupy. " ++
        "NOTHING IN THE TRANSLATION DEPENDS ON IT. The hedge 'to my knowledge' is " ++
        "preserved rather than dropped, and dropping it would be strengthening a " ++
        "claim without stronger evidence." } ]

/-- Obligations carrying a given status. -/
def withStatus (s : Status) : List Obligation :=
  obligations.filter (fun o => o.status == s)

/-- Rendered as one line per obligation, for the audit to print and parse. -/
def report : String :=
  String.intercalate "\n"
    (obligations.map fun o =>
      "OBLIGATION\t" ++ o.id ++ "\t" ++ o.layer ++ "\t" ++ o.status.label ++ "\t" ++
        o.summary ++ "\t" ++ o.reason)

end OpenObligations
end Hyperethics
