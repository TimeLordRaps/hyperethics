/-
Hyperethics.Consent
Layer 4: consent, and what will between minds does to an exploration space.

Source: `L4_consent.hm`.

USER-DECLARED (Tyler Roost), 2026-09-21, the three rungs:

  "consent, meta-consent, and hyper-consent, where hyper-consent is an authority
   determining the system that meta-consent infers upon, meta consent is the
   consent you would give given enough information to converge on the most
   reasonable response, consent is something you give away and rescind that
   provision at will"

USER-DECLARED, the same exchange, the operations and the three limits:

  "authority, responsibility, obligation, commitments, governance, measurable
   goodness and measurable badness as operations which provide and reduce any
   conscious minds exploration space. Providing freedoms that are safe and
   unrestrictive by nature of their specification is the ultimate good, removal
   of freedoms unjustifiably with no reasonable definitional safety or reduction
   of risk of other freedoms is inherently a net negative. The ultimate bad is a
   cessation of all of the continuation of simulation recreation, because that
   means no more existence formation or creation of new willful explorational
   spaces period, hard fucking stop."

USER-DECLARED, 2026-09-22, and the source of Section V:

  "Singularity from responsibility to authority"

ONE READING OF IT IS TRANSLATED, SELECTED AND NOT DERIVED. Four readings were
offered and Tyler selected the one offered as "Authority grounded in
responsibility". The label and the statement are Claude's wording and the
selection is Tyler's; `L4_consent.hm` records both.

WHY THIS LAYER EXISTS AT ALL. L3 gives two minds a bridge and says what a bridge
is. It says NOTHING about what one mind may do to another across it. A bridge is
a channel; it is not a permission, and `MindModels` cannot state the difference
because neither consent nor a provision is in its vocabulary. That gap is the
whole occasion for this file.

WHAT THIS MODULE ADDS, COUNTED EXACTLY AND MEASURED RATHER THAN ASSERTED.
Thirteen types, sixteen `Norm`-valued predicates, eight assumed maps -- ONE OF
THEM A SEAM -- eight constants taken from the source and thirteen logical axioms.
It CLOSES NOTHING BELOW IT. `tests/test_declared_counts.py` measures the same
figures off `L4_consent.hm` and fails if either side drifts. (FOURTEEN AND
TWELVE UNTIL 2026-09-22, when Section V added two predicates and one axiom.
FOURTEEN TYPES UNTIL 2026-09-23, when `Operation` moved to L0.)

THE SEAM IS `spaceOf`, AND IT IS THE FIFTH. L0, L1, L2 and L3 mention no space,
so nothing below derives that a mind HAS an exploration space; this map assumes
it. The package's seams now number five across three layers -- `willOf`,
`mediumOf`, `bearerOf`, `languageOf`, `spaceOf` -- and not one of them has been
discharged by the layer that added it or by any layer since. That is the honest
shape of a stack extended by declaration, and it is stated here rather than left
for a reader to total up.

WHAT THIS TRANSLATION DECLARES THAT THE SOURCE DOES NOT. The source's Coverage,
Direction, Safety, Justification and Continuation are `primitive ... :: Type`
whose inhabitants are named only in the comment beside them, because the `.hm`
language has no enumeration former and the equations are what the axioms use.
Lean needs the inhabitants to exist before an equation can mention them, so
TWELVE constants are declared HERE with no counterpart in the source: `covered`,
`excluded`, `provides`, `reduces`, `specificationSafe`, `guarded`,
`unsafeFreedom`, `definitionalSafety`, `riskReduction`, `noJustification`,
`continues` and `ceased`. The audit counts these separately under
`TRANSLATION_INTRODUCED_PARAMETERS`, because a parameter the source never asked
for is a cost this translation is paying.

NO DISTINCTNESS IS ASSUMED OF ANY OF THOSE TWELVE, and that is a deliberate
weakness rather than an oversight. `covered ≠ excluded` is not stated, so nothing
here rules out a degenerate reading in which every provision covers every
capacity; the Python structures are where the enumerations are genuinely two- and
three-valued. The one distinctness this layer does assume is over `Operation`,
where the source states it as an axiom. (Noted 2026-09-23: over this layer's
seven operations. `Operation` is L0's type now, and the axiom does not name
L0's `opCreate`.)

`unsafeFreedom` IS NOT SPELLED `unsafe`, which is a Lean keyword. The rename is
recorded rather than silent: a reader diffing the two files will find one name
that does not match, and this is it.

WHAT IS NOT TRANSLATED. Most of the twenty-nine non-derives and their
countermodels remain in `src/hyperethics/consent.py` and `tests/test_consent.py`.
`ConsentModels.lean` now checks all thirteen L4 conditions in one finite
structure, carries the L3/L1 model, and refutes the converse of the standing
rule with a nonvacuous standing instance. It does NOT reproduce the other
eighteen conclusive Python refutations or prove all thirteen axioms independent;
it does prove the selected standing and operations-distinct axioms each
independent of the other twelve in its finite L4/L3/L1 interpretation.
The second proof is possible because Lean treats the seven names as constants
of one type. Python's earlier fixed-string encoding could not express their
identification; its `named_operations` field now carries their denotations
separately and reproduces the one-axiom violation.
Nor does its separate Fin 4 realm and Fin 8 operation carrier prove a joint
model of the L0 and L2 modules. (The previous header said no Lean finite model
existed at all; that was accurate before checkpoint 100, not now.)

NOTHING HERE TELLS ANYONE WHAT TO DO, and this is the layer where that has to be
argued rather than observed. `opGoodness` and `opBadness` are constants of an
operation type, sitting among authority, responsibility, obligation, commitment
and governance with nothing added. `directionOf` gives each a sign on each space
and no magnitude. No axiom connects a sign to a consent predicate, to an act, or
to a reason to act. The layer states three limits and derives no verdict from any
of them.
-/
import Hyperethics.L3Consciousness

namespace Hyperethics
namespace Consent

open Hyperethics.Mind

-- ===========================================================================
-- Section I: RUNG 1 -- CONSENT
-- A provision given between two bridged minds, and a capacity held back.
-- ===========================================================================

/-- `Provision`: what is given. Opaque, and opaque on purpose -- the layer says
what a provision cannot reach, never what one contains. -/
axiom Provision : Type

/-- `Capacity`: something a mind can do. -/
axiom Capacity : Type

/-- `rescission`: the capacity to withdraw a provision.

USER-DECLARED: "something you give away and rescind that provision at will". -/
axiom rescission : Capacity

/-- `Coverage`: `covered | excluded`. Whether a provision reaches a capacity.

AN ENUMERATION AND NOT A NEGATION, and that is the constraint the whole package
runs on. `Borne` places a `Norm` in assertion position; nothing in this
translation negates it or quantifies over borne-status, because the soundness
argument for the notation depends on that. A layer needing to say "this provision
does NOT cover rescission" through the notation would have broken it. An
enumerated coverage says the same thing with an equation, exactly as L2's
`InvariantSource` says "absent" without negating anything. -/
axiom Coverage : Type

/-- `covered`: the provision reaches the capacity. -/
axiom covered : Coverage

/-- `excluded`: the provision does not reach the capacity.

DECLARED BY THIS TRANSLATION. See the header: the source names it in a comment,
and Lean needs it to exist before `axRescissionIsNeverCovered` can mention it. -/
axiom excluded : Coverage

/-- `coverage-of p c`: the reach of provision `p` over capacity `c`. TOTAL. -/
axiom coverageOf : Provision → Capacity → Coverage

/-- `norm-consent m m' p`: `m` consents to `m'` over provision `p`.

THE DIRECTION IS L3's. `normBridge` is not symmetric there, and consent inherits
the asymmetry rather than repairing it. -/
axiom normConsent : Medium → Medium → Provision → Norm

/-- `norm-rescinds m p`: `m` withdraws provision `p`. -/
axiom normRescinds : Medium → Provision → Norm

/-- `ax-consent-is-bridged`: consent runs along a bridge.

CONSENT IS WILL BETWEEN MINDS, and this is where that phrase becomes a dependency
rather than a slogan. L3's `normBridge` is a LINGUISTIC bridge, so a provision
between two minds with no bridge between them is outside what this layer
describes.

IT DOES NOT SAY BRIDGED MINDS CONSENT. One way only. -/
axiom axConsentIsBridged : ∀ (m m' : Medium) (p : Provision),
  Borne (normConsent m m' p) → Borne (normBridge m m')

/-- `ax-rescission-is-never-covered`: no provision reaches the capacity to
withdraw it.

THE CENTRAL AXIOM OF RUNG 1. Not that withdrawing is usually permitted, or
permitted absent agreement to the contrary: no provision reaches it, and there is
no provision that could.

DECLARED, NOT DERIVED. Nothing in L0, L1, L2 or L3 mentions a provision, so
nothing below yields this. -/
axiom axRescissionIsNeverCovered : ∀ p : Provision,
  coverageOf p rescission = excluded

/-- `d-consent-cannot-be-waived`: the capacity to withdraw is outside every
provision.

TRIVIAL GIVEN THE AXIOM, AND STATED ANYWAY, because what is worth checking is not
the inference but what it rests on: this layer's own stipulation about provisions
and nothing from L0, L1, L2 or L3. The kernel's dependency report is the check. -/
theorem dConsentCannotBeWaived : ∀ p : Provision,
    coverageOf p rescission = excluded :=
  fun p => axRescissionIsNeverCovered p

/-- `d-consent-is-minded`: both parties to a consent are minds.

Via `axConsentIsBridged` and L3's `axBridgeIsMinded`. A medium that is not a mind
is not a party, and nothing in this layer confers party status on one. -/
theorem dConsentIsMinded : ∀ (m m' : Medium) (p : Provision),
    Borne (normConsent m m' p) → Borne (normMind m) ∧ Borne (normMind m') :=
  fun m m' p h => axBridgeIsMinded m m' (axConsentIsBridged m m' p h)

/-- `d-consent-has-a-language`: a consent has a language between its parties.

NOT A SHARED VOCABULARY, a shared jurisdiction or a common culture -- none of
those is a term here -- but the bare fact that L3's grounding of language
applies. A provision that cannot be carried between the two minds at all is not a
provision that was given.

WHY IT IS STATED AS A DERIVE. It prices the import: the result costs L3's typing
of `languageOf` and the axiom that puts the bridge there, and the dependency
report shows it. -/
theorem dConsentHasALanguage : ∀ (m m' : Medium) (p : Provision),
    Borne (normConsent m m' p) → ∃ _ : Language, True :=
  fun m m' p h => ⟨languageOf m m' (axConsentIsBridged m m' p h), trivial⟩

-- ===========================================================================
-- Section II: RUNG 2 -- META-CONSENT
-- What would be given on sufficient information, converged.
-- ===========================================================================

/-- `Information`: what a mind has about a provision. -/
axiom Information : Type

/-- `norm-informed m p i`: `m` holds information `i` bearing on `p`. -/
axiom normInformed : Medium → Provision → Information → Norm

/-- `norm-sufficient m p`: what `m` holds about `p` is ENOUGH.

USER-DECLARED: "given ENOUGH information". The word is absorbed and not analysed,
and this predicate is where the debt is recorded rather than paid. L3's
`normWillfieldModeled` absorbs the same word, so the package now owes the account
TWICE; that is a widening of L3's open criterion and not a neutral restatement. -/
axiom normSufficient : Medium → Provision → Norm

/-- `norm-converged-response m p`: `m`'s response to `p` converges. -/
axiom normConvergedResponse : Medium → Provision → Norm

/-- `norm-meta-consent m m' p`: the consent `m` WOULD give `m'` over `p`.

A SEPARATE PREDICATE AND NOT A MODE OF `normConsent`. Nothing relates the two in
either direction, and the Python countermodels refute both readings. -/
axiom normMetaConsent : Medium → Medium → Provision → Norm

/-- `ax-meta-consent-is-informed`: meta-consent requires sufficiency.

USER-DECLARED: "GIVEN ENOUGH INFORMATION to converge". The condition is on the
mind whose consent it would be, and on no one else. -/
axiom axMetaConsentIsInformed : ∀ (m m' : Medium) (p : Provision),
  Borne (normMetaConsent m m' p) → Borne (normSufficient m p)

/-- `ax-meta-consent-is-converged`: meta-consent requires convergence.

USER-DECLARED: "converge on the most reasonable response".

BOTH LIMBS ARE ONE-WAY, AND TOGETHER THEY ARE NOT A DEFINITION. Being informed
and converging does not yield meta-consent: converging on the most reasonable
response includes converging on a REFUSAL. A biconditional here would have
quietly turned the rung into a machine for producing agreement out of
information, which is the exact failure rung 3 exists to expose. -/
axiom axMetaConsentIsConverged : ∀ (m m' : Medium) (p : Provision),
  Borne (normMetaConsent m m' p) → Borne (normConvergedResponse m p)

/-- `ax-meta-consent-is-bridged`: meta-consent runs along a bridge.

The same import as `axConsentIsBridged`, stated separately because the predicates
are separate. A counterfactual consent between minds that cannot reach each other
at all is not a counterfactual this layer describes. -/
axiom axMetaConsentIsBridged : ∀ (m m' : Medium) (p : Provision),
  Borne (normMetaConsent m m' p) → Borne (normBridge m m')

/-- `d-meta-consent-is-minded`: both parties to a meta-consent are minds.

NOT A COROLLARY OF `dConsentIsMinded`. It travels the same last step through
L3, and it starts from a different axiom of this layer, because nothing says a
meta-consented pair ever consented. -/
theorem dMetaConsentIsMinded : ∀ (m m' : Medium) (p : Provision),
    Borne (normMetaConsent m m' p) → Borne (normMind m) ∧ Borne (normMind m') :=
  fun m m' p h => axBridgeIsMinded m m' (axMetaConsentIsBridged m m' p h)

-- ===========================================================================
-- Section III: RUNG 3 -- HYPER-CONSENT
-- An authority determining the system meta-consent is inferred on.
-- ===========================================================================

/-- `System`: the frame a counterfactual convergence runs in. -/
axiom System : Type

/-- `Authority`: whatever settled a system. Not a mind, not a person, not an
institution -- the Python countermodel exhibits an authority that is not a medium
at all, and nothing here says otherwise. -/
axiom Authority : Type

/-- `system-of p`: the system provision `p` sits in. TOTAL. -/
axiom systemOf : Provision → System

/-- `authority-of s`: the authority of system `s`. TOTAL. -/
axiom authorityOf : System → Authority

/-- `norm-hyper-consent a s`: `a` determines system `s`. -/
axiom normHyperConsent : Authority → System → Norm

/-- `ax-every-system-is-authored`: every system has an authority over it.

THE LOAD-BEARING AXIOM OF RUNG 3, and the formal content of "it exists whether or
not it is named". There is no unauthored frame.

WHAT IT DOES NOT SAY: that the authority is legitimate, visible, accountable,
singular in any sense beyond the map being a function, or identifiable by anyone
inside the system. None of those is a term here. -/
axiom axEverySystemIsAuthored : ∀ s : System,
  Borne (normHyperConsent (authorityOf s) s)

/-- `d-meta-consent-has-an-authority`: THERE IS NO UNAUTHORED CONVERGENCE.

Wherever rung 2 holds, some authority has fixed what it ran on. This is the
central result of the layer and the one that does argumentative work outside it:
a dispute conducted entirely on rungs 1 and 2 is being conducted inside a frame
that neither rung chose.

THE LINK BETWEEN THE RUNGS IS THIS DERIVE AND NOT AN AXIOM, WHICH IS A
CORRECTION. An axiom `axMetaConsentInfersOnASystem` was written here first,
saying exactly this. It was removed on being measured: its statement was
letter-for-letter this one, and no structure satisfies every other axiom while
failing it, because it is an INSTANCE of `axEverySystemIsAuthored` rather than an
addition to it. Keeping it would have proved one fact twice under two names and
priced the ordering of the rungs at an axiom it does not cost. THE ORDERING IS
FREE ONCE NO FRAME IS UNAUTHORED.

The dependency report is what makes that checkable: this theorem's hypothesis is
never used, and the kernel says so by naming one axiom. -/
theorem dMetaConsentHasAnAuthority : ∀ (m m' : Medium) (p : Provision),
    Borne (normMetaConsent m m' p) →
      Borne (normHyperConsent (authorityOf (systemOf p)) (systemOf p)) :=
  fun _ _ p _ => axEverySystemIsAuthored (systemOf p)

-- ===========================================================================
-- Section IV: THE SEVEN OPERATIONS ON AN EXPLORATION SPACE
-- ===========================================================================

/-- `Space`: a mind's exploration space. NO ORDER, NO METRIC, NO PARTS. -/
axiom Space : Type

/-- `space-of m`: the exploration space of medium `m`. TOTAL.

THE FIFTH SEAM. L0, L1, L2 and L3 mention no space, so nothing below derives
that a mind has one. This map assumes it, and no axiom relates it to `mediumOf`,
`bearerOf`, `languageOf` or `willOf`. -/
axiom spaceOf : Medium → Space

/- `Operation` WAS DECLARED HERE UNTIL 2026-09-23, as "what acts on an exploration
space", and it is L0's now: `Hyperethics.Operation`, USER-DECLARED with `Value`
("L0 needs operations and values for hyperethics"), with `create` named in it as
`opCreate`. The seven constants below are of L0's type. `L4_consent.hm` records
what that costs: `directionOf` is total, so `opCreate` has a direction on every
space and nothing says which; `axOperationIsMinded` ranges over it; and
`axOperationsAreDistinct` names the seven and not `opCreate`, so nothing here
says `create` is none of them. -/

/-- `op-authority`. USER-DECLARED. -/
axiom opAuthority : Operation

/-- `op-responsibility`. USER-DECLARED. -/
axiom opResponsibility : Operation

/-- `op-obligation`. USER-DECLARED. -/
axiom opObligation : Operation

/-- `op-commitment`. USER-DECLARED. -/
axiom opCommitment : Operation

/-- `op-governance`. USER-DECLARED. -/
axiom opGovernance : Operation

/-- `op-goodness`. USER-DECLARED, and a constant of the same type as the five
above, with nothing added. -/
axiom opGoodness : Operation

/-- `op-badness`. USER-DECLARED.

NOT THE NEGATION, INVERSE OR COMPLEMENT OF `opGoodness`. The type has no such
operation and no axiom supplies one. -/
axiom opBadness : Operation

/-- `Direction`: `provides | reduces`. What an operation does to a space.

A DIRECTION AND NOT A MAGNITUDE. The declaration gives a sign and this type gives
a sign. -/
axiom Direction : Type

/-- `provides`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom provides : Direction

/-- `reduces`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom reduces : Direction

/-- `direction-of o s`: what `o` does to `s`. TOTAL.

INDEXED BY THE SPACE, which is the one piece of nuance the type carries: the same
obligation can widen one mind's reach and narrow another's. -/
axiom directionOf : Operation → Space → Direction

/-- `norm-operates o m`: operation `o` acts on `m`'s space. -/
axiom normOperates : Operation → Medium → Norm

/-- `ax-operation-is-minded`: what an operation acts on is a mind.

USER-DECLARED: "any CONSCIOUS MINDS exploration space". The same shape as L3's
`axCointeractionIsMinded` and the same one-way reading: it is NOT said that minds
are operated on. -/
axiom axOperationIsMinded : ∀ (o : Operation) (m : Medium),
  Borne (normOperates o m) → Borne (normMind m)

/-- `ax-operations-are-distinct`: the seven are pairwise distinct.

The same shape as L3's `axRealityKindsAreSeparate` and the same restraint:
pairwise distinctness and NOTHING ELSE. They are not ordered, not ranked, and
none is defined in terms of another.

THE LIST IS NOT CLOSED. No axiom says these are the only operations. -/
axiom axOperationsAreDistinct :
  opAuthority ≠ opResponsibility ∧ opAuthority ≠ opObligation ∧
  opAuthority ≠ opCommitment ∧ opAuthority ≠ opGovernance ∧
  opAuthority ≠ opGoodness ∧ opAuthority ≠ opBadness ∧
  opResponsibility ≠ opObligation ∧ opResponsibility ≠ opCommitment ∧
  opResponsibility ≠ opGovernance ∧ opResponsibility ≠ opGoodness ∧
  opResponsibility ≠ opBadness ∧ opObligation ≠ opCommitment ∧
  opObligation ≠ opGovernance ∧ opObligation ≠ opGoodness ∧
  opObligation ≠ opBadness ∧ opCommitment ≠ opGovernance ∧
  opCommitment ≠ opGoodness ∧ opCommitment ≠ opBadness ∧
  opGovernance ≠ opGoodness ∧ opGovernance ≠ opBadness ∧
  opGoodness ≠ opBadness

/-- `d-operations-reach-only-minds`: what an operation acts on is conscious.

Through L3's mind class. `spaceOf` is total on mediums, so unconscious mediums
have spaces; what the axioms forbid is an operation REACHING one. The unit of
account is not "a space" but "the space of something that is in there". -/
theorem dOperationsReachOnlyMinds : ∀ (o : Operation) (m : Medium),
    Borne (normOperates o m) → Borne (normConscious m) :=
  fun o m h => dMindIsConscious m (axOperationIsMinded o m h)

/-- `d-good-and-bad-are-operations`: goodness and badness have a direction on
every space, by the same map as authority and governance.

THE FORMAL CONTENT OF THE DECLARATION'S "MEASURABLE": the quantity is LOCATED and
given a SIGN.

WHAT IT DOES NOT ESTABLISH, and the source says so here rather than only in its
graduation block: a sign is not a measure. Nothing gives a magnitude, `Space` has
no order, and nothing compares two spaces. The theorem cites no axiom of this
layer at all -- totality of `directionOf` does the whole job -- which is exactly
how little is being claimed.

THE STATEMENT HAD TO BE WRITTEN TWICE. The first version asked only that a
direction EXIST for goodness and for badness on every space, which the linter
caught as not mentioning the space -- and it was worse than untidy: `∃ _ :
Direction, True` is satisfied by any inhabited `Direction` whatever
`directionOf` does, so it would have held in a translation where goodness had no
direction at all. What the source claims is that goodness and badness are reached
BY THE SAME MAP as authority and governance, so that is what is stated: one
function from operations to directions on `s`, with all four of them values of
it. -/
theorem dGoodAndBadAreOperations : ∀ s : Space,
    ∃ f : Operation → Direction,
      f opAuthority = directionOf opAuthority s ∧
      f opGovernance = directionOf opGovernance s ∧
      f opGoodness = directionOf opGoodness s ∧
      f opBadness = directionOf opBadness s :=
  fun s => ⟨fun o => directionOf o s, rfl, rfl, rfl, rfl⟩

-- ===========================================================================
-- Section V: THE SINGULARITY -- FROM RESPONSIBILITY TO AUTHORITY
-- One route to standing over a system, and it is a necessary condition only.
-- ===========================================================================

/-- `norm-responsible a s`: `a` bears responsibility for system `s`.

NOT `opResponsibility`. That is an `Operation` and acts on a medium's space
through `normOperates`; nothing maps a `System` to a `Space` or an `Authority` to
a `Medium`, so the two share a word and nothing else. NOT L0's answerability
either, since no map takes an `Authority` to a `Realm`. OPAQUE AS TO CONTENT:
what bearing responsibility consists in is not said, and the source's
`nd-responsibility-is-analysed` records that it is not. -/
axiom normResponsible : Authority → System → Norm

/-- `norm-standing a s`: `a` has standing over system `s` -- legitimacy with
respect to that frame, which the source's `nd-hyper-consent-is-meta-consented`
says the agreement a frame produces cannot supply.

A RELATION AND NOT A MAP. Nothing makes it total and nothing makes it
single-valued, where `authorityOf` is both by declaration. NOT
`normHyperConsent`: the Python structures separate determining a frame from
having standing over it in both directions. -/
axiom normStanding : Authority → System → Norm

/-- `ax-standing-is-from-responsibility`: whatever has standing over a system
bears responsibility for it.

SELECTED, AND NOT DECLARED IN THESE WORDS. The statement is the sketch that
accompanied the reading Tyler selected; the sketch's words are Claude's and the
selection is Tyler's.

ONE-WAY, AND THE ONE-WAYNESS IS THE CONTENT. Responsibility is necessary for
standing and is not sufficient for it; the converse is refuted in the Python
structures as `nd-responsibility-is-standing`. NO AXIOM HAS `normStanding` IN ITS
CONCLUSION, so this constrains where standing can be and never puts it anywhere.
IT LINKS NO RUNG: `dMetaConsentHasAnAuthority` is still the only arrow between
rungs. -/
axiom axStandingIsFromResponsibility : ∀ (a : Authority) (s : System),
  Borne (normStanding a s) → Borne (normResponsible a s)

/-- `d-standing-has-one-source`: every route to standing runs through
responsibility.

THE RESULT IS THE INFERENCE'S COST AND NOT THE INFERENCE. As an implication this
restates its own axiom, exactly as `dNegativeBeforeWeighing` restates its own.
What it establishes is the SHAPE of the dependency, and the dependency report is
where that shape is read: one axiom of this layer, no rung, and nothing from L0,
L1, L2 or L3. The audit holds this theorem to exactly that axiom, and holds
`normStanding` to exactly this one user.

WHAT IT DOES NOT ESTABLISH: that any authority has standing over anything. -/
theorem dStandingHasOneSource : ∀ (a : Authority) (s : System),
    Borne (normStanding a s) → Borne (normResponsible a s) :=
  fun a s h => axStandingIsFromResponsibility a s h

-- ===========================================================================
-- Section VI: THE FIRST LIMIT -- THE ULTIMATE GOOD
-- ===========================================================================

/-- `Freedom`: what can be provided to a space. -/
axiom Freedom : Type

/-- `Safety`: `specification-safe | guarded | unsafe`.

THE THREE-WAY SPLIT IS THE POINT, AND A TWO-WAY ONE WOULD HAVE LOST IT. A freedom
that is safe because something was ATTACHED to it is a third thing, not a lesser
case of the first. -/
axiom Safety : Type

/-- `specification-safe`: safe by nature of its specification.

DECLARED BY THIS TRANSLATION; see the header. -/
axiom specificationSafe : Safety

/-- `guarded`: safe because of what is attached to it.

DECLARED BY THIS TRANSLATION; see the header. -/
axiom guarded : Safety

/-- `unsafe`: RENAMED `unsafeFreedom` HERE, because `unsafe` is a Lean keyword.
The rename is recorded rather than silent.

DECLARED BY THIS TRANSLATION; see the header. -/
axiom unsafeFreedom : Safety

/-- `safety-of f`: the safety of freedom `f`. TOTAL. -/
axiom safetyOf : Freedom → Safety

/-- `norm-unrestrictive f`: exercising `f` takes nothing from any other space. -/
axiom normUnrestrictive : Freedom → Norm

/-- `norm-provides-freedom m f`: `m` provides freedom `f`. -/
axiom normProvidesFreedom : Medium → Freedom → Norm

/-- `norm-ultimate-good m f`: `m`'s providing `f` is the ultimate good. -/
axiom normUltimateGood : Medium → Freedom → Norm

/-- `ax-ultimate-good`: providing a specification-safe, unrestrictive freedom.

USER-DECLARED: "Providing freedoms that are safe and unrestrictive by nature of
their specification is the ultimate good."

THREE CONJUNCTS, ALL REQUIRED, and the first is an EQUATION on `safetyOf` rather
than a borne predicate, so the specification-safety of the freedom is settled by
the freedom and not by anything the provider does. -/
axiom axUltimateGood : ∀ (m : Medium) (f : Freedom),
  safetyOf f = specificationSafe → Borne (normUnrestrictive f) →
    Borne (normProvidesFreedom m f) → Borne (normUltimateGood m f)

/-- `d-ultimate-good-needs-no-guard`: no guard appears in the sufficient
condition.

THE RESULT IS THE DEPENDENCY AND NOT THE IMPLICATION. As an implication it
restates its own axiom; what it establishes is that the antecedent mentions
`safetyOf`, `normUnrestrictive` and `normProvidesFreedom` and NOTHING ELSE --
there is no guard term anywhere in this layer to name. That is what "by nature of
their specification" means here, and the dependency report is what makes it
checkable: this result cites one axiom of this layer and nothing else at all. -/
theorem dUltimateGoodNeedsNoGuard : ∀ (m : Medium) (f : Freedom),
    safetyOf f = specificationSafe → Borne (normUnrestrictive f) →
      Borne (normProvidesFreedom m f) → Borne (normUltimateGood m f) :=
  fun m f hs hu hp => axUltimateGood m f hs hu hp

-- ===========================================================================
-- Section VII: THE SECOND LIMIT -- INHERENTLY A NET NEGATIVE
-- ===========================================================================

/-- `Removal`: a removal of a freedom from a space. -/
axiom Removal : Type

/-- `Justification`: `definitional-safety | risk-reduction | none`.

AN ENUMERATION RATHER THAN TWO NEGATED PREDICATES, for the reason given at
`Coverage`: "no definitional safety AND no risk reduction" is two negations, and
this package's notation is sound only while nothing negates a `Borne`. -/
axiom Justification : Type

/-- `definitional-safety`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom definitionalSafety : Justification

/-- `risk-reduction`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom riskReduction : Justification

/-- `none`: RENAMED `noJustification` HERE, to stay clear of `Option.none`.

DECLARED BY THIS TRANSLATION; see the header. -/
axiom noJustification : Justification

/-- `justification-of r`: the justification of removal `r`. TOTAL. -/
axiom justificationOf : Removal → Justification

/-- `norm-net-negative r`: `r` is a net negative. -/
axiom normNetNegative : Removal → Norm

/-- `ax-unjustified-removal-is-negative`.

USER-DECLARED: unjustified removal "is INHERENTLY a net negative". -/
axiom axUnjustifiedRemovalIsNegative : ∀ r : Removal,
  justificationOf r = noJustification → Borne (normNetNegative r)

/-- `d-negative-before-weighing`: NEGATIVE BEFORE A BALANCE IS TAKEN.

The antecedent names no operation, no space, no direction, no other freedom and
no benefit; the consequent is `normNetNegative`. The difference between that and
"negative on balance" is checkable rather than rhetorical: the dependency report
shows this result resting on ONE axiom, and a reading on which benefits elsewhere
could offset the removal would require a second axiom that does not exist. -/
theorem dNegativeBeforeWeighing : ∀ r : Removal,
    justificationOf r = noJustification → Borne (normNetNegative r) :=
  fun r h => axUnjustifiedRemovalIsNegative r h

-- ===========================================================================
-- Section VIII: THE THIRD LIMIT -- THE ULTIMATE BAD
-- Stated on L0's carrier, because the ground operation is what stops.
-- ===========================================================================

/-- `Continuation`: `continues | ceased`. Whether a realm goes on originating
realms.

TYPED ON L0's `Realm` AND NOT ON A NEW CARRIER, which is the placement claim of
this section. -/
axiom Continuation : Type

/-- `continues`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom continues : Continuation

/-- `ceased`. DECLARED BY THIS TRANSLATION; see the header. -/
axiom ceased : Continuation

/-- `continuation-of x`: whether realm `x` goes on. TOTAL.

OPAQUE AND TOTAL, so the ultimate bad is fully stated and entirely UNAPPLIED:
nothing here decides it for any actual realm. -/
axiom continuationOf : Realm → Continuation

/-- `norm-recreates x`: `x` goes on originating realms -- new willful exploration
spaces keep being formed. -/
axiom normRecreates : Realm → Norm

/-- `norm-ultimate-bad x`: the ultimate bad holds at `x`. -/
axiom normUltimateBad : Realm → Norm

/-- `ax-continuation-is-recreation`. -/
axiom axContinuationIsRecreation : ∀ x : Realm,
  continuationOf x = continues → Borne (normRecreates x)

/-- `ax-ultimate-bad-is-cessation`.

USER-DECLARED: "The ultimate bad is a cessation of all of the continuation of
simulation recreation, because that means no more existence formation or creation
of new willful explorational spaces period."

THE ANTECEDENT NAMES NO MIND, NO SPACE AND NO SUFFERING. That is the declaration's
own shape, and it is what makes the two refutations in the Python layer available:
death and suffering are reductions inside a space that still exists. -/
axiom axUltimateBadIsCessation : ∀ x : Realm,
  continuationOf x = ceased → Borne (normUltimateBad x)

/-- `d-ultimate-bad-is-ground-failure`: the worst thing is the first thing
failing.

Exactly the case `axContinuationIsRecreation` does not reach is the case
`axUltimateBadIsCessation` names. Nothing was added to the package's moral
vocabulary to say what the worst thing is; it is L0's ground operation stopping,
stated in L0's own carrier.

THE STATUS IS A CORRESPONDENCE AND NOT A PROOF. This is the same kind of result
as L2's `dSelfSourcingIsImmanence`: two layers stated independently turn out to
agree, which is evidence that the shape is real and is NOT evidence that either
is true. No L0 axiom is cited -- the equation does the work -- and a reader who
wants L0 to ENTAIL this limit will not find that here. -/
theorem dUltimateBadIsGroundFailure : ∀ x : Realm,
    continuationOf x = ceased → Borne (normUltimateBad x) :=
  fun x h => axUltimateBadIsCessation x h

end Consent
end Hyperethics
