"""Proof audit for the hyperethics Lean 4 translation.

Run from this directory:

    python -u audit.py

The audit builds the translation, asks the kernel what each result actually
depends on, and checks those dependencies against what `L0_creation.hm` and
`L2_will.hm` claim. It then prints the open obligations the translation carries.

WHAT AN EXIT ZERO DOES AND DOES NOT MEAN
----------------------------------------
Exit zero means: the translation compiled, no admitted proof was found, every
derive depends on exactly the axioms the source attributes to it, every finite
result depends on no hyperethics axiom, and the seam is unused -- and, since
2026-09-23, the fifth L0 axiom is used by exactly one derive,
`dArchetypeCreatesCreate`. (Until Tyler corrected that axiom later the same day,
it was used by nothing, and this said so.)

It does NOT mean the theory's logical axioms are consistent, that they are
true, that the translation is faithful to the source, or that hyperethics is a
correct moral theory. It does not discharge GC-5 or GC-6, and nothing here
bears on either.
A proof assistant checks that conclusions follow from assumptions. Whether these
assumptions should be made is not a question it can be asked.

Exit meanings:

  0   the audited checks passed and no admitted proof was found
  1   a build, tool, dependency, or inventory check failed
  2   admitted theorem proofs remain (`sorry`, `admit`, or `native_decide`)
  124 a subprocess exceeded its time bound
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# --------------------------------------------------------------------------
# What the source says each derive rests on.
#
# This table is the audit's whole point. `L0_creation.hm` states, in prose, which
# axioms each derive uses and that the operant needs two of them with neither
# alone sufficing. The kernel's dependency report is checked against this table,
# so a translation that quietly leaned on an extra axiom would fail here rather
# than read plausibly.
# --------------------------------------------------------------------------

EXPECTED_DERIVE_AXIOMS = {
    # d-self-contained, step 3: the archetype reaches itself. The self axiom
    # alone; immanence cannot place the archetype inside itself.
    "Hyperethics.orbitFirst": {"Hyperethics.axArchetypeSelf"},
    # d-self-contained, step 1: every later orbit member is created. Immanence
    # alone.
    "Hyperethics.orbitAfterFirst": {"Hyperethics.axImmanence"},
    # THE OPERANT. Both, and the two lines above are why neither alone suffices.
    "Hyperethics.dSelfContained": {
        "Hyperethics.axImmanence",
        "Hyperethics.axArchetypeSelf",
    },
    "Hyperethics.dNoExterior": {"Hyperethics.axImmanence"},
    "Hyperethics.dAuthorshipExposure": {
        "Hyperethics.axImmanence",
        "Hyperethics.axReturn",
    },
    "Hyperethics.dTwoBearers": {"Hyperethics.axOther"},
    "Hyperethics.archetypeIsArchetypal": {"Hyperethics.axImmanence"},
    # d-archetype-creates-create, 2026-09-23. The fifth axiom ALONE: none of the
    # four creation axioms, because the archetype creating `create` is not a
    # claim about realms. OperationModels.theFourDoNotGiveTheDerive is the finite
    # half of this line.
    "Hyperethics.dArchetypeCreatesCreate": {
        "Hyperethics.axArchetypeCreatesOperationsAndValues",
    },
    # L1. The COMBINATIONS are the layer's content. Only the last line names
    # axTomViaLanguage, which is d-entity-via-tom-is-linguistic stated as a fact
    # about dependencies: a reader who rejects the language assumption loses
    # exactly one result and keeps three.
    "Hyperethics.Entity.dEntityDecides": {"Hyperethics.Entity.axEntityClass"},
    "Hyperethics.Entity.dEntitySubjectifiable": {"Hyperethics.Entity.axEntityClass"},
    "Hyperethics.Entity.dTomDeciderIsEntity": {
        "Hyperethics.Entity.axEntityClass",
        "Hyperethics.Entity.axSubjectifyViaTom",
    },
    "Hyperethics.Entity.dEntityViaTomIsLinguistic": {
        "Hyperethics.Entity.axEntityClass",
        "Hyperethics.Entity.axSubjectifyViaTom",
        "Hyperethics.Entity.axTomViaLanguage",
    },
    # The second declaration. The crossing into L2 costs the coextension and the
    # representation map, and costs NEITHER language assumption nor the ToM
    # route: membership is what earns a representation, by whatever route
    # membership was reached.
    "Hyperethics.Entity.dWillRepresentableDecides": {
        "Hyperethics.Entity.axEntityClass",
        "Hyperethics.Entity.axEntityIsWillRepresentable",
    },
    "Hyperethics.Entity.dWillRepresentableIsSubjectifiable": {
        "Hyperethics.Entity.axEntityClass",
        "Hyperethics.Entity.axEntityIsWillRepresentable",
    },
    "Hyperethics.Entity.dEntityHasAWillRepresentation": {
        "Hyperethics.Entity.axEntityIsWillRepresentable",
    },
    "Hyperethics.Entity.dTomDeciderHasAWillRepresentation": {
        "Hyperethics.Entity.axEntityClass",
        "Hyperethics.Entity.axSubjectifyViaTom",
        "Hyperethics.Entity.axEntityIsWillRepresentable",
    },
    # L3. Two of these reach DOWN THROUGH L1, and that is the whole payoff of the
    # 2026-09-21 renumbering: under the old ordering the entity class sat above
    # the will layer and nothing consumed it. The two lines that name
    # Entity.axEntityClass and Entity.axEntityIsWillRepresentable are the layering
    # reported by the kernel rather than asserted in a docstring.
    "Hyperethics.Mind.dMindIsConscious": {"Hyperethics.Mind.axMindClass"},
    "Hyperethics.Mind.dMindConverges": {"Hyperethics.Mind.axMindClass"},
    "Hyperethics.Mind.dCointeractorIsAMind": {
        "Hyperethics.Mind.axCointeractionIsMinded",
    },
    "Hyperethics.Mind.dCointeractedEntityIsAnEntity": {
        "Hyperethics.Mind.axEntityCointeractionIsWillful",
    },
    "Hyperethics.Mind.dCointeractedEntityDecides": {
        "Hyperethics.Mind.axEntityCointeractionIsWillful",
        "Hyperethics.Entity.axEntityClass",
    },
    "Hyperethics.Mind.dCointeractedEntityIsWillRepresentable": {
        "Hyperethics.Mind.axEntityCointeractionIsWillful",
        "Hyperethics.Entity.axEntityIsWillRepresentable",
    },
    "Hyperethics.Mind.dBridgedIsAMind": {"Hyperethics.Mind.axBridgeIsMinded"},
    "Hyperethics.Mind.dWillfieldModelingBridges": {
        "Hyperethics.Mind.axBridgeViaWillfield",
    },
    # The one result that costs BOTH bridge axioms. It is what says willfield
    # modelling REACHES minds rather than manufacturing them, and it is why the
    # seam could not have been named mindOf.
    "Hyperethics.Mind.dWillfieldModeledEntityHasAMindedMedium": {
        "Hyperethics.Mind.axBridgeViaWillfield",
        "Hyperethics.Mind.axBridgeIsMinded",
    },
    "Hyperethics.Mind.dPointwiseBridgeIsABridge": {
        "Hyperethics.Mind.axBridgeAtRefines",
    },
    # The second L3 declaration, 2026-09-21. The time clause costs ONE axiom and
    # buys two results; the thought chain costs three and buys four.
    "Hyperethics.Mind.dTimeIsConsciousBorne": {
        "Hyperethics.Mind.axConsciousnessPrecedesTime",
    },
    # The one place the time axiom does work at a bridge. It costs the time
    # axiom ALONE and not axBridgeAtRefines, because the position is conscious
    # whether or not the bridge that lands there refines to one.
    "Hyperethics.Mind.dPointwiseBridgeHasAConsciousBearer": {
        "Hyperethics.Mind.axConsciousnessPrecedesTime",
    },
    "Hyperethics.Mind.dThinkerIsAMind": {
        "Hyperethics.Mind.axConstructionIsMinded",
    },
    "Hyperethics.Mind.dThoughtHasAConstructor": {
        "Hyperethics.Mind.axThoughtClass",
    },
    # THE LONGEST CHAIN IN THE LAYER, and the reason thought sits at L3 rather
    # than in a layer of its own: three axioms, reported by the kernel.
    "Hyperethics.Mind.dThoughtEntailsConsciousness": {
        "Hyperethics.Mind.axThoughtClass",
        "Hyperethics.Mind.axConstructionIsMinded",
        "Hyperethics.Mind.axMindClass",
    },
    "Hyperethics.Mind.dThoughtIsAreal": {
        "Hyperethics.Mind.axThoughtIsAreal",
    },
    # The third L3 result that reaches DOWN into L1 -- not through an L1 axiom
    # but onto an L1 PREDICATE, normLinguistic, which is why this line names
    # only an L3 axiom while the claim lands one layer down.
    "Hyperethics.Mind.dWillfieldModeledEntityIsLinguistic": {
        "Hyperethics.Mind.axLanguageReachesTheEntity",
    },
    # IMMEDIATE FROM THE TYPING, and the EMPTY SET is what says so: the kernel
    # reports the assumed map languageOf and NO LOGICAL AXIOM AT ALL. A language
    # exists exactly where a bridge does because of how languageOf is typed, not
    # because anything was assumed about languages. The seam check below is what
    # prices the map; this line prices the theory, and the theory pays nothing.
    "Hyperethics.Mind.dBridgeHasALanguage": set(),
    # SECTION IV-B, the third declaration. Each reflection derive unfolds its
    # class axiom and then reaches ONE existing axiom -- which is the check that
    # "nothing new is primitive" was a real claim and not a slogan: if either
    # limb had needed a new assumption to reach mindhood, it would appear here.
    "Hyperethics.Mind.dReflectionInThoughtIsMinded": {
        "Hyperethics.Mind.axReflectionInThoughtClass",
        "Hyperethics.Mind.axConstructionIsMinded",
    },
    "Hyperethics.Mind.dReflectionInLanguageIsMinded": {
        "Hyperethics.Mind.axReflectionInLanguageClass",
        "Hyperethics.Mind.axBridgeIsMinded",
    },
    # THE ONLY RESULT THAT PRICES ALL THREE REFLECTION AXIOMS AT ONCE, and the
    # only consequence the disjunction has on its own: reflection is minded
    # whichever way it arrives, which costs both limbs and the class that joins
    # them.
    "Hyperethics.Mind.dReflectionIsMinded": {
        "Hyperethics.Mind.axReflectionClass",
        "Hyperethics.Mind.axReflectionInThoughtClass",
        "Hyperethics.Mind.axReflectionInLanguageClass",
        "Hyperethics.Mind.axConstructionIsMinded",
        "Hyperethics.Mind.axBridgeIsMinded",
    },
    "Hyperethics.Mind.dReflectionInThoughtIsAreal": {
        "Hyperethics.Mind.axReflectionInThoughtClass",
        "Hyperethics.Mind.axThoughtIsAreal",
    },
    # NOT AS FREE AS dBridgeHasALanguage, AND THE AUDIT IS WHAT SAID SO. The
    # language still comes from the typing of languageOf and from nothing
    # assumed about languages -- but reaching the bridge from the REFLECTION
    # hypothesis costs the class axiom, where dBridgeHasALanguage is handed the
    # bridge already. An empty set was written here first and the dependency
    # check rejected it. That is the check working: one axiom is the difference
    # between "a bridge carries a language" and "reflecting in language carries
    # one", and the difference was not visible by reading the statement.
    "Hyperethics.Mind.dReflectionInLanguageHasALanguage": {
        "Hyperethics.Mind.axReflectionInLanguageClass",
    },
    # L4. THE INTERESTING COLUMN IS THE SECOND ONE: four of the ten reach down
    # into L3, and they reach it through two DIFFERENT axioms of this layer,
    # which is what keeps the two rungs from collapsing into one.
    "Hyperethics.Consent.dConsentCannotBeWaived": {
        "Hyperethics.Consent.axRescissionIsNeverCovered",
    },
    "Hyperethics.Consent.dConsentIsMinded": {
        "Hyperethics.Consent.axConsentIsBridged",
        "Hyperethics.Mind.axBridgeIsMinded",
    },
    # NOT dConsentIsMinded's dependency set with a name changed. The last step
    # is shared; the first is a different axiom of this layer, because nothing
    # says a meta-consented pair ever consented.
    "Hyperethics.Consent.dMetaConsentIsMinded": {
        "Hyperethics.Consent.axMetaConsentIsBridged",
        "Hyperethics.Mind.axBridgeIsMinded",
    },
    # The language comes from the TYPING of Mind.languageOf and from nothing
    # assumed about languages, exactly as dBridgeHasALanguage. One axiom of this
    # layer is what puts the bridge there.
    "Hyperethics.Consent.dConsentHasALanguage": {
        "Hyperethics.Consent.axConsentIsBridged",
    },
    # THE CENTRAL RESULT, AND THE CHEAPEST ONE IN THE LAYER. One axiom, and the
    # hypothesis is never used -- the ordering of the rungs is free once no
    # frame is unauthored. An axiom saying this directly was written and removed
    # on being measured; see the theorem's docstring.
    "Hyperethics.Consent.dMetaConsentHasAnAuthority": {
        "Hyperethics.Consent.axEverySystemIsAuthored",
    },
    "Hyperethics.Consent.dOperationsReachOnlyMinds": {
        "Hyperethics.Consent.axOperationIsMinded",
        "Hyperethics.Mind.axMindClass",
    },
    # THE EMPTY SET IS THE POINT AND IT IS NOT A PLACEHOLDER. Goodness and
    # badness get a direction on every space by the totality of directionOf and
    # by nothing else, so no axiom of this layer is cited -- which is exactly
    # how little "measurable" has been answered by.
    "Hyperethics.Consent.dGoodAndBadAreOperations": set(),
    "Hyperethics.Consent.dUltimateGoodNeedsNoGuard": {
        "Hyperethics.Consent.axUltimateGood",
    },
    "Hyperethics.Consent.dNegativeBeforeWeighing": {
        "Hyperethics.Consent.axUnjustifiedRemovalIsNegative",
    },
    # NO L0 AXIOM. The equation does the work, and a reader who wants L0 to
    # ENTAIL the third limit will not find it here.
    "Hyperethics.Consent.dUltimateBadIsGroundFailure": {
        "Hyperethics.Consent.axUltimateBadIsCessation",
    },
    # Section V, 2026-09-22. ONE AXIOM AND NOTHING ELSE IS THE SINGULARITY: not
    # axEverySystemIsAuthored, not a rung, and nothing below L4. A second axiom
    # in this set would be a second route to standing.
    "Hyperethics.Consent.dStandingHasOneSource": {
        "Hyperethics.Consent.axStandingIsFromResponsibility",
    },
}

# Uninterpreted parameters, split by whether the source declares them.
SOURCE_BACKED_PARAMETERS = {
    "Realm",  # primitive Realm :: Type
    "Norm",  # primitive Norm :: Type
    "archetype",  # primitive archetype :: Realm
    "create",  # primitive create :: Realm -> Realm
    "normOther",  # opaque norm-other
    "normInhabits",  # opaque norm-inhabits
    "normReturns",  # opaque norm-returns
    # L0, 2026-09-23, USER-DECLARED: "L0 needs operations and values for
    # hyperethics". Two types, one constant, two opaques, and no assumed map:
    # nothing takes an Operation to a map on realms. The two opaques were
    # normHolds and normCreates until Tyler corrected the fifth axiom later the
    # same day; both went with the first reading.
    "Operation",  # primitive Operation :: Type (L0; L4 declared it until then)
    "Value",  # primitive Value :: Type      (L0)
    "opCreate",  # constant op-create           (L0)
    "normCreatesOperation",  # opaque norm-creates-operation (L0)
    "normCreatesValue",  # opaque norm-creates-value     (L0)
    "Will",  # primitive Will :: Type  (L2, the seam's target)
    "willOf",  # opaque will-of         (L2, the seam)
    "normDecides",  # opaque norm-decides            (L1)
    "normSubjectifiable",  # opaque norm-subjectifiable     (L1)
    "normTomRepresentable",  # opaque norm-tom-representable  (L1)
    "normLinguistic",  # opaque norm-linguistic         (L1)
    "normEntity",  # opaque norm-entity             (L1)
    "normWillRepresentable",  # opaque norm-will-representable (L1)
    "willRepresentationOf",  # opaque will-representation-of  (L1, partial)
    "Medium",  # primitive Medium :: Type       (L3)
    "Index",  # primitive Index :: Type        (L3)
    "normConscious",  # opaque norm-conscious          (L3)
    "normConverges",  # opaque norm-converges          (L3)
    "normMind",  # opaque norm-mind               (L3)
    "mediumOf",  # opaque medium-of               (L3, THE SECOND SEAM)
    "normCointeracts",  # opaque norm-cointeracts        (L3)
    "normCointeractsEntity",  # opaque norm-cointeracts-entity (L3)
    "normModels",  # opaque norm-models             (L3)
    "normWillfieldModeled",  # opaque norm-willfield-modeled  (L3)
    "normBridge",  # opaque norm-bridge             (L3)
    "normBridgeAt",  # opaque norm-bridge-at          (L3)
    "bearerOf",  # opaque bearer-of               (L3, THE FOURTH SEAM)
    "Reality",  # primitive Reality :: Type      (L3)
    "RealityKind",  # primitive RealityKind :: Type  (L3)
    "Thought",  # primitive Thought :: Type      (L3)
    "Language",  # primitive Language :: Type     (L3)
    "areality",  # constant areality              (L3)
    "surreality",  # constant surreality            (L3)
    "preality",  # constant preality              (L3)
    "baseReality",  # constant base-reality          (L3)
    "normConstructs",  # opaque norm-constructs         (L3)
    "normProjects",  # opaque norm-projects           (L3)
    "kindOf",  # opaque kind-of                 (L3)
    "languageOf",  # opaque language-of             (L3, THE THIRD SEAM)
    # The third declaration, 2026-09-21. Three opaques, no new type and no new
    # assumed map: both limbs are stated in vocabulary the layer already had.
    "normReflectsInThought",  # opaque norm-reflects-in-thought (L3)
    "normReflectsInLanguage",  # opaque norm-reflects-in-language (L3)
    "normReflects",  # opaque norm-reflects            (L3)
    "Provision",  # primitive Provision :: Type    (L4)
    "Capacity",  # primitive Capacity :: Type     (L4)
    "Coverage",  # primitive Coverage :: Type     (L4)
    "Information",  # primitive Information :: Type  (L4)
    "System",  # primitive System :: Type       (L4)
    "Authority",  # primitive Authority :: Type    (L4)
    "Space",  # primitive Space :: Type        (L4)
    # Operation was here, as L4's, until 2026-09-23. It is L0's now, above, and
    # the seven constants below are of L0's type.
    "Direction",  # primitive Direction :: Type    (L4)
    "Freedom",  # primitive Freedom :: Type      (L4)
    "Safety",  # primitive Safety :: Type       (L4)
    "Removal",  # primitive Removal :: Type      (L4)
    "Justification",  # primitive Justification :: Type (L4)
    "Continuation",  # primitive Continuation :: Type (L4)
    "rescission",  # constant rescission            (L4)
    "opAuthority",  # constant op-authority          (L4)
    "opResponsibility",  # constant op-responsibility     (L4)
    "opObligation",  # constant op-obligation         (L4)
    "opCommitment",  # constant op-commitment         (L4)
    "opGovernance",  # constant op-governance         (L4)
    "opGoodness",  # constant op-goodness           (L4)
    "opBadness",  # constant op-badness            (L4)
    "coverageOf",  # opaque coverage-of             (L4)
    "normConsent",  # opaque norm-consent            (L4)
    "normRescinds",  # opaque norm-rescinds           (L4)
    "normInformed",  # opaque norm-informed           (L4)
    "normSufficient",  # opaque norm-sufficient         (L4)
    "normConvergedResponse",  # opaque norm-converged-response (L4)
    "normMetaConsent",  # opaque norm-meta-consent       (L4)
    "systemOf",  # opaque system-of               (L4)
    "authorityOf",  # opaque authority-of            (L4)
    "normHyperConsent",  # opaque norm-hyper-consent      (L4)
    "spaceOf",  # opaque space-of                (L4, THE FIFTH SEAM)
    "directionOf",  # opaque direction-of            (L4)
    "normOperates",  # opaque norm-operates           (L4)
    "safetyOf",  # opaque safety-of               (L4)
    "normUnrestrictive",  # opaque norm-unrestrictive      (L4)
    "normProvidesFreedom",  # opaque norm-provides-freedom   (L4)
    "normUltimateGood",  # opaque norm-ultimate-good      (L4)
    "justificationOf",  # opaque justification-of        (L4)
    "normNetNegative",  # opaque norm-net-negative       (L4)
    "continuationOf",  # opaque continuation-of         (L4)
    "normRecreates",  # opaque norm-recreates          (L4)
    "normUltimateBad",  # opaque norm-ultimate-bad       (L4)
    # Section V, 2026-09-22. Two opaques, no new type and no new assumed map.
    "normResponsible",  # opaque norm-responsible        (L4)
    "normStanding",  # opaque norm-standing           (L4)
}

# Declared by this translation, with no counterpart in the .hm sources. Counted
# separately because a parameter the source never asked for is a cost the
# translation is paying, and absorbing it into the total would hide it.
TRANSLATION_INTRODUCED_PARAMETERS = {
    "Borne",  # the source names BORNE/UNBORNE in prose and declares no predicate
    # L4's five enumerated types. The source declares each as `primitive :: Type`
    # and names its inhabitants only in the comment beside it, because the .hm
    # language has no enumeration former -- but the axioms are EQUATIONS on those
    # inhabitants, and Lean needs them to exist before an equation can mention
    # one. NO DISTINCTNESS IS ASSUMED OF ANY OF THEM: `covered != excluded` is
    # not stated here, so nothing rules out a degenerate reading, and the Python
    # structures are where the enumerations are genuinely two- and three-valued.
    "covered",  # Coverage      (L4)
    "excluded",  # Coverage      (L4)
    "provides",  # Direction     (L4)
    "reduces",  # Direction     (L4)
    "specificationSafe",  # Safety        (L4)
    "guarded",  # Safety        (L4)
    "unsafeFreedom",  # Safety        (L4) -- renamed; `unsafe` is a Lean keyword
    "definitionalSafety",  # Justification (L4)
    "riskReduction",  # Justification (L4)
    "noJustification",  # Justification (L4) -- renamed, to stay clear of Option.none
    "continues",  # Continuation  (L4)
    "ceased",  # Continuation  (L4)
}

# Which layer declares which logical axioms. The audit checks the SET and not a
# count: a count is compatible with an axiom being swapped for another, and the
# whole point of the inventory is that a new assumption cannot enter quietly.
LOGICAL_AXIOMS_BY_LAYER = {
    # The four creation axioms, and since 2026-09-23 the fifth, USER-DECLARED.
    # One derive is priced at the fifth; FIFTH_L0_USERS below checks that. (No
    # derive was, until the axiom was corrected later the same day.)
    "L0": {
        "axOther",
        "axImmanence",
        "axReturn",
        "axArchetypeSelf",
        "axArchetypeCreatesOperationsAndValues",
    },
    "L1": {
        "axEntityClass",
        "axSubjectifyViaTom",
        "axTomViaLanguage",
        "axEntityIsWillRepresentable",
    },
    "L3": {
        "axMindClass",
        "axCointeractionIsMinded",
        "axEntityCointeractionIsWillful",
        "axBridgeIsMinded",
        "axBridgeViaWillfield",
        "axBridgeAtRefines",
        # The second declaration, 2026-09-21.
        "axConsciousnessPrecedesTime",
        "axRealityKindsAreSeparate",
        "axConstructionIsMinded",
        "axThoughtClass",
        "axThoughtIsAreal",
        "axLanguageReachesTheEntity",
        # The third declaration, 2026-09-21. NOT REQUIRED BY IsMindModel: the
        # finite encodings DEFINE the three reflection predicates, so these three
        # hold there by construction and the independence result still covers
        # eleven. See the reflection-class-adequacy and
        # reflection-axiom-independence obligations.
        "axReflectionInThoughtClass",
        "axReflectionInLanguageClass",
        "axReflectionClass",
    },
    # L4, 2026-09-21. TWELVE, AND THIRTEEN WERE WRITTEN: the removed one was
    # axMetaConsentInfersOnASystem, an instance of axEverySystemIsAuthored whose
    # statement was letter-for-letter dMetaConsentHasAnAuthority's. Nothing here
    # proves all these independent -- ConsentModels.lean checks one model and
    # standing-only and operations-distinct-only violations. All thirteen
    # axioms now have Python independence witnesses, but eleven lack Lean
    # counterparts. Python's role labels stay fixed; model-carried denotations
    # now express the distinctness violation there too.
    #
    # THIRTEEN AGAIN SINCE 2026-09-22, AND THE THIRTEENTH IS A DIFFERENT AXIOM.
    # axStandingIsFromResponsibility arrived with Section V; the removed one
    # stays removed.
    "L4": {
        "axConsentIsBridged",
        "axRescissionIsNeverCovered",
        "axMetaConsentIsInformed",
        "axMetaConsentIsConverged",
        "axMetaConsentIsBridged",
        "axEverySystemIsAuthored",
        "axOperationIsMinded",
        "axOperationsAreDistinct",
        "axUltimateGood",
        "axUnjustifiedRemovalIsNegative",
        "axContinuationIsRecreation",
        "axUltimateBadIsCessation",
        "axStandingIsFromResponsibility",
    },
}

SOURCE_LOGICAL_AXIOMS = set().union(*LOGICAL_AXIOMS_BY_LAYER.values())

# The namespace each layer's declarations live in.
LAYER_NAMESPACE = {
    "L0": "Hyperethics.",
    "L1": "Hyperethics.Entity.",
    "L3": "Hyperethics.Mind.",
    "L4": "Hyperethics.Consent.",
}

# The same axioms, fully qualified, for reading the kernel's report.
#
# DERIVED AND NOT RETYPED. This set used to be written out by hand beside the
# by-layer table, and on 2026-09-21 the two came apart: six axioms were added to
# the layer accounting and not to this set, so every result resting on one of
# them was reported as resting on NOTHING and the audit accused the source table
# of overclaiming. A check that silently weakens when someone edits one of two
# lists is not a check, so there is one list now.
LOGICAL_AXIOMS = {
    LAYER_NAMESPACE[layer] + name
    for layer, names in LOGICAL_AXIOMS_BY_LAYER.items()
    for name in names
}

# Lean's own logical axioms. Assumptions of Lean, not of hyperethics.
LEAN_LOGICAL_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}

# The first seam. It must appear in the dependencies of nothing.
#
# The check is made where the seam is REACHABLE. Before 2026-09-21 that was the
# entity layer; the renumbering put entity below will, so the seam is now
# reachable from L3, which imports Hyperethics.Seam and names neither willOf nor
# willRepresentationOf. Unused-in-scope is a fact about the kernel's report; the
# audit fails if it stops holding, and MIND_LAYER_MODULE below is what makes it
# non-vacuous.
SEAM_AXIOM = "Hyperethics.Seam.willOf"

# The module that must have the first seam in scope and not use it. If this file
# ever stops importing Hyperethics.Seam, the check above becomes vacuous without
# any test failing, so the import itself is checked.
MIND_LAYER_MODULE = Path("Hyperethics/L3Consciousness.lean")
MIND_LAYER_IMPORT = "import Hyperethics.Seam"

# The SECOND, THIRD AND FOURTH seams, none of which is required to be unused.
# Each is priced at the results that name it, so the audit checks a SET rather
# than absence: a seam reaching further than the source says is a change to what
# the layer claims, and it should fail rather than pass unremarked.
#
# languageOf is priced at ONE USER, and that user says nothing about what a
# language is. `d-bridge-has-a-language` is immediate from the typing -- a
# language exists exactly where a bridge does -- and a SECOND user would mean
# some result had started depending on WHAT a language is, which is
# grounded-hypercalculi's question and not this repository's.
MIND_SEAM_AXIOM = "Hyperethics.Mind.mediumOf"
MIND_SEAM_USERS = {
    "Hyperethics.Mind.dWillfieldModelingBridges",
    "Hyperethics.Mind.dWillfieldModeledEntityHasAMindedMedium",
}

TIME_SEAM_AXIOM = "Hyperethics.Mind.bearerOf"
TIME_SEAM_USERS = {
    "Hyperethics.Mind.dTimeIsConsciousBorne",
    "Hyperethics.Mind.dPointwiseBridgeHasAConsciousBearer",
}

LANGUAGE_SEAM_AXIOM = "Hyperethics.Mind.languageOf"
# IT WAS ONE RESULT UNTIL 2026-09-21. The reflection section added the reflexive
# case, so the third seam is now priced at two -- the same map, used the same way,
# by one more theorem. GC-13a got bigger, not different.
#
# AND THEN L4 MADE IT THREE, ON THE SAME DAY, AND THIS ONE IS DIFFERENT IN KIND:
# it is the first time an assumed map of L3 is consumed by a layer ABOVE L3.
# `dConsentHasALanguage` reaches the seam through `axConsentIsBridged` and reads
# off the language the bridge carries, so a consent gets a language for exactly
# the reason a bridge does and for no reason of its own. THE AUDIT FOUND THIS,
# NOT THE PROSE: the entry below was added because the kernel reported a third
# user, and the price L4 pays for its language claim is L3's undischarged
# GC-13a. A reader who takes `d-consent-has-a-language` as evidence that consent
# is linguistic has bought an assumption one layer down, and this is where it is
# charged.
LANGUAGE_SEAM_USERS = {
    "Hyperethics.Mind.dBridgeHasALanguage",
    "Hyperethics.Mind.dReflectionInLanguageHasALanguage",
    "Hyperethics.Consent.dConsentHasALanguage",
}

# L4's Section V, 2026-09-22. NOT A SEAM, AND PRICED THE WAY THE SEAMS ARE. The
# singularity is a claim about routes to standing, so the check is on who names
# the predicate: one result does, and it is the derive whose whole content is
# that standing needs responsibility. A second user would be a second thing said
# about standing, and the source says one.
STANDING_PREDICATE = "Hyperethics.Consent.normStanding"
STANDING_USERS = {"Hyperethics.Consent.dStandingHasOneSource"}

# `nd-good-from-immanence`: no evaluative primitive EXCEPT WHERE THE SOURCE
# DECLARES ONE, which since L4 is a real exception and not a loophole.
EVALUATIVE = ("good", "ought", "prefer", "value", "harm", "choose")

# THE RULE USED TO READ "anywhere, at any layer" AND THAT SENTENCE IS NOW FALSE.
# L4 declares `op-goodness` and `op-badness` as operations and states an ultimate
# good, on Tyler's declaration, so a guard that forbids the word outright would
# be forbidding the source. The sentence is corrected rather than quietly
# widened, because what `nd-good-from-immanence` actually protects is narrower
# and still holds: NO EVALUATIVE NAME IS REACHED FROM AN L0 AXIOM. Good is
# declared at L4 and derived from immanence nowhere.
#
# THREE THINGS KEEP THIS FROM BEING A HOLE.
#
#   1. EXACT NAMES, NOT SUBSTRINGS. The scan below stays substring-based for
#      everything else -- loosening it to word boundaries would let
#      `goodnessScore` or `axHarmBound` through -- and this list is matched on
#      the whole name, so a new evaluative declaration does not inherit an
#      allowance from an old one.
#   2. EACH ONE MUST BE IN THE SOURCE. `check_names` converts every entry back
#      to its kebab-case spelling and requires it to appear in `L0_creation.hm`
#      or `L4_consent.hm`. (It said `L4_consent.hm` alone until 2026-09-23.)
#      An evaluative name invented by this translation fails the audit exactly
#      as it did before.
#   3. NO L0 AXIOM MAY REACH ONE. Checked against the dependency table, which
#      prices `dUltimateGoodNeedsNoGuard` at one axiom of L4 and nothing else.
#
# AND ON 2026-09-23 L0 ITSELF DECLARED ONE, so point 3 is read more carefully.
# "L0 needs operations and values for hyperethics" put a type named Value, and
# an axiom naming it, into the ground layer, so "no evaluative name at L0" is
# now false as a sentence about names. What point 3 protects is still true as a
# sentence about dependencies: one derive is priced at the fifth L0 axiom, and
# it is the one FIFTH_L0_USERS names, checked against the kernel -- that the
# archetype creates `create`, which evaluates nothing -- and none of
# EVALUATIVE_RESULTS rests on any L0 axiom. At L0 the archetype creates every
# value; nothing ranks one, and good is still reached from nothing there.
# (Until Tyler corrected the fifth axiom later that day, a value was held and
# created an operation, no derive was priced at the axiom, and the allowances
# were Value and the two names of the first axiom.)
USER_DECLARED_EVALUATIVE = {
    "Value",  # primitive Value :: Type                    (L0)
    "normCreatesValue",  # opaque norm-creates-value              (L0)
    "axArchetypeCreatesOperationsAndValues",  # axiom ax-archetype-creates-operations-and-values (L0)
    "AxArchetypeCreatesOperationsAndValues",  # the same axiom, decidable, in FiniteModel (L0)
    "opGoodness",  # constant op-goodness              (L4)
    "normUltimateGood",  # opaque norm-ultimate-good         (L4)
    "axUltimateGood",  # axiom ax-ultimate-good            (L4)
    "dUltimateGoodNeedsNoGuard",  # derive d-ultimate-good-needs-no-guard (L4)
    "dGoodAndBadAreOperations",  # derive d-good-and-bad-are-operations  (L4)
}

#: The sources an evaluative allowance may be earned from.
EVALUATIVE_SOURCES = ("L0_creation.hm", "L4_consent.hm")

#: The USER-DECLARED fifth L0 axiom, and the results Audit.lean reports that may
#: depend on it. `L0_creation.hm` says one derive uses it,
#: d-archetype-creates-create, and this is where that sentence is checked rather
#: than trusted: a second user would be a new claim about what the archetype's
#: creating does, and the source must state it first. (Until later on
#: 2026-09-23 the axiom was `axArchetypeValuesCreateOperations` and the set was
#: empty.)
FIFTH_L0_AXIOM = "Hyperethics.axArchetypeCreatesOperationsAndValues"
FIFTH_L0_USERS = {"Hyperethics.dArchetypeCreatesCreate"}

#: Evaluative results that no L0 axiom may appear in the dependencies of.
EVALUATIVE_RESULTS = {
    "Hyperethics.Consent.dUltimateGoodNeedsNoGuard",
    "Hyperethics.Consent.dGoodAndBadAreOperations",
    "Hyperethics.Consent.dUltimateBadIsGroundFailure",
}


def kebab(name: str) -> str:
    """`axUltimateGood` -> `ax-ultimate-good`. The source's own spelling."""
    out = ""
    for char in name:
        if char.isupper() and out:
            out += "-"
        out += char.lower()
    return out

# THE GUARD IS SUBSTRING-BASED AND STAYS THAT WAY. Loosening it to word
# boundaries would let `goodness_score` or `axHarmBound` through, which is the
# failure it exists to catch. What it needs instead is an exemption list of
# English words that CONTAIN an evaluative term without being one, applied by
# deletion before the scan -- so a name like `thoughtfulOught` still trips it.
#
# "thought" contains "ought". It arrived with the second L3 declaration, where
# thought is an objectification of a projection of a constructed reality and
# carries no evaluative content whatever. `tests/test_consciousness.py` applies
# the same exemption, by the same reasoning, for the same word.
NOT_EVALUATIVE_DESPITE_ENGLISH = ("thought",)


def despite_english(name: str) -> str:
    """`name`, lowered, with the English collisions removed."""
    lowered = name.lower()
    for word in NOT_EVALUATIVE_DESPITE_ENGLISH:
        lowered = lowered.replace(word, "")
    return lowered

# The vocabulary check `tests/test_will.py` applies to the Python package,
# applied here to Lean declaration names. A borrowing hides in names long after
# it has been removed from imports.
BORROWED_ELECTRICAL = ("induct", "ohm", "henry", "farad", "volt", "capacit", "resist")

# The same shape of exemption as NOT_EVALUATIVE_DESPITE_ENGLISH and for the same
# reason, and like that one it is matched on the WHOLE NAME rather than as a
# substring: `capacitance` and `capacitor` still trip the scan.
#
# "Capacity" contains "capacit". It arrived with L4, where a capacity is
# something a mind can do -- the capacity to rescind a provision -- and carries
# no electrical content whatever. Dropping "capacit" from the list instead would
# have retired the check for the one word it was most likely to catch.
NOT_ELECTRICAL_DESPITE_ENGLISH = {"Capacity"}

# An admitted proof produces a usable theorem with no proof behind it.
# `native_decide` is included: it trusts the compiler and adds
# `Lean.ofReduceBool` to the kernel's trust base, which is an admission wearing a
# tactic's clothes.
ADMISSION_TOKENS = ("sorry", "admit", "native_decide")

DECL_RE = re.compile(
    r"^(?:noncomputable\s+)?(?:private\s+|protected\s+)?"
    r"(axiom|theorem|def|abbrev|structure|inductive)\s+([^\s:(\[{⦃]+)"
)
CONSTRUCTOR_RE = re.compile(r"^\s*\|\s*([A-Za-z«][^\s:(\[]*)")
AXIOMS_LINE_RE = re.compile(r"^'([^']+)' (?:depends on axioms: \[(.*)|does not depend on any axioms)")


class AuditFailure(Exception):
    """A check the audit is entitled to fail on."""


class Timeout(Exception):
    """A subprocess exceeded its time bound."""


def say(message: str = "") -> None:
    print(message, flush=True)


def heading(message: str) -> None:
    say()
    say(message)
    say("-" * len(message))


# --------------------------------------------------------------------------
# Source inventory. Runs without Lean.
# --------------------------------------------------------------------------


def lean_sources() -> list[Path]:
    files = sorted(ROOT.glob("*.lean")) + sorted(ROOT.glob("Hyperethics/*.lean"))
    if not files:
        raise AuditFailure(f"no Lean sources under {ROOT}")
    return files


def strip_comments(text: str) -> str:
    """Remove block and line comments so prose is never mistaken for code.

    The sources discuss `good`, `ought`, `inductance` and `sorry` at length in
    their docstrings, and must: a translation that could not name what it
    excludes could not explain itself. Only declarations are scanned.
    """
    out: list[str] = []
    depth = 0
    index = 0
    while index < len(text):
        if text.startswith("/-", index):
            depth += 1
            index += 2
        elif text.startswith("-/", index) and depth:
            depth -= 1
            index += 2
        elif depth:
            index += 1
        elif text.startswith("--", index):
            end = text.find("\n", index)
            index = len(text) if end == -1 else end
        else:
            out.append(text[index])
            index += 1
    return "".join(out)


def declarations() -> dict[str, list[tuple[str, str]]]:
    """Declared names by kind, as (name, file) pairs, comments removed."""
    found: dict[str, list[tuple[str, str]]] = {}
    for path in lean_sources():
        code = strip_comments(path.read_text(encoding="utf-8"))
        in_inductive = False
        for line in code.splitlines():
            match = DECL_RE.match(line)
            if match:
                kind, name = match.group(1), match.group(2)
                found.setdefault(kind, []).append((name, path.name))
                in_inductive = kind == "inductive"
                continue
            if in_inductive:
                ctor = CONSTRUCTOR_RE.match(line)
                if ctor:
                    found.setdefault("constructor", []).append((ctor.group(1), path.name))
                elif line.strip() and not line.startswith((" ", "\t")):
                    in_inductive = False
    return found


def check_admissions() -> list[str]:
    """Every admitted proof in the sources. Expected to be empty."""
    hits: list[str] = []
    for path in lean_sources():
        code = strip_comments(path.read_text(encoding="utf-8"))
        for number, line in enumerate(code.splitlines(), start=1):
            for token in ADMISSION_TOKENS:
                if re.search(rf"\b{token}\b", line):
                    hits.append(f"{path.name}:{number}: {token}: {line.strip()}")
    return hits


def check_names(decls: dict[str, list[tuple[str, str]]]) -> None:
    """No evaluative primitive, and no borrowed electrical vocabulary."""
    names = [(name, where) for pairs in decls.values() for name, where in pairs]

    evaluative = [
        (name, where)
        for name, where in names
        if any(word in despite_english(name) for word in EVALUATIVE)
        and name not in USER_DECLARED_EVALUATIVE
    ]
    if evaluative:
        raise AuditFailure(
            "nd-good-from-immanence: evaluative primitive declared: "
            + ", ".join(f"{n} ({w})" for n, w in evaluative)
        )

    # Every allowance must be earned from the source, and every allowance must
    # be used. An entry that stops matching a declaration is an allowance nobody
    # is checking, which is how a list like this rots into a permission slip.
    declared = {name for name, _ in names}
    source = "\n".join(
        (ROOT.parent / layer).read_text(encoding="utf-8") for layer in EVALUATIVE_SOURCES
    )
    for allowed in sorted(USER_DECLARED_EVALUATIVE):
        if allowed not in declared:
            raise AuditFailure(
                f"the evaluative allowance {allowed} matches no declaration -- "
                "remove it rather than leaving an unused permission"
            )
        if kebab(allowed) not in source:
            raise AuditFailure(
                f"the evaluative allowance {allowed} is not declared in "
                f"{' or '.join(EVALUATIVE_SOURCES)} as {kebab(allowed)} -- "
                "nd-good-from-immanence allows what the source declares, not what "
                "this translation adds"
            )

    # THE CLAIM THE ALLOWANCE RESTS ON. Good is DECLARED at L4; it is not
    # reached from immanence. The dependency table is where that is priced, and
    # this is where it is stated at the point of exception.
    l0_axioms = {LAYER_NAMESPACE["L0"] + name
                 for name in LOGICAL_AXIOMS_BY_LAYER["L0"]}
    for result in sorted(EVALUATIVE_RESULTS):
        leaned_on = EXPECTED_DERIVE_AXIOMS.get(result, set()) & l0_axioms
        if leaned_on:
            raise AuditFailure(
                f"nd-good-from-immanence: {result} is priced at an L0 axiom "
                f"({', '.join(sorted(leaned_on))}) -- good would then be derived "
                "from immanence, which the source refuses"
            )

    borrowed = [
        (name, where)
        for name, where in names
        if any(word in name.lower() for word in BORROWED_ELECTRICAL)
        and name not in NOT_ELECTRICAL_DESPITE_ENGLISH
    ]
    if borrowed:
        raise AuditFailure(
            "the vocabulary of this layer is not will-native: "
            + ", ".join(f"{n} ({w})" for n, w in borrowed)
            + " -- the electrical reading lives in metamathethicology.will_electrophysics"
        )
    say(f"  no evaluative primitive among {len(names)} declared names except "
        f"{len(USER_DECLARED_EVALUATIVE)} the source declares")
    say("  and no L0 axiom in the dependencies of any L4 evaluative result: good "
        "is declared")
    say("  at L4, not derived from immanence")
    for allowed in sorted(NOT_ELECTRICAL_DESPITE_ENGLISH):
        if allowed not in declared:
            raise AuditFailure(
                f"the electrical exemption {allowed} matches no declaration -- "
                "remove it rather than leaving an unused permission"
            )
    say(f"  no borrowed electrical term among {len(names)} declared names except "
        f"{len(NOT_ELECTRICAL_DESPITE_ENGLISH)} English collision")


def report_inventory(details: bool) -> dict[str, list[tuple[str, str]]]:
    heading("Source inventory")
    decls = declarations()
    axioms = decls.get("axiom", [])
    axiom_names = {name for name, _ in axioms}

    source_params = sorted(axiom_names & SOURCE_BACKED_PARAMETERS)
    introduced = sorted(axiom_names & TRANSLATION_INTRODUCED_PARAMETERS)
    logical = sorted(axiom_names & SOURCE_LOGICAL_AXIOMS)
    unclassified = sorted(
        axiom_names
        - SOURCE_BACKED_PARAMETERS
        - TRANSLATION_INTRODUCED_PARAMETERS
        - SOURCE_LOGICAL_AXIOMS
    )

    say(f"  files                          {len(lean_sources())}")
    say(f"  theorems                       {len(decls.get('theorem', []))}")
    say(f"  definitions (def/abbrev)       "
        f"{len(decls.get('def', [])) + len(decls.get('abbrev', []))}")
    say(f"  assumptions (axiom)            {len(axioms)}")
    say(f"    source-backed parameters     {len(source_params)}  {', '.join(source_params)}")
    say(f"    translation-introduced       {len(introduced)}  {', '.join(introduced)}")
    say(f"    logical axioms of the theory {len(logical)}")
    for layer, expected in sorted(LOGICAL_AXIOMS_BY_LAYER.items()):
        found = sorted(axiom_names & expected)
        say(f"      {layer} {len(found)}  {', '.join(found)}")

    if unclassified:
        raise AuditFailure(
            "an axiom is declared that the audit's inventory does not know about: "
            + ", ".join(unclassified)
            + " -- add it to the inventory with its provenance rather than letting it pass"
        )
    for layer, expected in sorted(LOGICAL_AXIOMS_BY_LAYER.items()):
        found = axiom_names & expected
        if found != expected:
            raise AuditFailure(
                f"{layer} declares {sorted(expected)}; the translation has {sorted(found)}"
            )
    # L2 declares none, and that is the seam. Every L2 result is about concrete
    # data, so the layer adds no logical axiom -- only the two parameters of
    # Hyperethics.Seam, which are counted above and used by nothing.
    if "L2" in LOGICAL_AXIOMS_BY_LAYER:
        raise AuditFailure("L2 declares no logical axiom; an entry for it means the seam moved")

    if details:
        say()
        for kind in ("axiom", "theorem"):
            for name, where in decls.get(kind, []):
                say(f"    {kind:<8} {name}  ({where})")

    check_names(decls)
    return decls


# --------------------------------------------------------------------------
# Lean.
# --------------------------------------------------------------------------


def run(cmd: list[str], timeout: int, label: str) -> str:
    """Run a subprocess, streaming its output, and return what it printed."""
    say(f"  $ {' '.join(cmd)}")
    started = time.monotonic()
    try:
        process = subprocess.Popen(
            cmd,
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
    except FileNotFoundError as error:
        raise AuditFailure(f"{label}: {error}") from error

    collected: list[str] = []
    assert process.stdout is not None
    try:
        for line in process.stdout:
            collected.append(line)
            say("    " + line.rstrip())
            if time.monotonic() - started > timeout:
                process.kill()
                raise Timeout(f"{label} exceeded {timeout}s")
        process.wait(timeout=max(1, timeout - int(time.monotonic() - started)))
    except subprocess.TimeoutExpired as error:
        process.kill()
        raise Timeout(f"{label} exceeded {timeout}s") from error

    if process.returncode != 0:
        raise AuditFailure(f"{label} exited {process.returncode}")
    return "".join(collected)


def parse_axiom_report(output: str) -> tuple[dict[str, tuple[str, set[str]]], list[str], list[str]]:
    """Read the markers Audit.lean prints.

    Returns the per-declaration dependency sets keyed by name, the recorded
    obligations, and the reported facts.
    """
    deps: dict[str, tuple[str, set[str]]] = {}
    obligations: list[str] = []
    facts: list[str] = []

    lines = output.splitlines()
    index = 0
    in_obligations = False
    while index < len(lines):
        line = lines[index].strip()
        if line.startswith("HE_AXIOMS_BEGIN:"):
            _, kind, name = line.split(":", 2)
            body: list[str] = []
            index += 1
            while index < len(lines) and lines[index].strip() != "HE_AXIOMS_END":
                body.append(lines[index].strip())
                index += 1
            joined = " ".join(body)
            match = AXIOMS_LINE_RE.match(joined)
            if match is None:
                raise AuditFailure(f"could not read the dependency report for {name}: {joined!r}")
            listed = match.group(2)
            if listed is None:
                deps[name] = (kind, set())
            else:
                deps[name] = (
                    kind,
                    {item.strip() for item in listed.rstrip("]").split(",") if item.strip()},
                )
        elif line == "HE_OBLIGATIONS_BEGIN":
            in_obligations = True
        elif line == "HE_OBLIGATIONS_END":
            in_obligations = False
        elif in_obligations and line.startswith("OBLIGATION\t"):
            obligations.append(line)
        elif line.startswith("HE_FACT\t"):
            facts.append(line)
        index += 1

    if not deps:
        raise AuditFailure("Audit.lean produced no dependency report")
    return deps, obligations, facts


def _check_structural_dependencies(
    deps: dict[str, tuple[str, set[str]]], module: str, report_kind: str,
    namespace: str | None = None,
) -> None:
    """One inventory/assumption policy for separately classified structural proofs.

    ``namespace`` is the Lean namespace when it differs from the module name, as
    ``Hyperethics.Will`` does from ``L2Will``."""
    prefix = f"Hyperethics.{namespace or module}."
    source = (ROOT / f"Hyperethics/{module}.lean").read_text(encoding="utf-8")
    expected = {prefix + name for name in re.findall(r"(?m)^theorem (\w+)", source)}
    actual = {name for name, (kind, _) in deps.items()
              if name.startswith(prefix) or kind == report_kind}
    if not expected or expected != actual:
        raise AuditFailure(f"{report_kind} theorem inventory differs from the kernel report")
    for name in sorted(actual):
        kind, used = deps[name]
        if kind != report_kind or used - LEAN_LOGICAL_AXIOMS:
            raise AuditFailure(f"{report_kind} result {name} has wrong kind or extra assumptions: {used}")


def check_formation_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Inclusion proofs, not ethical axioms or proof of Python evidence completion."""
    _check_structural_dependencies(deps, "FormationOrder", "formation")


def check_alternative_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Conditional witness and finite scope/search results, without theory axioms."""
    _check_structural_dependencies(deps, "AlternativeNecessity", "alternative")


def check_alternative_evidence_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Four-state candidate translation, not evidence authenticity or moral truth."""
    _check_structural_dependencies(deps, "AlternativeEvidence", "alternative_evidence")


def check_knowledge_cascade_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Knowing/believing, idea and cascade results, without theory axioms."""
    _check_structural_dependencies(deps, "KnowledgeCascade", "knowledge_cascade")


def check_will_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Every L2 will theorem is reported, and none rests on a theory axiom.

    Added 2026-12-13 when the six-component tensor was replaced by time x
    relation x invariance: a layer whose definitions change is where a theorem
    can drop out of the report unnoticed."""
    _check_structural_dependencies(deps, "L2Will", "will", namespace="Will")


def check_compassion_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Conditional geometry, not moral truth or empirical correspondence."""
    _check_structural_dependencies(deps, "Compassion", "compassion")


def check_collective_agency_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Conditional structural composition, not moral or legal validity."""
    _check_structural_dependencies(deps, "CollectiveAgency", "collective_agency")


def check_collective_consent_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Finite native L4 projection, not real-world consent or authority."""
    _check_structural_dependencies(deps, "CollectiveConsent", "collective_consent")


def check_measure_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Finite numerator proofs, not ethical calibration or a Python refinement proof."""
    _check_structural_dependencies(deps, "FiniteMeasure", "measure")


def check_transition_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Signature-level successor facts, not new L4 axioms or an adopted law."""
    _check_structural_dependencies(deps, "SpaceTransition", "transition")


def check_causal_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Finite countermodels, not empirical identification or a causal axiom."""
    _check_structural_dependencies(deps, "CausalIdentification", "causal")


def check_consent_model_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """Finite L4 witness, including its carried L3/L1 model, without theory axioms."""
    _check_structural_dependencies(deps, "ConsentModels", "consent_model")


def check_dependencies(deps: dict[str, tuple[str, set[str]]]) -> None:
    """The heart of the audit: do the results rest on what they claim to?"""
    failures: list[str] = []
    check_formation_dependencies(deps)
    check_alternative_dependencies(deps)
    check_alternative_evidence_dependencies(deps)
    check_knowledge_cascade_dependencies(deps)
    check_will_dependencies(deps)
    check_measure_dependencies(deps)
    check_compassion_dependencies(deps)
    check_collective_agency_dependencies(deps)
    check_collective_consent_dependencies(deps)
    check_transition_dependencies(deps)
    check_causal_dependencies(deps)
    check_consent_model_dependencies(deps)

    for name, (kind, used) in sorted(deps.items()):
        theory = {a for a in used if a.startswith("Hyperethics.")}
        theory_logical = theory & LOGICAL_AXIOMS
        foreign = used - theory - LEAN_LOGICAL_AXIOMS
        if foreign:
            failures.append(f"{name}: depends on unrecognized axioms {sorted(foreign)}")

        if SEAM_AXIOM in used:
            failures.append(
                f"{name}: depends on the seam {SEAM_AXIOM}. GC-3 records the seam as "
                "undischarged; a result that uses it has closed it or has leaked it, "
                "and either way the obligation register is now wrong"
            )

        if kind == "derive":
            expected = EXPECTED_DERIVE_AXIOMS.get(name)
            if expected is None:
                failures.append(f"{name}: no expected-axiom entry in the audit table")
            elif theory_logical != expected:
                failures.append(
                    f"{name}: rests on {sorted(theory_logical)} but the source attributes "
                    f"{sorted(expected)}"
                )
        elif kind in {"finite", "will", "entity", "mind", "architect"} and theory:
            failures.append(
                f"{name}: a {kind} result depends on hyperethics axioms {sorted(theory)}. "
                "A countermodel proved from the axioms it separates establishes nothing"
            )

    source = (ROOT / MIND_LAYER_MODULE).read_text(encoding="utf-8")
    if MIND_LAYER_IMPORT not in source:
        failures.append(
            f"{MIND_LAYER_MODULE.name} does not contain {MIND_LAYER_IMPORT!r}. The "
            f"unused check on {SEAM_AXIOM} is only a check where the seam is in scope, "
            "and this is the only module that puts it in scope without using it"
        )

    for ordinal, criterion, seam, expected in (
        ("second", "GC-5", MIND_SEAM_AXIOM, MIND_SEAM_USERS),
        ("fourth", "GC-13b", TIME_SEAM_AXIOM, TIME_SEAM_USERS),
        ("third", "GC-13a", LANGUAGE_SEAM_AXIOM, LANGUAGE_SEAM_USERS),
    ):
        used_by = {n for n, (_, axioms) in deps.items() if seam in axioms}
        if used_by != expected:
            failures.append(
                f"the {ordinal} seam {seam} is used by {sorted(used_by)}, not by "
                f"{sorted(expected)}. L3's {criterion} prices the seam at exactly "
                f"{len(expected)} result(s), and a different set means the price changed"
            )

    standing_users = {n for n, (_, axioms) in deps.items() if STANDING_PREDICATE in axioms}
    if standing_users != STANDING_USERS:
        failures.append(
            f"{STANDING_PREDICATE} is named by {sorted(standing_users)}, not by "
            f"{sorted(STANDING_USERS)}. L4's Section V says one thing about standing "
            "-- that it needs responsibility -- and a different set of users means "
            "something more is now being said"
        )

    fifth_users = {n for n, (_, axioms) in deps.items() if FIFTH_L0_AXIOM in axioms}
    if fifth_users != FIFTH_L0_USERS:
        failures.append(
            f"{FIFTH_L0_AXIOM} is used by {sorted(fifth_users)}, not by "
            f"{sorted(FIFTH_L0_USERS)}. L0_creation.hm says one derive rests on the "
            "USER-DECLARED fifth axiom, d-archetype-creates-create; a different set "
            "is a different claim about what the archetype's creating does, and the "
            "source must state it first"
        )

    derives = sorted(n for n, (k, _) in deps.items() if k == "derive")
    missing = sorted(set(EXPECTED_DERIVE_AXIOMS) - set(derives))
    if missing:
        failures.append(f"the audit expects derives that Audit.lean does not report: {missing}")

    if failures:
        raise AuditFailure("dependency check failed:\n    " + "\n    ".join(failures))

    finite = [n for n, (k, _) in deps.items() if k == "finite"]
    will = [n for n, (k, _) in deps.items() if k == "will"]
    architect = [n for n, (k, _) in deps.items() if k == "architect"]
    entity = [n for n, (k, _) in deps.items() if k == "entity"]
    mind = [n for n, (k, _) in deps.items() if k == "mind"]
    say(f"  {len(derives)} derives rest on exactly the axioms the source attributes to them")
    say(f"  {len(finite)} L0 finite results rest on no hyperethics axiom")
    say(f"  {len(will)} L2 results rest on no hyperethics axiom, the seam included")
    say(f"  {len(architect)} L2 Section IV archetype-architect results rest on no hyperethics axiom")
    say(f"  {len(entity)} L1 finite results rest on no hyperethics axiom")
    say(f"  {len(mind)} L3 finite results rest on no hyperethics axiom")
    formation = [n for n, (k, _) in deps.items() if k == "formation"]
    say(f"  {len(formation)} proposed formation-order results rest on no hyperethics axiom")
    measures = [n for n, (k, _) in deps.items() if k == "measure"]
    say(f"  {len(measures)} finite-measure numerator results rest on no hyperethics axiom")
    compassion = [n for n, (k, _) in deps.items() if k == "compassion"]
    say(f"  {len(compassion)} conditional compassion geometry results rest on no hyperethics axiom")
    collective = [n for n, (k, _) in deps.items() if k == "collective_agency"]
    say(f"  {len(collective)} collective agency results rest on no hyperethics axiom")
    collective_consent = [n for n, (k, _) in deps.items() if k == "collective_consent"]
    say(f"  {len(collective_consent)} collective consent results rest on no hyperethics axiom")
    transitions = [n for n, (k, _) in deps.items() if k == "transition"]
    say(f"  {len(transitions)} proposed space-transition results rest on no hyperethics axiom")
    causal = [n for n, (k, _) in deps.items() if k == "causal"]
    say(f"  {len(causal)} finite causal-identification results rest on no hyperethics axiom")
    say(f"  the seam {SEAM_AXIOM} is used by nothing")
    say(f"  the fifth L0 axiom {FIFTH_L0_AXIOM.rsplit('.', 1)[-1]} is used by "
        f"{', '.join(n.rsplit('.', 1)[-1] for n in sorted(FIFTH_L0_USERS))} "
        "and by nothing else")
    say(f"  {STANDING_PREDICATE} is named by "
        f"{', '.join(sorted(STANDING_USERS))} and by nothing else")


def report_operant(deps: dict[str, tuple[str, set[str]]]) -> None:
    """The operant's two-axiom structure, read off the kernel's report."""
    heading("The operant, as the kernel sees it")
    first = deps["Hyperethics.orbitFirst"][1] & LOGICAL_AXIOMS
    after = deps["Hyperethics.orbitAfterFirst"][1] & LOGICAL_AXIOMS
    both = deps["Hyperethics.dSelfContained"][1] & LOGICAL_AXIOMS
    say(f"  the first orbit member (the archetype itself)  {sorted(first)}")
    say(f"  every later orbit member (created realms)      {sorted(after)}")
    say(f"  d-self-contained, the number one operant       {sorted(both)}")
    if first == after:
        raise AuditFailure("the two steps use the same axiom; 'neither alone suffices' is not shown")
    if both != first | after:
        raise AuditFailure("the operant does not use exactly the union of its two steps")
    say("  the two steps take different axioms and the operant takes both.")
    say("  That neither alone SUFFICES is the finite half, and is proved in")
    say("  Hyperethics.Independence: dropping either breaks the operant at a named realm.")


def report_entity_class(deps: dict[str, tuple[str, set[str]]]) -> None:
    """What each L1 derive costs, read off the kernel's report.

    The layer's claim is that the language assumption buys exactly one result.
    That is checkable rather than assertable, and this is the check.
    """
    heading("The entity class, as the kernel sees it")
    rows = (
        ("every entity decides", "Hyperethics.Entity.dEntityDecides"),
        ("every entity is subjectifiable", "Hyperethics.Entity.dEntitySubjectifiable"),
        ("a representable decider is an entity", "Hyperethics.Entity.dTomDeciderIsEntity"),
        ("that route is language-bound", "Hyperethics.Entity.dEntityViaTomIsLinguistic"),
        ("a will-representable object decides",
         "Hyperethics.Entity.dWillRepresentableDecides"),
        ("...and is subjectifiable",
         "Hyperethics.Entity.dWillRepresentableIsSubjectifiable"),
        ("every entity has a will-representation",
         "Hyperethics.Entity.dEntityHasAWillRepresentation"),
        ("so does a representable decider",
         "Hyperethics.Entity.dTomDeciderHasAWillRepresentation"),
    )
    language = "Hyperethics.Entity.axTomViaLanguage"
    users: list[str] = []
    for label, name in rows:
        used = sorted(a.rsplit(".", 1)[-1] for a in deps[name][1] & LOGICAL_AXIOMS)
        say(f"  {label:<38} {used}")
        if language in deps[name][1]:
            users.append(name)

    if users != ["Hyperethics.Entity.dEntityViaTomIsLinguistic"]:
        raise AuditFailure(
            "the language assumption is used by "
            f"{sorted(users)}, not by d-entity-via-tom-is-linguistic alone. "
            "L1_entity.hm prices it at exactly one result; the register is now wrong"
        )
    say("  the language assumption is named by the central result and by nothing else.")
    say("  A reader who rejects it loses that one result and keeps the other seven.")
    say("  What it costs is checked here; whether it is TRUE is ax-tom-via-language,")
    say("  recorded open in Hyperethics.OpenObligations and argued for nowhere.")
    say()

    # The second declaration, priced the same way. The crossing into L2 must cost
    # the coextension and must NOT cost the language assumption: a representation
    # is earned by membership, by whatever route membership was reached.
    crossing = (
        "Hyperethics.Entity.dEntityHasAWillRepresentation",
        "Hyperethics.Entity.dTomDeciderHasAWillRepresentation",
    )
    for name in crossing:
        if language in deps[name][1]:
            raise AuditFailure(
                f"{name.rsplit('.', 1)[-1]} depends on the language assumption. "
                "L1_entity.hm states that a will-representation is earned by class "
                "membership by whatever route, so this crossing must not cost it"
            )
    representation = "Hyperethics.Entity.willRepresentationOf"
    users = sorted(n for n, (_, axioms) in deps.items() if representation in axioms)
    if users != sorted(crossing):
        raise AuditFailure(
            f"the representation map is used by {users}, not by the two crossing "
            "results alone. A third user means the map reached further than the "
            "source says it does"
        )
    say("  the representation map is used by the two crossings and by nothing else,")
    say("  and neither of them costs the language assumption.")
    say("  WHAT IT DOES NOT SAY: that the will representing an object is BORNE by it.")
    say("  That is GC-8, recorded open. Seam.willOf is used by nothing, and the")
    say("  2026-09-21 renumbering moved the layer that check is worth anything at:")
    say("  entity now sits BELOW will, so the seam is not reachable from L1 and")
    say("  unused-at-L1 is cheap. L3 imports the seam and names neither willOf nor")
    say("  willRepresentationOf, so that is where the fact is re-established.")


def seam_users(deps: dict[str, tuple[str, set[str]]], seam: str) -> list[str]:
    """The short names of every result the kernel reports as naming `seam`."""
    return sorted(
        name.rsplit(".", 1)[-1]
        for name, (_, axioms) in deps.items()
        if seam in axioms
    )


def report_mind_layer(deps: dict[str, tuple[str, set[str]]]) -> None:
    """What each L3 derive costs, and which of them reach down into L1."""
    heading("The mind layer, as the kernel sees it")
    rows = (
        ("every mind is conscious", "Hyperethics.Mind.dMindIsConscious"),
        ("every mind's will states converge", "Hyperethics.Mind.dMindConverges"),
        ("a cointeractor is a mind", "Hyperethics.Mind.dCointeractorIsAMind"),
        ("a cointeracted object is an entity",
         "Hyperethics.Mind.dCointeractedEntityIsAnEntity"),
        ("...and therefore DECIDES", "Hyperethics.Mind.dCointeractedEntityDecides"),
        ("...and is will-representable",
         "Hyperethics.Mind.dCointeractedEntityIsWillRepresentable"),
        ("the far end of a bridge is a mind", "Hyperethics.Mind.dBridgedIsAMind"),
        ("willfield modelling builds a bridge",
         "Hyperethics.Mind.dWillfieldModelingBridges"),
        ("...to a medium that is ALREADY a mind",
         "Hyperethics.Mind.dWillfieldModeledEntityHasAMindedMedium"),
        ("a landed bridge is a bridge", "Hyperethics.Mind.dPointwiseBridgeIsABridge"),
        ("every position of time is borne", "Hyperethics.Mind.dTimeIsConsciousBorne"),
        ("...so a LANDED bridge lands on one",
         "Hyperethics.Mind.dPointwiseBridgeHasAConsciousBearer"),
        ("a constructor of a reality is a mind", "Hyperethics.Mind.dThinkerIsAMind"),
        ("a thought's reality has a constructor",
         "Hyperethics.Mind.dThoughtHasAConstructor"),
        ("...so a THOUGHT ENTAILS A CONSCIOUSNESS",
         "Hyperethics.Mind.dThoughtEntailsConsciousness"),
        ("a thought's reality is an areality", "Hyperethics.Mind.dThoughtIsAreal"),
        ("a willfield-modelled entity is linguistic",
         "Hyperethics.Mind.dWillfieldModeledEntityIsLinguistic"),
        ("every bridge is carried in a language",
         "Hyperethics.Mind.dBridgeHasALanguage"),
    )
    for label, name in rows:
        used = sorted(a.rsplit(".", 1)[-1] for a in deps[name][1] & LOGICAL_AXIOMS)
        say(f"  {label:<38} {used}")

    l1 = {"Hyperethics.Entity." + a for a in LOGICAL_AXIOMS_BY_LAYER["L1"]}
    reaching = sorted(
        name.rsplit(".", 1)[-1] for _, name in rows if deps[name][1] & l1
    )
    if len(reaching) != 2:
        raise AuditFailure(
            f"{len(reaching)} L3 results reach into L1's axioms, not two. The "
            "2026-09-21 renumbering is worth exactly the results that consume the "
            "entity class from above, and the audit reports that count rather than "
            "the layering being taken on trust"
        )
    say(f"  two L3 results are proved THROUGH L1's axioms: {reaching}")
    say("  That is what the 2026-09-21 renumbering earned. Under the old ordering the")
    say("  entity class sat above the will layer and no result anywhere consumed it.")
    say()
    users = sorted(
        n.rsplit(".", 1)[-1]
        for n, (_, axioms) in deps.items()
        if MIND_SEAM_AXIOM in axioms
    )
    say(f"  the second seam medium-of  is named by {users}")
    say(f"  the fourth seam bearer-of  is named by {seam_users(deps, TIME_SEAM_AXIOM)}")
    say(f"  the third seam  language-of is named by {seam_users(deps, LANGUAGE_SEAM_AXIOM)}")
    say(f"  and by nothing else. Of the {len(rows)} results above, a reader who rejects")
    say("  medium-of loses two; bearer-of, two more; language-of, one.")
    say("  NONE OF THE THREE IS PROGRESS ON THE FIRST SEAM. will-of, medium-of,")
    say("  bearer-of and language-of are connected by no axiom, and L2's GC-3 stands")
    say("  exactly where it stood. The layer carries FOUR assumed maps, THREE OF THEM")
    say("  SEAMS, and closes none of them: what it assumes grew faster than what it")
    say("  settles. kind-of is the fourth map and is not a seam, which is why the .hm")
    say("  counts three where this file counts four.")
    say()
    say("  CONSCIOUSNESS IS PRIOR TO TIME -- DECLARED, AND NOT DERIVED. Until")
    say("  2026-09-21 this report said the claim was not stateable here, because Index")
    say("  carries no order. PRIORITY IS NOT ORDER: the claim needed a dependency")
    say("  between Medium and Index, which bearer-of supplies. Index still carries no")
    say("  order, no metric and no direction, and GC-6 is LARGER than it was, not")
    say("  smaller -- an assumption is a bigger commitment than a gap. What IS settled")
    say("  is that the asymmetry lives in the structures: MindModels refutes the")
    say("  converse, and the axioms still do not choose where a bridge lands.")
    say()
    say("  NO CALCULUS OF LANGUAGES IS BUILT HERE. language-of is partial on bridges")
    say("  by typing, so a language exists exactly where a bridge does, and the one")
    say("  result naming it costs NO LOGICAL AXIOM. Alphabets, productions, grammars,")
    say("  derivation relations and quotation are grounded-hypercalculi's language")
    say("  calculus, cited and not reproduced.")


def report_obligations(obligations: list[str], facts: list[str]) -> None:
    heading("Facts republished from the translation")
    for fact in facts:
        parts = fact.split("\t")
        say(f"  {parts[1]:<24} {parts[2]}")

    heading("Open obligations")
    say("  These are what the translation does NOT establish. The audit prints them")
    say("  on every run, and exit zero does not shorten this list.")
    say()
    for entry in obligations:
        _, ident, layer, status, summary, reason = entry.split("\t", 5)
        say(f"  [{status}] {layer} {ident}")
        say(f"      {summary}")
        for line in wrap(reason, 74):
            say(f"      {line}")
        say()
    say(f"  {len(obligations)} obligations recorded, none discharged by this run.")


def wrap(text: str, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    if current:
        lines.append(current)
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=600, help="per-subprocess bound in seconds")
    parser.add_argument("--lake", default=None, help="path to the Lake executable")
    parser.add_argument("--inventory-only", action="store_true", help="skip Lean entirely")
    parser.add_argument("--details", action="store_true", help="list every declared name")
    args = parser.parse_args(argv)

    say("hyperethics proof audit")
    say("=======================")
    say("Model checking confirms nothing universally; a single countermodel refutes")
    say("conclusively. A proof assistant checks that conclusions follow from")
    say("assumptions, and nothing here bears on whether the assumptions are true.")

    try:
        report_inventory(args.details)

        heading("Admitted proofs")
        admissions = check_admissions()
        if admissions:
            for entry in admissions:
                say(f"  {entry}")
            say()
            say(f"  {len(admissions)} admitted proof(s) remain.")
            say("  An admitted proof produces a usable theorem with nothing behind it.")
            say("  Open obligations belong in Hyperethics.OpenObligations as inert data,")
            say("  which cannot be applied to anything, rather than as `sorry`.")
            return 2
        say("  none. No `sorry`, no `admit`, no `native_decide`.")
        say("  Every open obligation is recorded as data in Hyperethics.OpenObligations,")
        say("  where it proves nothing and can be applied to nothing.")

        if args.inventory_only:
            say()
            say("Inventory only; Lean was not run. No proof was checked.")
            return 0

        lake = args.lake or shutil.which("lake")
        if lake is None:
            raise AuditFailure("lake not found on PATH; pass --lake PATH")

        heading("Build")
        run([lake, "build"], args.timeout, "lake build")

        heading("Kernel dependency report")
        output = run([lake, "env", "lean", "Audit.lean"], args.timeout, "lake env lean Audit.lean")
        deps, obligations, facts = parse_axiom_report(output)

        heading("Dependency check")
        check_dependencies(deps)

        report_operant(deps)
        report_entity_class(deps)
        report_mind_layer(deps)
        report_obligations(obligations, facts)

    except Timeout as error:
        say()
        say(f"TIMEOUT: {error}")
        return 124
    except AuditFailure as error:
        say()
        say(f"FAILED: {error}")
        return 1

    heading("Result")
    say("  The translation compiled, no proof is admitted, every derive rests on")
    say("  exactly the axioms the source attributes to it, every finite result rests")
    say("  on no hyperethics axiom, will-of is used by nothing, and medium-of,")
    say("  bearer-of and language-of are each used by exactly the results the source")
    say("  attributes them to.")
    say()
    n = len(SOURCE_LOGICAL_AXIOMS)
    say(f"  This does not establish that the {n} logical axioms are consistent or")
    say("  true, that the translation is faithful to the .hm sources, or that")
    say("  hyperethics is a correct moral theory. L3's GC-5, GC-6 and GC-13 remain")
    say("  open, and nothing here touches them; L4's GC-13 is a different criterion")
    say("  under the same number, and nothing here touches it either. GC-6 got")
    say("  LARGER on 2026-09-21, not smaller: the priority of consciousness over time")
    say("  is now assumed rather than absent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
