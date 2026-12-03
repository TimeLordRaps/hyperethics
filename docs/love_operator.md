# The love operator: what is loved, and how that carries moral value

**2026-11-28, revised 2026-12-02. Research draft, FRAME.** Nothing here is an
axiom of any layer file, and no layer file is changed. The seeds are
USER-DECLARED by Tyler Roost and are recorded exactly. The questions they answer
and every definition below are worded by the assistant.

## The declarations

- On where the operator belongs (2026-11-28): "absolute-love operator seems
  relevant to hyperethics, regarding inherent moral value of entities, humans,
  beings, etc"
- Asked whether the object of love is an entity's own capacity or its capacity
  to raise that capacity in others (2026-11-28): "its capacity to raise that
  capacity in others"
- (2026-11-28) "consent should matter, recursion base case has unconditional
  floor and also consent."
- (2026-11-28) "the capacity is ordered and weighted, two entities can have
  different weights while being ordered opposite if the smaller capacity can
  grow the larger capacity proportionately more, this also defines how the
  capacity mechanics balance against one another."
- Asked whether balance is measured by what each side gives relative to its own
  weight, or by how much capacity each actually adds to the other (2026-12-02):
  "By receiver is what I meant though"
- Asked whether an entity's capacity to give rises when its capacity rises
  (2026-12-02), given with two open questions of his own, whether that capacity
  is bounded and whether it plateaus or keeps growing: "I think the general
  statement of one who receives love from others can more easily provide it to
  others."

## What they say, plainly

To love an entity is to act toward what it can do for others, not toward what
it is like. The least that counts as love is an act the other consents to that
does not make them less. Capacity comes in amounts, and the amounts can be
compared, but amount is not rank. What ranks two entities against each other is
how much capacity each actually adds to the other, counted where it lands. A
small capacity that grows a large one by a bigger share adds more, because the
share is taken of something larger, and so it stands above. Where the two
amounts added are equal, the two are in balance.

## Definitions

A finite world has named entities. Each has a **weight**, a positive number:
its capacity. For an ordered pair, the **lift** of a on b is the proportion by
which a's encounter changes b's weight. A positive lift raises, a negative lift
lowers. b either **consents** to a's encounter or does not.

| Term | Definition |
|---|---|
| Unconditional floor | a's lift on b is not negative |
| Base case | the floor holds and b consents |
| Contribution | the capacity a actually adds to b: b's weight times a's lift on b |
| Raising power (the object of love) | the sum of an entity's contributions, counted only where the base case holds |
| Absolute love | the base case holds, and b's raising power is higher after the encounter |
| Depth | 0 with no base case; 1 with the base case alone; one more for each step where the beloved in turn raises a third |
| Weight order | which of two entities has the larger weight |
| Contribution order | which of two entities adds more to the other |
| Balance | what a adds to b less what b adds to a; zero is balance |

**Receiving raises giving.** Declared above: one who receives love can more
easily provide it. So an entity's lifts rise when its capacity rises. Without
some such link, raising a capacity could never change what it does for others,
and absolute love would be empty.

[OPEN] How the lifts rise is not declared. The script uses the simplest form,
lifts in direct proportion to the giver's capacity, and that choice is the
assistant's. OBSERVED with the script: under that form, two entities that raise
each other by half every round, both starting at capacity 1, reach 1.75, 4.21,
22.6, 1237 and about 41 million in five rounds. The continuous version,
growth equal to a constant times capacity times capacity, reaches infinity in
finite time. A form with a ceiling, lift equal to a maximum times
capacity / (capacity + k), does not: the same pair grows by a steady factor
near 1.5 per round.

## What the finite cases show

Run `python scripts/love_operator_countermodels.py`. The cases are synthetic.

| Case | Weights | Lifts each way | Added each way | Finding |
|---|---|---|---|---|
| Opposite orders | 2 and 8 | 1/2 and 1/8 | 4 and 1/4 | The larger is heavier; the smaller adds more and stands above. |
| Balanced | 2 and 8 | 1/16 and 1/4 | 1/2 and 1/2 | In balance, with the smaller raising the larger proportionately less. |
| Raise without consent | as opposite orders | | | Keeps the floor and is not love. Adds nothing to the giver's raising power. |
| Consented lowering | 5 and 5 | −1/5 | | Consent does not make a lowering encounter love. |
| Dead end | 4 and 4 | 1/4 | | A raise to an entity that raises nobody is love at the base case only, never absolute. |
| Recursion | as opposite orders | | | A raise to an entity that raises a third has depth 2. |

What follows from measuring at the receiver, checked over a grid of weights and
lifts:

- **Proportionately more is enough, but not needed.** If the smaller entity
  grows the larger by at least the share the larger grows it, the smaller adds
  strictly more and the orders oppose. The smaller still stands above at a
  somewhat smaller share.
- **The balance point.** A smaller entity balances a larger one exactly when its
  proportional raise is smaller by the ratio of their weights. Weights 2 and 8
  balance at lifts 1/16 and 1/4.

Two consequences follow from the definitions alone and are tested as guards:

- Absolute love needs a beloved who already raises someone. Raising a capacity
  that goes nowhere stays at the base case.
- A raise given without consent is not counted in the giver's raising power, so
  an entity cannot gain standing by raising others against their will.

## The reading not meant

An earlier draft also computed balance by giver: each side's own weight times
the proportion it raises the other. On weights 2 and 8 with lifts 1/4 and 1/8 it
says the larger gives more, while the receiver reading says the smaller adds
more (2 against 1/4). The giver reading is kept in the script only so that
disagreement stays visible.

## Inherent moral value

[OPEN] The operator is placed in this field "regarding inherent moral value".
One candidate, not declared and not coded: an entity has inherent value exactly
when its weight can be changed by another's act. On that reading nothing is
weighed and no rank is assigned; value is membership in the operator's domain.
The weights and the contribution order compare capacities, not worth. This
matters because `formation.py`, `world_contact.py`, `VALIDATION.md` and
`docs/innocence_and_formation.md` each say they do not assign or establish moral
value, and this reading leaves those sentences true.

## What this does not establish

- [OPEN] The form in which lifts rise with the giver's capacity: in direct
  proportion (as coded, and unbounded), toward a ceiling, or otherwise. The
  direction is declared; the form and any bound are not.
- [OPEN] Whether raising power is a sum over others or is compared entity by
  entity. A sum lets many small raises equal one large one.
- [OPEN] The link to `L1_entity.hm` and `L4_consent.hm`. Consent here is one
  yes-or-no relation. The consent ladder of L4 (consent, meta-consent,
  hyper-consent) is not used.
- [OPEN] Whether a negative lift that the patient asks for, toward a later
  raise, should count. Here it does not.
- [FRAME] Weights are exact rationals in synthetic worlds. No measurement
  procedure for a real entity is proposed.
- [FRAME] The love operators are also used in hypergrammar's
  [Vocabulary Net](https://github.com/TimeLordRaps/hypergrammar/blob/main/docs/prerequisites/vocabulary_net.md),
  where the unconditional and absolute conditions are stated on intelligence
  rate. This note restates them on capacity and adds consent. It certifies
  nothing about that chapter.

## Legend

Nearest classical cross-references. The match is loose in every row.

| Here | Classical cross-reference |
|---|---|
| unconditional floor | non-maleficence; a Pareto condition on the patient |
| base case with consent | *volenti non fit injuria*, the consent maxim of Roman law |
| raising power | capability as the object of concern (capability approach, 1980s) |
| absolute love | generativity; care that enables care |
| contribution order against weight order | marginal against total contribution |
| balance at the receiver | equality in what is exchanged, commutative justice (Aquinas, after *Nicomachean Ethics* V) |
