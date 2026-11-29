# The love operator: what is loved, and how that carries moral value

**2026-11-28. Research draft, FRAME.** Nothing here is an axiom of any layer
file, and no layer file is changed. The seeds are USER-DECLARED by Tyler Roost
in one working session and are recorded exactly. The questions they answer and
every definition below are worded by the assistant.

## The declarations

- On where the operator belongs: "absolute-love operator seems relevant to
  hyperethics, regarding inherent moral value of entities, humans, beings, etc"
- Asked whether the object of love is an entity's own capacity or its capacity
  to raise that capacity in others: "its capacity to raise that capacity in
  others"
- "consent should matter, recursion base case has unconditional floor and also
  consent."
- "the capacity is ordered and weighted, two entities can have different
  weights while being ordered opposite if the smaller capacity can grow the
  larger capacity proportionately more, this also defines how the capacity
  mechanics balance against one another."

## What they say, plainly

To love an entity is to act toward what it can do for others, not toward what
it is like. The least that counts as love is an act the other consents to that
does not make them less. Capacity comes in amounts, and the amounts can be
compared, but amount is not rank: a small capacity that grows a large one by a
bigger share stands above it in the order that matters here, and that same
comparison is what keeps unequal capacities in balance.

## Definitions

A finite world has named entities. Each has a **weight**, a positive number:
its capacity. For an ordered pair, the **lift** of a on b is the proportion by
which a's encounter changes b's weight. A positive lift raises, a negative lift
lowers. b either **consents** to a's encounter or does not.

| Term | Definition |
|---|---|
| Unconditional floor | a's lift on b is not negative |
| Base case | the floor holds and b consents |
| Raising power (the object of love) | an entity's weight times the lifts it gives, counted only where the base case holds |
| Absolute love | the base case holds, and b's raising power is higher after the encounter |
| Depth | 0 with no base case; 1 with the base case alone; one more for each step where the beloved in turn raises a third |
| Weight order | which of two entities has the larger weight |
| Raising order | which of two entities grows the other by the larger proportion |

## What the finite cases show

Run `python scripts/love_operator_countermodels.py`. The cases are synthetic.

| Case | Finding |
|---|---|
| Opposite orders | Weights 2 and 8, lifts 1/2 and 1/8. The larger entity is heavier and the smaller one raises proportionately more, so the two orders oppose. |
| Raise without consent | The same raise with consent withheld keeps the floor and is not love. It adds nothing to the giver's raising power. |
| Dead end | A consented raise to an entity that raises nobody is love at the base case only. It is never absolute. |
| Consented lowering | Consent does not make a lowering encounter love. The floor fails. |
| Recursion | A raise to an entity that raises a third has depth 2. |

Two consequences follow from the definitions alone and are tested as guards:

- Absolute love needs a beloved who already raises someone. Raising a capacity
  that goes nowhere stays at the base case.
- A raise given without consent is not counted in the giver's own raising
  power, so an entity cannot gain standing by raising others against their will.

## Balance: two readings that disagree

The fourth declaration says the opposed orders define how capacities balance.
Two readings fit the sentence, and one case separates them.

| Reading | Compared quantity | Opposite-orders case | Weights 2 and 8, lifts 1/4 and 1/8 |
|---|---|---|---|
| A, by giver | own weight times the proportion it raises the other | balanced (1 and 1) | the larger gives more |
| B, by receiver | the amount of capacity actually added to the other | the smaller gives more (4 and 1/4) | the smaller gives more |

Under reading A, a smaller capacity balances a larger one exactly when its
proportional raise is larger by the inverse ratio of the weights. That matches
the phrase "proportionately more" most directly, and it is the reading the first
case was built to satisfy. It is the assistant's choice among two, not a
declared one.

## Inherent moral value

[OPEN] The operator is placed in this field "regarding inherent moral value".
One candidate, not declared and not coded: an entity has inherent value exactly
when its weight can be changed by another's act. On that reading nothing is
weighed and no rank is assigned; value is membership in the operator's domain.
The weights compare capacities, not worth. This matters because
`formation.py`, `world_contact.py`, `VALIDATION.md` and
`docs/innocence_and_formation.md` each say they do not assign or establish moral
value, and this reading leaves those sentences true.

## What this does not establish

- [OPEN] Which balance reading is intended.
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
| raising order against weight order | marginal against total contribution |
| balance by giver | proportional reciprocity (*Nicomachean Ethics* V) |
