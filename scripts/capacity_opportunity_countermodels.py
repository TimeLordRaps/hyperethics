"""FRAME: natural access/capacity pairs underdetermine identity and cause.

Run with ``python scripts/capacity_opportunity_countermodels.py``. Booleans
are stipulated events without physical units, intensity or ethical magnitude.
The reported capacity flag lacks an independently validated meaning in the
proxy model; the two retained-ability models share a meaning but differ in
cause. Controlled overrides are formal probes, not human intervention advice.
"""

import json

MODELS = ("current_access_proxy", "access_learned_capacity", "background_capacity")


def run_model(kind, *, background=True, learning_access=None, current_access=None):
    """Evaluate three acyclic Boolean mechanisms under named overrides.

    Natural earlier and current access both equal the background factor.
    A supplied override replaces only its named access equation. The capacity
    flag is the measured/reportable value, not an authenticated human ability.
    """
    if kind not in MODELS:
        raise ValueError("unknown capacity-opportunity model")
    if any(type(value) is not bool for value in (background,) + tuple(
        value for value in (learning_access, current_access) if value is not None
    )):
        raise TypeError("background and interventions must be Boolean")
    learning = background if learning_access is None else learning_access
    current = background if current_access is None else current_access
    capacity = {
        "current_access_proxy": current,
        "access_learned_capacity": learning,
        "background_capacity": background,
    }[kind]
    return {
        "background": background, "learning_access": learning,
        "current_access": current, "capacity_flag": capacity,
    }


def run_experiment():
    """Expose agreement on natural histories and divergence off that diagonal."""
    natural = {
        str(background).lower(): {
            kind: run_model(kind, background=background) for kind in MODELS
        } for background in (False, True)
    }
    current_withdrawal = {
        kind: run_model(kind, background=True, current_access=False) for kind in MODELS
    }
    learning_withdrawal = {
        kind: run_model(kind, background=True, learning_access=False) for kind in MODELS
    }
    return {
        "classification": "FRAME synthetic structural countermodels",
        "models": list(MODELS), "natural_traces": natural,
        "natural_traces_identical": all(
            len({tuple(trace.items()) for trace in rows.values()}) == 1
            for rows in natural.values()
        ),
        "controlled_current_withdrawal": current_withdrawal,
        "controlled_learning_withdrawal": learning_withdrawal,
        "effect_identity": "UNKNOWN", "access_to_capacity_causation": "UNKNOWN",
        "ethical_net": "UNKNOWN", "relative_culpability": "UNKNOWN",
        "limitations": [
            "Natural paired records and a background contrast do not identify the capacity flag's meaning or cause.",
            "A flag that tracks current access can be a proxy rather than a measured retained ability.",
            "A retained ability can depend on earlier access or on a shared background factor.",
            "The two formal access overrides separate these equations only if their meaning, feasibility and measurement are independently justified.",
            "No source authentication, real person's capacity, intervention validity, effect count, ethical direction or blame is established.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2), flush=True)
