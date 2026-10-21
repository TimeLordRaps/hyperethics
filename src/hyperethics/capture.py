"""L2 capture: what it costs to pass a gate, and what the structure pays back.

The rule in `corruption` is structural: it reads marks off a governance system.
This module asks the quantitative question behind it. If someone set out to take
a power, or to take the power that changes the rules, what would they have to
spend, and does the system itself hand them anything to spend it with?

The model, stated so its assumptions can be argued with
    - Bringing a party under control costs that party's `price`, once.
    - A party under control does what its controller says, and so does everyone
      it commands, at no further cost (`control_closure`).
    - A power is controlled when its holder and every effective blocker are.
    - Controlling a power yields its `stake`, once, as soon as it is controlled,
      and the attacker may spend that on further purchases (reinvestment).
    - The system is toppled when its amendment power is controlled: from then on
      the rules are the attacker's to change.
    Every one of these is an assumption of the model and none is a measurement of
    any real institution. Prices and stakes are inputs, and whether the model
    describes any real institution is `nd-adequacy-of-the-capture-model`, open.
    Two laws of it hold exactly (`d-capture-laws`): reinvestment never hurts, and a
    check with no stake never lowers any outlay.

Exactness
    `control_outlay` returns the least initial budget that lets SOME order of
    purchases control a power, not an estimate. It enumerates subsets of parties,
    so it refuses systems above `EXACT_PARTY_LIMIT` rather than guess: group
    parties into roles first. The recurrence is a bottleneck dynamic program over
    purchased sets, and `tests/test_capture.py` checks it against every ordered
    sequence of purchases played out literally.

Silent spread
    A power whose holder can pass its gate unaided, and whose exercise reaches
    parties the holder does not dwell among, lets that holder extend control over
    those parties without answering for it: nothing the exercise produces returns
    to bind the holder, and nobody can block it. `spread_relation` is the closure
    of that growth. It is the mechanism by which an exempt power turns into
    control, and it is empty for a system that obeys the rule.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from itertools import combinations
from numbers import Real

from .governance import Edge, Governance, control_closure, gate_need, gate_size
from .ground import Status, Verdict

EXACT_PARTY_LIMIT = 14


class _Net:
    """A bitmask index of one system under one control relation, built per analysis."""

    __slots__ = ("names", "index", "n", "clo", "price", "power_names", "need", "stake", "_income")

    def __init__(self, system: Governance, relation=None) -> None:
        n = len(system.parties)
        if n > EXACT_PARTY_LIMIT:
            raise ValueError(
                f"{system.name!r} has {n} parties and the exact analysis enumerates subsets "
                f"(limit {EXACT_PARTY_LIMIT}); group parties into roles before asking"
            )
        self.n = n
        self.names = tuple(p.name for p in system.parties)
        self.index = {name: i for i, name in enumerate(self.names)}
        pairs = system.controls if relation is None else relation
        onward = [0] * n
        for source, target in pairs:
            onward[self.index[source]] |= 1 << self.index[target]
        clo = []
        for i in range(n):
            seen = frontier = 1 << i
            while frontier:
                low = frontier & -frontier
                frontier ^= low
                new = onward[low.bit_length() - 1] & ~seen
                seen |= new
                frontier |= new
            clo.append(seen)
        self.clo = tuple(clo)
        self.price = tuple(p.price for p in system.parties)
        self.power_names = tuple(w.name for w in system.powers)
        self.need = tuple(self.mask(gate_need(system, w.name)) for w in system.powers)
        self.stake = tuple(w.stake for w in system.powers)
        self._income: dict[int, Real] = {}

    def party(self, name: str) -> int:
        try:
            return self.index[name]
        except KeyError:
            raise KeyError(f"{name!r} is not a party of this system") from None

    def power(self, name: str) -> int:
        try:
            return self.power_names.index(name)
        except ValueError:
            raise KeyError(f"{name!r} is not a power of this system") from None

    def mask(self, names) -> int:
        mask = 0
        for name in names:
            mask |= 1 << self.party(name)
        return mask

    def closure(self, mask: int) -> int:
        out = 0
        while mask:
            low = mask & -mask
            mask ^= low
            out |= self.clo[low.bit_length() - 1]
        return out

    def controlled(self, mask: int) -> tuple[int, ...]:
        return tuple(j for j, need in enumerate(self.need) if not need & ~mask)

    def income(self, mask: int) -> Real:
        if mask not in self._income:
            self._income[mask] = sum(self.stake[j] for j in self.controlled(mask))
        return self._income[mask]

    def names_of(self, mask: int) -> tuple[str, ...]:
        return tuple(self.names[i] for i in range(self.n) if mask >> i & 1)


# ---------------------------------------------------------------------------
# The price of a gate, and the profit in a bundle.
# ---------------------------------------------------------------------------


def controlled_by(system: Governance, captured, *, relation=None) -> tuple[str, ...]:
    """The powers whose whole gate lies within the control of `captured`."""
    held = control_closure(system, tuple(captured), relation=relation)
    return tuple(w.name for w in system.powers if gate_need(system, w.name) <= held)


def gate_cost(system: Governance, power: str, *, relation=None) -> Real:
    """The cheapest total price of parties that together control the whole gate.

    Infinite if every cover includes a party that cannot be bought.
    """
    net = _Net(system, relation)
    need = net.need[net.power(power)]
    covered = [0] * (1 << net.n)
    cost: list[Real] = [0] * (1 << net.n)
    best: Real = math.inf
    for roots in range(1, 1 << net.n):
        low = roots & -roots
        i = low.bit_length() - 1
        rest = roots ^ low
        covered[roots] = covered[rest] | net.clo[i]
        cost[roots] = cost[rest] + net.price[i]
        if not need & ~covered[roots] and cost[roots] < best:
            best = cost[roots]
    return best


@dataclass(frozen=True, slots=True)
class SelfFunding:
    """A set of parties whose capture pays for itself.

    `roots` are what is bought; `powers` are everything their control reaches;
    `income` is the sum of those stakes and `cost` the sum of the prices paid.
    """

    roots: tuple[str, ...]
    powers: tuple[str, ...]
    cost: Real
    income: Real

    @property
    def profit(self) -> Real:
        return self.income - self.cost


def self_funding_bundle(system: Governance, *, relation=None) -> SelfFunding | None:
    """The most profitable set of parties to buy, if any set is profitable at all.

    Profitable means strictly more is collected than was spent, all at once and
    with no reinvestment. Break-even is not profit. This is a bundle test, not a
    per-power one: a checker shared by two powers is bought once and serves both,
    so two powers that are each unprofitable can be profitable together.
    """
    net = _Net(system, relation)
    covered = [0] * (1 << net.n)
    cost: list[Real] = [0] * (1 << net.n)
    best_key: tuple[Real, int, int] | None = None
    chosen = 0
    for roots in range(1, 1 << net.n):
        low = roots & -roots
        i = low.bit_length() - 1
        rest = roots ^ low
        covered[roots] = covered[rest] | net.clo[i]
        cost[roots] = cost[rest] + net.price[i]
        if math.isinf(cost[roots]):
            continue
        profit = net.income(covered[roots]) - cost[roots]
        if profit <= 0:
            continue
        # Most profit; then fewest roots; then the lowest-numbered, so the answer is stable.
        key = (profit, -bin(roots).count("1"), -roots)
        if best_key is None or key > best_key:
            best_key, chosen = key, roots
    if best_key is None:
        return None
    return SelfFunding(
        roots=net.names_of(chosen),
        powers=tuple(net.power_names[j] for j in net.controlled(covered[chosen])),
        cost=cost[chosen],
        income=net.income(covered[chosen]),
    )


# ---------------------------------------------------------------------------
# Silent spread.
# ---------------------------------------------------------------------------


def spread_relation(system: Governance) -> frozenset[Edge]:
    """The control relation the structure grows into if nothing stops it.

    Whoever can pass a power's gate unaided can exercise it at will, and what it
    exercises over the part of its reach that the holder does not dwell in comes
    back to no one. So that party comes to command that part. Command compounds:
    once a party commands a holder, it can pass that holder's gates too.
    """
    edges = set(system.controls)
    exempt = {
        w.name: tuple(r for r in w.reach if r not in w.inhabited)
        for w in system.powers
    }
    needs = {w.name: gate_need(system, w.name) for w in system.powers}
    while True:
        added: set[Edge] = set()
        for power in system.powers:
            targets = exempt[power.name]
            if not targets:
                continue
            for party in system.parties:
                if needs[power.name] <= control_closure(system, (party.name,), relation=edges):
                    added.update(
                        (party.name, target) for target in targets
                        if target != party.name and (party.name, target) not in edges
                    )
        if not added:
            return frozenset(edges)
        edges |= added


# ---------------------------------------------------------------------------
# The exact outlay.
# ---------------------------------------------------------------------------


class Attacker(str, Enum):
    """Who is trying to take the amendment power, and with what to begin."""

    INSIDER = "insider"  # up to `collusion_bound` members, commanding what they command
    BUYER = "buyer"      # outsiders, paying prices and keeping nothing the powers yield
    FUNDED = "funded"    # outsiders, spending what each captured power yields as it comes


@dataclass(frozen=True, slots=True)
class Outlay:
    """The least initial budget that controls one power, and one way to spend it."""

    attacker: str
    power: str
    amount: Real
    free: tuple[str, ...]
    bought: tuple[str, ...]
    captured: tuple[str, ...]
    controlled: tuple[str, ...]
    reinvest: bool
    relation: frozenset[Edge]


def control_outlay(
    system: Governance,
    power: str,
    *,
    free=(),
    reinvest: bool = True,
    relation=None,
    attacker: str = "custom",
) -> Outlay:
    """The least initial budget that lets some order of purchases control `power`.

    `free` are parties the attacker commands at the start, with everyone they
    command. With `reinvest`, each power's stake is collected once, as soon as it
    is controlled, and may pay for later purchases.

    Buying a set R in some order needs, at each step, a budget covering that
    step's price net of everything collected so far. What has been collected
    depends only on WHICH parties are held, not on the order they were bought in,
    so the budget a set needs is the cheapest choice of last purchase:

        need(R) = min over x in R of max( need(R - x), price(R) - income(held(R - x)) )

    with need(empty) = 0. The answer is the least need(R) over sets R that put the
    power's whole gate inside the attacker's control.
    """
    pairs = frozenset(system.controls if relation is None else relation)
    net = _Net(system, pairs)
    target = net.need[net.power(power)]
    start = net.closure(net.mask(free))
    buy = [i for i in range(net.n) if not start >> i & 1]
    count = len(buy)

    def collected(held: int) -> Real:
        return net.income(held) if reinvest else 0

    held = [start] * (1 << count)
    paid: list[Real] = [0] * (1 << count)
    need_for: list[Real] = [0] * (1 << count)
    last = [-1] * (1 << count)
    best_amount: Real = 0 if not target & ~start else math.inf
    best_set = 0
    for subset in range(1, 1 << count):
        low = subset & -subset
        j = low.bit_length() - 1
        rest = subset ^ low
        held[subset] = held[rest] | net.clo[buy[j]]
        paid[subset] = paid[rest] + net.price[buy[j]]
        cheapest: Real = math.inf
        choice = -1
        bits = subset
        while bits:
            bit = bits & -bits
            bits ^= bit
            without = subset ^ bit
            value = max(need_for[without], paid[subset] - collected(held[without]))
            if value < cheapest:
                cheapest, choice = value, bit.bit_length() - 1
        need_for[subset] = cheapest
        last[subset] = choice
        if not target & ~held[subset] and cheapest < best_amount:
            best_amount, best_set = cheapest, subset

    order: list[int] = []
    subset = best_set
    while subset:
        order.append(buy[last[subset]])
        subset ^= 1 << last[subset]
    order.reverse()
    final = held[best_set]
    return Outlay(
        attacker=attacker,
        power=power,
        amount=best_amount,
        free=net.names_of(start),
        bought=tuple(net.names[i] for i in order),
        captured=net.names_of(final),
        controlled=tuple(net.power_names[j] for j in net.controlled(final)),
        reinvest=reinvest,
        relation=pairs,
    )


def topple_outlay(system: Governance, attacker: Attacker) -> Outlay:
    """What it costs this kind of attacker to take the power that changes the rules.

    All three attackers act on the grown control relation, `spread_relation`, so a
    system whose exempt powers have been spreading is judged as it would be then.
    """
    if system.amendment is None:
        raise ValueError(
            f"{system.name!r} has no amendment power to topple; the rules have no owner"
        )
    grown = spread_relation(system)
    if attacker is Attacker.INSIDER:
        members = system.members
        best: Outlay | None = None
        for size in range(1, min(system.collusion_bound, len(members)) + 1):
            for coalition in combinations(members, size):
                out = control_outlay(system, system.amendment, free=coalition,
                                     reinvest=True, relation=grown, attacker=attacker.value)
                if best is None or out.amount < best.amount:
                    best = out
                if best.amount == 0:
                    return best  # nothing is cheaper than nothing, and this is the first such
        if best is None:
            return Outlay(attacker.value, system.amendment, math.inf, (), (), (), (), True, grown)
        return best
    return control_outlay(
        system, system.amendment, free=system.outsiders,
        reinvest=attacker is Attacker.FUNDED, relation=grown, attacker=attacker.value,
    )


def unbreakable(system: Governance) -> Verdict:
    """Whether no attacker can take the amendment power at any finite outlay.

    HOLDS_IN_MODEL here is rare and means every attacker needs the impossible.
    It is not what the rule promises (`nd-admissible-implies-unbreakable`). The
    rule raises the price; it does not make the price infinite.
    """
    cheapest: Outlay | None = None
    for attacker in Attacker:
        out = topple_outlay(system, attacker)
        if out.amount != math.inf and (cheapest is None or out.amount < cheapest.amount):
            cheapest = out
    if cheapest is None:
        return Verdict("unbreakable", Status.HOLDS_IN_MODEL)
    return Verdict(
        "unbreakable", Status.FAILS_IN_MODEL, (cheapest.attacker, *cheapest.bought),
        f"the {cheapest.attacker} attacker topples this system for an outlay of {cheapest.amount}",
    )


# ---------------------------------------------------------------------------
# Replaying an outlay, and holding on to what was taken.
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class Step:
    """One purchase: what was paid, what was collected afterwards, what came under control."""

    party: str
    price: Real
    budget_before: Real
    harvested: Real
    budget_after: Real
    newly_controlled: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Trace:
    """A purchase order played out step by step."""

    start: Real
    steps: tuple[Step, ...]
    toppled: bool


def replay(system: Governance, outlay: Outlay) -> Trace:
    """Play an outlay's purchases in order, refusing any the budget cannot fund."""
    net = _Net(system, outlay.relation)
    target = net.need[net.power(outlay.power)]
    held = net.closure(net.mask(outlay.free))
    controlled = set(net.controlled(held))
    budget = outlay.amount
    if outlay.reinvest:
        budget = budget + sum(net.stake[j] for j in controlled)
    steps = []
    for name in outlay.bought:
        i = net.party(name)
        price = net.price[i]
        if price > budget:
            raise ValueError(f"the budget does not fund the purchase of {name!r}")
        before = budget
        held |= net.clo[i]
        now = set(net.controlled(held))
        fresh = sorted(now - controlled)
        harvested = sum(net.stake[j] for j in fresh) if outlay.reinvest else 0
        controlled = now
        budget = budget - price + harvested
        steps.append(Step(name, price, before, harvested, budget,
                          tuple(net.power_names[j] for j in fresh)))
    return Trace(outlay.amount, tuple(steps), not target & ~held)


def sustained_cost(system: Governance, power: str, horizon: int) -> Real:
    """What holding a power across `horizon` periods costs, re-buying at each hand-over.

    A holder with a term gives the power up when it ends, so the gate has to be
    bought again. With no term, buying it once buys it for good. This is the cost
    side of the `unbounded-term` mark.
    """
    if type(horizon) is not int or horizon < 1:
        raise ValueError("horizon must be a positive integer")
    term = system.power(power).term
    purchases = 1 if term is None else -(-horizon // term)
    return gate_cost(system, power) * purchases


def shadow_margin(system: Governance) -> Real:
    """How many hidden control relations the system could absorb and still pass the rule.

    One more command relation lowers any gate by at most one root
    (`d-hidden-command-bound`), so a system whose smallest gate holds more than
    `collusion_bound` roots stays above the bound under that many hidden
    relations. Negative means it is already below.
    """
    if not system.powers:
        return math.inf
    smallest = min(gate_size(system, w.name) for w in system.powers)
    return smallest - (system.collusion_bound + 1)
