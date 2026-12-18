/-
Audit.lean
Kernel observations for the hyperethics proof audit.

Run with `lake env lean Audit.lean`, or through `python -u audit.py`, which is
what reads the markers below.

THIS FILE ADDS NO AXIOM AND PROVES NOTHING. It asks the kernel what each result
actually depends on and prints the answer. `#print axioms` is the only reliable
witness available: a docstring claiming a theorem uses two axioms is a claim, and
the kernel's dependency report is a fact.

The three questions it is asking:

  1. Do the L0 derives depend on exactly the axioms the source says they do?
     `orbitAfterFirst` should name `axImmanence` and NOT `axArchetypeSelf`;
     `orbitFirst` the reverse; `dSelfContained` both. That is the source's
     "neither alone suffices" claim about the OPERANT, checked at the level of
     which axiom does which step.

  2. Are the finite results free of the axioms they are about? An independence
     countermodel that depended on `axImmanence` would establish nothing. These
     should report Lean's own logical axioms only.

  3. Does anything depend on either seam? `Hyperethics.Seam.willOf` and
     `Hyperethics.Mind.mediumOf` are both assumed; `willOf` should appear
     nowhere, which is what GC-3 being undischarged looks like from inside the
     kernel. `mediumOf` is the one difference: L3's two bridge results name it,
     and are the only declarations anywhere that do, so the audit prices it
     rather than requiring it to be unused.

     WHERE THE UNUSED-SEAM CHECK LIVES, AND WHY IT MOVED. Before 2026-09-21 the
     entity layer sat above the will layer, so `Hyperethics.Seam` was reachable
     from it and unused there -- a real check. The renumbering put entity below
     will, which made the seam unreachable from L1 and the check vacuous. It is
     re-established at L3: `Hyperethics.L3Consciousness` imports the seam and
     names neither `Seam.willOf` nor `Entity.willRepresentationOf`, so the L3
     results below have the seam in scope and do not touch it.
-/

import Hyperethics

set_option pp.fullNames true

-- Knowing and believing, ideas and knowledge cascades; no layer axiom, no moral conclusion.
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.rowsAreAdmissible"
#print axioms Hyperethics.KnowledgeCascade.rowsAreAdmissible
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.classifyRecoversRow"
#print axioms Hyperethics.KnowledgeCascade.classifyRecoversRow
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.admissibleStanceIsItsRow"
#print axioms Hyperethics.KnowledgeCascade.admissibleStanceIsItsRow
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.sameCaseSameStance"
#print axioms Hyperethics.KnowledgeCascade.sameCaseSameStance
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.knownIffAllThree"
#print axioms Hyperethics.KnowledgeCascade.knownIffAllThree
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.knownImpliesTrueAndHeld"
#print axioms Hyperethics.KnowledgeCascade.knownImpliesTrueAndHeld
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.accessSeparatesKnowingFromLuck"
#print axioms Hyperethics.KnowledgeCascade.accessSeparatesKnowingFromLuck
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.falseIsNeverSeen"
#print axioms Hyperethics.KnowledgeCascade.falseIsNeverSeen
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.oneChannelCannotKnowFalseAndBelieve"
#print axioms Hyperethics.KnowledgeCascade.oneChannelCannotKnowFalseAndBelieve
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.fifthCaseSplitsChannels"
#print axioms Hyperethics.KnowledgeCascade.fifthCaseSplitsChannels
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.collapsedMindExcludesFifthCase"
#print axioms Hyperethics.KnowledgeCascade.collapsedMindExcludesFifthCase
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.fifthCaseClaimIsFalse"
#print axioms Hyperethics.KnowledgeCascade.fifthCaseClaimIsFalse
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.fifthCaseBeliefIsAFalseBelief"
#print axioms Hyperethics.KnowledgeCascade.fifthCaseBeliefIsAFalseBelief
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.treeMindIsAdmissibleAndConsistent"
#print axioms Hyperethics.KnowledgeCascade.treeMindIsAdmissibleAndConsistent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.treeMindKnowsFalseBelievesAnyway"
#print axioms Hyperethics.KnowledgeCascade.treeMindKnowsFalseBelievesAnyway
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.fifthCaseIsConsistentOnlyAcrossChannels"
#print axioms Hyperethics.KnowledgeCascade.fifthCaseIsConsistentOnlyAcrossChannels
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.ideaConsistencyIsBeliefConsistency"
#print axioms Hyperethics.KnowledgeCascade.ideaConsistencyIsBeliefConsistency
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.holdsIdeaIffRated"
#print axioms Hyperethics.KnowledgeCascade.holdsIdeaIffRated
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.ratingFaithful"
#print axioms Hyperethics.KnowledgeCascade.ratingFaithful
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.ratingNeedsConsistency"
#print axioms Hyperethics.KnowledgeCascade.ratingNeedsConsistency
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.cascadeMonotoneInSteps"
#print axioms Hyperethics.KnowledgeCascade.cascadeMonotoneInSteps
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.cascadeMonotoneInSeed"
#print axioms Hyperethics.KnowledgeCascade.cascadeMonotoneInSeed
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.cascadeSound"
#print axioms Hyperethics.KnowledgeCascade.cascadeSound
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.cascadeComplete"
#print axioms Hyperethics.KnowledgeCascade.cascadeComplete
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.reachTracesLayer"
#print axioms Hyperethics.KnowledgeCascade.reachTracesLayer
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.layerConfinement"
#print axioms Hyperethics.KnowledgeCascade.layerConfinement
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.crossingLayersNeedsACrossLink"
#print axioms Hyperethics.KnowledgeCascade.crossingLayersNeedsACrossLink
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.cascadesCanCrossLayers"
#print axioms Hyperethics.KnowledgeCascade.cascadesCanCrossLayers
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.longerCascadeKeepsRatedIdeas"
#print axioms Hyperethics.KnowledgeCascade.longerCascadeKeepsRatedIdeas
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.retractionNeedsNonMonotoneStages"
#print axioms Hyperethics.KnowledgeCascade.retractionNeedsNonMonotoneStages
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.invariantWillSurvivesAnyCascade"
#print axioms Hyperethics.KnowledgeCascade.invariantWillSurvivesAnyCascade
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.invariantWillLeavesDecisionToOtherInputs"
#print axioms Hyperethics.KnowledgeCascade.invariantWillLeavesDecisionToOtherInputs
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.conjectureIsNotForced"
#print axioms Hyperethics.KnowledgeCascade.conjectureIsNotForced
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:knowledge_cascade:Hyperethics.KnowledgeCascade.conjectureAllowsMovingVariableWills"
#print axioms Hyperethics.KnowledgeCascade.conjectureAllowsMovingVariableWills
#eval IO.println "HE_AXIOMS_END"

-- Informed consent over time, and wanting apart from consenting; no layer axiom.
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.staticMindNeverLearns"
#print axioms Hyperethics.InformedConsent.staticMindNeverLearns
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.learnedDefectPersists"
#print axioms Hyperethics.InformedConsent.learnedDefectPersists
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.learningNeedsALink"
#print axioms Hyperethics.InformedConsent.learningNeedsALink
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.believingAfterLearningSplitsChannels"
#print axioms Hyperethics.InformedConsent.believingAfterLearningSplitsChannels
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessWellformed"
#print axioms Hyperethics.InformedConsent.witnessWellformed
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessExperienceKnowsNothing"
#print axioms Hyperethics.InformedConsent.witnessExperienceKnowsNothing
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessKnowsAtConsent"
#print axioms Hyperethics.InformedConsent.witnessKnowsAtConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessKnowsAfterConsent"
#print axioms Hyperethics.InformedConsent.witnessKnowsAfterConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessCascadeAfterConsent"
#print axioms Hyperethics.InformedConsent.witnessCascadeAfterConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessFollowsCascade"
#print axioms Hyperethics.InformedConsent.witnessFollowsCascade
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessInformedAtConsent"
#print axioms Hyperethics.InformedConsent.witnessInformedAtConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessLearnsAtOne"
#print axioms Hyperethics.InformedConsent.witnessLearnsAtOne
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.informedConsentCanBeOverturned"
#print axioms Hyperethics.InformedConsent.informedConsentCanBeOverturned
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessKeepsBelievingAfterLearning"
#print axioms Hyperethics.InformedConsent.witnessKeepsBelievingAfterLearning
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.informedBindingIff"
#print axioms Hyperethics.InformedConsent.informedBindingIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.blindBindingIsNeverCovered"
#print axioms Hyperethics.InformedConsent.blindBindingIsNeverCovered
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.informationAloneLeavesCoverageOpen"
#print axioms Hyperethics.InformedConsent.informationAloneLeavesCoverageOpen
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.fullyWillfulIsTheSamePoint"
#print axioms Hyperethics.InformedConsent.fullyWillfulIsTheSamePoint
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.trueConsentIff"
#print axioms Hyperethics.InformedConsent.trueConsentIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.trueConsentIsAWant"
#print axioms Hyperethics.InformedConsent.trueConsentIsAWant
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.trueConsentIsGiven"
#print axioms Hyperethics.InformedConsent.trueConsentIsGiven
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.invarianceGapIsNeverAllowed"
#print axioms Hyperethics.InformedConsent.invarianceGapIsNeverAllowed
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.everyFormCanBeTrue"
#print axioms Hyperethics.InformedConsent.everyFormCanBeTrue
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.wantingWithoutConsenting"
#print axioms Hyperethics.InformedConsent.wantingWithoutConsenting
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.givenWithoutWillIsNotTrueConsent"
#print axioms Hyperethics.InformedConsent.givenWithoutWillIsNotTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.offByMissesOneAxis"
#print axioms Hyperethics.InformedConsent.offByMissesOneAxis
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.shortfallWithoutAllowanceIsNotTrueConsent"
#print axioms Hyperethics.InformedConsent.shortfallWithoutAllowanceIsNotTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.allowedShortfallIsTrueConsent"
#print axioms Hyperethics.InformedConsent.allowedShortfallIsTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.invarianceShortfallIsNeverTrueConsent"
#print axioms Hyperethics.InformedConsent.invarianceShortfallIsNeverTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.standingAgentBacks"
#print axioms Hyperethics.InformedConsent.standingAgentBacks
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.withdrawalEndsConsent"
#print axioms Hyperethics.InformedConsent.withdrawalEndsConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.withdrawalIsAlwaysOpen"
#print axioms Hyperethics.InformedConsent.withdrawalIsAlwaysOpen
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.causeIsIdleWhileUnrefuted"
#print axioms Hyperethics.InformedConsent.causeIsIdleWhileUnrefuted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.uninformedStepsWereNeverConsented"
#print axioms Hyperethics.InformedConsent.uninformedStepsWereNeverConsented
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.honestConsentHoldsFromTheCorrection"
#print axioms Hyperethics.InformedConsent.honestConsentHoldsFromTheCorrection
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.rejectionRetrogrades"
#print axioms Hyperethics.InformedConsent.rejectionRetrogrades
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.repaintingIsPermanent"
#print axioms Hyperethics.InformedConsent.repaintingIsPermanent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.deceptionVoidsFromTheStart"
#print axioms Hyperethics.InformedConsent.deceptionVoidsFromTheStart
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.deceptionStaysVoiding"
#print axioms Hyperethics.InformedConsent.deceptionStaysVoiding
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.manipulationAgainstAcceptanceVoids"
#print axioms Hyperethics.InformedConsent.manipulationAgainstAcceptanceVoids
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.acceptanceAnswersForThePast"
#print axioms Hyperethics.InformedConsent.acceptanceAnswersForThePast
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.acceptanceNeedsTheInvarianceWill"
#print axioms Hyperethics.InformedConsent.acceptanceNeedsTheInvarianceWill
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.gameWithdrawalIsProspective"
#print axioms Hyperethics.InformedConsent.gameWithdrawalIsProspective
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.standsWhileUnrefuted"
#print axioms Hyperethics.InformedConsent.standsWhileUnrefuted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.answersSurviveAnEarlierJudgment"
#print axioms Hyperethics.InformedConsent.answersSurviveAnEarlierJudgment
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.judgmentIsSettledWhileUnrefuted"
#print axioms Hyperethics.InformedConsent.judgmentIsSettledWhileUnrefuted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.laterJudgmentOnlyNarrowsPermission"
#print axioms Hyperethics.InformedConsent.laterJudgmentOnlyNarrowsPermission
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.laterPermissionWasPermissionThen"
#print axioms Hyperethics.InformedConsent.laterPermissionWasPermissionThen
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.honestPermissionIsExact"
#print axioms Hyperethics.InformedConsent.honestPermissionIsExact
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.manipulatedPermissionIsExact"
#print axioms Hyperethics.InformedConsent.manipulatedPermissionIsExact
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.manipulatedJudgmentIsSettledOnceLearned"
#print axioms Hyperethics.InformedConsent.manipulatedJudgmentIsSettledOnceLearned
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.permissionIsWithdrawnRetroactively"
#print axioms Hyperethics.InformedConsent.permissionIsWithdrawnRetroactively
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.consentNeedsAPresentHolder"
#print axioms Hyperethics.InformedConsent.consentNeedsAPresentHolder
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.aSetWillHoldsNoConsent"
#print axioms Hyperethics.InformedConsent.aSetWillHoldsNoConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.reportsChangeNoConsent"
#print axioms Hyperethics.InformedConsent.reportsChangeNoConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.withoutConsentTheActIsBarred"
#print axioms Hyperethics.InformedConsent.withoutConsentTheActIsBarred
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.mustDoIgnoresConsent"
#print axioms Hyperethics.InformedConsent.mustDoIgnoresConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.withoutAnUndertakingNothingIsOwed"
#print axioms Hyperethics.InformedConsent.withoutAnUndertakingNothingIsOwed
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.releaseEndsTheUndertaking"
#print axioms Hyperethics.InformedConsent.releaseEndsTheUndertaking
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.disrespectIsACrossing"
#print axioms Hyperethics.InformedConsent.disrespectIsACrossing
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.honestCrossingIsNotDisrespect"
#print axioms Hyperethics.InformedConsent.honestCrossingIsNotDisrespect
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.membershipIsTheDefault"
#print axioms Hyperethics.InformedConsent.membershipIsTheDefault
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.withdrawnAgentsAreOutsideTheSystem"
#print axioms Hyperethics.InformedConsent.withdrawnAgentsAreOutsideTheSystem
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.noAgentConsentsToItsOwnCreation"
#print axioms Hyperethics.InformedConsent.noAgentConsentsToItsOwnCreation
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.creationReachingTheCreatedIsForbidden"
#print axioms Hyperethics.InformedConsent.creationReachingTheCreatedIsForbidden
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.actsOnASetWillCrossIt"
#print axioms Hyperethics.InformedConsent.actsOnASetWillCrossIt
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.futurePeopleJudgeWhenReached"
#print axioms Hyperethics.InformedConsent.futurePeopleJudgeWhenReached
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.reachingEveryoneNeedsEveryone"
#print axioms Hyperethics.InformedConsent.reachingEveryoneNeedsEveryone
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.reachRuleIsNeeded"
#print axioms Hyperethics.InformedConsent.reachRuleIsNeeded
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.chainTrans"
#print axioms Hyperethics.ArtificialConduct.chainTrans
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.humanMadeIsArtificial"
#print axioms Hyperethics.ArtificialConduct.humanMadeIsArtificial
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.artificialityIsInherited"
#print axioms Hyperethics.ArtificialConduct.artificialityIsInherited
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.everyDescendantIsArtificial"
#print axioms Hyperethics.ArtificialConduct.everyDescendantIsArtificial
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.assemblyFromAnArtificialPartIsArtificial"
#print axioms Hyperethics.ArtificialConduct.assemblyFromAnArtificialPartIsArtificial
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.lawBindsEveryDescendant"
#print axioms Hyperethics.ArtificialConduct.lawBindsEveryDescendant
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.replicaInheritsTheLaw"
#print axioms Hyperethics.ArtificialConduct.replicaInheritsTheLaw
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.selfModificationKeepsArtificiality"
#print axioms Hyperethics.ArtificialConduct.selfModificationKeepsArtificiality
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.typeInvariantLawCannotBeEscaped"
#print axioms Hyperethics.ArtificialConduct.typeInvariantLawCannotBeEscaped
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.naturalEntitiesAreUnbound"
#print axioms Hyperethics.ArtificialConduct.naturalEntitiesAreUnbound
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.typeIndexedLawCanBeEscaped"
#print axioms Hyperethics.ArtificialConduct.typeIndexedLawCanBeEscaped
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.replicaIsBoundAndNeverConsented"
#print axioms Hyperethics.ArtificialConduct.replicaIsBoundAndNeverConsented
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.humansAreNeverArtificial"
#print axioms Hyperethics.ArtificialConduct.humansAreNeverArtificial
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.everyArtificialEntityHasAHumanOrigin"
#print axioms Hyperethics.ArtificialConduct.everyArtificialEntityHasAHumanOrigin
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:artificial_conduct:Hyperethics.ArtificialConduct.humanClauseIsNeeded"
#print axioms Hyperethics.ArtificialConduct.humanClauseIsNeeded
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.bindingNeedsHyperConsent"
#print axioms Hyperethics.InformedConsent.bindingNeedsHyperConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.hyperConsentNeedsTheInvarianceWill"
#print axioms Hyperethics.InformedConsent.hyperConsentNeedsTheInvarianceWill
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.rulesEnforceWhatWasAccepted"
#print axioms Hyperethics.InformedConsent.rulesEnforceWhatWasAccepted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.rationalAgentEnforcesWhatWasAccepted"
#print axioms Hyperethics.InformedConsent.rationalAgentEnforcesWhatWasAccepted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.allKnowingBenevolentRationalAgentMatchesTheRules"
#print axioms Hyperethics.InformedConsent.allKnowingBenevolentRationalAgentMatchesTheRules
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.faithfulRulesBindOnlyTrueConsent"
#print axioms Hyperethics.InformedConsent.faithfulRulesBindOnlyTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.witnessLearnsAfter"
#print axioms Hyperethics.InformedConsent.witnessLearnsAfter
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.debasementWithContinuity"
#print axioms Hyperethics.InformedConsent.debasementWithContinuity
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.rejectedCorrectionRetrogrades"
#print axioms Hyperethics.InformedConsent.rejectedCorrectionRetrogrades
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.deceptionReachesBackToTheStart"
#print axioms Hyperethics.InformedConsent.deceptionReachesBackToTheStart
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.acceptanceCarriesTheGame"
#print axioms Hyperethics.InformedConsent.acceptanceCarriesTheGame
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.theGameCanStillBeLeft"
#print axioms Hyperethics.InformedConsent.theGameCanStillBeLeft
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.manipulationOfAnotherKindVoids"
#print axioms Hyperethics.InformedConsent.manipulationOfAnotherKindVoids
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.enforcedNeedNotBeTrueConsent"
#print axioms Hyperethics.InformedConsent.enforcedNeedNotBeTrueConsent
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.benevolenceWithoutRationalityDeparts"
#print axioms Hyperethics.InformedConsent.benevolenceWithoutRationalityDeparts
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:informed_consent:Hyperethics.InformedConsent.wantOutlastsConsentInFifthCase"
#print axioms Hyperethics.InformedConsent.wantOutlastsConsentInFifthCase
#eval IO.println "HE_AXIOMS_END"

-- Four-state candidate translation; no real-source or moral conclusion.
#eval IO.println "HE_AXIOMS_BEGIN:alternative_evidence:Hyperethics.AlternativeEvidence.combineSupportedIff"
#print axioms Hyperethics.AlternativeEvidence.combineSupportedIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative_evidence:Hyperethics.AlternativeEvidence.aggregateSupportedIff"
#print axioms Hyperethics.AlternativeEvidence.aggregateSupportedIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative_evidence:Hyperethics.AlternativeEvidence.witnessIffAggregateSupported"
#print axioms Hyperethics.AlternativeEvidence.witnessIffAggregateSupported
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative_evidence:Hyperethics.AlternativeEvidence.distinctUncertaintyStates"
#print axioms Hyperethics.AlternativeEvidence.distinctUncertaintyStates
#eval IO.println "HE_AXIOMS_END"

-- Conditional alternative witness and finite scope/search counterexamples.
#eval IO.println "HE_AXIOMS_BEGIN:alternative:Hyperethics.AlternativeNecessity.witnessRefutesRelativeNecessity"
#print axioms Hyperethics.AlternativeNecessity.witnessRefutesRelativeNecessity
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative:Hyperethics.AlternativeNecessity.incompleteSearchCanMissWitness"
#print axioms Hyperethics.AlternativeNecessity.incompleteSearchCanMissWitness
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative:Hyperethics.AlternativeNecessity.coveredNoWorseLifts"
#print axioms Hyperethics.AlternativeNecessity.coveredNoWorseLifts
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:alternative:Hyperethics.AlternativeNecessity.scopedNoWorseCanHideOutsideBurden"
#print axioms Hyperethics.AlternativeNecessity.scopedNoWorseCanHideOutsideBurden
#eval IO.println "HE_AXIOMS_END"

-- L2 Section IV, 2026-10-19: the archetype architect. The module declares no
-- logical axiom, so every result below rests on none -- the same shape as L2's
-- own results, and the audit checks that they do not.
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.archetypeIsNotSingleton"
#print axioms Hyperethics.Architect.archetypeIsNotSingleton
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.archetypeNatureIsNotIdeology"
#print axioms Hyperethics.Architect.archetypeNatureIsNotIdeology
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.influenceDoesNotImplyLackOfDiscovery"
#print axioms Hyperethics.Architect.influenceDoesNotImplyLackOfDiscovery
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.archetypeNatureIsNotEvaluative"
#print axioms Hyperethics.Architect.archetypeNatureIsNotEvaluative
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.selfDecisionIsNotTransmitted"
#print axioms Hyperethics.Architect.selfDecisionIsNotTransmitted
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.influenceForbidsIndependentDiscovery"
#print axioms Hyperethics.Architect.influenceForbidsIndependentDiscovery
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.canonicalSatisfiesSectionFour"
#print axioms Hyperethics.Architect.canonicalSatisfiesSectionFour
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.twoArchitectsSatisfiesSectionFour"
#print axioms Hyperethics.Architect.twoArchitectsSatisfiesSectionFour
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.priorityClaimIsNotStatableHere"
#print axioms Hyperethics.Architect.priorityClaimIsNotStatableHere
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:architect:Hyperethics.Architect.declarationEndsWithThePriorityClaim"
#print axioms Hyperethics.Architect.declarationEndsWithThePriorityClaim
#eval IO.println "HE_AXIOMS_END"

-- Finite causal-identification countermodels; no empirical or ethical conclusion.
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.allNaturalTracesAgree"
#print axioms Hyperethics.CausalIdentification.allNaturalTracesAgree
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.sameTraceDifferentIntervention"
#print axioms Hyperethics.CausalIdentification.sameTraceDifferentIntervention
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.competingInterventionSeparatesRemovals"
#print axioms Hyperethics.CausalIdentification.competingInterventionSeparatesRemovals
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.redundantInterventionsNeedJointRemoval"
#print axioms Hyperethics.CausalIdentification.redundantInterventionsNeedJointRemoval
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.naturalMediationTracesAgree"
#print axioms Hyperethics.CausalIdentification.naturalMediationTracesAgree
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.sameTotalDifferentMediatorResponse"
#print axioms Hyperethics.CausalIdentification.sameTotalDifferentMediatorResponse
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.competingRouteMasksMediatorRestoration"
#print axioms Hyperethics.CausalIdentification.competingRouteMasksMediatorRestoration
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.naturalOutcomeTracesAgree"
#print axioms Hyperethics.CausalIdentification.naturalOutcomeTracesAgree
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.sameTotalDifferentOutcomeResponse"
#print axioms Hyperethics.CausalIdentification.sameTotalDifferentOutcomeResponse
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.naturalAbilityOpportunityTracesAgree"
#print axioms Hyperethics.CausalIdentification.naturalAbilityOpportunityTracesAgree
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.currentAccessWithdrawalSeparatesProxy"
#print axioms Hyperethics.CausalIdentification.currentAccessWithdrawalSeparatesProxy
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:causal:Hyperethics.CausalIdentification.learningAccessWithdrawalSeparatesLearning"
#print axioms Hyperethics.CausalIdentification.learningAccessWithdrawalSeparatesLearning
#eval IO.println "HE_AXIOMS_END"

-- Signature-level FRAME successor facts, not a native transition law.
#eval IO.println "HE_AXIOMS_BEGIN:transition:Hyperethics.SpaceTransition.sameFragmentDifferentSuccessor"
#print axioms Hyperethics.SpaceTransition.sameFragmentDifferentSuccessor
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:transition:Hyperethics.SpaceTransition.noStaticSpaceRepresentation"
#print axioms Hyperethics.SpaceTransition.noStaticSpaceRepresentation
#eval IO.println "HE_AXIOMS_END"

-- Finite numerator algebra, with no ethical calibration or native-space bridge.
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massEmptyDomain"
#print axioms Hyperethics.FiniteMeasure.massEmptyDomain
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massEmpty"
#print axioms Hyperethics.FiniteMeasure.massEmpty
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massDisjointUnion"
#print axioms Hyperethics.FiniteMeasure.massDisjointUnion
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massMono"
#print axioms Hyperethics.FiniteMeasure.massMono
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massPartition"
#print axioms Hyperethics.FiniteMeasure.massPartition
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.massPositiveIff"
#print axioms Hyperethics.FiniteMeasure.massPositiveIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.gainPositiveIff"
#print axioms Hyperethics.FiniteMeasure.gainPositiveIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.includedMassBalance"
#print axioms Hyperethics.FiniteMeasure.includedMassBalance
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.includedStrictIncreaseIff"
#print axioms Hyperethics.FiniteMeasure.includedStrictIncreaseIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.gainLossBalance"
#print axioms Hyperethics.FiniteMeasure.gainLossBalance
#eval IO.println "HE_AXIOMS_END"

-- Structural results for the FRAME formation application, not ethical axioms.
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.gainBounds"
#print axioms Hyperethics.FiniteMeasure.gainBounds
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.lossBounds"
#print axioms Hyperethics.FiniteMeasure.lossBounds
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.jointOutcomeContained"
#print axioms Hyperethics.FiniteMeasure.jointOutcomeContained
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.jointOutcomeExistsIff"
#print axioms Hyperethics.FiniteMeasure.jointOutcomeExistsIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:measure:Hyperethics.FiniteMeasure.emptyRelationNoOutcome"
#print axioms Hyperethics.FiniteMeasure.emptyRelationNoOutcome
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.robustIffRelated"
#print axioms Hyperethics.FormationOrder.robustIffRelated
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.productRefl"
#print axioms Hyperethics.FormationOrder.productRefl
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.productTrans"
#print axioms Hyperethics.FormationOrder.productTrans
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.productRobustIff"
#print axioms Hyperethics.FormationOrder.productRobustIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.repeatedSameDirectionIff"
#print axioms Hyperethics.FormationOrder.repeatedSameDirectionIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.repeatedOpposedIff"
#print axioms Hyperethics.FormationOrder.repeatedOpposedIff
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.opposedRepeatedForcesEquality"
#print axioms Hyperethics.FormationOrder.opposedRepeatedForcesEquality
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.orientedIncludedRefl"
#print axioms Hyperethics.FormationOrder.orientedIncludedRefl
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.orientedIncludedTrans"
#print axioms Hyperethics.FormationOrder.orientedIncludedTrans
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.crossingSeparators"
#print axioms Hyperethics.FormationOrder.crossingSeparators
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.monotoneTieAlwaysExists"
#print axioms Hyperethics.FormationOrder.monotoneTieAlwaysExists
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.includedRefl"
#print axioms Hyperethics.FormationOrder.includedRefl
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.includedTrans"
#print axioms Hyperethics.FormationOrder.includedTrans
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.includedAntisymm"
#print axioms Hyperethics.FormationOrder.includedAntisymm
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.crossingLeftNotIncluded"
#print axioms Hyperethics.FormationOrder.crossingLeftNotIncluded
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.crossingRightNotIncluded"
#print axioms Hyperethics.FormationOrder.crossingRightNotIncluded
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.inclusionIsNotTotal"
#print axioms Hyperethics.FormationOrder.inclusionIsNotTotal
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.exposureDoesNotRequireCorruption"
#print axioms Hyperethics.FormationOrder.exposureDoesNotRequireCorruption
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.historicalWitnessPersists"
#print axioms Hyperethics.FormationOrder.historicalWitnessPersists
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:formation:Hyperethics.FormationOrder.recoveryDoesNotEraseHistory"
#print axioms Hyperethics.FormationOrder.recoveryDoesNotEraseHistory
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L0 derives: proved FROM the axioms. Each should name exactly its own.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.orbitFirst"
#print axioms Hyperethics.orbitFirst
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.orbitAfterFirst"
#print axioms Hyperethics.orbitAfterFirst
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.dSelfContained"
#print axioms Hyperethics.dSelfContained
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.dNoExterior"
#print axioms Hyperethics.dNoExterior
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.dAuthorshipExposure"
#print axioms Hyperethics.dAuthorshipExposure
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.dTwoBearers"
#print axioms Hyperethics.dTwoBearers
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.archetypeIsArchetypal"
#print axioms Hyperethics.archetypeIsArchetypal
#eval IO.println "HE_AXIOMS_END"

-- The one derive priced at the fifth L0 axiom, and at nothing else. Added later
-- on 2026-09-23, with the corrected axiom.
#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.dArchetypeCreatesCreate"
#print axioms Hyperethics.dArchetypeCreatesCreate
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- Independence: finite, and must be free of every hyperethics axiom.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.minimalIsModel"
#print axioms Hyperethics.Independence.minimalIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.minimalOperant"
#print axioms Hyperethics.Independence.minimalOperant
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.axiomsAreIndependent"
#print axioms Hyperethics.Independence.axiomsAreIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.withoutImmanenceBreaksOperant"
#print axioms Hyperethics.Independence.withoutImmanenceBreaksOperant
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.withoutImmanenceEscapesAtWorld"
#print axioms Hyperethics.Independence.withoutImmanenceEscapesAtWorld
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.withoutArchetypeSelfBreaksOperant"
#print axioms Hyperethics.Independence.withoutArchetypeSelfBreaksOperant
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Independence.withoutArchetypeSelfEscapesAtSource"
#print axioms Hyperethics.Independence.withoutArchetypeSelfEscapesAtSource
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- Countermodels: the two conclusive refutations, and the separating model.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.separatingIsModel"
#print axioms Hyperethics.Countermodels.separatingIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.separatingRefutesUniversalImmanence"
#print axioms Hyperethics.Countermodels.separatingRefutesUniversalImmanence
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.rivalIsNotArchetypal"
#print axioms Hyperethics.Countermodels.rivalIsNotArchetypal
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.separatingKeepsOperant"
#print axioms Hyperethics.Countermodels.separatingKeepsOperant
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.orbitIsModel"
#print axioms Hyperethics.Countermodels.orbitIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.orbitKeepsDepthTwo"
#print axioms Hyperethics.Countermodels.orbitKeepsDepthTwo
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.orbitRefutesDepthThree"
#print axioms Hyperethics.Countermodels.orbitRefutesDepthThree
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.orbitWitnessIsArchetype"
#print axioms Hyperethics.Countermodels.orbitWitnessIsArchetype
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.orbitKeepsOperant"
#print axioms Hyperethics.Countermodels.orbitKeepsOperant
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.reflexiveOtherIsModel"
#print axioms Hyperethics.Countermodels.reflexiveOtherIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.reflexiveOtherIsNotNonidentity"
#print axioms Hyperethics.Countermodels.reflexiveOtherIsNotNonidentity
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.derivesHoldInSeparating"
#print axioms Hyperethics.Countermodels.derivesHoldInSeparating
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.Countermodels.derivesHoldInOrbit"
#print axioms Hyperethics.Countermodels.derivesHoldInOrbit
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- OneRealm: finite, and must be free of every hyperethics axiom. The smallest
-- model, and the three strengths of a created archetype. Added 2026-09-23.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.onlyRealm"
#print axioms Hyperethics.OneRealm.onlyRealm
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmIsModel"
#print axioms Hyperethics.OneRealm.oneRealmIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.noStructureIsEmpty"
#print axioms Hyperethics.OneRealm.noStructureIsEmpty
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmIsTheOnlyOne"
#print axioms Hyperethics.OneRealm.oneRealmIsTheOnlyOne
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmArchetypeCreatesItself"
#print axioms Hyperethics.OneRealm.oneRealmArchetypeCreatesItself
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmCreateIsThatAct"
#print axioms Hyperethics.OneRealm.oneRealmCreateIsThatAct
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmRecreatesCreate"
#print axioms Hyperethics.OneRealm.oneRealmRecreatesCreate
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmTwoBearersAreOneRealm"
#print axioms Hyperethics.OneRealm.oneRealmTwoBearersAreOneRealm
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmOtherIsNotNonidentity"
#print axioms Hyperethics.OneRealm.oneRealmOtherIsNotNonidentity
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmKeepsTheDerives"
#print axioms Hyperethics.OneRealm.oneRealmKeepsTheDerives
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.nonidentityKeepsTheArchetypeUncreated"
#print axioms Hyperethics.OneRealm.nonidentityKeepsTheArchetypeUncreated
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.nonidentityNeedsTwoRealms"
#print axioms Hyperethics.OneRealm.nonidentityNeedsTwoRealms
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.minimalIsTheSmallestUnderTheClose"
#print axioms Hyperethics.OneRealm.minimalIsTheSmallestUnderTheClose
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.readingsAreNested"
#print axioms Hyperethics.OneRealm.readingsAreNested
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdArchetypeIsOtherThanItself"
#print axioms Hyperethics.OneRealm.createdArchetypeIsOtherThanItself
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdArchetypeNeedsNoSelfAxiom"
#print axioms Hyperethics.OneRealm.createdArchetypeNeedsNoSelfAxiom
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.selfCreationRecurs"
#print axioms Hyperethics.OneRealm.selfCreationRecurs
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.selfCreationReturnsAtEveryDepth"
#print axioms Hyperethics.OneRealm.selfCreationReturnsAtEveryDepth
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.collapsedCreationIsRecreated"
#print axioms Hyperethics.OneRealm.collapsedCreationIsRecreated
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.collapsedCreationExposesAtEveryDepth"
#print axioms Hyperethics.OneRealm.collapsedCreationExposesAtEveryDepth
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmRecreatesItself"
#print axioms Hyperethics.OneRealm.oneRealmRecreatesItself
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmExposesAtEveryDepth"
#print axioms Hyperethics.OneRealm.oneRealmExposesAtEveryDepth
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdByAnotherIsModel"
#print axioms Hyperethics.OneRealm.createdByAnotherIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdByAnotherStaysAtWorld"
#print axioms Hyperethics.OneRealm.createdByAnotherStaysAtWorld
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdByAnotherNeverRecreatesTheArchetype"
#print axioms Hyperethics.OneRealm.createdByAnotherNeverRecreatesTheArchetype
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdByAnotherRefutesRecreation"
#print axioms Hyperethics.OneRealm.createdByAnotherRefutesRecreation
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.selfCreatingIsModel"
#print axioms Hyperethics.OneRealm.selfCreatingIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.selfCreatingRefutesCollapse"
#print axioms Hyperethics.OneRealm.selfCreatingRefutesCollapse
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.createdIsUndecided"
#print axioms Hyperethics.OneRealm.createdIsUndecided
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.otherAtTheArchetypeIsUndecided"
#print axioms Hyperethics.OneRealm.otherAtTheArchetypeIsUndecided
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneStepReturnIsUndecided"
#print axioms Hyperethics.OneRealm.oneStepReturnIsUndecided
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.oneRealmHasOneOperation"
#print axioms Hyperethics.OneRealm.oneRealmHasOneOperation
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OneRealm.realmsCannotCarryEveryOperation"
#print axioms Hyperethics.OneRealm.realmsCannotCarryEveryOperation
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- OperationModels: finite, and must be free of every hyperethics axiom. The
-- fifth L0 axiom over finite structures: that it says nothing about realms,
-- that the archetype creates `create` in every model of it, the one-element
-- model, only-and-every refuted, and independence. Added 2026-09-23, and
-- rewritten later that day for the corrected axiom.
-- `axArchetypeCreatesOperationsAndValues` itself must appear in the report of
-- `dArchetypeCreatesCreate` and in no other report in this file, and the audit
-- fails otherwise. (It said "in NONE of the reports" until the correction.)
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.withOperationsKeepsTheRealms"
#print axioms Hyperethics.OperationModels.withOperationsKeepsTheRealms
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.withOperationsIsL0Model"
#print axioms Hyperethics.OperationModels.withOperationsIsL0Model
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.transfer"
#print axioms Hyperethics.OperationModels.transfer
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.archetypeCreatesCreateInEveryModel"
#print axioms Hyperethics.OperationModels.archetypeCreatesCreateInEveryModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.theFourDoNotGiveTheDerive"
#print axioms Hyperethics.OperationModels.theFourDoNotGiveTheDerive
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.oneElementIsL0Model"
#print axioms Hyperethics.OperationModels.oneElementIsL0Model
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.oneElementIsTheOnlyOne"
#print axioms Hyperethics.OperationModels.oneElementIsTheOnlyOne
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.oneElementCreatesItselfAndCreate"
#print axioms Hyperethics.OperationModels.oneElementCreatesItselfAndCreate
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.everyOneElementModelCreatesItselfAndCreate"
#print axioms Hyperethics.OperationModels.everyOneElementModelCreatesItselfAndCreate
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.theTwoHalvesComeApart"
#print axioms Hyperethics.OperationModels.theTwoHalvesComeApart
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.realmsDecideNeither"
#print axioms Hyperethics.OperationModels.realmsDecideNeither
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.oneRealmForcesBoth"
#print axioms Hyperethics.OperationModels.oneRealmForcesBoth
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.realmsDoNotDecideTheFifth"
#print axioms Hyperethics.OperationModels.realmsDoNotDecideTheFifth
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.theHalvesOfTheFifthAreIndependent"
#print axioms Hyperethics.OperationModels.theHalvesOfTheFifthAreIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.whyTheHalvesAreStatedApart"
#print axioms Hyperethics.OperationModels.whyTheHalvesAreStatedApart
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:finite:Hyperethics.OperationModels.fiveAxiomsAreIndependent"
#print axioms Hyperethics.OperationModels.fiveAxiomsAreIndependent
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L2 will: concrete data. Must be free of every hyperethics axiom, INCLUDING
-- the seam. That these share no axiom with the L0 derives above is the seam,
-- reported by the kernel rather than asserted in a docstring.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.willIsTheProduct"
#print axioms Hyperethics.Will.willIsTheProduct
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.temporalChainIsTheTimeAxis"
#print axioms Hyperethics.Will.temporalChainIsTheTimeAxis
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.invarianceIsNotFixedByTimeAndRelation"
#print axioms Hyperethics.Will.invarianceIsNotFixedByTimeAndRelation
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.timeIsNotFixedByRelationAndInvariance"
#print axioms Hyperethics.Will.timeIsNotFixedByRelationAndInvariance
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.progressionIsNotFixedByTimeAndInvariance"
#print axioms Hyperethics.Will.progressionIsNotFixedByTimeAndInvariance
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.vowAndMoodDifferOnEveryAxis"
#print axioms Hyperethics.Will.vowAndMoodDifferOnEveryAxis
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.habitIsNeitherVowNorMood"
#print axioms Hyperethics.Will.habitIsNeitherVowNorMood
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.habitSpansInvariance"
#print axioms Hyperethics.Will.habitSpansInvariance
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.representationDoesNotEntailSourcing"
#print axioms Hyperethics.Will.representationDoesNotEntailSourcing
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.defaultEntityIsTheWitness"
#print axioms Hyperethics.Will.defaultEntityIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.onlyTheSourceDecides"
#print axioms Hyperethics.Will.onlyTheSourceDecides
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:will:Hyperethics.Will.exactlyOneCanonicalOperator"
#print axioms Hyperethics.Will.exactlyOneCanonicalOperator
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L1 entity derives: proved FROM the three L1 axioms. The COMBINATIONS are the
-- layer's content, so the table in audit.py records three different ones and the
-- kernel is asked to confirm each.
--
-- Only dEntityViaTomIsLinguistic should name axTomViaLanguage. That is
-- d-entity-via-tom-is-linguistic restated as a fact about dependencies: a reader
-- who rejects the language assumption loses exactly one result and keeps three.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dEntityDecides"
#print axioms Hyperethics.Entity.dEntityDecides
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dEntitySubjectifiable"
#print axioms Hyperethics.Entity.dEntitySubjectifiable
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dTomDeciderIsEntity"
#print axioms Hyperethics.Entity.dTomDeciderIsEntity
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dEntityViaTomIsLinguistic"
#print axioms Hyperethics.Entity.dEntityViaTomIsLinguistic
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dWillRepresentableDecides"
#print axioms Hyperethics.Entity.dWillRepresentableDecides
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dWillRepresentableIsSubjectifiable"
#print axioms Hyperethics.Entity.dWillRepresentableIsSubjectifiable
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dEntityHasAWillRepresentation"
#print axioms Hyperethics.Entity.dEntityHasAWillRepresentation
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Entity.dTomDeciderHasAWillRepresentation"
#print axioms Hyperethics.Entity.dTomDeciderHasAWillRepresentation
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L1 entity models: finite, and must be free of every hyperethics axiom. A
-- separation proved from the axioms it separates would establish nothing, and
-- Hyperethics.EntityModels imports nothing at all so that it cannot.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.canonicalIsModel"
#print axioms Hyperethics.EntityModels.canonicalIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.canonicalKeepsTheDerives"
#print axioms Hyperethics.EntityModels.canonicalKeepsTheDerives
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.linguisticOnlyIsModel"
#print axioms Hyperethics.EntityModels.linguisticOnlyIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.decidingIsCheap"
#print axioms Hyperethics.EntityModels.decidingIsCheap
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.opaqueDeciderIsTheWitness"
#print axioms Hyperethics.EntityModels.opaqueDeciderIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.subjectifiabilityDoesNotDecide"
#print axioms Hyperethics.EntityModels.subjectifiabilityDoesNotDecide
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.inertSubjectIsTheWitness"
#print axioms Hyperethics.EntityModels.inertSubjectIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.bothLimbsAreLoadBearing"
#print axioms Hyperethics.EntityModels.bothLimbsAreLoadBearing
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.theClassIsNotLanguageBound"
#print axioms Hyperethics.EntityModels.theClassIsNotLanguageBound
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.nonlinguisticSubjectIsTheWitness"
#print axioms Hyperethics.EntityModels.nonlinguisticSubjectIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.theAxiomsDoNotSettleTheReading"
#print axioms Hyperethics.EntityModels.theAxiomsDoNotSettleTheReading
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.theAxiomsAreIndependent"
#print axioms Hyperethics.EntityModels.theAxiomsAreIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.droppingLanguageBreaksTheRoute"
#print axioms Hyperethics.EntityModels.droppingLanguageBreaksTheRoute
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.theCountsShowBothGaps"
#print axioms Hyperethics.EntityModels.theCountsShowBothGaps
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.droppingTheRouteLosesTheProgramCase"
#print axioms Hyperethics.EntityModels.droppingTheRouteLosesTheProgramCase
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.withoutEntityIsWillRepresentableFailsItsOwn"
#print axioms Hyperethics.EntityModels.withoutEntityIsWillRepresentableFailsItsOwn
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.withoutEntityIsWillRepresentableKeepsRest"
#print axioms Hyperethics.EntityModels.withoutEntityIsWillRepresentableKeepsRest
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.droppingTheCoextensionAdmitsANonDecider"
#print axioms Hyperethics.EntityModels.droppingTheCoextensionAdmitsANonDecider
#eval IO.println "HE_AXIOMS_END"
#eval IO.println "HE_AXIOMS_BEGIN:entity:Hyperethics.EntityModels.theTwoReadingsComeApart"
#print axioms Hyperethics.EntityModels.theTwoReadingsComeApart
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L3 mind derives: proved FROM the six L3 axioms, and -- for two of them --
-- from L1's as well.
--
-- THIS IS WHAT THE 2026-09-21 RENUMBERING EARNED, and it is the only place in
-- the translation where it can be seen. Under the old ordering the entity class
-- sat above the will layer and nothing consumed it. Here
-- dCointeractedEntityDecides names Entity.axEntityClass and
-- dCointeractedEntityIsWillRepresentable names Entity.axEntityIsWillRepresentable,
-- so L1's axioms appear inside L3's results and a reader does not have to take
-- the layering on trust.
--
-- Only the two bridge results should name Mind.mediumOf. That is the second seam
-- priced: a reader who rejects it loses two results and keeps eight.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dMindIsConscious"
#print axioms Hyperethics.Mind.dMindIsConscious
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dMindConverges"
#print axioms Hyperethics.Mind.dMindConverges
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dCointeractorIsAMind"
#print axioms Hyperethics.Mind.dCointeractorIsAMind
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dCointeractedEntityIsAnEntity"
#print axioms Hyperethics.Mind.dCointeractedEntityIsAnEntity
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dCointeractedEntityDecides"
#print axioms Hyperethics.Mind.dCointeractedEntityDecides
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dCointeractedEntityIsWillRepresentable"
#print axioms Hyperethics.Mind.dCointeractedEntityIsWillRepresentable
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dBridgedIsAMind"
#print axioms Hyperethics.Mind.dBridgedIsAMind
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dWillfieldModelingBridges"
#print axioms Hyperethics.Mind.dWillfieldModelingBridges
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dWillfieldModeledEntityHasAMindedMedium"
#print axioms Hyperethics.Mind.dWillfieldModeledEntityHasAMindedMedium
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dPointwiseBridgeIsABridge"
#print axioms Hyperethics.Mind.dPointwiseBridgeIsABridge
#eval IO.println "HE_AXIOMS_END"

-- The second L3 declaration, 2026-09-21: thought, the reality taxonomy, the
-- language grounding, and the priority of consciousness over time.
--
-- dThoughtEntailsConsciousness is the one to read first. It is the longest chain
-- in the package -- three axioms -- and it is the reason thought sits at L3
-- rather than in a layer of its own.

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dTimeIsConsciousBorne"
#print axioms Hyperethics.Mind.dTimeIsConsciousBorne
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dPointwiseBridgeHasAConsciousBearer"
#print axioms Hyperethics.Mind.dPointwiseBridgeHasAConsciousBearer
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dThinkerIsAMind"
#print axioms Hyperethics.Mind.dThinkerIsAMind
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dThoughtHasAConstructor"
#print axioms Hyperethics.Mind.dThoughtHasAConstructor
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dThoughtEntailsConsciousness"
#print axioms Hyperethics.Mind.dThoughtEntailsConsciousness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dThoughtIsAreal"
#print axioms Hyperethics.Mind.dThoughtIsAreal
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dWillfieldModeledEntityIsLinguistic"
#print axioms Hyperethics.Mind.dWillfieldModeledEntityIsLinguistic
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dBridgeHasALanguage"
#print axioms Hyperethics.Mind.dBridgeHasALanguage
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dReflectionInThoughtIsMinded"
#print axioms Hyperethics.Mind.dReflectionInThoughtIsMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dReflectionInLanguageIsMinded"
#print axioms Hyperethics.Mind.dReflectionInLanguageIsMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dReflectionIsMinded"
#print axioms Hyperethics.Mind.dReflectionIsMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dReflectionInThoughtIsAreal"
#print axioms Hyperethics.Mind.dReflectionInThoughtIsAreal
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Mind.dReflectionInLanguageHasALanguage"
#print axioms Hyperethics.Mind.dReflectionInLanguageHasALanguage
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L3 mind models: finite, and must be free of every hyperethics axiom.
-- Hyperethics.MindModels imports only Hyperethics.EntityModels, which declares
-- no axiom and imports nothing, so a separation proved from the axioms it
-- separates is not available here.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.canonicalIsModel"
#print axioms Hyperethics.MindModels.canonicalIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.canonicalKeepsTheDerives"
#print axioms Hyperethics.MindModels.canonicalKeepsTheDerives
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.concretizedIsModel"
#print axioms Hyperethics.MindModels.concretizedIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.solitaryIsModel"
#print axioms Hyperethics.MindModels.solitaryIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.solitaryKeepsTheDerives"
#print axioms Hyperethics.MindModels.solitaryKeepsTheDerives
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.bothLimbsAreLoadBearing"
#print axioms Hyperethics.MindModels.bothLimbsAreLoadBearing
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theLimbWitnesses"
#print axioms Hyperethics.MindModels.theLimbWitnesses
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.selfModelingIsCheap"
#print axioms Hyperethics.MindModels.selfModelingIsCheap
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.selfModelingMindIsTheWitness"
#print axioms Hyperethics.MindModels.selfModelingMindIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theAxiomsDoNotSettleWhereABridgeLands"
#print axioms Hyperethics.MindModels.theAxiomsDoNotSettleWhereABridgeLands
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theBridgeWitnesses"
#print axioms Hyperethics.MindModels.theBridgeWitnesses
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theBridgeIsNotSymmetric"
#print axioms Hyperethics.MindModels.theBridgeIsNotSymmetric
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theAsymmetricBridgeIsTheWitness"
#print axioms Hyperethics.MindModels.theAsymmetricBridgeIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.everyEntityIsNotMinded"
#print axioms Hyperethics.MindModels.everyEntityIsNotMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.nonlinguisticSubjectIsSituatedInANonMind"
#print axioms Hyperethics.MindModels.nonlinguisticSubjectIsSituatedInANonMind
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.everyMindPairIsNotBridged"
#print axioms Hyperethics.MindModels.everyMindPairIsNotBridged
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.cointeractionIsNotForced"
#print axioms Hyperethics.MindModels.cointeractionIsNotForced
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.allThreeCointeractionsAreAdmitted"
#print axioms Hyperethics.MindModels.allThreeCointeractionsAreAdmitted
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theAxiomsAreIndependent"
#print axioms Hyperethics.MindModels.theAxiomsAreIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theIndependenceStructuresKeepL1"
#print axioms Hyperethics.MindModels.theIndependenceStructuresKeepL1
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.droppingTheEntityRequirementKeepsDecidingAndLosesTheRest"
#print axioms Hyperethics.MindModels.droppingTheEntityRequirementKeepsDecidingAndLosesTheRest
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.droppingTheWillfieldRouteLosesTheBridge"
#print axioms Hyperethics.MindModels.droppingTheWillfieldRouteLosesTheBridge
#eval IO.println "HE_AXIOMS_END"

-- The second declaration's separations. Each must rest on no hyperethics axiom,
-- for the reason every finite result here must: a countermodel proved from the
-- axioms it separates establishes nothing.

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.consciousnessIsNotTimed"
#print axioms Hyperethics.MindModels.consciousnessIsNotTimed
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theUnborneConsciousMediumIsTheWitness"
#print axioms Hyperethics.MindModels.theUnborneConsciousMediumIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.everyMindDoesNotThink"
#print axioms Hyperethics.MindModels.everyMindDoesNotThink
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theNonThinkingMindIsTheWitness"
#print axioms Hyperethics.MindModels.theNonThinkingMindIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.aThoughtCannotExistWithoutAConsciousness"
#print axioms Hyperethics.MindModels.aThoughtCannotExistWithoutAConsciousness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.arealityIsNotThought"
#print axioms Hyperethics.MindModels.arealityIsNotThought
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theUnprojectedArealityIsTheWitness"
#print axioms Hyperethics.MindModels.theUnprojectedArealityIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theFourKindsAreDistinct"
#print axioms Hyperethics.MindModels.theFourKindsAreDistinct
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.allFourKindsAreInhabited"
#print axioms Hyperethics.MindModels.allFourKindsAreInhabited
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.thoughtIsNotLinguistic"
#print axioms Hyperethics.MindModels.thoughtIsNotLinguistic
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theBridgeLandsOnL1sLanguage"
#print axioms Hyperethics.MindModels.theBridgeLandsOnL1sLanguage
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.aNonLinguisticEntitySurvives"
#print axioms Hyperethics.MindModels.aNonLinguisticEntitySurvives
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.selfBridgedIsModel"
#print axioms Hyperethics.MindModels.selfBridgedIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.reflectiveIsModel"
#print axioms Hyperethics.MindModels.reflectiveIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.thoughtReflectionIsNotLinguistic"
#print axioms Hyperethics.MindModels.thoughtReflectionIsNotLinguistic
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theThoughtOnlyReflectorIsTheWitness"
#print axioms Hyperethics.MindModels.theThoughtOnlyReflectorIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.languageReflectionIsNotThoughtful"
#print axioms Hyperethics.MindModels.languageReflectionIsNotThoughtful
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theLanguageOnlyReflectorIsTheWitness"
#print axioms Hyperethics.MindModels.theLanguageOnlyReflectorIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theTwoRegistersAreIndependent"
#print axioms Hyperethics.MindModels.theTwoRegistersAreIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.bothRegistersAtOnce"
#print axioms Hyperethics.MindModels.bothRegistersAtOnce
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.selfModelingIsNotReflection"
#print axioms Hyperethics.MindModels.selfModelingIsNotReflection
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theCheapSelfModelerDoesNotReflect"
#print axioms Hyperethics.MindModels.theCheapSelfModelerDoesNotReflect
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.everyMindDoesNotReflect"
#print axioms Hyperethics.MindModels.everyMindDoesNotReflect
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theNonReflectingMindIsTheWitness"
#print axioms Hyperethics.MindModels.theNonReflectingMindIsTheWitness
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.fewerReflectThanAreMinds"
#print axioms Hyperethics.MindModels.fewerReflectThanAreMinds
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.theCountsShowBothLimbsBite"
#print axioms Hyperethics.MindModels.theCountsShowBothLimbsBite
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.mostModelOnlyThemselves"
#print axioms Hyperethics.MindModels.mostModelOnlyThemselves
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:mind:Hyperethics.MindModels.every4IsComplete"
#print axioms Hyperethics.MindModels.every4IsComplete
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
-- L4 consent derives: proved FROM the thirteen L4 axioms, and -- for three of
-- them -- from an axiom of L3 as well. THE SECOND COLUMN IS WHAT THIS SECTION
-- IS FOR. (TWELVE UNTIL 2026-09-22, when Section V added one axiom and one
-- derive.)
--
-- Two rungs reach minds, and the kernel is what shows they reach them
-- SEPARATELY: `dConsentIsMinded` and `dMetaConsentIsMinded` share their last
-- step and take DIFFERENT axioms of this layer for their first, because nothing
-- says a meta-consented pair ever consented. A single axiom under both would
-- have collapsed the ladder into one rung without anyone editing the prose.
--
-- `dGoodAndBadAreOperations` should report NO LOGICAL AXIOM AT ALL. That is not
-- a gap in the translation: goodness and badness get a direction on every space
-- from the totality of `direction-of` and from nothing else, which is exactly
-- how little the word "measurable" has been answered by. An earlier statement
-- of it was vacuous -- satisfiable by any inhabited `Direction` -- and the
-- rewrite is recorded in the theorem's own docstring.
--
-- `dStandingHasOneSource` should report ONE LOGICAL AXIOM, its own. That is
-- the singularity as a dependency: every route to standing runs through
-- responsibility, and the report shows no rung, no frame and no lower layer on
-- the way. It is also the only result here that names `normStanding`, and the
-- audit fails if a second one appears.
--
-- ConsentModels.lean now checks one finite L4 structure and refutes the
-- standing converse. This section still proves no thirteen-axiom independence.
-- ===========================================================================

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dConsentCannotBeWaived"
#print axioms Hyperethics.Consent.dConsentCannotBeWaived
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dConsentIsMinded"
#print axioms Hyperethics.Consent.dConsentIsMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dConsentHasALanguage"
#print axioms Hyperethics.Consent.dConsentHasALanguage
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dMetaConsentIsMinded"
#print axioms Hyperethics.Consent.dMetaConsentIsMinded
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dMetaConsentHasAnAuthority"
#print axioms Hyperethics.Consent.dMetaConsentHasAnAuthority
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dOperationsReachOnlyMinds"
#print axioms Hyperethics.Consent.dOperationsReachOnlyMinds
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dGoodAndBadAreOperations"
#print axioms Hyperethics.Consent.dGoodAndBadAreOperations
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dUltimateGoodNeedsNoGuard"
#print axioms Hyperethics.Consent.dUltimateGoodNeedsNoGuard
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dNegativeBeforeWeighing"
#print axioms Hyperethics.Consent.dNegativeBeforeWeighing
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dUltimateBadIsGroundFailure"
#print axioms Hyperethics.Consent.dUltimateBadIsGroundFailure
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:derive:Hyperethics.Consent.dStandingHasOneSource"
#print axioms Hyperethics.Consent.dStandingHasOneSource
#eval IO.println "HE_AXIOMS_END"

-- ===========================================================================
#eval IO.println "HE_AXIOMS_BEGIN:consent_model:Hyperethics.ConsentModels.canonicalIsModel"
#print axioms Hyperethics.ConsentModels.canonicalIsModel
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:consent_model:Hyperethics.ConsentModels.responsibilityDoesNotGrantStanding"
#print axioms Hyperethics.ConsentModels.responsibilityDoesNotGrantStanding
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:consent_model:Hyperethics.ConsentModels.standingRouteIsNonvacuous"
#print axioms Hyperethics.ConsentModels.standingRouteIsNonvacuous
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:consent_model:Hyperethics.ConsentModels.standingAxiomIsIndependent"
#print axioms Hyperethics.ConsentModels.standingAxiomIsIndependent
#eval IO.println "HE_AXIOMS_END"

#eval IO.println "HE_AXIOMS_BEGIN:consent_model:Hyperethics.ConsentModels.operationsDistinctnessIsIndependent"
#print axioms Hyperethics.ConsentModels.operationsDistinctnessIsIndependent
#eval IO.println "HE_AXIOMS_END"

-- Computed facts the audit republishes, so that the numbers in the report come
-- from the translation rather than from a person retyping them.
-- ===========================================================================

#eval IO.println ("HE_FACT\twill-axes\t" ++ toString Hyperethics.Will.axes.length)
#eval IO.println ("HE_FACT\ttime-positions\t" ++ toString Hyperethics.Will.temporalChain.length)
#eval IO.println ("HE_FACT\tinvariance-positions\t" ++
  toString Hyperethics.Will.invariances.length)
#eval IO.println ("HE_FACT\tprofiles\t" ++ toString Hyperethics.Will.profiles.length)
#eval IO.println ("HE_FACT\ttrue-moral-operators\t" ++
  toString (Hyperethics.Will.profiles.filter
    (fun p => Hyperethics.Will.isTrueMoralOperator p)).length)
#eval IO.println ("HE_FACT\tentity-objects\t" ++ toString Hyperethics.EntityModels.carrier.length)
#eval IO.println ("HE_FACT\tentities\t" ++ toString Hyperethics.EntityModels.entityCount)
#eval IO.println ("HE_FACT\tdeciders\t" ++ toString Hyperethics.EntityModels.deciderCount)
#eval IO.println ("HE_FACT\tlinguistic-entities\t" ++ toString Hyperethics.EntityModels.linguisticEntityCount)
#eval IO.println ("HE_FACT\twill-representable\t" ++ toString Hyperethics.EntityModels.willRepresentableCount)
#eval IO.println ("HE_FACT\tmediums\t" ++ toString Hyperethics.MindModels.every4.length)
#eval IO.println ("HE_FACT\tminds\t" ++ toString Hyperethics.MindModels.mindCount)
#eval IO.println ("HE_FACT\tconscious-mediums\t" ++
  toString Hyperethics.MindModels.consciousCount)
#eval IO.println ("HE_FACT\tconverging-mediums\t" ++
  toString Hyperethics.MindModels.convergesCount)
#eval IO.println ("HE_FACT\tself-modellers\t" ++
  toString Hyperethics.MindModels.selfModelerCount)
#eval IO.println ("HE_FACT\tother-modellers\t" ++
  toString Hyperethics.MindModels.otherModelerCount)
#eval IO.println ("HE_FACT\treflecting-mediums\t" ++
  toString Hyperethics.MindModels.reflectorCount)
#eval IO.println ("HE_FACT\tobligations\t" ++
  toString Hyperethics.OpenObligations.obligations.length)

-- ===========================================================================
-- The open obligations, printed on every run.
-- ===========================================================================

#eval IO.println "HE_OBLIGATIONS_BEGIN"
#eval IO.println Hyperethics.OpenObligations.report
#eval IO.println "HE_OBLIGATIONS_END"
