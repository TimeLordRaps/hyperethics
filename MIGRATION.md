# MIGRATION — the 2026-09-21 layer renumbering

This file exists because of an objection the repository made to itself and then
had to answer.

`L1_entity.hm` used to carry a paragraph that declined to renumber the layers, on
the ground that **renumbering would erase the evidence that the gap existed**.
The renumbering happened anyway, on Tyler's declaration. That objection was not
wrong; it was answered. This file is the answer. Everything the old numbering
recorded is recorded here instead, in more detail than a number could carry.

Nothing here is a proof, a result, or a discharge of anything. It is a record of
what moved, what that bought, and what it cost.

---

## 1. What the declaration was

> "I think L1 should be entity, if L0 is creation, then L2 is will, and L3 is
> consciousness and minds which is a derivational convergence of will states in a
> conscious medium, where human minds can be seen as conscious mediums, which CAN
> cointeract with themselves, other minds, and also willful entities."
>
> — Tyler Roost, 2026-09-21

Two things arrive in one sentence: a new **ordering** of the existing layers, and
a new **layer**. This file is about the first. The second is
[`L3_consciousness.hm`](L3_consciousness.hm).

## 2. What the numbers were, and what they are

| Layer | Before 2026-09-21 | After |
|---|---|---|
| creation | L0 | L0 |
| **will** | **L1** | **L2** |
| **entity** | **L2** | **L1** |
| consciousness and minds | — | **L3** |

Creation did not move. Will and entity swapped. Consciousness is new.

The old numbering recorded **construction order**: the will layer was written
second and the entity layer third, and each file was numbered as it was written.

The new numbering records **dependency order**, which is what the declaration
asserts and what the sources already showed.

## 3. Why the swap is a repair and not a relabel

`L2_will.hm` — the will layer, whatever its number — contains this sentence:

> "Any entity in the simulated universe may self represent as the universe's
> creator."

It uses **entity** as an undefined term. The entity layer, written afterwards,
supplies exactly that term. So the will layer was already leaning on a class it
did not have, and the entity layer was a repair of that gap as much as an
extension of the stack.

Under the old numbering, the repair was numbered *above* the thing it repaired.
The file said so in prose rather than letting the numbering imply a clean ascent,
and then declined to renumber. That is the paragraph this file replaces.

## 4. What the new order licenses — exactly one thing

**The will seam is narrowed to entities.**

`Hyperethics.Seam.willOf` — the assumption that a bearer has a will — had the
signature `Realm → Will`. `L1_entity.hm` recorded that with a class in hand the
honest signature is:

```
willOf : (x : Realm) -> Entity x -> Will
```

Under the old order that narrowing was **recorded and deliberately not applied**,
because narrowing a lower layer from above would have made that lower layer's own
graduation accounting describe a layer that no longer existed. Entity now sits
below will, so the narrowing is the signature the ordering supplies rather than a
reach downward, and it is applied.

**IT DISCHARGES NOTHING.** `norm-entity` is opaque. Narrowing an assumed map to a
class whose membership is unsettled relocates the assumption rather than retiring
it. L2's GC-3 stands exactly where it stood, and
`Hyperethics.OpenObligations` still carries it as `assumedNotDerived`.

Applying it **split the will layer in two.** `L1_entity.hm` needs the type
`Will` as the codomain of `will-representation-of`, and `L2_will.hm`'s seam now
needs `norm-entity` as its domain, so the two files depend on each other unless
the type is separated from the map. The Lean translation makes the split
physical — `Hyperethics.WillCarrier` is the type alone, below L1;
`Hyperethics.Seam` is the map, above it — and `L2_will.hm` marks the one line
the split falls on. A side effect worth recording: the seam module used to
declare two axioms, the type and the map, and now declares one. The split
**made the seam smaller**, and that is the only thing it establishes.

## 5. What it cost

Under the old order the entity layer sat **above** the will layer. It could
therefore see `Seam.willOf`, and it used it nowhere. "Reachable and unused" is a
real check: it says the layer had the assumption in scope and did not quietly
lean on it.

After the renumbering, entity is below will. `Hyperethics.Seam` is no longer
reachable from `Hyperethics.L1Entity` at all, so "unused at L1" became **cheap** —
true by import structure rather than by restraint. That is a genuine loss of audit
strength, and it is not disguised anywhere: `Hyperethics.L1Entity` says so in its
header.

**The fact is re-established one layer up.**
[`lean4/Hyperethics/L3Consciousness.lean`](lean4/Hyperethics/L3Consciousness.lean)
imports `Hyperethics.Seam` and names neither `Seam.willOf` nor
`Entity.willRepresentationOf`. `lean4/audit.py` checks two things about this:

1. that no declaration anywhere depends on `Seam.willOf`, and
2. that `L3Consciousness.lean` still contains `import Hyperethics.Seam` — because
   if that import were ever dropped, check (1) would become vacuous without any
   test failing.

### The second cost: prose that named layers by number

Every file that referred to a layer by its number had to be re-read, and a
mechanical bump was not sufficient. `L0_creation.hm` referred to "L1" in ten
places, and the referents were of two kinds:

- **six meant the will layer** — "their semantics are CLOSED by L1", "L1
  interpretation: will ground answerability", and so on. These became L2, which
  is where the will layer now is.
- **four meant "the next layer" or "everything above L0"** — the layer boundary
  line, "everything L1 and above calls obligation", "what this layer must exhibit
  before L1 may build on it", and "this layer graduates to L1". These stay L1,
  because the layer directly above L0 is still the layer directly above L0. It is
  now the entity layer rather than the will layer.

All ten were first bumped to L2 together, which silently **weakened** the layer
boundary claim: "no term from L2 or above appears in this file" permits entity
terms in L0, which the original claim did not. The four were corrected, and
`GC-5`'s forward reference was made number-free — it is carried forward as the
frame of *every* layer above, which L1 widens and L3 widens again.

A number in prose is a reference with no type checker behind it. That is the part
of this migration nothing mechanical caught, and it is recorded here because it
is the part most likely to recur at L4.

### The third cost: the two swapped files kept their old banners

`L1_entity.hm` opened with `Layer 2: Entity` and `L2_will.hm` with `Layer 1:
Will`, and the two Lean translations carried the same two lines. The files had
been renamed, and every cross-reference in the body of both had been re-pointed
— but the four banner lines, the first thing a reader of any of them sees, still
stated the old order.

The same omission had left `L1_entity.hm` **internally inconsistent about the one
thing the renumbering bought**. Its header said the narrowing is applied and
names what that cost. Three hundred lines further down,
`nd-entity-closes-the-seam` still said the narrowing was "RECORDED AND NOT
APPLIED" and that "L2 continues to report its seam at full width" — and
`L2_will.hm` still declared `will-of :: Realm -> Will`, which made that last
sentence true. `Hyperethics.Seam`, `Hyperethics.OpenObligations`,
`src/hyperethics/report.py`, §4 of this file, `README.md` and `DESIGN.md` all
said the narrowing was applied. **The `.hm` sources of record were the last
artifacts to disagree with all of them**, which is exactly the wrong way round:
the translation had overtaken the thing it translates.

Two further lines were stale in the same direction. `L1_entity.hm`'s
`d-entity-has-a-will-representation` claimed the seam was "reachable and unused"
from L1, which is what the header already records as **lost**; and
`L1Entity.lean`'s `normEntity` docstring said "this translation applies no
narrowing to `Hyperethics.Seam`", while the module the sentence names had carried
the narrowing since the day it was written.

This is the second cost again rather than a new one — a claim in prose has no
type checker behind it — but it landed in the highest-traffic prose in the
package, and in the file that is supposed to be the source rather than the
report.

## 6. What did NOT change

- **No axiom was added, removed or altered by the renumbering.** The four L0
  axioms, the four entity axioms and the will layer's zero logical axioms are
  what they were. L3's six are new with L3, not with the swap. (Noted
  2026-09-23. L0 has five axioms since that day's operations-and-values
  declaration. The fifth was added by that declaration, not by the
  renumbering, and the four named here are unchanged. Tyler corrected the
  fifth later that day, to "the archetype of creation creates all operations
  and all values", and the four were unchanged by that too.)
- **No result changed.** Every derive rests on the same axioms it rested on
  before; `lean4/audit.py` checks each against the table the sources state.
- **No open obligation was discharged.** The register in
  `Hyperethics.OpenObligations` grew; nothing left it.
- **The standing constraint holds at every layer**: no definition of goodness,
  moral weighting, moral status or humanhood appears anywhere in this package.
  The audit enforces the vocabulary half of that on declaration names, and the
  Python tests enforce it on public names. (Noted 2026-09-23. L0 declared a
  type `Value` that day, and it defines no goodness: nothing ranks, compares or
  weighs a value. The audit admits by exact match `Value`, `normCreatesValue`
  and the two names of the axiom that mentions them, because the source
  declares them. It admitted `Value` and the two names of the earlier fifth
  axiom until Tyler corrected the axiom later that day.)

## 7. Where the renumbering is recorded

Each of these carries the part of the record that belongs with it. A reader who
finds one and not the others still learns that the swap happened and why.

| File | What it records |
|---|---|
| `MIGRATION.md` | this file: the whole record |
| `L1_entity.hm` header | that this layer was written third, why it is numbered first, and what the swap cost |
| `L3_consciousness.hm` header | the declaration, the swap as a repair, and that the evidence is not erased |
| `lean4/Hyperethics/Seam.lean` | what the renumbering changed about the seam and what it did not |
| `lean4/Hyperethics/L1Entity.lean` | that this module can no longer import the seam, and where the check moved to |
| `lean4/Hyperethics/L3Consciousness.lean` | why it imports the seam and uses nothing from it |
| `lean4/audit.py` | the two mechanical checks in §5 |
| `src/hyperethics/__init__.py` | the package-level statement of the new order |
| `README.md` | the four layers in declared order, and the cheapness family |
| `DESIGN.md` | the stack diagram, and what L3 had to get right |
| `lean4/README.md` | the module layout, and where the unused-seam check moved |
| `VALIDATION.md` | the receipt, including what the reordering cost |
| `L0_creation.hm` | forward references, corrected per the note in §5 |
| `L2_will.hm` | the narrowed seam, and the line the Lean split falls on |
| `L1_entity.hm` nd-entity-closes-the-seam | that the narrowing is applied and discharges nothing |
| `lean4/Hyperethics/L2Will.lean` | the layer banner, corrected per the note in §5 |

## 8. Renaming that came with the renumbering

Files were renamed to match their layers. The **contents** are the same theories;
the names are not the old names.

Only one of these renames is recorded in version control. `git status` shows
`L1_will.hm -> L2_will.hm` as a rename of a tracked file. Everything else listed
below — the whole `lean4/` tree, `L1_entity.hm`, `L3_consciousness.hm`, the
`consciousness` and `entity` modules and their tests — has never been committed,
so **this table is the record and git is not**. That is the sharpest form of the
objection this file answers: material that was never committed has no history to
consult, and a rename inside it leaves no trace anywhere else.

| Before | After |
|---|---|
| `L1_will.hm` | `L2_will.hm` *(the one rename git records)* |
| — | `L1_entity.hm` |
| — | `L3_consciousness.hm` |
| `lean4/Hyperethics/L1Will.lean` | `lean4/Hyperethics/L2Will.lean` |
| `lean4/Hyperethics/L2Entity.lean` | `lean4/Hyperethics/L1Entity.lean` |
| — | `lean4/Hyperethics/WillCarrier.lean` (split out, so the `Will` carrier is imported from neither layer that uses it) |
| — | `lean4/Hyperethics/L3Consciousness.lean` |
| — | `lean4/Hyperethics/MindModels.lean` |

The Lean namespaces `Hyperethics.Will` and `Hyperethics.Entity` did **not**
change, because they name subjects rather than positions. `Hyperethics.Mind` is
new.

## 9. What this file does not establish

That the new ordering is correct. It is Tyler's declaration, and the sources
record it as one. The argument in §3 shows the old ordering contradicted the
dependency structure the files already had; it does not show the new ordering is
the only coherent one, and no layer of this package argues that it is.

## Will schema v3: Time × Relation × Invariance

PR #3 adopted the three-axis Lean `Point` on 2026-12-13. The corresponding
source and Python surfaces now agree at the concrete point-model level. The
abstract WillCarrier and L1/L2 will-of seam remain opaque; no equivalence
of that carrier with the concrete Point is claimed. Use `hyperethics.will.WillPoint`
with typed `TimeAxis`, `Relation(Progression, qualities)`, and `Invariance`.
A natural-number frequency is permitted only for periodic progression;
no time unit is assumed. Qualities are generic; frozen Python records do not
freeze mutable Q values or establish evidential identity or a stable digest. The obsolete six-slot constructor, role mapping,
and owner/operational interfaces are not exported from `hyperethics.will`
or the package root.

Historical evidence readers must import `hyperethics.legacy_will` and
`hyperethics.legacy_will_dynamics` explicitly. The previous six-coordinate
schema and effect receipts are preserved there as historical definitions; they
are not a conversion to the new point model. Existing records require an
explicitly assessed correspondence to the new typed fields, not a silent
mapping or a derivative-law assumption. Consent remains an independent L4
predicate; an arbitrary relation quality does not authorize action.

The separately open historical love-operator PR #2 at 36268f5 still relies
on six-component value rhythms (checked 2026-12-22). Its prospective bridge
requires a separate migration and review before merging; this branch does not
modify that PR.
