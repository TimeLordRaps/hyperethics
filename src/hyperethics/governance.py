"""L2 governance: the structure a rule about power is stated over.

This module implements the data half of `L2_governance.hm`. It says what a
governance system IS -- parties, powers, who can block whom, who commands whom --
and what stands between a party and a power (a gate). It states no rule. The
rule, and the marks it is made of, are in `corruption`; the economics of
capturing a gate are in `capture`.

Reading L0 onto governance
    A power is `create` in the political realm: the ability to author states of
    affairs that others live in. Its holder is a bearer. The `reach` of a power
    is its creative orbit, the parties its exercise touches. A holder that is
    itself within that reach, bound by what the power produces, DWELLS in it, and
    `inhabited` is that part of the reach. What a holder authors without dwelling
    in is an exempt realm, exactly as in L0. Accountability is `norm-returns`: a
    party that can block a power is a party the power's exercise returns to.

Why checks are powers
    A check is a veto, and a veto is a power. A power that blocks another but
    answers to no one is a power with an exempt realm, so the rule has to apply
    to checks too. In a finite system that makes the chain of checks close on
    itself, which is the governance form of L0's `creative_orbit` closing on a
    finite carrier. `Power.vetoes` is how that is written: the same object acts
    and checks.

Price and stake
    `Party.price` is what an attacker pays to bring a party under control.
    `Power.stake` is what controlling a power yields the one who controls it.
    Both are attacker-side quantities supplied by whoever builds the model. They
    are not values in the evaluative sense, nothing here ranks outcomes, and no
    result depends on either number being right: the rule, the marks and the gate
    sizes use none of them; only the cost and outlay functions in `capture` do.

Fail-closed defaults
    A `Power` is built with no check, an unbounded term and an empty `inhabited`
    unless said otherwise, so a power that is not carefully described reads as
    corrupting. The rule bites on omission.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from itertools import combinations
from numbers import Real

Edge = tuple[str, str]


def _name(value: object, label: str) -> None:
    if type(value) is not str or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")


def _names(value: object, label: str) -> None:
    if type(value) is not tuple:
        raise TypeError(f"{label} must be a tuple of names")
    for item in value:
        _name(item, label)
    if len(set(value)) != len(value):
        raise ValueError(f"{label} must not repeat a name")


def _flag(value: object, label: str) -> None:
    if type(value) is not bool:
        raise TypeError(f"{label} must be a bool")


def _number(value: object, label: str, *, finite: bool) -> None:
    if type(value) is bool or not isinstance(value, Real):
        raise TypeError(f"{label} must be a real number")
    if math.isnan(value):
        raise ValueError(f"{label} must not be NaN")
    if value < 0:
        raise ValueError(f"{label} must be nonnegative")
    if finite and math.isinf(value):
        raise ValueError(f"{label} must be finite")


def _edges(value: object, parties: set[str], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of party pairs")
    for item in value:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError(f"{label} must contain two-element tuples")
        for part in item:
            if part not in parties:
                raise ValueError(f"{label} mentions the unknown party {part!r}")


@dataclass(frozen=True, slots=True)
class Party:
    """A holder, a checker, or a bystander; inside the system or outside it.

    `price` is what an attacker pays to bring this party under control. Infinity
    is an incorruptible party. Zero is a party the attacker already commands.
    """

    name: str
    price: Real = 1.0
    member: bool = True

    def __post_init__(self) -> None:
        _name(self.name, "party name")
        _number(self.price, "price", finite=False)
        _flag(self.member, "member")


@dataclass(frozen=True, slots=True)
class Power:
    """The ability to author a state of affairs others live in.

    `reach` is the parties the exercise touches; `inhabited` is the part of that
    reach the holder is itself bound by. `vetoes` names the powers this one can
    block. `ex_ante` says the block lands before the exercise rather than after;
    it matters only for an `irreversible` power, whose ex-post blocks arrive too
    late to gate anything. `term` is how many periods the holder keeps the power
    before it must pass on, and None means no limit.
    """

    name: str
    holder: str
    reach: tuple[str, ...] = ()
    inhabited: tuple[str, ...] = ()
    vetoes: tuple[str, ...] = ()
    ex_ante: bool = False
    stake: Real = 1.0
    irreversible: bool = False
    term: int | None = None

    def __post_init__(self) -> None:
        _name(self.name, "power name")
        _name(self.holder, "holder")
        _names(self.reach, "reach")
        _names(self.inhabited, "inhabited")
        _names(self.vetoes, "vetoes")
        if not set(self.inhabited) <= set(self.reach):
            raise ValueError("inhabited must lie within reach")
        _flag(self.ex_ante, "ex_ante")
        _flag(self.irreversible, "irreversible")
        _number(self.stake, "stake", finite=True)
        if self.term is not None and (type(self.term) is not int or self.term < 1):
            raise ValueError("term must be a positive integer or None")


@dataclass(frozen=True, slots=True)
class Governance:
    """A finite governance system.

    `controls` holds the pairs (x, y) where x commands y: appointment, funding,
    kinship, leverage, anything that makes y act on x's instruction. `declared`
    is the part of that the system itself acknowledges, and None means all of
    it. The gap between the two is shadow control. `collusion_bound` is how many
    parties the system claims to withstand colluding. `max_term`, if set, caps
    `Power.term`. `amendment` names the power that can change the rules.
    """

    name: str
    parties: tuple[Party, ...]
    powers: tuple[Power, ...]
    controls: frozenset[Edge] = frozenset()
    declared: frozenset[Edge] | None = None
    collusion_bound: int = 1
    max_term: int | None = None
    amendment: str | None = None

    def __post_init__(self) -> None:
        _name(self.name, "governance name")
        if type(self.parties) is not tuple or not self.parties:
            raise ValueError("a governance system needs at least one party")
        if any(type(p) is not Party for p in self.parties):
            raise TypeError("parties must be Party instances")
        if type(self.powers) is not tuple or any(type(w) is not Power for w in self.powers):
            raise TypeError("powers must be a tuple of Power instances")
        party_names = [p.name for p in self.parties]
        if len(set(party_names)) != len(party_names):
            raise ValueError("party names must be unique")
        power_names = [w.name for w in self.powers]
        if len(set(power_names)) != len(power_names):
            raise ValueError("power names must be unique")
        known_parties, known_powers = set(party_names), set(power_names)
        for power in self.powers:
            if power.holder not in known_parties:
                raise ValueError(f"holder {power.holder!r} of {power.name!r} is not a party")
            for label, names in (("reach", power.reach), ("inhabited", power.inhabited)):
                for name in names:
                    if name not in known_parties:
                        raise ValueError(f"{label} of {power.name!r} mentions the unknown "
                                         f"party {name!r}")
            for name in power.vetoes:
                if name not in known_powers:
                    raise ValueError(f"vetoes of {power.name!r} mentions the unknown "
                                     f"power {name!r}")
        _edges(self.controls, known_parties, "controls")
        if self.declared is not None:
            _edges(self.declared, known_parties, "declared")
            if not self.declared <= self.controls:
                raise ValueError("declared must be a subset of controls")
        if (type(self.collusion_bound) is not int or self.collusion_bound < 1):
            raise ValueError("collusion_bound must be a positive integer")
        if self.max_term is not None and (type(self.max_term) is not int or self.max_term < 1):
            raise ValueError("max_term must be a positive integer or None")
        if self.amendment is not None and self.amendment not in known_powers:
            raise ValueError(f"amendment {self.amendment!r} is not a power of this system")

    def party(self, name: str) -> Party:
        for party in self.parties:
            if party.name == name:
                return party
        raise KeyError(f"{name!r} is not a party of this system")

    def power(self, name: str) -> Power:
        for power in self.powers:
            if power.name == name:
                return power
        raise KeyError(f"{name!r} is not a power of this system")

    @property
    def members(self) -> tuple[str, ...]:
        return tuple(p.name for p in self.parties if p.member)

    @property
    def outsiders(self) -> tuple[str, ...]:
        return tuple(p.name for p in self.parties if not p.member)


# ---------------------------------------------------------------------------
# Control, vetoes and gates.
# ---------------------------------------------------------------------------


def control_closure(
    system: Governance, roots: tuple[str, ...] | frozenset[str], *, relation=None
) -> frozenset[str]:
    """Every party that acts on the instruction of some root, the roots included.

    `relation` replaces the system's own `controls`, which is how the analyses in
    `capture` ask the same question over a larger relation.
    """
    pairs = system.controls if relation is None else relation
    known = {p.name for p in system.parties}
    for root in roots:
        if root not in known:
            raise KeyError(f"{root!r} is not a party of this system")
    onward: dict[str, list[str]] = {}
    for source, target in pairs:
        onward.setdefault(source, []).append(target)
    reached = set(roots)
    frontier = list(reached)
    while frontier:
        for target in onward.get(frontier.pop(), ()):
            if target not in reached:
                reached.add(target)
                frontier.append(target)
    return frozenset(reached)


def checking_powers(system: Governance, power: str, *, effective: bool = True) -> tuple[str, ...]:
    """The powers that can block `power`, in declaration order.

    A block that lands after an irreversible exercise gates nothing, so with
    `effective` set only an ex-ante block counts against an irreversible power.
    """
    target = system.power(power)
    return tuple(
        other.name for other in system.powers
        if power in other.vetoes and (not effective or other.ex_ante or not target.irreversible)
    )


def vetoers(system: Governance, power: str, *, effective: bool = True) -> frozenset[str]:
    """The parties that hold a power able to block `power`."""
    return frozenset(system.power(name).holder
                     for name in checking_powers(system, power, effective=effective))


def gate_need(system: Governance, power: str) -> frozenset[str]:
    """The parties that must all be on board for `power` to be exercised.

    The holder, and every holder of an effective block. A single uncaptured
    member of this set can stop the exercise.
    """
    return frozenset({system.power(power).holder}) | vetoers(system, power)


def gate_size(system: Governance, power: str, *, relation=None) -> int:
    """The fewest parties that would have to act together to pass the gate.

    A root passes along everyone it commands, so this counts independent roots,
    not names: a boss over both the holder and the checker is one root. It is
    always at least one, and never more than the size of the gate.
    """
    need = gate_need(system, power)
    closures = {
        p.name: control_closure(system, (p.name,), relation=relation) for p in system.parties
    }
    candidates = [name for name, reached in closures.items() if reached & need]
    for size in range(1, len(need) + 1):
        for roots in combinations(candidates, size):
            if need <= frozenset().union(*(closures[r] for r in roots)):
                return size
    raise AssertionError("every member of the need is its own root, so a cover exists")


# ---------------------------------------------------------------------------
# What the system admits to, and who is on the outside.
# ---------------------------------------------------------------------------


def undeclared_controls(system: Governance) -> frozenset[Edge]:
    """Control that exists and that the system has not acknowledged."""
    if system.declared is None:
        return frozenset()
    return system.controls - system.declared


def observed(system: Governance) -> Governance:
    """The system as an auditor reading only its declarations would see it."""
    if system.declared is None:
        return system
    return replace(system, controls=system.declared, declared=None)


def externally_controlled(system: Governance, party: str) -> bool:
    """Whether the party is outside the system or answers to someone who is."""
    system.party(party)
    return party in control_closure(system, system.outsiders)
