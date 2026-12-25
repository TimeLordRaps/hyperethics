/-
FORM: conditional finite compassion alternatives, not a moral valuation.
FRAME: interpreting the coordinates and assessment gates in actual cases.
Each coordinate is a nonnegative numerator in its own common unit; no
conversion from welfare to capacity or inference to phenomenal experience.
-/
import Std.Tactic

namespace Hyperethics.Compassion

inductive Finding where
  | supported | refuted | unknown | conflicted
  deriving DecidableEq

/-- Coordinates can index one shell and one effect kind each. -/
structure Effects (n : Nat) where
  gains : Fin n → Nat
  losses : Fin n → Nat

def WeaklyDominates {n : Nat} (a b : Effects n) : Prop :=
  (∀ i, b.gains i ≤ a.gains i) ∧ (∀ i, a.losses i ≤ b.losses i)

def Dominates {n : Nat} (a b : Effects n) : Prop :=
  WeaklyDominates a b ∧ ¬ WeaklyDominates b a

theorem weakDominanceTrans {n : Nat} {a b c : Effects n}
    (ab : WeaklyDominates a b) (bc : WeaklyDominates b c) :
    WeaklyDominates a c :=
  ⟨fun i => Nat.le_trans (bc.1 i) (ab.1 i),
    fun i => Nat.le_trans (ab.2 i) (bc.2 i)⟩

theorem dominanceIrrefl {n : Nat} (a : Effects n) : ¬ Dominates a a :=
  fun h => h.2 h.1

theorem dominanceTrans {n : Nat} {a b c : Effects n}
    (ab : Dominates a b) (bc : Dominates b c) : Dominates a c :=
  ⟨weakDominanceTrans ab.1 bc.1, fun ca => ab.2 (weakDominanceTrans bc.1 ca)⟩

structure Gate where
  cost : Nat
  consent : Finding
  floor : Finding
  permission : Finding
  feasibility : Finding
  correspondence : Finding
  observed : Finding
  entrustedAuthority : Finding

def SupportedPlan (budget : Nat) (p : Gate) : Prop :=
  p.cost ≤ budget ∧ p.consent = .supported ∧ p.floor = .supported ∧
  p.permission = .supported ∧ p.feasibility = .supported ∧
  p.correspondence = .supported

theorem refuseExcludes (budget : Nat) (p : Gate) (h : p.consent = .refuted) :
    ¬ SupportedPlan budget p := by
  intro approved
  have eq := approved.2.1
  rw [h] at eq
  contradiction

theorem floorExcludes (budget : Nat) (p : Gate) (h : p.floor = .refuted) :
    ¬ SupportedPlan budget p := by
  intro approved
  have eq := approved.2.2.1
  rw [h] at eq
  contradiction

theorem unknownConsentNotSupported (budget : Nat) (p : Gate)
    (h : p.consent = .unknown) : ¬ SupportedPlan budget p := by
  intro approved
  have eq := approved.2.1
  rw [h] at eq
  contradiction

theorem authorityNotSufficient :
    ∃ p, p.entrustedAuthority = .supported ∧ ¬ SupportedPlan 6 p := by
  let p : Gate := ⟨6, .refuted, .supported, .supported, .supported,
                   .supported, .supported, .supported⟩
  exact ⟨p, rfl, refuseExcludes 6 p rfl⟩

theorem observedDoesNotChangeSupport (budget : Nat) (p : Gate) (x : Finding) :
    SupportedPlan budget { p with observed := x } ↔ SupportedPlan budget p := Iff.rfl

/-- Supported synthetic relation: the two marginals have witnesses, but no
supported joint witness at their corner. These are arithmetic, not moral units. -/
def fixture : List (Nat × Nat) := [(6, 0), (3, 3), (0, 6)]

theorem fixtureMarginalsNotJoint :
    (6, 0) ∈ fixture ∧ (0, 6) ∈ fixture ∧ (6, 6) ∉ fixture := by
  decide

end Hyperethics.Compassion
