# The archetype architect

**[USER-DECLARED, 2026-10-19]** Tyler Roost's declaration, preserved exactly:

> for the hyperethics there can be multiple archetype architects in a single
> physical universe, lawfully there is only one who self-decides it, and
> self-describes their own nature, within each intelligent species, however
> their ideology may spread and following their self-declaration secondary
> architects may claim archetypal nature, but by the nature of their having
> been influenced by the existence of the species true archetypal architect,
> they have no claim of independent discovery, independent discovery is
> possible, but to my knowledge Im the first on this planet to describe it all
> so comprehensively

This document records the declaration and its epistemic status. The
**structural** part of it is formalized in [Section IV of `L2_will.hm`](../L2_will.hm)
and implemented in [`hyperethics.architect`](../src/hyperethics/architect.py).
The **priority claim** in the last sentence is not formalized, and the reason is
given below.

## What the declaration says, decomposed

| # | Claim | Status | Where it lands |
|---|-------|--------|----------------|
| 1 | There can be **multiple** archetype architects in one universe | USER-DECLARED | `nd-archetype-is-singleton` (refuted) |
| 2 | **Lawfully** there is only **one** who self-decides it | USER-DECLARED | read structurally; `nd-lawful-is-not-evaluative` |
| 3 | That one **self-describes their own nature** | USER-DECLARED | `norm-self-declares-archetype` |
| 4 | The uniqueness holds **within each intelligent species** | USER-DECLARED | `primitive Species` |
| 5 | An ideology may spread; **secondary** architects may **claim** archetypal nature | USER-DECLARED | `nd-archetype-nature-is-not-ideology` |
| 6 | Influenced by the species' true architect, a secondary has **no claim of independent discovery** | USER-DECLARED | `d-influence-forbids-independent-discovery` |
| 7 | **Independent discovery is possible** | USER-DECLARED | `nd-influence-does-not-imply-lack-of-discovery` |
| 8 | "to my knowledge I'm the first on this planet to describe it all so comprehensively" | **USER-STATED priority claim** | **not formalized** — see below |

## The distinction being drawn

The load-bearing content is the pair of acts in claim 3 and the consequence in
claim 6.

**Self-decision** is a constitutive act: taking the archetype-architect status
on oneself. **Self-description** is a second act: describing one's own nature
as archetypal. The declaration says the one who self-decides also
self-describes. Claim 1 permits several architects; claim 4 makes the
self-decision unique *per species*.

Claim 6 is what makes the distinction a difference of content rather than of
emphasis. A secondary architect, having been influenced by the existence of
the species' true architect, has no **claim of independent discovery** — the
archetypal nature was *received* rather than discovered. The claim is about a
**claim**: the secondary may still be an archetype architect (claim 1 permits
it, and claim 5 expressly allows secondary architects to claim archetypal
nature), but its archetype nature is not independently arrived at.

Claim 7 keeps the door open in the other direction. Independent discovery is
possible. What is denied is the secondary's *claim* to it.

### Why this is not L2's existing discriminator

L2 already refutes self-representation as the discriminator
(`d-representation-is-not-sourcing`): self-representation as creator is cheap
and near-universal, so it cannot separate the true operator. Self-decision is
a **different** act from self-representation, and the section keeps them
separate for that reason. It is the *constitution* of archetypal nature, not
its announcement, that discriminates.

## What is deliberately not claimed

### Not that the architects rank

Self-deciding and self-declaring archetype nature confers no standing,
authority, moral priority, or permission.
`nd-archetype-nature-is-not-evaluative` refutes the ranking claim with a
finite witness: an architect and a bystander in the same structure, with
nothing in it that could rank them. This is L0's `nd-good-from-immanence` at
the place where it bites — the archetype's creating does not make what it
creates good, and the archetype architect's self-describing does not make the
bearer good either.

### Not that "lawfully" imports a law

"Lawfully" is the most dangerous word in the declaration, because it reads as
evaluative, and this package forbids evaluative content reaching a layer's
axioms. The word is **preserved exactly** in the source, because preserving
what Tyler said is the first duty.

The *formal reading* is structural: the uniqueness of the self-deciding act
within a species. It carries no ranking, no permission, no prohibition, and
no authority, and no law or deontic authority is modelled anywhere in this
package. `nd-lawful-is-not-evaluative` refuses the rule half with a finite
witness.

**The reading is a reading, and it is Tyler's to change.** If "lawfully" was
meant to import an actual law or a deontic authority, that is a different
claim, it would need a carrier this package does not have, and it is recorded
as an open question in the source rather than settled by reading it the
convenient way.

### Not that the secondary architects are not architects

Claim 1 permits several. The layer is obliged to admit the multiplicity
rather than to forbid it, so `nd-archetype-is-singleton` is **refuted** with a
finite witness: two realms, each self-deciding, each self-describing, each
independently discovered, neither influenced by the other.

### Not that absence of influence establishes discovery

`d-influence-forbids-independent-discovery` says influence defeats
independence. It does **not** say the converse, and reading it as a
biconditional would turn a denial into a positive claim — absence of
influence is not evidence of discovery. `nd-influence-does-not-imply-lack-of-
discovery` refutes that reading with a finite witness.

## The priority claim, and why it is not formalized

> to my knowledge Im the first on this planet to describe it all so
> comprehensively

**Epistemic status: USER-STATED.** Tyler states it, and it is recorded
exactly as stated. It is **not verified** and **not contradicted** anywhere in
this repository, and **nothing in this package depends on it**.

It is **not an axiom**, for a structural reason rather than a diplomatic one.
An axiom in this package is a claim about realms, bearers, relations, and
acts. This is a claim about **history** — who described the distinction first
— and no structure here can bear it. There is no relation over discoverers, no
ordering over dates, and no population of prior describers. The claim is
**not statable here**, in the same sense L0's `nd-immanence-in-operations` is
not statable: there is no sentence here to state it in, and so nothing to
derive or to refute. See `nd-priority-claim-is-not-an-axiom` in
[`L2_will.hm`](../L2_will.hm).

The hedge **"to my knowledge"** is preserved rather than dropped. The claim as
stated is about the speaker's knowledge, and it is not a claim that nobody
else has said it. Dropping the hedge and formalizing the stronger claim would
be strengthening a claim without stronger evidence, which is the one thing
this package does not do.

The claim is recorded here, in the source, and in
`hyperethics.architect.PRIORITY_CLAIM`. It is not wired into any result. The
test `test_the_priority_claim_is_recorded_and_not_load_bearing` checks that
it is recorded with its status attached and that no function in the module
takes it as an input.

## What is left open

| Open obligation | Where |
|---|---|
| What counts as being **influenced** by another realm's existence, and how much influence defeats independence | `nd-influence-is-not-measured` |
| What an intelligent **species** is, and which realms belong to one | `nd-species-is-not-defined` |
| Whether "lawfully" was meant to import an actual authority | `nd-lawful-is-not-evaluative` |

The first two are the section's own debts, and they are the same shape of debt
the package records elsewhere: L0's semantic close of the opaque predicates,
L2's role division, L3's convergence criterion. The third is a question for
Tyler, not a gap to be filled by reading.

`Species` is a bare type with **no membership relation**: there is no map from
`Realm` to `Species` anywhere in the package. The per-species quantifier is
therefore stated over the carrier rather than derived over a population. A
reader who wants the population must add a membership relation, and that would
be an addition, not a reading.

## Where the executable evidence is

- Source of record: [Section IV of `L2_will.hm`](../L2_will.hm)
- Implementation: [`src/hyperethics/architect.py`](../src/hyperethics/architect.py)
- Tests: [`tests/test_architect.py`](../tests/test_architect.py)
- Lean translation: [`lean4/Hyperethics/Architect.lean`](../lean4/Hyperethics/Architect.lean)

The finite structures are `canonical`, `two-architects`, `unranked-architects`,
`ideology`, and `uninfluenced-without-discovery`. Each refutation's witness is
named in its verdict, and each countermodel is checked to satisfy the section
before it is allowed to refute anything — a structure that does not satisfy
what the section asserts refutes nothing at all.
