/-
FORM: finite structural propositions about composition, not axioms of morality.
FRAME: the evidence, agency, normative and legal interpretation of these data.
-/
import Std.Tactic

namespace Hyperethics.CollectiveAgency

inductive Position where
  | support | oppose | abstain | missing
  deriving DecidableEq

structure Profile (n : Nat) where
  position : Fin n → Position
  attributed : Fin n → Bool
  commitment : Fin n → Bool
  rosterQualified : Bool
  patienthood : Option Bool

def UnanimousSupport {n : Nat} (p : Profile n) : Prop :=
  0 < n ∧ p.rosterQualified = true ∧
  ∀ a, p.attributed a = true ∧ p.position a = .support

def SharedCommitment {n : Nat} (p : Profile n) : Prop :=
  UnanimousSupport p ∧ ∀ a, p.commitment a = true

def Disagreement {n : Nat} (p : Profile n) : Prop :=
  ∃ a b, p.attributed a = true ∧ p.position a = .support ∧
    p.attributed b = true ∧ p.position b = .oppose

theorem sharedRequiresUnanimity {n : Nat} (p : Profile n) :
    SharedCommitment p → UnanimousSupport p := fun h => h.1

theorem patienthoodOptional {n : Nat} (p : Profile n) (v : Option Bool) :
    SharedCommitment {p with patienthood := v} ↔ SharedCommitment p := Iff.rfl

theorem noEmptyConsensus (p : Profile 0) : ¬ UnanimousSupport p := by
  intro h
  exact (Nat.lt_irrefl 0) h.1

theorem opposingAgentPrecludesConsensus {n : Nat} (p : Profile n)
    (a : Fin n) (h : p.position a = .oppose) : ¬ UnanimousSupport p := by
  intro u
  have s := (u.2.2 a).2
  rw [h] at s
  contradiction

theorem disagreementPrecludesConsensus {n : Nat} (p : Profile n)
    (h : Disagreement p) : ¬ UnanimousSupport p := by
  obtain ⟨_, b, _, _, _, hb⟩ := h
  exact opposingAgentPrecludesConsensus p b hb

theorem unattributedPrecludesConsensus {n : Nat} (p : Profile n)
    (a : Fin n) (h : p.attributed a = false) : ¬ UnanimousSupport p := by
  intro u
  have s := (u.2.2 a).1
  rw [h] at s
  contradiction

theorem missingPrecludesConsensus {n : Nat} (p : Profile n)
    (a : Fin n) (h : p.position a = .missing) : ¬ UnanimousSupport p := by
  intro u
  have s := (u.2.2 a).2
  rw [h] at s
  contradiction

theorem unqualifiedRosterPrecludesConsensus {n : Nat} (p : Profile n)
    (h : p.rosterQualified = false) : ¬ UnanimousSupport p := by
  intro u
  have s := u.2.1
  rw [h] at s
  contradiction

theorem withheldCommitmentPrecludesShared {n : Nat} (p : Profile n)
    (a : Fin n) (h : p.commitment a = false) : ¬ SharedCommitment p := by
  intro s
  have c := s.2 a
  rw [h] at c
  contradiction

/-- A minimal seam, not a theory of legal validity or enforcement. -/
structure RuleFacts where
  collectiveSupport : Bool
  enacted : Bool
  authority : Bool
  jurisdiction : Bool
  effective : Bool
  consequenceObserved : Bool

def Applicable (r : RuleFacts) : Prop :=
  r.enacted = true ∧ r.authority = true ∧ r.jurisdiction = true ∧ r.effective = true

theorem collectiveSupportDoesNotEnact :
    ∃ r, r.collectiveSupport = true ∧ ¬ Applicable r := by
  let r : RuleFacts := ⟨true, false, true, true, true, false⟩
  refine ⟨r, rfl, ?_⟩
  intro h
  cases h.1

theorem collectiveDissentDoesNotNegateApplicability :
    ∃ r, r.collectiveSupport = false ∧ Applicable r := by
  exact ⟨⟨false, true, true, true, true, false⟩, rfl, rfl, rfl, rfl, rfl⟩

theorem noAuthorityNotApplicable (r : RuleFacts) (h : r.authority = false) :
    ¬ Applicable r := by
  intro a
  have s := a.2.1
  rw [h] at s
  contradiction

theorem observationDoesNotGrantApplicability (r : RuleFacts) (v : Bool) :
    Applicable {r with consequenceObserved := v} ↔ Applicable r := Iff.rfl

end Hyperethics.CollectiveAgency
