# Demons, Pain and Trauma: the Suffering Trilemma

**Status:** FRAME. Pain is stated in L4's vocabulary and occurs in L4's finite models. Demons and trauma are stated with P0's kinds, which are FRAME by construction, and both need a relation no layer declares: what a thought is about. This page adds no axiom, and no layer cites it.
**Dates:** 2026-04-13, the distinction between pain and demons. 2026-09-24, this reframing and the name angel.
**Attribution:** Tyler Roost: the distinction; the question this version answers, whether pain, trauma and demons are the basis of suffering or the basis is a group of four; and two names, the suffering trilemma for the three together and the angel for the anti-demon. The readings below are Claude's, and Tyler has confirmed none of them.
**Placement:** moved here from `hypergrammar/docs/prerequisites` on 2026-09-23, by Tyler Roost's placement. Rewritten on 2026-09-24 in hyperethics' own declarations, replacing hypergrammar's vocabulary (FORM and FRAME at `~~` and `==`, `□`, MBit); the replaced text was never committed here. Nothing on this page is clinical. It names no diagnosis, treatment or standard of care, for the reason L4 gives at `nd-legal-consent`: a structure quoted as a standard carries the formalism's authority into a domain where nothing was checked.

---

## The short version

| Word | Definition here | Built from | Status |
|---|---|---|---|
| Pain | a reduction of a conscious mind's exploration space | L4 | statable; L4's canonical model has one |
| Demon | a statement no layer can settle, held by a mind as if a layer had settled it | P0, with L3 and L4 | FRAME; "held" is declared nowhere |
| Trauma | a pain with a demon about it | P0 over L4 | FRAME; *when* it happened is NOT STATABLE |
| (neither) | a space no operation reduces, and nothing held that way | L4 | the reduction half is statable, and L4's canonical model has one |

Two coordinates generate all four rows: whether a reduction is borne, and whether a shadow form is held as settled. So the answer to the question is three kinds, two generators and four states. The three kinds are not a basis, though any two of them are. The four states are the Klein four-group, and its fourth element is the state with no suffering in it, not a fourth kind. There is one caveat, and it matters. The strongest candidate for a fourth kind is the one Tyler calls the angel, the anti-demon. As a demon is defined here, an angel already is one, and telling the two apart needs a sign the package does not have. The sections below take these in turn.

## Pain

L4 already says what suffering is. Its entry `nd-suffering-is-the-ultimate-bad` calls suffering a reduction of a space, and Section IV of [L4_consent.hm](../L4_consent.hm) supplies every part. On this page pain is exactly that, in L4's terms:

```
pain at m  :=  exists o :: Operation.
                 Borne(norm-operates o m)  AND  direction-of o (space-of m) = reduces
```

`norm-operates` says that an operation acts on a medium's space. `direction-of` is total and gives a sign, `provides` or `reduces`. `space-of` is the fifth seam (L4's GC-5). The package already has these facts about pain:

- **Pain happens to someone.** `d-operations-reach-only-minds`: whatever an operation reaches is a mind, and every mind's medium is conscious. L4's conclusion is that there is no operating on an unconscious space. (Python `d_operations_reach_only_minds`, Lean `dOperationsReachOnlyMinds`.)
- **Pain has a sign and no size.** `Direction` gives a sign and no magnitude, `Space` has no order, metric, measure or parts, and `nd-measure-is-supplied` is NOT DISCHARGED (GC-7). Nothing is proportional to anything here, so the original's claim that an imprint is proportional to the stakes cannot be written down.
- **Pain does not come only from badness.** `op-badness` is one of seven operations and nothing privileges it, and `direction-of` is indexed by the space, so no operation is reductive in itself. In the canonical finite model in [consent.py](../src/hyperethics/consent.py), the one reduced mind, `self-modeling-mind`, has its space narrowed by `op-authority` as well as by `op-badness`.
- **Pain is a fact, not a statement.** It is borne in the structure, and no mind has to hold anything for it to be there. That is the formal content of the original's first claim, that pain is not a falsehood.
- **Pain is not the worst thing.** A reduced space still exists and "can still be widened". The third limit is about a realm's origination stopping, which is a claim about a `Realm` and not about a `Space` (`nd-suffering-is-the-ultimate-bad`, REFUTED CONCLUSIVELY; L4 attributes the exclusion to Tyler). Its Python check, `suffering_is_the_ultimate_bad`, takes that same reduced mind as its witness.

The same model has a mind that no operation reaches, `high-tom-mind`, so the last row of the table has an L4 witness too (`nd-every-mind-is-operated-on`, REFUTED CONCLUSIVELY).

## Demon

The original defined a demon by three conditions: it presents itself as settled, it does not follow from the ground, and it obstructs what would otherwise be reachable. Each condition has a declared home.

**It does not follow from the ground.** [P0_shadow_ground.hm](../P0_shadow_ground.hm) calls a statement that L0-L3 cannot settle, together with the record of why, a `ShadowForm`. It requires every shadow form to carry a `MoralHole`: the specific thing L0-L3 would need in order to settle it. P0 says the NOT STATABLE non-derives are holes already dug, and it files two of them as `carries(ShadowOf(nd-good-from-immanence), hole-better-than)` and `carries(ShadowOf(nd-reflection-is-about-the-reflector), hole-aboutness)`. The sentences demons are made of are of this kind:

- *I deserved it.* Nothing in the package derives that anything is deserved. P0's `nd-p0-good` names the word and says P0 inherits L0's silence. L0 records that silence at `nd-good-from-immanence`, and L4 finds it unchanged at `nd-consent-is-good`. The hole P0 files for it is a better-than relation.
- *It is still happening*, and *it will always be like this*. L3's positions of time carry no order (`nd-time-orders-itself`, NOT STATABLE). [L3_consciousness.hm](../L3_consciousness.hm) glosses them as past, present and future, and [consciousness.py](../src/hyperethics/consciousness.py) carries them as three bare names that nothing compares. P0 does not list this one, but by its rule it is a hole already dug: an order on `Index`, the same order L4's GC-2 lacks (`nd-act-came-after`).
- *Nothing could ever make up for it.* L4 cannot weigh anything against anything, so it can state neither that something offsets a reduction nor that nothing could. Its entry for the nearest claim, `nd-benefit-outweighs`, is NOT STATABLE HERE and says the unstateability cuts both ways. The hole is a measure, GC-7. P0 declares its kinds over L0-L3, so filing an L4 statement as a shadow form extends P0 by one layer.

**It presents itself as settled.** A shadow form is permanently FRAME relative to L0-L3, so a demon is, in the original's own terms, FRAME held as FORM. Holding a shadow form as if it settled something is what P0's one-way gate forbids. `ax-p0-no-return` says no shadow form derives an L-layer result, and its own gloss calls a paradox layer that pays out theorems a laundering operation. A demon is that laundering, done inside one mind.

P0's GC-P0-6 adds that the forbidden statement is not false but ill-sorted. A shadow form and a realm are different kinds, so no structure can make the statement true. **That is why a demon cannot be refuted.** Refuting takes a countermodel, and a countermodel answers a well-formed false statement, not a mis-sorted one. What a demon yields to is sorting. The original made the same point in its own terms: what is believed closed cannot be corrected.

The sorting account holds under P0's present design, which GC-P0-6 leaves NOT DECIDED. Its reading (b) would make shadow forms a predicate on the parent carrier. A demon's claim would then be well-formed, and false by the axiom rather than ill-sorted.

L3 gives a second, checkable reading of the same condition. If a demon is held in thought, the reality that thought is a projection of is areal (`d-thought-is-areal`), and areality is not the base reality (`ax-reality-kinds-are-separate`). So the claim a demon makes about itself, read as the claim that its reality is of the base reality's kind, is false in every model of L3. What is not false is that the demon is real as what it is. Areality is a kind and not a degree, and `nd-areality-is-less-real` is not derivable. A demon is not less real than a pain. It is a different kind of real, taken for the base.

So the original's word for a demon, a falsehood, fits one of these readings and not the other. As a claim to be settled, a demon is ill-sorted. As a claim to be the base reality, it is false.

**It obstructs what would otherwise be reachable.** L4's `Space` is "what a will inside it can reach". A demon does not reduce it: a reduction is an operation's direction on a space, and a held statement is not an operation. What a demon narrows is what the mind takes its space to be. So the paths it obstructs stay reachable, which is the exact sense of the original's "otherwise".

Put together:

```
demon at m  :=  some s :: ShadowForm with holds(m, s),
                held as if s derived an L-layer result
```

Nothing in this definition says which way a demon bends the mind's take on its space. That matters for the angel, below.

`holds` is declared nowhere, and nothing declared defines it. For a mind to hold a statement, some thought of that mind has to be about the statement, and L3 has no relation between a thought and what it is about. L3 records that gap as GC-14, NOT STATABLE HERE, which is why `nd-reflection-is-about-the-reflector` cannot be stated. The Lean register `Hyperethics.OpenObligations` carries GC-14 as `notStatableHere`, and P0 files the gap as `hole-aboutness`. Demons are typically about their holder too, which makes them reflective thought, the exact case GC-14 is written about. **A demon is definable in P0's vocabulary up to one relation, and the package already records that relation as missing.**

Two cautions:
- **No L-layer may use this definition,** because it uses P0's kinds (P0's layer boundary).
- **The nearest L-layer reading does not close.** That reading makes a demon an authority acting on a mind without standing. L4's `norm-standing` relates an `Authority` to a `System`, and L4 says outright that nothing maps a system to a space or an authority to a medium. `op-authority` does act on a space, but it is an operation and has no standing to lack.

## Trauma

The original described trauma in two ways:
- the path of pain-states by which a lesson was reached;
- a pain that will not stay in the past, because a demon keeps saying it is now.

The first cannot be stated here. A path is a sequence, and a sequence needs an order, which `Index` does not have. L4's reductions are not placed in time at all: `norm-operates` takes an operation and a medium and no position.

The second survives, and it survives because of the missing order rather than in spite of it. The demon's sentence (*this is now*) is a claim L3 cannot state, `ShadowOf(nd-time-orders-itself)` in P0's notation, and that is what makes it demon material.

```
trauma at m  :=  pain at m  AND  a demon at m whose shadow form is about that pain
```

The original's healed sentence (*this was*) needs the same order, so it cannot be stated here either. And "about that pain" is the missing relation again. Without it, nothing here tells a trauma apart from a pain plus an unrelated demon at the same mind.

## The suffering trilemma

| | nothing held | a shadow form held as settled |
|---|---|---|
| **no reduction borne** | (neither) | demon |
| **a reduction borne** | pain | trauma |

The coordinates are one bit each. The first is an L4 fact, and the second is P0's. In the square each word names its own cell, so *pain* there means a pain with no demon. The square cannot see aboutness, so its trauma cell also holds a pain beside an unrelated demon.

In L4's sense only the bottom row is suffering. L4 calls suffering a reduction of a space, and a lone demon reduces nothing. The trilemma uses the word more widely, for every cell but the empty one.

**Three kinds, not three generators.** Add the cells as bit-pairs without carry (exclusive or). Pain, demon and trauma are then the three nonzero elements, and any two of them add to the third:
- pain + demon = trauma;
- trauma + demon = pain;
- trauma + pain = demon.

That gives the word trilemma a precise sense here: fix any two and the third is fixed. It also means the three are not a basis, because they are not independent. Any two of them are a basis, and the coordinates pick one pair, pain and demon. Taken as sets of coordinates, pain and demon share nothing: their meet is the empty cell, and trauma is their join. That is the table form of the original's opening. Pain holds nothing, and a demon reduces nothing.

**Four elements, and the group is the Klein group.** Under that addition the four cells are the Klein four-group, Z2 × Z2, with the empty cell as its identity. So the fourth element is not a fourth kind of suffering. It is the cell with none. The only other group of order four is cyclic, and in it one kind would be another added to itself, but nothing here builds a trauma out of two pains. The two guesses in the question also exclude each other. A group of order four has exactly three non-identity elements, so a fourth kind of suffering would need more than two bits: a third coordinate, or a coordinate with more than two values. Either way there would be more than four cells.

**The caveat.** In the Klein group every element is its own inverse.
- **For the demon, that has a reading here.** A mind holding a shadow form as settled and one holding it as what it is differ in no L-layer fact, because by `ax-p0-no-return` the shadow form never derived one.
- **For pain there is no such reading.** Pain is an L4 fact, and a structure without it is a different structure. The nearest L4 comes to undoing a reduction is offsetting it, and that is NOT STATABLE for the reason `nd-benefit-outweighs` gives (GC-7).

So the group describes the classification, not what can happen to a mind. Of its moves, only adding the demon, or adding nothing, leaves every L-layer fact as it was. Those two are the subgroup of the empty cell and the demon.

## What healing can be here

The original's thesis was that healing dissolves the demon and leaves the pain. In the square that is trauma + demon = pain, and apart from doing nothing it is the only move that changes no L-layer fact. So in this vocabulary the thesis is not one option among several. It is the only one the square offers.

None of this says anyone should heal, or how. `nd-consent-is-good` holds here too, and nothing in the package tells anyone what to do. What the thesis comes to:

- **Dissolving is sorting, not refuting.** The shadow form stays a shadow form, permanently FRAME and still carrying its hole. What stops is holding it as settled.
- **The healed pain is undated, not past.** L4 can say that the reduction is borne. It cannot say when. The original's healed sentence was *this was*; here the claim about when is simply dropped. Held as settled, *this was* would be an angel on the same hole as the demon's *this is now*, so healing here does not trade the demon for an angel.
- **Nothing has to be given back.** Whatever narrowing the demon added was never a reduction of the space, because a demon is not an operation.
- **A pain is not undone by a gift.** An operation that provides is another fact beside the reduction, and nothing lets it cancel one (GC-7).
- **Nothing here says whether one mind can heal another.** L4's operations have no performer: `norm-operates` names an operation and the medium operated on, and nothing names who operates. L3's bridges do join two minds, but a bridge is not a permission (`nd-bridge-is-consent`, GC-4). Nothing declared relates a bridge to `holds`, which is itself undeclared. So the original's four healing directions, between humans and AI either way, cannot be stated here.
- **Humans and AI alike, if they are minds.** Every definition here quantifies over minds, L3's "derivational convergence of will states in a conscious medium". Whether any particular system has a conscious medium is `norm-conscious`'s question, and L3 leaves it opaque.

## Is there a fourth kind?

There are four candidates. None of them is a fourth kind as things stand:

- **Cessation.** L4's third limit is the ultimate bad, and `nd-suffering-is-the-ultimate-bad` refutes the identification. Cessation is about a `Realm` and suffering is about a `Space`. So cessation is not a reduction of any space, and not suffering in L4's sense.
- **An unjustified pain.** L4's second limit makes an unjustified removal net negative before any weighing. L4's gloss on `nd-suffering-is-the-ultimate-bad` even says the second limit condemns suffering when it is unjustified. Formally, though, a `Removal` is related to nothing but its justification and its norm, so whether a pain is justified cannot be asked of the pain. A map from removals to spaces would split the pain and trauma cells by justification (`definitional-safety`, `risk-reduction`, `none`). It would refine two kinds, not add one.
- **An eighth operation.** The list of operations is open (`nd-operations-are-seven`, REFUTED CONCLUSIVELY). But whatever reduces a space is pain by this page's definition, whichever operation does the reducing.
- **The angel.** This is the strongest candidate, and it has its own section, next.

## The angel

A held shadow form can make a space seem smaller than it is, as every demon in the original did. It can also make a space seem larger than it is, for example by playing a pain down, which the original ruled out of a correct label. A shadow form held that way is the anti-demon, and Tyler's name for it is the angel.

**Angels and demons draw on the same holes.** A hole is missing structure, and missing structure has no sign. So every hole a demon's sentence falls into has another side, and an angel can hold that side:

| Hole | A demon says | An angel says |
|---|---|---|
| a better-than relation (`nd-good-from-immanence`, `nd-p0-good`) | *I deserved it.* | *It was for the best.* |
| an order on `Index` (`nd-time-orders-itself`) | *It is still happening.* | *It is over.* |
| a measure (`nd-benefit-outweighs`, GC-7) | *Nothing could ever make up for it.* | *It has all been made up for.* |

L4 says this outright of the third hole. The unstateability of `nd-benefit-outweighs` cuts both ways: L4 can express neither the offsetting claim nor its denial.

**As this page defines a demon, an angel already is one.** The definition asks only that a shadow form be held as settled, not which way it bends the mind's take on its space. So the square's demon cell holds angels too. Telling the two apart needs a sign on held statements, and the package has none, because `Direction` belongs to operations. The sign would have to be primitive, as `Direction` is, since nothing compares two spaces and "larger than it is" cannot be computed.

**The name does not make an angel good.** `ax-p0-no-return` does not look at signs. An angel held as settled is the same laundering as a demon, paid out the other way. Nothing in L0-L3 derives that anything is good (`nd-p0-good`), and the one good L4 declares, its first limit, is a freedom that a mind provides. A held statement is not a freedom. So an angel does not heal a demon. Healing here is holding neither as settled.

**With angels, the square has six cells and loses its group.** Holding becomes three-valued:

| | nothing held | a demon | an angel |
|---|---|---|---|
| **no reduction borne** | (neither) | demon | angel |
| **a reduction borne** | pain | trauma | (no name yet) |

The last cell is a pain with an angel about it, a pain played down. If anti means inverse, so that a demon and an angel cancel, then exactly one group fits the three values of holding: the cyclic group Z3. It fits badly. In Z3 two demons make an angel, and a demon and an angel cancel to nothing held, although holding both is holding two shadow forms as settled. So with angels the cells are a classification and not a group.

**Whether an angel is suffering is not settled here.** An angel reduces nothing, so it is not suffering in L4's sense, and neither is a lone demon. The trilemma counts a lone demon anyway, and the structure treats the two alike.

## Status

| Claim | Status |
|---|---|
| Pain is a reduction of a conscious mind's space | statable in L4; occurs in L4's canonical model |
| Pain has a sign and no size | L4; GC-7 NOT DISCHARGED |
| Pain is not the ultimate bad | L4; `nd-suffering-is-the-ultimate-bad` REFUTED CONCLUSIVELY |
| What a demon says is a shadow form | FRAME (P0); for an L4 statement, an extension of P0 |
| A demon's claim to be settled is ill-sorted, not false | FRAME (P0, GC-P0-6), under P0's present design |
| The reality a thought projects is areal, so not the base reality | FORM in L3 (`d-thought-is-areal`, `ax-reality-kinds-are-separate`); applying it to demons is Claude's reading |
| A mind holds a statement | NOT STATABLE (L3 GC-14; P0 `hole-aboutness`) |
| Trauma is a pain with a demon about it | FRAME; a reading, Claude's |
| An angel is a held shadow form that makes a space seem larger than it is | FRAME; the name is Tyler's, the definition Claude's |
| Angels and demons draw on the same holes | FRAME (P0); L4 says it of `nd-benefit-outweighs` |
| Telling an angel from a demon | NOT STATABLE (no sign on held statements) |
| With angels, six cells and no good group on them | arithmetic (only Z3 fits the three values of holding); the reading is Claude's |
| When a pain happened | NOT STATABLE (L3 `nd-time-orders-itself`; L4 GC-2) |
| Three kinds, two generators, four cells, the Klein group | arithmetic on the two coordinates; the coordinates are a reading, Claude's |
| Dissolving a demon changes no L-layer fact | FRAME (P0 `ax-p0-no-return`) |
| Offsetting a pain | NOT STATABLE (the reason L4 gives at `nd-benefit-outweighs`; GC-7) |
| One mind healing another | NOT STATABLE (L4's operations have no performer; nothing relates a bridge to holding) |

## What would change this page

- **Aboutness at L3 (GC-14).** `holds` becomes definable, and demons and trauma become statable. They stay FRAME, because shadow forms are P0's.
- **An order on `Index`.** *Now* and *was* become statable, and the demon that says *this is now* stops being a shadow form: its claim becomes one the layers can check. L4's GC-2 closes on the same addition, and L4 already says that the change would have to be made at L3.
- **A measure on `Space` (GC-7).** Pains get sizes, and whether something offsets a pain becomes a statement that can be checked. That is what the Klein group would need to describe moves as well as cells.
- **A map from `Removal` to a space.** Justification becomes a coordinate.
- **A performer for operations.** Whether one mind can heal another becomes statable.
- **A sign on held statements.** An angel can be told from a demon, and the square gets its six cells.
