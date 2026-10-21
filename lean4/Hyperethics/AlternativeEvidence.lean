/-
FORM: a four-state translation of the candidate gates into propositional
Witness logic. The Supported case corresponds to the declared conjunction
policy of Python formation._all. This is a theorem about supplied status
labels, not proof that a cited source is true, independent, or applicable.

No status here is an ethical score or a physical quantity. A non-Supported
status is false only for the narrow proposition "this gate is supported";
Refuted, Unknown, and Conflicted remain distinct in aggregate reports.
-/

import Hyperethics.AlternativeNecessity

namespace Hyperethics.AlternativeEvidence

inductive Status where
  | supported | refuted | unknown | conflicted
  deriving DecidableEq

/-- Pairwise version of the declared Python _all precedence. -/
def combine : Status → Status → Status
  | .refuted, _ => .refuted
  | _, .refuted => .refuted
  | .conflicted, _ => .conflicted
  | _, .conflicted => .conflicted
  | .unknown, _ => .unknown
  | _, .unknown => .unknown
  | .supported, .supported => .supported

/-- Empty conjunction is Supported, matching formation._all. -/
def aggregate : List Status → Status
  | [] => .supported
  | head :: tail => combine head (aggregate tail)

def EverySupported : List Status → Prop
  | [] => True
  | head :: tail => head = .supported ∧ EverySupported tail

theorem combineSupportedIff (left right : Status) :
    combine left right = .supported ↔
    left = .supported ∧ right = .supported := by
  cases left <;> cases right <;> decide

theorem aggregateSupportedIff (states : List Status) :
    aggregate states = .supported ↔ EverySupported states := by
  induction states with
  | nil =>
    constructor
    · intro _
      trivial
    · intro _
      rfl
  | cons head tail ih =>
    constructor
    · intro h
      have pair := (combineSupportedIff head (aggregate tail)).mp h
      exact ⟨pair.1, ih.mp pair.2⟩
    · intro h
      exact (combineSupportedIff head (aggregate tail)).mpr
        ⟨h.1, ih.mpr h.2⟩

/-- Eleven candidate gates, in the same order as AlternativeNecessity.Frame. -/
structure CandidateEvidence where
  chaosOccurred : Status
  authorityContributed : Status
  contextAlignment : Status
  purposePreserved : Status
  alternativeFeasible : Status
  alternativeAuthorized : Status
  choiceAvailableToAuthority : Status
  chaosStrictlyLower : Status
  otherBurdensNoWorse : Status
  burdenScopeComplete : Status
  comparisonValidity : Status

def gateStatuses (e : CandidateEvidence) : List Status :=
  [e.chaosOccurred, e.authorityContributed, e.contextAlignment,
   e.purposePreserved, e.alternativeFeasible, e.alternativeAuthorized,
   e.choiceAvailableToAuthority, e.chaosStrictlyLower,
   e.otherBurdensNoWorse, e.burdenScopeComplete, e.comparisonValidity]

/-- Translate only Supported to a proposition; retain the raw statuses above. -/
def supportedFrame (e : CandidateEvidence) : AlternativeNecessity.Frame Unit := {
  chaosOccurred := e.chaosOccurred = .supported
  authorityContributed := e.authorityContributed = .supported
  contextAligned := fun _ => e.contextAlignment = .supported
  purposePreserved := fun _ => e.purposePreserved = .supported
  feasible := fun _ => e.alternativeFeasible = .supported
  authorized := fun _ => e.alternativeAuthorized = .supported
  choosable := fun _ => e.choiceAvailableToAuthority = .supported
  lessChaos := fun _ => e.chaosStrictlyLower = .supported
  otherBurdensNoWorse := fun _ => e.otherBurdensNoWorse = .supported
  burdenScopeComplete := fun _ => e.burdenScopeComplete = .supported
  comparisonValid := fun _ => e.comparisonValidity = .supported
}

/-- Exactly the supported candidate verdict, not every four-state result. -/
theorem witnessIffAggregateSupported (e : CandidateEvidence) :
    AlternativeNecessity.Witness (supportedFrame e) () ↔
    aggregate (gateStatuses e) = .supported := by
  have listIff := aggregateSupportedIff (gateStatuses e)
  constructor
  · intro witness
    rcases witness with ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩
    exact listIff.mpr ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, trivial⟩
  · intro verdict
    have every := listIff.mp verdict
    rcases every with ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, _⟩
    exact ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩

/-- Distinct nonsupport statuses survive aggregation; they are not False. -/
theorem distinctUncertaintyStates :
    aggregate [.unknown, .supported] = .unknown ∧
    aggregate [.conflicted, .supported] = .conflicted ∧
    aggregate [.refuted, .unknown] = .refuted := by
  exact ⟨rfl, rfl, rfl⟩

end Hyperethics.AlternativeEvidence
