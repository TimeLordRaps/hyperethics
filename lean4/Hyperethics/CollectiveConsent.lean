/-
FORM: binding collective profiles to the existing finite ConsentModels.
FRAME: correspondence to actual agents, provisions, systems and authority.
No new native axioms. No claim that a finite model authenticates consent.
-/
import Hyperethics.CollectiveAgency
import Hyperethics.ConsentModels

namespace Hyperethics.CollectiveConsent

open CollectiveAgency
open ConsentModels

structure ProvisionRef where
  giver : Fin 4
  grantee : Fin 4
  provision : Fin 3
  correspondence : Bool
  deriving DecidableEq

structure Binding (n : Nat) where
  profile : Profile n
  model : ConsentModel
  system : Fin 2
  mapping : Fin n → Option ProvisionRef
  frameCorrespondence : Bool
  collectiveAuthorship : Bool

def Valid {n : Nat} (b : Binding n) : Prop :=
  IsConsentModel b.model ∧
  (∀ a r, b.mapping a = some r →
    b.model.base.minds r.giver = true ∧ b.model.base.minds r.grantee = true ∧
    b.model.systemOf r.provision = b.system) ∧
  ∀ a c r s, b.mapping a = some r → b.mapping c = some s →
    r.giver = s.giver → a = c

def Attributed {n : Nat} (b : Binding n) (a : Fin n) (r : ProvisionRef) : Prop :=
  b.mapping a = some r ∧ b.frameCorrespondence = true ∧ r.correspondence = true

def Given {n : Nat} (b : Binding n) (r : ProvisionRef) : Prop :=
  b.model.consent r.giver r.grantee r.provision = true

def MetaGiven {n : Nat} (b : Binding n) (r : ProvisionRef) : Prop :=
  b.model.metaConsent r.giver r.grantee r.provision = true

def Rescinds {n : Nat} (b : Binding n) (r : ProvisionRef) : Prop :=
  b.model.rescinds r.giver r.provision = true

def CollectiveAuthorship {n : Nat} (b : Binding n) : Prop :=
  b.frameCorrespondence = true ∧ b.collectiveAuthorship = true ∧
  b.model.hyperConsent (b.model.authorityOf b.system) b.system = true

theorem bindingHasCorrectFrame {n : Nat} (b : Binding n) (h : Valid b)
    (a : Fin n) (r : ProvisionRef) (hr : b.mapping a = some r) :
    b.model.systemOf r.provision = b.system := (h.2.1 a r hr).2.2

theorem distinctAgentsCannotAlias {n : Nat} (b : Binding n) (h : Valid b)
    (a c : Fin n) (r s : ProvisionRef) (ar : b.mapping a = some r)
    (cs : b.mapping c = some s) (eq : r.giver = s.giver) :
    a = c := h.2.2 a c r s ar cs eq

theorem missingBindingNotAttributed {n : Nat} (b : Binding n) (a : Fin n)
    (r : ProvisionRef) (h : b.mapping a = none) : ¬ Attributed b a r := by
  intro att
  have eq := att.1
  rw [h] at eq
  contradiction

theorem frameNotEvidencedNotAttributed {n : Nat} (b : Binding n) (a : Fin n)
    (r : ProvisionRef) (h : b.frameCorrespondence = false) : ¬ Attributed b a r := by
  intro att
  have eq := att.2.1
  rw [h] at eq
  contradiction

theorem judgmentChangeDoesNotChangeGiven {n : Nat} (b : Binding n)
    (p : Profile n) (r : ProvisionRef) :
    Given {b with profile := p} r ↔ Given b r := Iff.rfl

theorem judgmentChangeDoesNotChangeMetaGiven {n : Nat} (b : Binding n)
    (p : Profile n) (r : ProvisionRef) :
    MetaGiven {b with profile := p} r ↔ MetaGiven b r := Iff.rfl

theorem judgmentChangeDoesNotChangeRescission {n : Nat} (b : Binding n)
    (p : Profile n) (r : ProvisionRef) :
    Rescinds {b with profile := p} r ↔ Rescinds b r := Iff.rfl

theorem nativeFrameAuthored {n : Nat} (b : Binding n) (h : Valid b) :
    b.model.hyperConsent (b.model.authorityOf b.system) b.system = true := by
  obtain ⟨_, _, _, _, _, _, author, _⟩ := h.1.1
  exact author b.system

theorem nativeStandingRequiresResponsibility {n : Nat} (b : Binding n)
    (h : Valid b) (standing : b.model.standing (b.model.authorityOf b.system) b.system = true) :
    b.model.responsible (b.model.authorityOf b.system) b.system = true :=
  h.1.2.2 _ _ standing

abbrev committed : Profile 1 :=
  ⟨fun _ => .support, fun _ => true, fun _ => true, true, none⟩

abbrev withheld : ProvisionRef := ⟨1, 0, 1, true⟩

abbrev witnessBinding : Binding 1 :=
  ⟨committed, canonical, 0, fun _ => some withheld, true, true⟩

theorem canonicalBindingValid : Valid witnessBinding := by
  refine ⟨canonicalIsModel, ?_, ?_⟩
  · intro _ r hr
    change some withheld = some r at hr
    cases hr
    decide
  · intro a c _ _ _ _ _
    exact Subsingleton.elim a c

theorem sharedCommitmentAndMetaNotGiven :
    Valid witnessBinding ∧ SharedCommitment witnessBinding.profile ∧
    Attributed witnessBinding 0 withheld ∧ MetaGiven witnessBinding withheld ∧
    ¬ Given witnessBinding withheld := by
  refine ⟨canonicalBindingValid, ?_, ?_, ?_, ?_⟩
  · unfold SharedCommitment UnanimousSupport
    decide
  · unfold Attributed
    decide
  · unfold MetaGiven
    decide
  · unfold Given
    decide

theorem collectiveAuthorshipNotStanding :
    Valid witnessBinding ∧ CollectiveAuthorship witnessBinding ∧
    witnessBinding.model.responsible 0 0 = true ∧
    witnessBinding.model.standing 0 0 = false := by
  refine ⟨canonicalBindingValid, ?_, by decide, by decide⟩
  unfold CollectiveAuthorship
  decide

theorem sharedCommitmentDoesNotSupplyAuthorship :
    SharedCommitment witnessBinding.profile ∧
    ¬ CollectiveAuthorship {witnessBinding with collectiveAuthorship := false} := by
  constructor
  · unfold SharedCommitment UnanimousSupport
    decide
  · unfold CollectiveAuthorship
    decide

abbrev givenAndWithdrawn : ConsentModel :=
  { canonical with rescinds := MindModels.relOf [(1, 0)] }

abbrev givenRef : ProvisionRef := ⟨1, 0, 0, true⟩

abbrev withdrawalBinding : Binding 1 :=
  { witnessBinding with model := givenAndWithdrawn, mapping := fun _ => some givenRef }

theorem withdrawalBindingValid : Valid withdrawalBinding := by
  refine ⟨canonicalIsModel, ?_, ?_⟩
  · intro _ r hr
    change some givenRef = some r at hr
    cases hr
    decide
  · intro a c _ _ _ _ _
    exact Subsingleton.elim a c

theorem givenAndRescissionCanBothBeRecorded :
    Valid withdrawalBinding ∧ SharedCommitment withdrawalBinding.profile ∧
    Given withdrawalBinding givenRef ∧ Rescinds withdrawalBinding givenRef := by
  refine ⟨withdrawalBindingValid, ?_, ?_, ?_⟩
  · unfold SharedCommitment UnanimousSupport
    decide
  · unfold Given
    decide
  · unfold Rescinds
    decide

end Hyperethics.CollectiveConsent
