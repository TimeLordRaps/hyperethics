"""FRAME: equal reports cannot identify one outcome or two dependent outcomes.

All values are stipulated Booleans without physical units or ethical magnitude.
An ability-target override is a formal operation on a validated outcome target,
not a proposal to intervene on a person. The report-only override changes a
measurement channel and deliberately supplies no outcome-target evidence.

Run with ``python scripts/effect_identity_countermodels.py``.
"""

import json

MODELS = ("one_target_two_labels", "two_dependent_targets")


def target_coordinates(kind):
    """Return stipulated target identities, not identities inferred from data."""
    if kind == "one_target_two_labels":
        return ("course_access",)
    if kind == "two_dependent_targets":
        return ("course_access", "retained_ability")
    raise ValueError("unknown effect-identity model")


def observe(kind, *, access, ability_target_override=None,
            ability_report_override=None):
    """Read two labels under distinct target and report-only operations.

    In the alias model both labels ordinarily read the one course-access
    target. In the dependent model retained ability is a separate target whose
    stipulated equation is ability = access unless its own target is overridden.
    The report channel may be altered in either model without altering a target.
    """
    target_coordinates(kind)
    if (type(access) is not bool
            or (ability_target_override is not None
                and type(ability_target_override) is not bool)
            or (ability_report_override is not None
                and type(ability_report_override) is not bool)):
        raise TypeError("access and overrides must be Boolean")
    if kind == "one_target_two_labels" and ability_target_override is not None:
        raise ValueError("one-target model has no independent ability target")
    ability = access if ability_target_override is None else ability_target_override
    report = ability if ability_report_override is None else ability_report_override
    return {"access_label": access, "ability_label": report}


def run_experiment():
    """Expose common observations and the target-identity assumption they hide."""
    natural = {
        str(access).lower(): {
            kind: observe(kind, access=access) for kind in MODELS
        } for access in (False, True)
    }
    access_probe = {kind: observe(kind, access=False) for kind in MODELS}
    report_probe = {
        kind: observe(kind, access=True, ability_report_override=False)
        for kind in MODELS
    }
    return {
        "classification": "FRAME synthetic target-identity countermodels",
        "models": list(MODELS),
        "stipulated_targets": {kind: list(target_coordinates(kind)) for kind in MODELS},
        "natural_reports": natural,
        "natural_reports_identical": all(
            len({tuple(report.items()) for report in rows.values()}) == 1
            for rows in natural.values()
        ),
        "access_target_probe": access_probe,
        "access_target_probe_identical": len({
            tuple(report.items()) for report in access_probe.values()
        }) == 1,
        "report_only_probe": report_probe,
        "report_only_probe_identical": len({
            tuple(report.items()) for report in report_probe.values()
        }) == 1,
        "independent_ability_target_defined": {
            "one_target_two_labels": False,
            "two_dependent_targets": True,
        },
        "dependent_model_ability_target_probe": observe(
            "two_dependent_targets", access=True, ability_target_override=False,
        ),
        "actual_effect_identity": "UNKNOWN",
        "actual_effect_count": "UNKNOWN",
        "ethical_net": "UNKNOWN", "relative_culpability": "UNKNOWN",
        "authorizes_external_action": False,
        "limitations": [
            "The stipulated target list is a model assumption, not an inference from two labels.",
            "Natural records and an access-target probe agree across the two mechanisms.",
            "Changing an ability report without changing its target does not establish another outcome.",
            "Only the distinct-target model defines the independent ability-target operation.",
            "A real target operation requires validated meaning, feasibility, exclusion and measurement; none is supplied here.",
            "Dependent distinct outcomes do not require causal independence, and two labels do not justify double counting.",
            "No real effect identity, outcome count, moral net or culpability is established.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2), flush=True)
