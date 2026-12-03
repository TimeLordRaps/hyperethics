"""FRAME: finite cases for a love operator whose object is the capacity to raise capacity.

Run with ``python scripts/love_operator_countermodels.py``. Every world here is
synthetic: a handful of named entities with exact rational weights. Nothing is
an observation of a person, and nothing here is an axiom of any layer file.

The seeds are USER-DECLARED and recorded verbatim in ``docs/love_operator.md``.
The definitions below are the assistant's reading of them. Balance is measured
by receiver, as declared on 2026-12-02.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class World:
    """Entities with a weighted capacity and what one encounter does to another.

    ``weight[e]`` is e's capacity, a positive rational. ``lift[(a, b)]`` is the
    proportion by which a's encounter changes b's capacity at a's present
    capacity: positive raises, negative lowers, absent means no change.
    ``consents`` holds (b, a) when b consents to a's encounter.

    USER-DECLARED direction (2026-12-02): one who receives love can more easily
    provide it, so an entity's lifts rise with its capacity. The FORM used here,
    lifts in direct proportion to capacity, is the assistant's choice and is
    unbounded; see docs/love_operator.md for what it does under repetition.
    """

    name: str
    weight: dict[str, F]
    lift: dict[tuple[str, str], F]
    consents: frozenset[tuple[str, str]]

    def __post_init__(self) -> None:
        if any(value <= 0 for value in self.weight.values()):
            raise ValueError("a capacity weight must be positive")
        for (agent, patient), value in self.lift.items():
            if agent not in self.weight or patient not in self.weight or agent == patient:
                raise ValueError(f"lift names an unknown or reflexive pair: {agent}, {patient}")
            if value <= -1:
                raise ValueError("an encounter cannot remove a whole capacity or more")
        for patient, agent in self.consents:
            if agent not in self.weight or patient not in self.weight:
                raise ValueError(f"consent names an unknown entity: {patient}, {agent}")

    def lift_of(self, agent: str, patient: str) -> F:
        return self.lift.get((agent, patient), F(0))


def keeps_floor(world: World, agent: str, patient: str) -> bool:
    """The unconditional floor: the encounter does not lower the patient."""
    return world.lift_of(agent, patient) >= 0


def consented(world: World, agent: str, patient: str) -> bool:
    return (patient, agent) in world.consents


def base_love(world: World, agent: str, patient: str) -> bool:
    """The base case of the recursion: the floor holds and the patient consents."""
    return keeps_floor(world, agent, patient) and consented(world, agent, patient)


def contribution(world: World, agent: str, patient: str) -> F:
    """The capacity the agent actually adds to the patient: measured at the receiver."""
    return world.weight[patient] * world.lift_of(agent, patient)


def raising_power(world: World, entity: str) -> F:
    """The object of love: the capacity an entity actually adds to others.

    Summed over the others it raises where the base case holds. A raise given
    without consent, or to a patient it lowers, is not counted.
    """
    return sum(
        (contribution(world, entity, other) for other in world.weight
         if other != entity and base_love(world, entity, other)),
        F(0),
    )


def after(world: World, agent: str, patient: str) -> World:
    """The world once the agent's encounter with the patient has happened."""
    factor = 1 + world.lift_of(agent, patient)
    weight = dict(world.weight)
    weight[patient] = weight[patient] * factor
    lift = {
        pair: value * factor if pair[0] == patient else value
        for pair, value in world.lift.items()
    }
    return World(world.name, weight, lift, world.consents)


def absolute_love(world: World, agent: str, patient: str) -> bool:
    """The base case holds and the patient's own raising power is higher afterwards."""
    if not base_love(world, agent, patient):
        return False
    return raising_power(after(world, agent, patient), patient) > raising_power(world, patient)


def love_depth(world: World, agent: str, patient: str, limit: int = 8) -> int:
    """How many steps the raise carries: 0 is no love, 1 is the base case only.

    Depth n + 1 needs absolute love toward a patient who in turn loves some
    third entity to depth n. The recursion bottoms out in the base case.
    """
    if not base_love(world, agent, patient):
        return 0
    if limit == 1 or not absolute_love(world, agent, patient):
        return 1
    onward = [
        love_depth(world, patient, third, limit - 1)
        for third in world.weight
        if third not in (agent, patient) and world.lift_of(patient, third) > 0
    ]
    return 1 + max(onward, default=0)


def heavier(world: World, left: str, right: str) -> bool:
    """The weight order: left has the larger capacity."""
    return world.weight[left] > world.weight[right]


def proportionately_more(world: World, left: str, right: str) -> bool:
    """Left grows right by a larger proportion than right grows left."""
    return world.lift_of(left, right) > world.lift_of(right, left)


def adds_more(world: World, left: str, right: str) -> bool:
    """The contribution order: left adds more capacity to right than right adds to left."""
    return contribution(world, left, right) > contribution(world, right, left)


def orders_oppose(world: World, left: str, right: str) -> bool:
    """One entity is heavier while the other adds more."""
    return (heavier(world, left, right) and adds_more(world, right, left)) or (
        heavier(world, right, left) and adds_more(world, left, right)
    )


def balance(world: World, left: str, right: str) -> F:
    """Balance by receiver, as declared: what left adds to right less what right adds to left.

    Zero means balanced; positive means left adds more.
    """
    return contribution(world, left, right) - contribution(world, right, left)


def balance_by_giver(world: World, left: str, right: str) -> F:
    """The reading NOT meant: each side's own weight times the proportion it raises the other.

    Kept only so the case where the two readings disagree stays visible.
    """
    return world.weight[left] * world.lift_of(left, right) - world.weight[right] * world.lift_of(right, left)


def sign(value: F) -> int:
    return (value > 0) - (value < 0)


def opposite_orders_world() -> World:
    """A small capacity that grows a large one proportionately more."""
    return World(
        "opposite-orders",
        {"small": F(2), "large": F(8), "third": F(3)},
        {("small", "large"): F(1, 2), ("large", "small"): F(1, 8), ("large", "third"): F(1, 3)},
        frozenset({("large", "small"), ("small", "large"), ("third", "large")}),
    )


def balanced_world() -> World:
    """A small capacity that balances a large one while growing it proportionately less."""
    return World(
        "balanced",
        {"small": F(2), "large": F(8)},
        {("small", "large"): F(1, 16), ("large", "small"): F(1, 4)},
        frozenset({("large", "small"), ("small", "large")}),
    )


def unconsented_world() -> World:
    """The opposite-orders raises with the larger entity's consent withheld."""
    base = opposite_orders_world()
    return World("raise-without-consent", base.weight, base.lift,
                 base.consents - {("large", "small")})


def dead_end_world() -> World:
    """A raise given to an entity that raises nobody."""
    return World(
        "dead-end",
        {"giver": F(4), "receiver": F(4)},
        {("giver", "receiver"): F(1, 4)},
        frozenset({("receiver", "giver")}),
    )


def lowering_world() -> World:
    """A consented encounter that lowers the patient."""
    return World(
        "consented-lowering",
        {"agent": F(5), "patient": F(5)},
        {("agent", "patient"): F(-1, 5)},
        frozenset({("patient", "agent")}),
    )


def disagreeing_balances_world() -> World:
    """A pair the receiver and giver readings judge in opposite directions."""
    return World(
        "readings-disagree",
        {"small": F(2), "large": F(8)},
        {("small", "large"): F(1, 4), ("large", "small"): F(1, 8)},
        frozenset({("large", "small"), ("small", "large")}),
    )


def report(world: World, left: str, right: str) -> dict[str, object]:
    return {
        "world": world.name,
        "pair": [left, right],
        "weights": [str(world.weight[left]), str(world.weight[right])],
        "lifts": [str(world.lift_of(left, right)), str(world.lift_of(right, left))],
        "contributions": [str(contribution(world, left, right)), str(contribution(world, right, left))],
        "base_love": [base_love(world, left, right), base_love(world, right, left)],
        "absolute_love": [absolute_love(world, left, right), absolute_love(world, right, left)],
        "love_depth": [love_depth(world, left, right), love_depth(world, right, left)],
        "raising_power": [str(raising_power(world, left)), str(raising_power(world, right))],
        "orders_oppose": orders_oppose(world, left, right),
        "balance": str(balance(world, left, right)),
        "balance_by_giver_not_meant": str(balance_by_giver(world, left, right)),
    }


def run_experiment() -> dict[str, object]:
    return {
        "classification": "FRAME",
        "balance_reading": "receiver (USER-DECLARED 2026-12-02)",
        "cases": {
            "opposite_orders": report(opposite_orders_world(), "small", "large"),
            "balanced": report(balanced_world(), "small", "large"),
            "raise_without_consent": report(unconsented_world(), "small", "large"),
            "dead_end": report(dead_end_world(), "giver", "receiver"),
            "consented_lowering": report(lowering_world(), "agent", "patient"),
            "readings_disagree": report(disagreeing_balances_world(), "small", "large"),
        },
        "not_established": [
            "The form in which lifts rise with capacity; direct proportion is the assistant's choice.",
            "Whether raising power sums over others or is compared entity by entity.",
            "Any link to L1_entity.hm or L4_consent.hm; no layer file is changed.",
            "Any claim about a person, a measurement procedure, or a moral ranking.",
        ],
    }


def main() -> None:
    print(json.dumps(run_experiment(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
