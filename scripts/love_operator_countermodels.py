"""FRAME: finite cases for a love operator whose object is the capacity to raise capacity.

Run with ``python scripts/love_operator_countermodels.py``. Every world here is
synthetic: a handful of named entities with exact rational weights. Nothing is
an observation of a person, and nothing here is an axiom of any layer file.

The seeds are USER-DECLARED and recorded verbatim in ``docs/love_operator.md``.
The definitions below are the assistant's reading of them. Balance is measured
by receiver, as declared on 2026-12-02. Ability and decision are kept apart, as
declared on 2026-12-03, and love lands in proportion to the pair's resonance.
The kinds of love, the nine combinations of giving and receiving, the
multiplicative reading and the rhythms made of will components follow the
declarations of 2026-12-04.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from fractions import Fraction as F


@dataclass(frozen=True)
class World:
    """Entities with a weighted capacity and what one encounter does to another.

    ``weight[e]`` is e's capacity, a positive rational. ``lift[(a, b)]`` is the
    proportion by which a chooses to change b's capacity: positive raises,
    negative lowers, absent means no change. ``consents`` holds (b, a) when b
    consents to a's encounter.

    ``ability[a]``, when stated, is the largest proportion a can raise anyone
    by, and every lift of a stays within it. The lift is a's decision.
    ``resonance[(a, b)]``, from 0 to 1, is the share of a's lift that b takes
    in; a pair not stated takes in all of it.

    USER-DECLARED direction (2026-12-02, refined 2026-12-03): one who receives
    love can more easily provide it. Here a raised entity's ability and lifts
    rise by the same factor, so the share of its ability it chooses to use is
    unchanged until it decides otherwise. The FORM, direct proportion, is the
    assistant's choice and is unbounded; see docs/love_operator.md.
    """

    name: str
    weight: dict[str, F]
    lift: dict[tuple[str, str], F]
    consents: frozenset[tuple[str, str]]
    ability: dict[str, F] = field(default_factory=dict)
    resonance: dict[tuple[str, str], F] = field(default_factory=dict)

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
        for entity, value in self.ability.items():
            if entity not in self.weight or value < 0:
                raise ValueError(f"an ability names an unknown entity or is negative: {entity}")
        for (agent, patient), value in self.lift.items():
            if agent in self.ability and value > self.ability[agent]:
                raise ValueError(f"{agent} cannot raise beyond its ability")
        for (agent, patient), value in self.resonance.items():
            if agent not in self.weight or patient not in self.weight or agent == patient:
                raise ValueError(f"resonance names an unknown or reflexive pair: {agent}, {patient}")
            if not 0 <= value <= 1:
                raise ValueError("resonance is a share from 0 to 1")

    def lift_of(self, agent: str, patient: str) -> F:
        return self.lift.get((agent, patient), F(0))

    def resonance_of(self, agent: str, patient: str) -> F:
        return self.resonance.get((agent, patient), F(1))

    def landed(self, agent: str, patient: str) -> F:
        """The proportion of the patient's capacity the lift actually changes."""
        return self.lift_of(agent, patient) * self.resonance_of(agent, patient)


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
    return world.weight[patient] * world.landed(agent, patient)


def offered(world: World, agent: str, patient: str) -> F:
    """What the agent chose to give the patient, valued at the receiver, before resonance."""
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
    factor = 1 + world.landed(agent, patient)
    weight = dict(world.weight)
    weight[patient] = weight[patient] * factor
    lift = {
        pair: value * factor if pair[0] == patient else value
        for pair, value in world.lift.items()
    }
    ability = {
        entity: value * factor if entity == patient else value
        for entity, value in world.ability.items()
    }
    return World(world.name, weight, lift, world.consents, ability, world.resonance)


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


def received(world: World, entity: str) -> F:
    """What the others actually add to the entity, where the base case holds."""
    return sum(
        (contribution(world, other, entity) for other in world.weight
         if other != entity and base_love(world, other, entity)),
        F(0),
    )


def net_flow(world: World, entity: str) -> F:
    """Raising power less what is received: above zero a source, below zero a sink."""
    return raising_power(world, entity) - received(world, entity)


def role(world: World, entity: str) -> str:
    return {1: "source", 0: "even", -1: "sink"}[sign(net_flow(world, entity))]


def offered_power(world: World, entity: str) -> F:
    """What the entity chose to give, where the base case holds: the decision."""
    return sum(
        (offered(world, entity, other) for other in world.weight
         if other != entity and base_love(world, entity, other)),
        F(0),
    )


def possible_giving(world: World, entity: str) -> F | None:
    """The most the entity could offer: its ability over every other that consents to it."""
    if entity not in world.ability:
        return None
    return world.ability[entity] * sum(
        (world.weight[other] for other in world.weight
         if other != entity and consented(world, entity, other)),
        F(0),
    )


def use_of_ability(world: World, entity: str) -> F | None:
    """The share of what it could offer that the entity chose to offer.

    None where it could offer nothing, so an entity unable to give is not
    judged by it. That case is nothing over nothing; ``ability_case`` names it.
    """
    possible = possible_giving(world, entity)
    if possible is None or possible == 0:
        return None
    return offered_power(world, entity) / possible


def landing_share(world: World, entity: str) -> F | None:
    """How much of what the entity offered is taken in: raising power over offer."""
    offer = offered_power(world, entity)
    if offer == 0:
        return None
    return raising_power(world, entity) / offer


# Value phases are counted in sixths of a turn, so every cosine below is exact.
COS_SIXTH = (F(1), F(1, 2), F(-1, 2), F(-1), F(-1, 2), F(1, 2))


def phase_resonance(phase_a: int, phase_b: int) -> F:
    """Resonance from two value phases: (1 + cos of the gap) / 2; 1 in phase, 0 opposite."""
    return (1 + COS_SIXTH[(phase_a - phase_b) % 6]) / 2


def phases_at(start: dict[str, int], frequency: dict[str, int], t: int) -> dict[str, int]:
    """Each phase moves by its own frequency, in sixths of a turn, every round."""
    return {entity: (phase + frequency.get(entity, 0) * t) % 6 for entity, phase in start.items()}


def with_phases(world: World, phases: dict[str, int]) -> World:
    """The same world with every pair's resonance set by the two phases."""
    resonance = {
        (agent, patient): phase_resonance(phases[agent], phases[patient])
        for agent in world.weight for patient in world.weight if agent != patient
    }
    return World(world.name, world.weight, world.lift, world.consents, world.ability, resonance)


def flow_edges(world: World) -> dict[tuple[str, str], F]:
    """The love network: an edge for each decision to raise where the base case holds,
    carrying what lands. An edge stays when resonance lets nothing land."""
    return {
        (agent, patient): contribution(world, agent, patient)
        for (agent, patient), value in world.lift.items()
        if value > 0 and base_love(world, agent, patient)
    }


def coherence(phases: dict[str, int], members: object) -> F:
    """Squared order parameter of the members' phases: 1 when all agree, 0 when they cancel."""
    group = sorted(set(members))  # type: ignore[call-overload]
    total = sum((COS_SIXTH[(phases[a] - phases[b]) % 6] for a in group for b in group), F(0))
    return total / len(group) ** 2


def local_coherence(world: World, phases: dict[str, int], entity: str) -> F:
    """Coherence of an entity with those it exchanges love with in the network."""
    edges = flow_edges(world)
    near = {entity} | {b for a, b in edges if a == entity} | {a for a, b in edges if b == entity}
    return coherence(phases, near)


def global_coherence(phases: dict[str, int]) -> F:
    return coherence(phases, phases)


# Something over nothing is undefined; nothing over nothing is indeterminate.
UNDEFINED = "undefined"
INDETERMINATE = "indeterminate"


def ratio(numerator: F, denominator: F) -> F | str:
    """A share that keeps the two empty cases apart.

    USER-DECLARED (2026-12-04): "Giving nothing often comes with receiving
    nothing though, so Im considering both the undefined and indeterminate
    cases." Neither case is zero, and they are not each other.
    """
    if denominator == 0:
        return INDETERMINATE if numerator == 0 else UNDEFINED
    return numerator / denominator


def return_ratio(world: World, entity: str) -> F | str:
    """What an entity gives over what it receives, both counted where they land."""
    return ratio(raising_power(world, entity), received(world, entity))


def ability_case(world: World, entity: str) -> F | str | None:
    """Use of ability with its empty case named. None only where no ability is stated.

    An entity that could offer nothing offered nothing: nothing over nothing.
    """
    possible = possible_giving(world, entity)
    if possible is None:
        return None
    return ratio(offered_power(world, entity), possible)


def love_kinds(world: World, agent: str, patient: str) -> tuple[str, ...]:
    """The named kinds the agent's encounter with the patient falls under.

    USER-DECLARED names (2026-12-04). Unconditional: the floor holds, so the
    encounter does not lower the other. Unrequited: a raise the other does not
    return. Each is one thing where the other consents and a separate thing
    where they do not. Only the consented kinds are the base case, and only
    they count toward raising power.
    """
    lift = world.lift_of(agent, patient)
    if lift < 0:
        return ()
    prefix = "" if consented(world, agent, patient) else "non-consensual "
    kinds = [prefix + "unconditional"]
    if lift > 0:
        returned = world.lift_of(patient, agent) > 0
        kinds.append(prefix + ("requited" if returned else "unrequited"))
    return tuple(kinds)


GIVING = ("gives", "gives nothing", "cannot give")
RECEIVING = ("receives", "receives nothing", "cannot receive")

# The names are the assistant's labels for the nine combinations.
TYPE_NAMES = {
    ("gives", "receives"): "provider and receiver",
    ("gives", "receives nothing"): "unrequited giver",
    ("gives", "cannot receive"): "giver love cannot reach",
    ("gives nothing", "receives"): "keeper",
    ("gives nothing", "receives nothing"): "withdrawn",
    ("gives nothing", "cannot receive"): "closed",
    ("cannot give", "receives"): "dependent",
    ("cannot give", "receives nothing"): "neglected",
    ("cannot give", "cannot receive"): "out of reach",
}


def giving_side(world: World, entity: str) -> str:
    """Gives, could give and gives nothing, or cannot give. Giving counts where the base case holds."""
    if offered_power(world, entity) > 0:
        return "gives"
    if world.ability.get(entity) == 0:
        return "cannot give"
    return "gives nothing"


def receiving_side(world: World, entity: str) -> str:
    """Receives, could receive and receives nothing, or takes nothing in from anyone."""
    if received(world, entity) > 0:
        return "receives"
    if all(world.resonance_of(other, entity) == 0 for other in world.weight if other != entity):
        return "cannot receive"
    return "receives nothing"


def love_type(world: World, entity: str) -> str:
    return TYPE_NAMES[(giving_side(world, entity), receiving_side(world, entity))]


def multiplicative(world: World, spare_the_unable: bool = False) -> World:
    """The reading in which what one takes in is multiplied by what one gives.

    USER-DECLARED as a doubt (2026-12-04): "Im not sure someone who provides 0
    love has capacity to receive love, as love feels at least to my knowledge
    multiplicative". FORM, the assistant's: each pair's resonance is multiplied
    by the receiver's use of ability, so one who gives nothing takes in
    nothing. An entity that could offer nothing has no use of ability; it takes
    in nothing too, unless ``spare_the_unable`` leaves it unjudged and open.
    """
    def openness(entity: str) -> F:
        case = ability_case(world, entity)
        if case is None:
            raise ValueError("the multiplicative reading needs every ability stated")
        if isinstance(case, str):
            return F(1) if spare_the_unable else F(0)
        return case

    resonance = {
        (agent, patient): world.resonance_of(agent, patient) * openness(patient)
        for agent in world.weight for patient in world.weight if agent != patient
    }
    return World(world.name + "-multiplicative", world.weight, world.lift, world.consents,
                 world.ability, resonance)


def change_made(world: World, agent: str, patient: str) -> F:
    """What the next state holds that this one does not.

    Love is read here as a difference between a state and the one after it, so
    it has nothing to be where no later state exists (USER-DECLARED 2026-12-04:
    love's description "depends on their necessarily existing a future state").
    """
    return after(world, agent, patient).weight[patient] - world.weight[patient]


# The six components of the legacy will, cited by name from
# hyperethics.legacy_will.Component. The current L2 will has three axes
# (hyperethics.will); nothing here translates between the two.
WILL_COMPONENTS = ("past", "present", "future", "relational", "invariant", "variable")
# USER-DECLARED (2026-12-04): love impacts "the present, and variational will,
# seemingly with no effect on invariant will".
MOVED_BY_LOVE = ("present", "variable")
# USER-DECLARED (2026-12-04): "love has romantic and sexual component dimensions".
LOVE_DIMENSIONS = ("romantic", "sexual")


def rhythm_resonance(left: dict[str, int], right: dict[str, int],
                     components: tuple[str, ...] = WILL_COMPONENTS) -> F:
    """Resonance of two value-rhythms: the mean, over the components read, of each one's agreement.

    A rhythm gives a phase for every component. The mean is the assistant's
    form. With every component at one shared phase it is the single-phase
    resonance above.
    """
    return sum((phase_resonance(left[c], right[c]) for c in components), F(0)) / len(components)


def with_rhythms(world: World, rhythms: dict[str, dict[str, int]],
                 dimensions: dict[tuple[str, str], tuple[str, ...]] | None = None) -> World:
    """The same world with each pair's resonance read from the two rhythms.

    A love with romantic or sexual dimensions also reads those components.
    """
    extra = dimensions or {}
    resonance = {
        (agent, patient): rhythm_resonance(
            rhythms[agent], rhythms[patient], WILL_COMPONENTS + extra.get((agent, patient), ()))
        for agent in world.weight for patient in world.weight if agent != patient
    }
    return World(world.name, world.weight, world.lift, world.consents, world.ability, resonance)


def step_toward(phase: int, target: int) -> int:
    """One sixth of a turn toward the target by the nearer side; exactly opposite moves forward."""
    gap = (target - phase) % 6
    if gap == 0:
        return phase
    return (phase + 1) % 6 if gap <= 3 else (phase - 1) % 6


def care_pull(receiver: dict[str, int], giver: dict[str, int]) -> dict[str, int]:
    """Care that lands moves the receiver's present and variable will toward the giver's.

    USER-DECLARED direction (2026-12-04): valence improvements "shape the
    underlying field that love can flow across". The step and the direction of
    the pull, receiver toward giver, are the assistant's form. Invariant will
    does not move.
    """
    return {
        component: step_toward(phase, giver[component]) if component in MOVED_BY_LOVE else phase
        for component, phase in receiver.items()
    }


def care_rounds(world: World, rhythms: dict[str, dict[str, int]], rounds: int) -> list[dict[str, dict[str, int]]]:
    """The rhythms round by round, each landing of love pulling its receiver once."""
    states = [rhythms]
    for _ in range(rounds):
        current = states[-1]
        landing = flow_edges(with_rhythms(world, current))
        following = dict(current)
        for (agent, patient), value in sorted(landing.items()):
            if value > 0:
                following[patient] = care_pull(following[patient], current[agent])
        states.append(following)
    return states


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


def everyone_consents(names: tuple[str, ...]) -> frozenset[tuple[str, str]]:
    return frozenset((patient, agent) for agent in names for patient in names if agent != patient)


def flows_world() -> World:
    """Three entities who receive alike and decide differently, and an elder who raises them."""
    names = ("elder", "returner", "keeper", "unable")
    return World(
        "flows",
        {"elder": F(8), "returner": F(4), "keeper": F(4), "unable": F(2)},
        {
            ("elder", "returner"): F(1, 2), ("elder", "keeper"): F(1, 2), ("elder", "unable"): F(1, 2),
            ("returner", "elder"): F(1, 4), ("returner", "unable"): F(1, 2),
            ("keeper", "elder"): F(1, 32),
        },
        everyone_consents(names),
        ability={"elder": F(1, 2), "returner": F(1, 2), "keeper": F(1, 2), "unable": F(0)},
    )


def resonance_world() -> World:
    """Two givers who offer alike: one to kin who takes all of it in, one across a gap."""
    names = ("insider", "bridger", "kin", "stranger")
    return World(
        "resonance",
        {name: F(4) for name in names},
        {("insider", "kin"): F(1, 2), ("bridger", "stranger"): F(1, 2)},
        everyone_consents(names),
        ability={name: F(1, 2) for name in names},
        resonance={("insider", "stranger"): F(1, 4), ("bridger", "stranger"): F(1, 4)},
    )


RESONANCE_PHASES = {"insider": 0, "bridger": 0, "kin": 0, "stranger": 2}
RESONANCE_FREQUENCY = {"stranger": 1}


def unrequited_world() -> World:
    """One who raises a beloved who consents and gives nothing back, and a stranger who has not consented."""
    return World(
        "unrequited",
        {"admirer": F(4), "beloved": F(4), "stranger": F(4)},
        {("admirer", "beloved"): F(1, 4), ("admirer", "stranger"): F(1, 4)},
        frozenset({("beloved", "admirer")}),
        ability={"admirer": F(1, 2), "beloved": F(1, 2), "stranger": F(1, 2)},
    )


TYPE_WITNESSES = ("partner", "mate", "admirer", "sealed", "keeper", "withdrawn",
                  "closed", "dependent", "neglected", "apart")


def types_world() -> World:
    """One witness for each of the nine combinations of giving and receiving."""
    takes_nothing_in = ("sealed", "closed", "apart")
    cannot_give = ("dependent", "neglected", "apart")
    quarter = F(1, 4)
    return World(
        "types",
        {name: F(4) for name in TYPE_WITNESSES},
        {
            ("partner", "mate"): quarter, ("mate", "partner"): quarter,
            ("admirer", "partner"): quarter, ("sealed", "partner"): quarter,
            ("partner", "sealed"): quarter, ("partner", "keeper"): quarter,
            ("partner", "closed"): quarter, ("partner", "dependent"): quarter,
            ("partner", "apart"): quarter,
        },
        everyone_consents(TYPE_WITNESSES),
        ability={name: F(0) if name in cannot_give else F(1, 2) for name in TYPE_WITNESSES},
        resonance={(other, name): F(0) for name in takes_nothing_in
                   for other in TYPE_WITNESSES if other != name},
    )


def rhythm_world() -> World:
    """One giver and two receivers: one out of step in what love moves, one also in what it does not."""
    names = ("bridger", "drifted", "opposed")
    return World(
        "rhythms",
        {name: F(4) for name in names},
        {("bridger", "drifted"): F(1, 2), ("bridger", "opposed"): F(1, 2)},
        everyone_consents(names),
        ability={name: F(1, 2) for name in names},
    )


def _rhythm(**phases: int) -> dict[str, int]:
    return {component: phases.get(component, 0) for component in WILL_COMPONENTS}


RHYTHMS = {
    "bridger": _rhythm(),
    "drifted": _rhythm(present=2, variable=2),
    "opposed": _rhythm(present=2, variable=2, invariant=3),
}


def rhythm_report(rounds: int = 3) -> list[dict[str, object]]:
    """Resonance with the bridger as care lands round after round."""
    world = rhythm_world()
    rows = []
    for t, rhythms in enumerate(care_rounds(world, RHYTHMS, rounds)):
        landing = with_rhythms(world, rhythms)
        rows.append({
            "round": t,
            "drifted_resonance": str(landing.resonance_of("bridger", "drifted")),
            "opposed_resonance": str(landing.resonance_of("bridger", "opposed")),
            "opposed_invariant": rhythms["opposed"]["invariant"],
        })
    return rows


def dimension_reading() -> dict[str, str]:
    """Two rhythms that agree in all six will components and are opposite romantically."""
    left = {**_rhythm(), "romantic": 0, "sexual": 0}
    right = {**_rhythm(), "romantic": 3, "sexual": 0}
    return {
        "neither": str(rhythm_resonance(left, right)),
        "romantic": str(rhythm_resonance(left, right, WILL_COMPONENTS + ("romantic",))),
        "romantic_and_sexual": str(rhythm_resonance(left, right, WILL_COMPONENTS + LOVE_DIMENSIONS)),
        "sexual": str(rhythm_resonance(left, right, WILL_COMPONENTS + ("sexual",))),
    }


def oscillation(rounds: int = 6) -> list[dict[str, object]]:
    """The resonance world as the stranger's phase turns by a sixth each round."""
    base = resonance_world()
    rows = []
    for t in range(rounds):
        phases = phases_at(RESONANCE_PHASES, RESONANCE_FREQUENCY, t)
        world = with_phases(base, phases)
        rows.append({
            "round": t,
            "stranger_resonance": str(world.resonance_of("bridger", "stranger")),
            "insider_lands": str(raising_power(world, "insider")),
            "bridger_lands": str(raising_power(world, "bridger")),
            "local_coherence": {e: str(local_coherence(world, phases, e)) for e in ("insider", "bridger")},
            "global_coherence": str(global_coherence(phases)),
        })
    return rows


def text(value: F | str | None) -> str | None:
    return None if value is None else str(value)


def flow_report(world: World) -> dict[str, dict[str, object]]:
    return {
        entity: {
            "weight": str(world.weight[entity]),
            "offered": str(offered_power(world, entity)),
            "given": str(raising_power(world, entity)),
            "received": str(received(world, entity)),
            "net_flow": str(net_flow(world, entity)),
            "role": role(world, entity),
            "use_of_ability": text(use_of_ability(world, entity)),
            "ability_case": text(ability_case(world, entity)),
            "return_ratio": str(return_ratio(world, entity)),
            "love_type": love_type(world, entity),
            "landing_share": text(landing_share(world, entity)),
        }
        for entity in world.weight
    }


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
        "flows": flow_report(flows_world()),
        "resonance": {
            "entities": flow_report(resonance_world()),
            "kin_after": str(after(resonance_world(), "insider", "kin").weight["kin"]),
            "stranger_after": str(after(resonance_world(), "bridger", "stranger").weight["stranger"]),
        },
        "network": {
            "flows_edges": {f"{a}->{b}": str(v) for (a, b), v in flow_edges(flows_world()).items()},
            "oscillation": oscillation(),
        },
        "kinds": {
            f"{a}->{b}": list(love_kinds(unrequited_world(), a, b))
            for a, b in (("admirer", "beloved"), ("admirer", "stranger"), ("beloved", "admirer"))
        },
        "types": {
            "plain": {e: love_type(types_world(), e) for e in TYPE_WITNESSES},
            "multiplicative": {e: love_type(multiplicative(types_world()), e) for e in TYPE_WITNESSES},
        },
        "multiplicative": {
            "strict": flow_report(multiplicative(flows_world())),
            "sparing_the_unable": flow_report(multiplicative(flows_world(), spare_the_unable=True)),
        },
        "rhythms": {"care": rhythm_report(), "dimensions": dimension_reading()},
        "not_established": [
            "The form in which ability and lifts rise with capacity; direct proportion is the assistant's choice.",
            "Whether raising power sums over others or is compared entity by entity.",
            "Whether moral intent is judged by what is offered or by what lands; resonance makes them differ.",
            "The measure and level of coherent morality: net flow, use of ability, or both.",
            "The form in which care moves a rhythm; one sixth of a turn per landing, receiver toward giver, is the assistant's choice.",
            "Whether one who gives nothing takes love in; the plain and the multiplicative readings are both computed.",
            "How love's romantic and sexual dimensions and the six will components combine.",
            "Whether a non-consensual kind is love or only named beside it; here it is named and never counts.",
            "Any link to L1_entity.hm or L4_consent.hm; no layer file is changed.",
            "Any claim about a person, a measurement procedure, or a moral ranking.",
        ],
    }


def main() -> None:
    print(json.dumps(run_experiment(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
