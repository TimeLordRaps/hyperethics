"""FRAME: finite consequences of proposed responsibility principles.

All inputs are hypothetical complete Boolean assignments, not EvidenceState
values, real-person findings or permission to act. This is a research experiment,
not a production responsibility evaluator. No rule is asserted morally true by
enumeration; see docs/responsibility_principles.md.
"""

import argparse
import json
from itertools import product

FIELDS = ("harm", "contribution", "negative_intent", "adverse_formation_contribution",
          "comfortable_formation", "participation_capacity", "repair_feasible",
          "repair_authorized", "repair_proportionate")


def _evaluate(values):
    if set(values) != set(FIELDS) or any(type(v) is not bool for v in values.values()):
        raise TypeError("experiment requires exactly nine complete Boolean propositions")
    h, c, p = values["harm"], values["contribution"], values["participation_capacity"]
    return {
        "inputs": values,
        "harm_only_answerability": h,
        "malice_only_answerability": h and c and p and values["negative_intent"],
        "adversity_erases_answerability": h and c and p and not values["adverse_formation_contribution"],
        "comfort_implies_answerability": h and values["comfortable_formation"],
        "proposed": {
            "answerability_route": h and c and p,
            "contribution_repair_route": h and c and all(values[k] for k in
                ("repair_feasible", "repair_authorized", "repair_proportionate")),
            "formation_review_required": values["adverse_formation_contribution"],
            "culpability": "UNDETERMINED", "standing_conferred": False,
        },
    }


def run_experiment():
    assignments = [dict(zip(FIELDS, bits)) for bits in product((False, True), repeat=len(FIELDS))]
    intent_violations, repair_violations = [], []
    for values in assignments:
        current = _evaluate(values)["proposed"]
        changed = _evaluate({**values, "negative_intent": not values["negative_intent"]})["proposed"]
        if any(current[k] != changed[k] for k in ("answerability_route", "contribution_repair_route")):
            intent_violations.append(values)
        if current["contribution_repair_route"] and any(not values[k] for k in
                ("harm", "contribution", "repair_feasible", "repair_authorized", "repair_proportionate")):
            repair_violations.append(values)
    base = {key: True for key in FIELDS}
    base.update(negative_intent=False, adverse_formation_contribution=False, comfortable_formation=False)
    examples = {
        "nonmalicious_contributor": _evaluate(base),
        "uninvolved_observer": _evaluate({**base, "contribution": False}),
        "adversity_shaped_contributor": _evaluate({**base, "adverse_formation_contribution": True}),
        "comfortable_noncontributor": _evaluate({**base, "comfortable_formation": True, "contribution": False}),
        "unable_to_participate": _evaluate({**base, "participation_capacity": False}),
    }
    return {
        "classification": "FRAME proposed rules; FORM finite Boolean consequences only",
        "assignments_checked": len(assignments), "fields": list(FIELDS),
        "intent_invariance_violations": intent_violations,
        "repair_prerequisite_violations": repair_violations,
        "examples": examples,
        "repair_gate_counterexamples": [{"missing_gate": key, **_evaluate({**base, key: False})}
            for key in ("repair_feasible", "repair_authorized", "repair_proportionate")],
        "limits": [
            "No validation of normative truth, real causation, evidence or legal obligation.",
            "False route means this sufficient proposal did not apply, not no responsibility.",
            "Unknown/conflicted evidence is outside this complete Boolean experiment.",
            "No external action, contact, sanction or authority standing is authorized.",
        ],
    }


def run_composition_experiment():
    """Finite countermodels; resource tokens are not moral or harm magnitudes.

    Three simultaneous hypothetical routes each consume one indivisible token
    from the same two-token pool. No sharing, replenishment or sequencing is
    available inside this example. Support is a complete Boolean assumption.
    Joint permission and actual repair outcomes are deliberately unassessed.
    """
    names = ("a", "b", "c")
    demand = dict.fromkeys(names, 1)
    capacity = 2
    subsets = [tuple(name for name, included in zip(names, bits) if included)
               for bits in product((False, True), repeat=3)]
    rows = []
    for supported in subsets:
        for selected in subsets:
            individual = all(name in supported for name in selected)
            feasible = sum(demand[name] for name in selected) <= capacity
            rows.append({
                "supported": list(supported), "selected": list(selected),
                "individually_supported": individual,
                "joint_resource_feasible": feasible,
                "passes_resource_screen": individual and feasible,
                "joint_permission": "UNASSESSED", "external_action_authorized": False,
            })
    feasible_sets = [set(row["selected"]) for row in rows
                     if row["supported"] == list(names) and row["passes_resource_screen"]]
    maximal = sorted(sorted(s) for s in feasible_sets
                     if not any(s < other for other in feasible_sets))
    targets = {"a": "loss-x", "b": "loss-x", "c": "loss-y"}
    return {
        "classification": "FRAME hypothetical model; FORM finite set/resource consequences only",
        "resource_unit": "indivisible hypothetical capacity token",
        "capacity": capacity, "demands": demand, "rows": rows,
        "all_supported_maximal_resource_subsets": maximal,
        "selected_plan": None, "normative_validity": "UNASSESSED",
        "overlapping_targets": {
            "proposal_targets": targets, "proposal_target_occurrences": len(targets),
            "distinct_targets": sorted(set(targets.values())), "duplicate_target": "loss-x",
            "repair_completed": "UNASSESSED", "harm_magnitude": "UNASSESSED",
        },
        "limits": [
            "Maximal by inclusion is not morally best, required or authorized.",
            "Target identity is stipulated; matching names in real records do not establish identity.",
            "Several contributions to one harm do not partition a fixed quantity of blame.",
            "Target overlap alone proves neither excessive repair nor incompatibility.",
            "Boolean support cannot represent unknown/conflicted evidence.",
            "The empty selection passes a resource screen but does not discharge any obligation.",
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--composition", action="store_true", help="run shared-resource countermodels")
    args = parser.parse_args()
    print(json.dumps(run_composition_experiment() if args.composition else run_experiment(),
                     indent=2), flush=True)
