/-
Finite Layer 4 (L4) consent model over the carried Layer 3 (L3)
MindModels structure and its Layer 1 (L1) base.

This interprets the thirteen Layer 4 axioms as separate refutable checks.
It does not import the abstract Consent axioms. The Bool predicates represent
borne norms in this finite structure; they do not evaluate any real authority.
The Layer 0 (L0) realm and operation carriers are represented by Fin 4 and
Fin 8 here, without claiming a joint model of the separate L0 and Layer 2
(L2) axiom modules.
-/
import Hyperethics.MindModels

namespace Hyperethics
namespace ConsentModels

abbrev triples {a b c : Nat} (xs : List (Fin a × Fin b × Fin c)) :
    Fin a → Fin b → Fin c → Bool :=
  fun x y z => xs.contains (x, y, z)

/-- Fixed finite carriers mirror the Python consent witness. The named operations
are data so distinctness can fail in a mutated structure. -/
structure ConsentModel where
  base : MindModels.MindModel 4 4 5 1
  coverageOf : Fin 3 → Fin 1 → Fin 2
  rescission : Fin 1
  consent : Fin 4 → Fin 4 → Fin 3 → Bool
  rescinds : Fin 4 → Fin 3 → Bool
  informed : Fin 4 → Fin 3 → Fin 2 → Bool
  sufficient : Fin 4 → Fin 3 → Bool
  convergedResponse : Fin 4 → Fin 3 → Bool
  metaConsent : Fin 4 → Fin 4 → Fin 3 → Bool
  systemOf : Fin 3 → Fin 2
  authorityOf : Fin 2 → Fin 3
  hyperConsent : Fin 3 → Fin 2 → Bool
  operationAuthority : Fin 8
  operationResponsibility : Fin 8
  operationObligation : Fin 8
  operationCommitment : Fin 8
  operationGovernance : Fin 8
  operationGoodness : Fin 8
  operationBadness : Fin 8
  spaceOf : Fin 4 → Fin 2
  directionOf : Fin 8 → Fin 2 → Fin 2
  operates : Fin 8 → Fin 4 → Bool
  responsible : Fin 3 → Fin 2 → Bool
  standing : Fin 3 → Fin 2 → Bool
  safetyOf : Fin 3 → Fin 3
  unrestrictive : Fin 3 → Bool
  providesFreedom : Fin 4 → Fin 3 → Bool
  ultimateGood : Fin 4 → Fin 3 → Bool
  justificationOf : Fin 2 → Fin 3
  netNegative : Fin 2 → Bool
  continuationOf : Fin 4 → Fin 2
  recreates : Fin 4 → Bool
  ultimateBad : Fin 4 → Bool

abbrev namedOperations (c : ConsentModel) : List (Fin 8) :=
  [c.operationAuthority, c.operationResponsibility, c.operationObligation,
   c.operationCommitment, c.operationGovernance, c.operationGoodness,
   c.operationBadness]

/-- The eleven Layer 4 conditions other than the standing and operation-name
distinctness rules, plus the carried L3/L1 model check. Separating these
conditions lets each remaining rule be tested without duplicating axioms.
The enum representatives are 1=excluded, 0=specification-safe,
2=no-justification, 0=continues, and 1=ceased. -/
abbrev CommonConsentConditions (c : ConsentModel) : Prop :=
  MindModels.IsMindModel c.base MindModels.every4 ∧
  (∀ m m' p, c.consent m m' p = true → c.base.bridge m m' = true) ∧
  (∀ p, c.coverageOf p c.rescission = 1) ∧
  (∀ m m' p, c.metaConsent m m' p = true → c.sufficient m p = true) ∧
  (∀ m m' p, c.metaConsent m m' p = true → c.convergedResponse m p = true) ∧
  (∀ m m' p, c.metaConsent m m' p = true → c.base.bridge m m' = true) ∧
  (∀ s, c.hyperConsent (c.authorityOf s) s = true) ∧
  (∀ o m, c.operates o m = true → c.base.minds m = true) ∧
  (∀ m f, c.safetyOf f = 0 → c.unrestrictive f = true →
    c.providesFreedom m f = true → c.ultimateGood m f = true) ∧
  (∀ r, c.justificationOf r = 2 → c.netNegative r = true) ∧
  (∀ x, c.continuationOf x = 0 → c.recreates x = true) ∧
  (∀ x, c.continuationOf x = 1 → c.ultimateBad x = true)

/-- The selected necessary condition: standing entails responsibility. -/
abbrev StandingRule (c : ConsentModel) : Prop :=
  ∀ a s, c.standing a s = true → c.responsible a s = true

/-- The seven named operations are pairwise distinct; other operations may
still exist in the carrier. -/
abbrev DistinctOperationsRule (c : ConsentModel) : Prop :=
  (namedOperations c).Nodup

/-- The carried base and all twelve L4 conditions except standing. -/
abbrev IsConsentModelWithoutStanding (c : ConsentModel) : Prop :=
  CommonConsentConditions c ∧ DistinctOperationsRule c

/-- The carried base and all twelve L4 conditions except distinctness. -/
abbrev IsConsentModelWithoutDistinctness (c : ConsentModel) : Prop :=
  CommonConsentConditions c ∧ StandingRule c

/-- All thirteen Layer 4 conditions over the carried L3/L1 model. -/
abbrev IsConsentModel (c : ConsentModel) : Prop :=
  CommonConsentConditions c ∧ DistinctOperationsRule c ∧ StandingRule c

/-- Authority 0 determines system 0 and bears responsibility but lacks standing.
Authorities 1 and 2 have standing over system 0 and bear responsibility there. -/
abbrev canonical : ConsentModel :=
  { base := MindModels.canonical
    coverageOf := fun _ _ => 1
    rescission := 0
    consent := triples [(1, 0, 0)]
    rescinds := MindModels.relOf []
    informed := triples [(1, 0, 0)]
    sufficient := MindModels.relOf [(1, 0), (1, 1)]
    convergedResponse := MindModels.relOf [(1, 0), (1, 1)]
    metaConsent := triples [(1, 0, 1)]
    systemOf := MindModels.mapOf 0 [0, 0, 1]
    authorityOf := MindModels.mapOf 0 [0, 1]
    hyperConsent := MindModels.relOf [(0, 0), (1, 1)]
    operationAuthority := 0
    operationResponsibility := 1
    operationObligation := 2
    operationCommitment := 3
    operationGovernance := 4
    operationGoodness := 5
    operationBadness := 6
    spaceOf := MindModels.mapOf 0 [0, 0, 1, 1]
    directionOf := fun _ _ => 0
    operates := MindModels.relOf [(0, 0), (4, 1), (6, 0)]
    responsible := MindModels.relOf [(0, 0), (1, 0), (1, 1), (2, 0)]
    standing := MindModels.relOf [(1, 0), (1, 1), (2, 0)]
    safetyOf := MindModels.mapOf 2 [0, 1, 2]
    unrestrictive := MindModels.memberOf [0, 1]
    providesFreedom := MindModels.relOf [(1, 0), (1, 1)]
    ultimateGood := MindModels.relOf [(1, 0)]
    justificationOf := MindModels.mapOf 2 [2, 0]
    netNegative := MindModels.memberOf [0]
    continuationOf := MindModels.mapOf 1 [0, 0, 0, 1]
    recreates := MindModels.memberOf [0, 1, 2]
    ultimateBad := MindModels.memberOf [3] }

theorem canonicalIsModel : IsConsentModel canonical := by
  constructor
  · simp only [CommonConsentConditions]
    repeat' constructor <;> decide
  · constructor <;> decide

/-- A checked counterexample to the converse of standing→responsibility. -/
theorem responsibilityDoesNotGrantStanding :
    IsConsentModel canonical ∧
    canonical.responsible 0 0 = true ∧ canonical.standing 0 0 = false := by
  exact ⟨canonicalIsModel, by decide, by decide⟩

/-- The one-way standing rule also has a true antecedent in this structure. -/
theorem standingRouteIsNonvacuous :
    canonical.standing 1 0 = true ∧ canonical.responsible 1 0 = true := by decide

/-- Change only the standing relation: authority 2 gains standing over system 1
but has no responsibility for that system. No other axiom reads standing. -/
abbrev standingOnlyViolation : ConsentModel :=
  { canonical with standing := MindModels.relOf [(1, 0), (1, 1), (2, 0), (2, 1)] }

/-- The standing axiom is independent of the other twelve in this finite
Layer 4/L3/L1 interpretation. This is not a joint L0/L2 model or a general
semantic adequacy proof for the translation. -/
theorem standingAxiomIsIndependent :
    IsConsentModelWithoutStanding standingOnlyViolation ∧
    ¬ StandingRule standingOnlyViolation := by
  constructor
  · constructor
    · simp only [CommonConsentConditions]
      repeat' constructor <;> decide
    · decide
  · decide

/-- Change only one named operation: responsibility and authority become the
same operation value. The predicates indexed by operations remain functions
on the carrier, so their values agree automatically at this identified point.
Python now carries each named operation's denotation as data and has a
corresponding one-field variant. This states no full semantic equivalence. -/
abbrev operationsOnlyViolation : ConsentModel :=
  { canonical with operationResponsibility := 0 }

/-- Distinctness is independent of the other twelve in this finite L4/L3/L1
interpretation. It is neither a joint L0/L2 model nor a proof that the Lean
and Python interpretations agree beyond the checked witness. -/
theorem operationsDistinctnessIsIndependent :
    IsConsentModelWithoutDistinctness operationsOnlyViolation ∧
    ¬ DistinctOperationsRule operationsOnlyViolation := by
  constructor
  · constructor
    · simp only [CommonConsentConditions]
      repeat' constructor <;> decide
    · decide
  · decide

end ConsentModels
end Hyperethics
