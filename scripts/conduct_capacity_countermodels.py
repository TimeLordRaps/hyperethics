"""FRAME: finite outcome-separation countermodels for formative assessment.

Run with ``python scripts/conduct_capacity_countermodels.py``. Every Boolean
marks a stipulated event without a physical unit, intensity or moral magnitude.
Controlled access restoration is hypothetical, not a human intervention plan.
The mechanisms establish no effect, capacity change or blame in an actual life.
"""

import json

MODELS = ("conduct_mediated", "capacity_mediated")
VISIBLE = ("authority_action", "listed_access_lost", "wrongdoing",
           "capacity_constricted")


def run_model(kind, *, trigger=True, authority=None, forced_access_lost=None):
    """Evaluate the acyclic Boolean equations under explicit overrides.

    Natural authority action equals the background trigger. Natural access
    loss equals that action. An override replaces only its named equation.
    """
    if kind not in MODELS:
        raise ValueError("unknown outcome-separation model")
    if any(type(value) is not bool for value in (trigger,) + tuple(
        value for value in (authority, forced_access_lost) if value is not None
    )):
        raise TypeError("events and interventions must be Boolean")
    action = trigger if authority is None else authority
    access_lost = action if forced_access_lost is None else forced_access_lost
    wrongdoing = access_lost if kind == "conduct_mediated" else action
    capacity_constricted = action if kind == "conduct_mediated" else access_lost
    return {
        "authority_action": action, "listed_access_lost": access_lost,
        "wrongdoing": wrongdoing, "capacity_constricted": capacity_constricted,
    }


def run_experiment():
    """Compare natural, total-action, and controlled-mediator traces."""
    natural = {
        str(trigger).lower(): {kind: run_model(kind, trigger=trigger)
                               for kind in MODELS}
        for trigger in (False, True)
    }
    total = {
        str(action).lower(): {kind: run_model(kind, authority=action)
                             for kind in MODELS}
        for action in (False, True)
    }
    controlled = {kind: run_model(kind, forced_access_lost=False)
                  for kind in MODELS}
    return {
        "classification": "FRAME synthetic structural countermodels",
        "visible_fields": list(VISIBLE), "natural_traces": natural,
        "total_action_traces": total, "controlled_access_restoration": controlled,
        "natural_traces_identical": all(len({tuple(trace.items()) for trace in rows.values()}) == 1
                                        for rows in natural.values()),
        "total_action_traces_identical": all(
            len({tuple(trace.items()) for trace in rows.values()}) == 1
            for rows in total.values()),
        "capacity_from_conduct_gate": "UNKNOWN",
        "actual_causal_attribution": "UNKNOWN",
        "ethical_net": "UNKNOWN", "relative_culpability": "UNKNOWN",
        "limitations": [
            "Identical natural and total-action traces do not identify which outcome is access-mediated.",
            "At fixed action, restored access changes conduct in one model and capacity in the other.",
            "A conduct response is not a formative-capacity response or a historical net component.",
            "The Boolean capacity event is stipulated, not an empirical measure of a person's life.",
            "No source authenticity, intervention validity, ethical direction or human intervention is supplied.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2), flush=True)
