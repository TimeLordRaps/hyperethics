"""FRAME: finite access-mediation countermodels for an authority-linked path.

Run with ``python scripts/authority_mediation_countermodels.py``. Every Boolean
marks an event and has no physical unit or moral magnitude. Setting access loss
is a hypothetical controlled intervention, not an ethical permission or a
feasible human experiment. No actual person's cause, blame or net is inferred.
"""

import json

MODELS = ("mediated_access", "direct_conduct", "competing_route")
VISIBLE = (
    "authority_action", "authority_chaos", "context_changed",
    "listed_access_lost", "wrongdoing",
)


def run_model(kind, *, trigger=True, authority=None, forced_access_lost=None, other=None):
    """Evaluate acyclic Boolean equations with explicit intervention overrides.

    The natural authority action equals the background trigger. In the
    competing-route model, the natural other route also equals that trigger.
    An override replaces one equation while leaving the others fixed.
    """
    if kind not in MODELS:
        raise ValueError("unknown mediation model")
    if kind != "competing_route" and other is not None:
        raise ValueError("other intervention applies only to the competing route")
    if any(type(value) is not bool for value in (trigger,) + tuple(
        value for value in (authority, forced_access_lost, other) if value is not None
    )):
        raise TypeError("events and interventions must be Boolean")
    action = trigger if authority is None else authority
    second = (trigger if kind == "competing_route" else False) if other is None else other
    chaos = action
    context = chaos
    access_lost = context if forced_access_lost is None else forced_access_lost
    if kind == "mediated_access":
        wrongdoing = access_lost
    elif kind == "direct_conduct":
        wrongdoing = action
    else:
        wrongdoing = access_lost or second
    return {
        "trigger": trigger, "authority_action": action, "other_route": second,
        "authority_chaos": chaos, "context_changed": context,
        "listed_access_lost": access_lost, "wrongdoing": wrongdoing,
    }


def run_experiment():
    """Separate natural traces, total action contrasts, and mediator probes."""
    natural_traces = {
        ("trigger_true" if trigger else "trigger_false"): {
            kind: {name: run_model(kind, trigger=trigger)[name] for name in VISIBLE}
            for kind in MODELS
        }
        for trigger in (False, True)
    }
    cases = {}
    for kind in MODELS:
        factual = run_model(kind)
        cases[kind] = {
            "factual": {name: factual[name] for name in VISIBLE},
            "without_authority": run_model(kind, authority=False),
            "restored_access": run_model(kind, forced_access_lost=False),
        }
        if kind == "competing_route":
            cases[kind]["restored_access_and_other_removed"] = run_model(
                kind, forced_access_lost=False, other=False)
    return {
        "classification": "FRAME synthetic structural countermodels",
        "visible_fields": list(VISIBLE), "natural_traces": natural_traces,
        "natural_traces_identical": all(
            len({tuple(trace.items()) for trace in family.values()}) == 1
            for family in natural_traces.values()
        ),
        "cases": cases,
        "causal_identification_gate": "UNKNOWN",
        "ethical_net": "UNKNOWN", "relative_culpability": "UNKNOWN",
        "limitations": [
            "Natural traces at both declared backgrounds do not identify access mediation.",
            "The mediated and direct models share the total authority-action contrast.",
            "A controlled access intervention separates them only under the stated equations.",
            "The competing route can mask access restoration unless it is also removed.",
            "No observation, intervention validity, feasibility or source authenticity is supplied.",
            "No human intervention is licensed by these hypothetical models.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2), flush=True)
