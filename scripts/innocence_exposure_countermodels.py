"""FRAME: finite synthetic boundaries between world contact and protection.

Run with ``python scripts/innocence_exposure_countermodels.py``. Difficult
reality contact is stipulated outside the current history API; the program
does not infer or verify it. None of these cases measures ethical net.
"""

import json

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History, history_report
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.opportunity_order import OpportunityComparison
from hyperethics.shielding import (
    ShieldingIntervention,
    ShieldingOpportunityLink,
    shielding_opportunity_report,
)

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:innocence-exposure-countermodel",))


def _world_contact_without_corruption(model):
    history = History(
        model, "self-modeling-mind", "declared difficult-world interval",
        baseline_uncorrupted=finding(), coverage_complete=finding(),
        episodes=(Episode(
            "world-encounter", 0, "inherited-practice", "open-system",
            chaos=finding(S.REFUTED), corruption=finding(S.REFUTED),
        ),),
    )
    return {
        "external_world_contact_stipulation": finding().state.value,
        "world_contact_inferred_by_history": "UNKNOWN",
        "history": history_report(history),
        "limit": (
            "Difficult reality contact is a separate synthetic stipulation, not an Episode "
            "finding or a verified observation. The history only assesses the named "
            "authority-corruption path."
        ),
    }


def _shielding_with_access(model, *, access_retained):
    history = History(
        model, "self-modeling-mind", "declared protection interval",
        baseline_uncorrupted=finding(), coverage_complete=finding(),
        episodes=(
            Episode("before", 0, "inherited-practice", "open-system",
                    chaos=finding(), corruption=finding(S.REFUTED)),
            Episode("after", 2, "inherited-practice", "open-system",
                    chaos=finding(S.REFUTED), corruption=finding(S.REFUTED)),
        ),
    )
    aspect = Aspect("trust", "Exposure to authority chaos and trust-related distortion")

    def snapshot(position, exposed):
        return Snapshot(history, position, (aspect,),
                        (("trust", finding(S.REFUTED)),),
                        (("trust", finding(exposed)),))

    intervention = ShieldingIntervention(
        "protection", "inherited-practice", 1,
        Comparison(snapshot(0, S.SUPPORTED), snapshot(2, S.REFUTED), finding()),
        occurred=finding(), protective_intent=finding(),
        exposure_contribution=finding(),
        opportunity_restricted=finding(S.REFUTED if access_retained else S.SUPPORTED),
        restriction_contribution=finding(),
    )

    def inventory(key, means):
        witness = AccessWitness(
            history, key, "study", "Pursue the specified study option",
            means=finding(means), constraints_satisfied=finding(),
        )
        return AccessInventory(history, key, "Study options", (witness,), finding())

    opportunities = OpportunityComparison(
        inventory("before", S.SUPPORTED),
        inventory("after", S.SUPPORTED if access_retained else S.REFUTED),
        finding(),
    )
    report = shielding_opportunity_report(ShieldingOpportunityLink(
        intervention, opportunities, "practical", finding()))
    return {
        "history": history_report(history),
        "shielding": report["shielding"],
        "opportunities": report,
    }


def run_experiment():
    model = canonical_model()
    return {
        "classification": "FRAME synthetic countermodels; no empirical or net conclusion",
        "difficult_reality_without_authority_corruption": _world_contact_without_corruption(model),
        "protective_shielding_with_access_loss": _shielding_with_access(
            model, access_retained=False),
        "protective_shielding_with_access_retained": _shielding_with_access(
            model, access_retained=True),
        "limits": [
            "History exposure means authority chaos, not every difficult fact about the world.",
            "Supported bounded preservation does not measure ignorance, maturity or whole-life innocence.",
            "Supplied causal findings are not authenticated; neither shielding case establishes net value.",
        ],
    }


if __name__ == "__main__":
    result = run_experiment()
    world = result["difficult_reality_without_authority_corruption"]
    compact = {
        "classification": result["classification"],
        "difficult_reality_without_authority_corruption": {
            "external_world_contact_stipulation": world["external_world_contact_stipulation"],
            "world_contact_inferred_by_history": world["world_contact_inferred_by_history"],
            "bounded_innocence": world["history"]["innocence"],
        },
        "shielding_cases": {
            name: {
                "bounded_innocence": result[name]["history"]["innocence"],
                "caused_chaos_exposure_reduction": result[name]["shielding"][
                    "caused_exposure_reduction"],
                "practical_restriction": result[name]["opportunities"][
                    "restriction_from_comparison"],
                "ethical_net": result[name]["opportunities"]["net_assessment"],
            }
            for name in ("protective_shielding_with_access_loss",
                         "protective_shielding_with_access_retained")
        },
        "limits": result["limits"],
    }
    print(json.dumps(compact, indent=2, sort_keys=True))
