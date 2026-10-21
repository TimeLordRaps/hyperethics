"""The bridge from an L0 realm model to an L2 governance system.

L0 supplies structure with no mention of rules, terms, prices or law, and the
bridge adds none. It reads what L0 does say onto the vocabulary L2 needs.

    realm b            a party b, and the power `create:b` held by b
    creative orbit     the reach of that power
    norm-inhabits      the part of the reach the holder dwells in
    norm-returns       y returns to bear on x: y can block `create:x`

So a power is exempt exactly when L0 says its bearer is not self-contained, and
unchecked exactly when nothing but the bearer itself returns to it. The bridge is
a reading and not a derivation; what it makes checkable is that the reading is
faithful in those two places, which `tests/test_bridge.py` does.

`d-corruption-is-exemption` is the faithfulness of this reading.

What it costs L0
    L0 refutes `nd-universal-immanence`: some model of the four axioms has a
    bearer that authors a realm it does not dwell in. The rule adopts that
    universality for bearers that hold power, and the bridge shows it as such
    (`d-rule-pays-for-universal-immanence`):
    every model whose governance system obeys the rule is a model in which every
    bearer dwells in everything it creates. The converse fails, since dwelling is
    one clause among several. And no model L0 itself presents, `minimal`,
    `separating` or `orbit`, obeys the rule. `immanent_model` is a model of the
    four axioms in which the rule holds, which shows the two are satisfiable
    together (`d-rule-is-satisfiable-with-l0`).

L0 has no terms, no prices and no amendment. Every power gets term 1, every party
price 1 and every power stake 1, which can neither trip the term and profit
clauses nor hide anything: with one power per party and stake equal to price, no
set of parties yields more than it costs. The amendment power is named by the
caller, since L0 says nothing about who may change the ground.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from .corruption import clauses_failed
from .governance import Governance, Party, Power
from .ground import RealmModel, Status, creative_orbit, is_model, universal_immanence


def governance_of(model: RealmModel, *, amendment: str | None = None) -> Governance:
    """Read an L0 realm model as a governance system. `amendment` names a realm."""
    if amendment is not None and amendment not in model.realms:
        raise ValueError(f"amendment must name a realm of the model; {amendment!r} is not one")
    parties = tuple(Party(realm) for realm in model.realms)
    powers = []
    for bearer in model.realms:
        orbit = creative_orbit(model, bearer)
        powers.append(Power(
            f"create:{bearer}", bearer,
            reach=orbit,
            inhabited=tuple(r for r in orbit if (bearer, r) in model.inhabits),
            vetoes=tuple(f"create:{other}" for other in model.realms
                         if (bearer, other) in model.returns),
            ex_ante=False, stake=1.0, irreversible=False, term=1,
        ))
    return Governance(
        f"governance-of-{model.name}", parties, tuple(powers),
        amendment=None if amendment is None else f"create:{amendment}",
    )


def immanent_model() -> RealmModel:
    """A model of the four axioms in which every bearer dwells in all it creates and is checked.

    Two realms create each other. Each inhabits both, and each returns to bear on
    both. Satisfies ax-other, ax-immanence, ax-return and ax-archetype-self, and
    its governance system obeys the rule.
    """
    a, w = "archetype", "world"
    return RealmModel(
        name="immanent",
        realms=(a, w),
        archetype=a,
        creates=((a, w), (w, a)),
        other=frozenset({(w, a), (a, a)}),
        inhabits=frozenset({(a, a), (a, w), (w, a), (w, w)}),
        returns=frozenset({(a, a), (w, w), (w, a), (a, w)}),
    )


# ---------------------------------------------------------------------------
# Exhaustive evidence on two realms.
# ---------------------------------------------------------------------------


def all_models_on(realms: tuple[str, ...]) -> Iterator[RealmModel]:
    """Every realm model on exactly these realms, with no filtering at all.

    Each total `create`, each choice of archetype, and each triple of relations
    `other`, `inhabits`, `returns`. That is n^n * n * 2^(3 n^2) structures, which is
    32768 for two realms and out of reach for three, so more than two is refused.
    """
    if type(realms) is not tuple or not 1 <= len(realms) <= 2:
        raise ValueError("exhaustive enumeration is only defined for one or two realms")
    pairs = [(a, b) for a in realms for b in realms]
    subsets = [
        frozenset(p for i, p in enumerate(pairs) if mask >> i & 1)
        for mask in range(1 << len(pairs))
    ]
    for targets in product(realms, repeat=len(realms)):
        creates = tuple(zip(realms, targets))
        for archetype in realms:
            for other, inhabits, returns in product(subsets, repeat=3):
                yield RealmModel("enumerated", realms, archetype, creates,
                                 other, inhabits, returns)


@dataclass(frozen=True, slots=True)
class Census:
    """What the rule does to every model of the four axioms on two realms.

    `models` is every structure enumerated; `axiom_models` those satisfying all
    four L0 axioms; `immanent` those among them where every bearer dwells in what
    it creates, which is `nd-universal-immanence` holding there; `obeying` those
    whose governance system obeys the rule. `by_clauses` counts the axiom models by
    exactly which clauses of the rule they fail.
    """

    models: int
    axiom_models: int
    immanent: int
    obeying: int
    by_clauses: tuple[tuple[tuple[str, ...], int], ...]


@lru_cache(maxsize=1)
def two_realm_census() -> Census:
    """Enumerate every structure on two realms once and count. Exhaustive, and only for two."""
    realms = ("archetype", "world")
    total = axiom = immanent = 0
    failing: Counter = Counter()
    for model in all_models_on(realms):
        total += 1
        if not is_model(model):
            continue
        axiom += 1
        immanent += universal_immanence(model).status is Status.HOLDS_IN_MODEL
        failing[clauses_failed(governance_of(model, amendment=model.archetype))] += 1
    return Census(
        models=total, axiom_models=axiom, immanent=immanent, obeying=failing[()],
        by_clauses=tuple(sorted(failing.items(), key=lambda kv: (-kv[1], kv[0]))),
    )
