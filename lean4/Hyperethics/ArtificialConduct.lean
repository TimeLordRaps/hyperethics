/-
Hyperethics.ArtificialConduct

One law of prohibited behavior states for every entity type, binding every
artificial entity: whatever people construct, directly or downstream.

USER-DECLARED (Tyler Roost, 2026-12-18): "We need some way to bridge the
framing of hyperethics around superintelligence, and self-replication, self
modification, and self assembly, also for nanotech. Ie if we have a
deontological representation of prohibited behavior states for any and every
entity type, those entities / agents that are artificial in nature, man
constructed, either directly or downstream, follows this representational
foundational computational law set."

The representation has three parts.

  * Provenance (`Provenance`): who is human, who constructs whom, and each
    entity's type and behavior state at each step. An entity is artificial
    when a chain of constructions leads to it from a human (`Artificial`).
  * The law (`Law`): for every entity type, which behavior states are
    prohibited. It is a parameter, written by people, not derived here.
  * Violation (`Law.Violates`): an artificial entity in a state its law
    prohibits.

What is proved:

  * Artificiality is inherited: whatever an artificial entity constructs is
    artificial, and so is every descendant, however many generations down.
    Self-replication and self-assembly from an artificial part therefore never
    leave the law. (`constructedIsArtificial`, `artificialityIsInherited`,
    `everyDescendantIsArtificial`, `assemblyFromAnArtificialPartIsArtificial`,
    `lawBindsEveryDescendant`, `replicaInheritsTheLaw`)
  * Self-modification cannot change artificiality, which rests on history,
    not on type, state or will. (`selfModificationKeepsArtificiality`)
  * A law indexed by type can be escaped by an entity changing its own type;
    a law that prohibits the same states for every type cannot.
    (`typeIndexedLawCanBeEscaped`, `typeInvariantLawCannotBeEscaped`)
  * Entities nobody constructed are not bound. (`naturalEntitiesAreUnbound`)
  * The bridge to consent: a replica an artificial entity creates is bound by
    the law and never consented to its creation.
    (`replicaIsBoundAndNeverConsented`)

MODELLING, Claude's reading (Tyler's to change):
  * "Man constructed" is read as `constructs`, given as data. Birth is not
    construction here: if it were, every child would be artificial. Where
    construction ends (tools, engineered organisms, edited humans) is his to
    draw.
  * Self-replication is constructing an entity of one's own type;
    self-assembly is being constructed by one's parts; self-modification is
    changing one's own type or state.
  * The prohibited states are the law's input. Nothing here says which states
    those are.

THIS MODULE DECLARES NO AXIOM. Every result is reported as
`artificial_conduct` in `Audit.lean`, and `audit.py` requires each to rest on
Lean's own logical axioms and nothing of hyperethics.
-/
import Hyperethics.InformedConsent

namespace Hyperethics
namespace ArtificialConduct

open InformedConsent

variable {A T S Act : Type}

/-- A chain of steps of `R` from `x`: `y` is reached from `x` by one or more
steps. -/
inductive Chain (R : A → A → Prop) (x : A) : A → Prop where
  | made {y : A} : R x y → Chain R x y
  | step {y z : A} : Chain R x y → R y z → Chain R x z

/-- Who is human, who constructs whom, and each entity's type `T` and behavior
state `S` at each step. -/
structure Provenance (A T S : Type) where
  human : A → Prop
  constructs : A → A → Prop
  typeAt : A → Nat → T
  stateAt : A → Nat → S

/-- Artificial: constructed by a human, directly or downstream. -/
def Provenance.Artificial (p : Provenance A T S) (y : A) : Prop :=
  ∃ h, p.human h ∧ Chain p.constructs h y

/-- The law: for each entity type, which behavior states are prohibited. -/
structure Law (T S : Type) where
  prohibited : T → S → Prop

/-- An artificial entity in a state the law prohibits for its type. -/
def Law.Violates (L : Law T S) (p : Provenance A T S) (a : A) (n : Nat) : Prop :=
  p.Artificial a ∧ L.prohibited (p.typeAt a n) (p.stateAt a n)

/-- The law prohibits the same states whatever the type. -/
def Law.TypeInvariant (L : Law T S) : Prop :=
  ∀ t t' s, L.prohibited t s ↔ L.prohibited t' s

theorem chainTrans {R : A → A → Prop} {h x y : A} (hx : Chain R h x)
    (hy : Chain R x y) : Chain R h y := by
  induction hy with
  | made hr => exact Chain.step hx hr
  | step _ hr ih => exact Chain.step ih hr

/-- What a human constructs is artificial. -/
theorem constructedIsArtificial (p : Provenance A T S) {h y : A}
    (hh : p.human h) (hc : p.constructs h y) : p.Artificial y :=
  ⟨h, hh, Chain.made hc⟩

/-- What an artificial entity constructs is artificial. -/
theorem artificialityIsInherited (p : Provenance A T S) {x y : A}
    (hx : p.Artificial x) (hc : p.constructs x y) : p.Artificial y :=
  let ⟨h, hh, hd⟩ := hx
  ⟨h, hh, Chain.step hd hc⟩

/-- Every descendant of an artificial entity is artificial. -/
theorem everyDescendantIsArtificial (p : Provenance A T S) {x y : A}
    (hx : p.Artificial x) (hd : Chain p.constructs x y) : p.Artificial y :=
  let ⟨h, hh, hhx⟩ := hx
  ⟨h, hh, chainTrans hhx hd⟩

/-- Self-assembly: an entity constructed by an artificial part is artificial. -/
theorem assemblyFromAnArtificialPartIsArtificial (p : Provenance A T S) {y : A}
    (hpart : ∃ x, p.constructs x y ∧ p.Artificial x) : p.Artificial y :=
  let ⟨_, hc, hx⟩ := hpart
  artificialityIsInherited p hx hc

/-- The law binds every descendant of an artificial entity. -/
theorem lawBindsEveryDescendant (L : Law T S) (p : Provenance A T S) {x y : A}
    {n : Nat} (hx : p.Artificial x) (hd : Chain p.constructs x y)
    (hs : L.prohibited (p.typeAt y n) (p.stateAt y n)) : L.Violates p y n :=
  ⟨everyDescendantIsArtificial p hx hd, hs⟩

/-- Self-replication: a replica of the same type in the same state violates
exactly when its maker does. -/
theorem replicaInheritsTheLaw (L : Law T S) (p : Provenance A T S) {x y : A}
    {n : Nat} (hc : p.constructs x y) (ht : p.typeAt y n = p.typeAt x n)
    (hs : p.stateAt y n = p.stateAt x n) (hv : L.Violates p x n) :
    L.Violates p y n :=
  ⟨artificialityIsInherited p hv.1 hc, ht ▸ hs ▸ hv.2⟩

/-- Self-modification changes nothing about artificiality: replace every
type and state an entity has, and it is artificial exactly as before. -/
theorem selfModificationKeepsArtificiality (p : Provenance A T S)
    (τ : A → Nat → T) (σ : A → Nat → S) (y : A) :
    ({ p with typeAt := τ, stateAt := σ } : Provenance A T S).Artificial y ↔
      p.Artificial y :=
  Iff.rfl

/-- Under a law that prohibits the same states for every type, changing type
changes nothing about violation. -/
theorem typeInvariantLawCannotBeEscaped (L : Law T S) (hL : L.TypeInvariant)
    (p : Provenance A T S) (τ : A → Nat → T) (a : A) (n : Nat) :
    L.Violates ({ p with typeAt := τ } : Provenance A T S) a n ↔ L.Violates p a n :=
  ⟨fun ⟨ha, hs⟩ => ⟨ha, (hL _ _ _).1 hs⟩, fun ⟨ha, hs⟩ => ⟨ha, (hL _ _ _).1 hs⟩⟩

/-- Entities nobody constructed from a human are not bound. -/
theorem naturalEntitiesAreUnbound (L : Law T S) (p : Provenance A T S) {a : A}
    (ha : ¬ p.Artificial a) (n : Nat) : ¬ L.Violates p a n :=
  fun hv => ha hv.1

/-- A human `true` constructs `false`, whose type is restricted (`true`) at
step 0 and unrestricted from step 1, in one unchanging state. -/
def escapeProvenance : Provenance Bool Bool Unit where
  human h := h = true
  constructs x y := x = true ∧ y = false
  typeAt _ n := n == 0
  stateAt _ _ := ()

/-- A law that prohibits every state of the restricted type only. -/
def typeIndexedLaw : Law Bool Unit where
  prohibited t _ := t = true

/-- A law indexed by type can be escaped: the same artificial entity, in the
same state, violates it at step 0 and not at step 1, only because it changed
its own type. -/
theorem typeIndexedLawCanBeEscaped :
    escapeProvenance.Artificial false ∧
    escapeProvenance.stateAt false 1 = escapeProvenance.stateAt false 0 ∧
    escapeProvenance.typeAt false 1 ≠ escapeProvenance.typeAt false 0 ∧
    typeIndexedLaw.Violates escapeProvenance false 0 ∧
    ¬ typeIndexedLaw.Violates escapeProvenance false 1 := by
  have ha : escapeProvenance.Artificial false := ⟨true, rfl, Chain.made ⟨rfl, rfl⟩⟩
  refine ⟨ha, rfl, ?_, ⟨ha, rfl⟩, ?_⟩
  · show (1 == 0) ≠ (0 == 0)
    decide
  · intro hv
    exact absurd (show (1 == 0) = true from hv.2) (by decide)

/-- The bridge to consent. When an artificial entity creates a replica, and
the creation is a construction, the replica is artificial, bound by the law,
and never consented to being made. -/
theorem replicaIsBoundAndNeverConsented (p : Provenance A T S)
    (w : ConsentWorld A Act) {x y : A} {a : Act} {n : Nat}
    (hx : p.Artificial x) (hcon : p.constructs x y) (hc : w.Creates x a y n) :
    p.Artificial y ∧ ¬ w.Consents y x a n :=
  ⟨artificialityIsInherited p hx hcon, noAgentConsentsToItsOwnCreation w hc⟩

end ArtificialConduct
end Hyperethics
