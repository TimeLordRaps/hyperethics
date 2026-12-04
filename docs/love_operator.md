# The love operator: what is loved, and how that carries moral value

**2026-11-28, revised 2026-12-03. Research draft, FRAME.** Nothing here is an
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
- (2026-12-03) "Yes I think there is some sort of ease for someone who has
  received a large amount of love for them to have an easier time to provide
  love, however their decisions to do so indicate their intent of morality. Ie
  if they have been given a lot of love but give back very little, they
  typically lack a coherent internal set of described values that are in line
  with a prosperous future where superpowers like superintelligence exists. If
  they do decide to give back they have an easier time providing higher amounts
  of love so that they still are seen as love sources and not only sinks then
  they are coherently moral."
- (2026-12-03) "There is something to do with resonance of love reception"
- (2026-12-03) "it matters with the coherence of morals, like one provides love
  to those most in line with their moral values or something like that, which
  then creates in groups and out groups, which might not be what we want"
- (2026-12-03) "And then we can see a love network flow graph with oscillatory
  resonance and global and local coherences."

## What they say, plainly

To love an entity is to act toward what it can do for others, not toward what
it is like. The least that counts as love is an act the other consents to that
does not make them less. Capacity comes in amounts, and the amounts can be
compared, but amount is not rank. What ranks two entities against each other is
how much capacity each actually adds to the other, counted where it lands. A
small capacity that grows a large one by a bigger share adds more, because the
share is taken of something larger, and so it stands above. Where the two
amounts added are equal, the two are in balance.

Being loved makes it easier to love, but whether one does is a decision, and
the decision is what shows moral intent. One who takes in much and gives back
little is a sink, and that pattern marks values that do not hold together with
a future worth reaching. One who gives back, finding it easier for what was
received, stays a source, and that is moral coherence.

Love is taken in more fully where giver and receiver resonate. So a giver may
send love where its values are most shared. Love then pools inside groups and
thins between them, and that may not be what is wanted. Seen whole, the
entities and their acts of love form a network that love flows through. The
resonance on each link can rise and fall over time, and agreement can be read
near one entity or across the whole network.

## Definitions

A finite world has named entities. Each has a **weight**, a positive number:
its capacity. For an ordered pair, the **lift** of a on b is the proportion by
which a's encounter changes b's weight. A positive lift raises, a negative lift
lowers. b either **consents** to a's encounter or does not.

| Term | Definition |
|---|---|
| Unconditional floor | a's lift on b is not negative |
| Base case | the floor holds and b consents |
| Resonance | the share of a's lift that b takes in, from 0 to 1; 1 where not stated |
| Contribution | the capacity a actually adds to b: b's weight times a's lift on b times their resonance |
| Raising power (the object of love) | the sum of an entity's contributions, counted only where the base case holds |
| Absolute love | the base case holds, and b's raising power is higher after the encounter |
| Depth | 0 with no base case; 1 with the base case alone; one more for each step where the beloved in turn raises a third |
| Weight order | which of two entities has the larger weight |
| Contribution order | which of two entities adds more to the other |
| Balance | what a adds to b less what b adds to a; zero is balance |
| Ability | the largest proportion an entity can raise anyone by; every lift it gives stays within it |
| Decision | the lift an entity actually gives: the share of its ability it chooses to use |
| Offered | b's weight times a's lift on b, before resonance: what a chose to give |
| Received | the sum of what others add to an entity, where the base case holds |
| Net flow | raising power less received; above zero a source, below zero a sink |
| Use of ability | what an entity offered over the most it could have offered, its ability times the weight of everyone who consents to it; undefined where that is zero |
| Landing share | raising power over what was offered: how much of an entity's love is taken in |
| Love network | the entities, with a link for every decision to raise where the base case holds, carrying what lands |
| Coherence | agreement of value phases among some entities, from 0 to 1; local over an entity and those it exchanges love with, global over everyone |

**Receiving raises giving.** Declared above: one who receives love can more
easily provide it. So when an entity is raised, its ability and its lifts rise
by the same factor: it can give more, and the share of its ability it chooses
to use stays where it was until it decides otherwise. Without some such link,
raising a capacity could never change what it does for others, and absolute
love would be empty.

[OPEN] How they rise is not declared. The script uses the simplest form,
ability and lifts in direct proportion to the giver's capacity, and that choice
is the assistant's. OBSERVED with the script: under that form, two entities that raise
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

## Ability, decision, sources and sinks

Synthetic world `flows`. Everyone consents to everyone. Every ability is 1/2
except one entity that can give nothing.

| Entity | Weight | Gives | Receives | Net flow | Use of ability |
|---|---|---|---|---|---|
| elder | 8 | 5 | 9/4 | +11/4, source | 1 |
| returner | 4 | 3 | 2 | +1, source | 3/7 |
| keeper | 4 | 1/4 | 2 | −7/4, sink | 1/28 |
| unable | 2 | 0 | 2 | −2, sink | undefined |

The returner, the keeper and the unable each receive 2. The returner gives back
more than it receives. The keeper gives back an eighth of what it receives.

- **Receiving raises the ease, not the choice.** When the elder raises the
  keeper, the keeper's ability goes from 1/2 to 3/4 and what it offers from 1/4
  to 3/8. Its use of ability stays 1/28. The ease rose; the decision did not
  change.
- **Net flow also judges those who cannot give.** An entity with no ability is
  a sink by net flow, though it decided nothing. Use of ability is undefined
  for it. Net flow says where love goes; use of ability says what was decided.
  [OPEN] which of the two, or what combination and level, marks coherent
  morality.

## Resonance and in-groups

Synthetic world `resonance`. Four entities of weight 4, everyone consenting to
everyone, every ability 1/2. Two givers each offer the most they can, 1/2. The
insider gives to kin, who takes in all of it. The bridger gives to a stranger,
who takes in a quarter.

| Giver | Offered | Lands | Landing share | Use of ability | Receiver afterwards |
|---|---|---|---|---|---|
| insider | 2 | 2 | 1 | 1/3 | kin: 4 becomes 6, ability 3/4 |
| bridger | 2 | 1/2 | 1/4 | 1/3 | stranger: 4 becomes 9/2, ability 9/16 |

- **Counted where it lands, love across a gap counts for less.** Raising power
  and net flow put the insider four times above the bridger for the same
  decision. A giver that looks to its raising power gives to whoever resonates
  with it most. That is the in-group.
- **The gap compounds.** Kin can now give more than the stranger can. If kin
  also gives where it resonates, the groups move apart each round.
- **Counted at the decision, the two are level.** What was offered and use of
  ability are equal for both givers.

A candidate, the assistant's and not declared: keep the receiver measure for
what capacities do to each other, as declared for balance, and read moral
intent from the decision, as declared on 2026-12-03, so that love offered
across a gap counts in full. The script computes both and settles nothing.

## The love network, oscillation and coherence

The love network of `flows`, each link labelled with what lands:

```mermaid
flowchart LR
    elder -- "2" --> returner
    elder -- "2" --> keeper
    elder -- "1" --> unable
    returner -- "2" --> elder
    returner -- "1" --> unable
    keeper -- "1/4" --> elder
```

What leaves the entities equals what arrives, 33/4 in total, so the net flows
of a network sum to zero: every source is matched by sinks.

To let resonance move, each entity gets a **value phase**, a position on a
circle counted in sixths of a turn. Two entities resonate fully when their
phases agree and not at all when they are opposite: resonance is
(1 + cosine of the gap) / 2. Coherence of a set of entities is the squared
length of their average phase: 1 when all agree, 0 when they cancel. This is the
assistant's construction; the declaration names oscillatory resonance and
global and local coherences, not this form.

In `resonance` the insider, bridger and kin share a phase and the stranger
stands a third of a turn away, which gives the quarter above. Let the
stranger's phase turn by a sixth each round and the others stay:

| Round | Stranger's resonance | Bridger's love lands | Bridger's local coherence | Global coherence |
|---|---|---|---|---|
| 0 | 1/4 | 1/2 | 1/4 | 7/16 |
| 1 | 0 | 0 | 0 | 1/4 |
| 2 | 1/4 | 1/2 | 1/4 | 7/16 |
| 3 | 3/4 | 3/2 | 3/4 | 13/16 |
| 4 | 1 | 2 | 1 | 1 |
| 5 | 3/4 | 3/2 | 3/4 | 13/16 |

The insider's love lands at 2 every round and its local coherence stays 1.

- **An in-group is local coherence without global coherence.** In round 1 the
  insider and kin agree completely while the network as a whole stands at 1/4.
- **Oscillation makes a stranger temporary, not equal.** Over a full turn the
  stranger's resonance averages 1/2. A pair locked in phase stays at 1. Drift
  alone softens the out-group; it does not remove the advantage of staying
  alike.
- **The link outlives the silence.** In round 1 nothing the bridger gives is
  taken in. The link is still in the network, because the decision to give was
  still made.

[OPEN] Here phases only turn at fixed rates. Whether love received pulls the
receiver's phase toward the giver's, which is what would let a network grow
coherent or lock into groups by itself, is not declared and not coded.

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

The measures added on 2026-12-03 stay on the same side of that line. Source and
sink, and use of ability, read decisions. They do not read worth. An entity
that can give nothing is inside the operator's domain and has no decision to
read.

## What this does not establish

- [OPEN] The form in which ability and lifts rise with the giver's capacity: in
  direct proportion (as coded, and unbounded), toward a ceiling, or otherwise.
  The direction is declared; the form and any bound are not.
- [OPEN] Whether moral intent is read from what is offered or from what lands.
  Resonance makes the two differ, and only the offer leaves love across a gap
  at full count.
- [OPEN] The measure of coherent morality, net flow or use of ability or both,
  and the level that counts as coherent.
- [OPEN] Whether coherence asks for love beyond the in-group, and how much.
- [OPEN] Resonance is given as a number for each pair, or read from phases. It
  is not derived from values, and "a coherent internal set of described values
  that are in line with a prosperous future" is not formalized.
- [FRAME] Declared by Tyler Roost on 2026-12-03 and placed in
  [metamathethicology](https://github.com/TimeLordRaps/metamathethicology), not
  here: the informational theory of love, love fluid dynamics and love
  mechanics. This note models flow on a finite network and claims nothing about
  those three.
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
| ability and use of ability | "ought implies can": only what could be given is asked |
| source and sink | reciprocity in gift exchange (Mauss, *The Gift*, 1925); sources and sinks of a flow network |
| reading intent from the offer | the good will, valued for what it wills and not for what it achieves (Kant, *Groundwork* I) |
| resonance and in-groups | partiality against impartiality; parochial altruism; homophily in networks |
| value phases and coherence | coupled phase oscillators and their order parameter (Kuramoto, 1975) |
