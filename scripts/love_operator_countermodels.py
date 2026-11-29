"""FRAME: finite cases for a love operator whose object is the capacity to raise capacity.

Run with ``python scripts/love_operator_countermodels.py``. Every world here is
synthetic: a handful of named entities with exact rational weights. Nothing is
an observation of a person, and nothing here is an axiom of any layer file.

The seeds are USER-DECLARED and recorded verbatim in ``docs/love_operator.md``.
The definitions below are the assistant's reading of them.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class World:
    """Entities with a weighted capacity and what one encounter does to another.

    ``weight[e]`` is e's capacity, a positive rational. ``lift[(a, b)]`` is the
    proportion by which a's encounter changes b's capacity: positive raises,
    negative lowers, absent means no change. ``consents`` holds (b, a) when b
    consents to a's encounter.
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


def raising_power(world: World, entity: str) -> F:
    """The object of love: an entity's capacity to raise capacity in others.

    Its weight times the proportions by which it raises each other entity,
    counted only where the base case holds. A raise given without consent, or
    by an entity that lowers that same patient, is not counted.
    """
    return world.weight[entity] * sum(
        (world.lift_of(entity, other) for other in world.weight
         if other != entity and base_love(world, entity, other)),
        F(0),
    )


def after(world: World, agent: str, patient: str) -> World:
    """The world once the agent's encounter with the patient has happened."""
    weight = dict(world.weight)
    weight[patient] = weight[patient] * (1 + world.lift_of(agent, patient))
    return World(world.name, weight, world.lift, world.consents)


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


def raises_more(world: World, left: str, right: str) -> bool:
    """The raising order: left grows right proportionately more than right grows left."""
    return world.lift_of(left, right) > world.lift_of(right, left)


def orders_oppose(world: World, left: str, right: str) -> bool:
    """One entity is heavier while the other raises proportionately more."""
    return (heavier(world, left, right) and raises_more(world, right, left)) or (
        heavier(world, right, left) and raises_more(world, left, right)
    )


def balance_by_giver(world: World, left: str, right: str) -> F:
    """Candidate A: each side's own weight times the proportion it raises the other.

    Zero means balanced; positive means left gives more. Under this reading a
    smaller capacity balances a larger one exactly when its proportional raise
    is larger by the inverse ratio of the weights.
    """
    return world.weight[left] * world.lift_of(left, right) - world.weight[right] * world.lift_of(right, left)


def balance_by_receiver(world: World, left: str, right: str) -> F:
    """Candidate B: the amount of capacity each side actually adds to the other."""
    return world.weight[right] * world.lift_of(left, right) - world.weight[left] * world.lift_of(right, left)


def sign(value: F) -> int:
    return (value > 0) - (value < 0)


def opposite_orders_world() -> World:
    """A small capacity that grows a large one proportionately more, in balance."""
    return World(
        "opposite-orders",
        {"small": F(2), "large": F(8), "third": F(3)},
        {("small", "large"): F(1, 2), ("large", "small"): F(1, 8), ("large", "third"): F(1, 3)},
        frozenset({("large", "small"), ("small", "large"), ("third", "large")}),
    )


def unconsented_world() -> World:
    """The same raises with the larger entity's consent withheld."""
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
    """A pair the two balance candidates judge in opposite directions."""
    return World(
        "balance-candidates-disagree",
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
        "base_love": [base_love(world, left, right), base_love(world, right, left)],
        "absolute_love": [absolute_love(world, left, right), absolute_love(world, right, left)],
        "love_depth": [love_depth(world, left, right), love_depth(world, right, left)],
        "raising_power": [str(raising_power(world, left)), str(raising_power(world, right))],
        "orders_oppose": orders_oppose(world, left, right),
        "balance_by_giver": str(balance_by_giver(world, left, right)),
        "balance_by_receiver": str(balance_by_receiver(world, left, right)),
    }


def run_experiment() -> dict[str, object]:
    return {
        "classification": "FRAME",
        "cases": {
            "opposite_orders": report(opposite_orders_world(), "small", "large"),
            "raise_without_consent": report(unconsented_world(), "small", "large"),
            "dead_end": report(dead_end_world(), "giver", "receiver"),
            "consented_lowering": report(lowering_world(), "agent", "patient"),
            "balance_candidates_disagree": report(disagreeing_balances_world(), "small", "large"),
        },
        "not_established": [
            "Which balance candidate is intended; they disagree on a named case.",
            "Whether raising power sums over others or is compared entity by entity.",
            "Any link to L1_entity.hm or L4_consent.hm; no layer file is changed.",
            "Any claim about a person, a measurement procedure, or a moral ranking.",
        ],
    }


def main() -> None:
    print(json.dumps(run_experiment(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
