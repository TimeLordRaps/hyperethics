"""Seeded random governance systems and independent oracles, for property tests.

Everything here is integer-valued on purpose. Prices and stakes are summed and
compared, and integer-valued floats make those sums exact, so a property test
that fails fails because the property is false and never because two float sums
associated differently.

The oracles at the bottom recompute the definitions from their words, with no
bitmask and no shared helper, so that an agreement between them and the library
is evidence about the library and not about one shared bug.
"""

from __future__ import annotations

import random
from dataclasses import replace
from itertools import combinations, permutations

from hyperethics.governance import Governance, Party, Power


def random_governance(rng: random.Random, *, max_parties: int = 5, max_powers: int = 5,
                      require_amendment: bool = False, veto_p: float = 0.25) -> Governance:
    """A random well-formed system. Most are inadmissible; that is the point.

    `veto_p` is the chance that one power can block another; raise it to get
    systems in which every power has someone who can check it.
    """
    n = rng.randint(2, max_parties)
    names = [f"p{i}" for i in range(n)]
    parties = tuple(
        Party(name, price=rng.randint(1, 4), member=rng.random() < 0.85) for name in names
    )
    m = rng.randint(1, max_powers)
    power_names = [f"w{j}" for j in range(m)]
    powers = []
    for power_name in power_names:
        reach = tuple(x for x in names if rng.random() < 0.5)
        inhabited = tuple(x for x in reach if rng.random() < 0.6)
        powers.append(Power(
            power_name,
            rng.choice(names),
            reach=reach,
            inhabited=inhabited,
            vetoes=tuple(q for q in power_names if rng.random() < veto_p),
            ex_ante=rng.random() < 0.5,
            stake=rng.randint(0, 4),
            irreversible=rng.random() < 0.2,
            term=rng.choice([None, 1, 2, 3]),
        ))
    controls = frozenset(
        (a, b) for a in names for b in names if a != b and rng.random() < 0.12
    )
    declared = None if rng.random() < 0.5 else frozenset(
        edge for edge in controls if rng.random() < 0.6
    )
    amendment = rng.choice(power_names) if require_amendment else rng.choice([None, *power_names])
    return Governance(
        f"random-{rng.randrange(10**6)}", parties, tuple(powers),
        controls=controls, declared=declared,
        collusion_bound=rng.randint(1, 2), max_term=rng.choice([None, 2, 3]),
        amendment=amendment,
    )


def random_admissible(rng: random.Random) -> Governance:
    """A system built to obey the rule, so the derives can be tried on many of them.

    Each power has its own holder and is blocked ex ante by `collusion_bound`
    other powers with distinct holders, nobody commands anybody who matters, and
    every term is bounded. Bystanders, and open command among them that touches
    no gate, are added at random. The caller still checks the result, because the point is to find out.
    """
    k = rng.randint(1, 2)
    m = rng.randint(k + 1, k + 3)
    holders = [f"h{i}" for i in range(m)]
    bystanders = [f"b{i}" for i in range(rng.randint(0, 2))]
    names = holders + bystanders
    parties = tuple(Party(n, price=3, member=True) for n in names)
    powers = []
    for i in range(m):
        # Power i blocks the k powers after it, so each power is blocked by k others.
        blocked = tuple(f"w{(i + step) % m}" for step in range(1, k + 1))
        powers.append(Power(
            f"w{i}", holders[i], reach=tuple(holders), inhabited=tuple(holders),
            vetoes=blocked, ex_ante=True, stake=rng.randint(0, 1), term=rng.randint(1, 3),
        ))
    controls = frozenset()
    if len(bystanders) == 2 and rng.random() < 0.5:
        controls = frozenset({(bystanders[0], bystanders[1])})  # open, and in nobody's gate
    return Governance(
        f"admissible-{rng.randrange(10**6)}", parties, tuple(powers),
        controls=controls, collusion_bound=k, amendment="w0",
    )


def perturbed(rng: random.Random, system: Governance) -> Governance:
    """One small random change: drop a veto, add a command, or move a holder.

    Applied to a system that obeys the rule, this lands near the rule's boundary,
    which is where an equivalence between two ways of testing it is most likely
    to come apart and where uniformly random systems almost never are.
    """
    names = [p.name for p in system.parties]
    powers = list(system.powers)
    kind = rng.choice(["drop-veto", "add-control", "move-holder", "none"])
    if kind == "add-control" and len(names) >= 2:
        a, b = rng.sample(names, 2)
        return replace(system, controls=system.controls | {(a, b)})
    if kind == "drop-veto":
        candidates = [i for i, w in enumerate(powers) if w.vetoes]
        if candidates:
            i = rng.choice(candidates)
            dropped = rng.choice(powers[i].vetoes)
            powers[i] = replace(powers[i], vetoes=tuple(v for v in powers[i].vetoes
                                                         if v != dropped))
    elif kind == "move-holder":
        i = rng.randrange(len(powers))
        powers[i] = replace(powers[i], holder=rng.choice(names))
    return replace(system, powers=tuple(powers))


# --- independent oracles ----------------------------------------------------


def oracle_closure(roots, edges):
    """Everything reachable from `roots` along `edges`, by plain relaxation."""
    reached = set(roots)
    changed = True
    while changed:
        changed = False
        for source, target in edges:
            if source in reached and target not in reached:
                reached.add(target)
                changed = True
    return reached


def oracle_need(G, power_name):
    """The holder plus the holder of every power that can effectively block it."""
    power = next(w for w in G.powers if w.name == power_name)
    need = {power.holder}
    for other in G.powers:
        if power_name in other.vetoes and (other.ex_ante or not power.irreversible):
            need.add(other.holder)
    return need


def oracle_gate_size(G, power_name):
    need = oracle_need(G, power_name)
    names = [p.name for p in G.parties]
    for size in range(1, len(names) + 1):
        for roots in combinations(names, size):
            if need <= oracle_closure(roots, G.controls):
                return size
    raise AssertionError("every party is its own root, so some cover must exist")


def oracle_gate_cost(G, power_name):
    need = oracle_need(G, power_name)
    price = {p.name: p.price for p in G.parties}
    names = list(price)
    best = float("inf")
    for size in range(1, len(names) + 1):
        for roots in combinations(names, size):
            if need <= oracle_closure(roots, G.controls):
                best = min(best, sum(price[r] for r in roots))
    return best


def oracle_controlled(G, captured, edges=None):
    """Powers whose whole gate lies inside the closure of `captured`."""
    edges = G.controls if edges is None else edges
    held = oracle_closure(captured, edges)
    return [w.name for w in G.powers if oracle_need(G, w.name) <= held]


def oracle_min_budget(G, target, free, *, reinvest, edges=None):
    """Least initial budget that lets some purchase order control `target`.

    Tries every ordered sequence of distinct purchasable parties and plays it
    out literally, collecting each power's stake the moment it is controlled.
    Exponential, so only for systems of a handful of parties.
    """
    edges = G.controls if edges is None else edges
    price = {p.name: p.price for p in G.parties}
    stake = {w.name: w.stake for w in G.powers}
    start = oracle_closure(free, edges)
    need = oracle_need(G, target)
    buyable = [name for name in price if name not in start]

    def income(captured):
        if not reinvest:
            return 0
        return sum(stake[w] for w in oracle_controlled(G, captured, edges))

    best = float("inf")
    for size in range(0, len(buyable) + 1):
        for order in permutations(buyable, size):
            captured = set(start)
            # The budget needed is the worst shortfall met along the way.
            spent = 0
            needed = 0
            for name in order:
                shortfall = spent + price[name] - income(captured)
                needed = max(needed, shortfall)
                spent += price[name]
                captured |= oracle_closure([name], edges)
            if need <= captured:
                best = min(best, max(needed, 0))
    return best
