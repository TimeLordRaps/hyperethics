"""FRAME: finite cases showing what a two-field innocence profile omits.

Run with ``python scripts/innocence_order_countermodels.py``. These are
mutually exclusive synthetic assessments of one declared history coordinate,
not observations of people or an exhaustive theory of world contact.
"""

import json

from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.world_contact import WorldContactCase, world_contact_report

S = EvidenceState


def finding(case: str, state: EvidenceState = S.SUPPORTED) -> Evidence:
    return Evidence(state, (f"synthetic:innocence-order/{case}",))


def run_experiment() -> dict[str, object]:
    history = History(
        canonical_model(), "high-tom-mind", "declared claim-contact interval",
        baseline_uncorrupted=finding("history"),
        coverage_complete=finding("history"),
        episodes=(Episode(
            "encounter", 0, "inherited-practice", "open-system",
            chaos=finding("history", S.REFUTED),
            corruption=finding("history", S.REFUTED),
        ),),
    )

    def case(key: str, *, contact: EvidenceState, choice: EvidenceState,
             refusal: EvidenceState, revisit: EvidenceState,
             withholding: EvidenceState) -> dict[str, object]:
        encounter = WorldContactCase(
            history, "encounter", "given-provision", "partial-account",
            "Accurate claim relevant to the named provision",
            "Direct condition described by that claim",
            claim_accuracy=finding(key),
            claim_received=finding(key, contact),
            claim_understood=finding(key, contact),
            provision_relevance=finding(key),
            direct_condition_experienced=finding(key, S.REFUTED),
            choice_to_encounter=finding(key, choice),
            meaningful_refusal=finding(key, refusal),
            revisit_available=finding(key, revisit),
            authority_withholding=finding(key, withholding),
        )
        return world_contact_report(encounter)

    cases = {
        "chosen_contact": case(
            "chosen-contact", contact=S.SUPPORTED, choice=S.SUPPORTED,
            refusal=S.SUPPORTED, revisit=S.SUPPORTED, withholding=S.REFUTED),
        "noncontact_with_refusal_available": case(
            "refusal-available", contact=S.REFUTED, choice=S.REFUTED,
            refusal=S.SUPPORTED, revisit=S.SUPPORTED, withholding=S.REFUTED),
        "noncontact_with_authority_withholding": case(
            "authority-withholding", contact=S.REFUTED, choice=S.REFUTED,
            refusal=S.REFUTED, revisit=S.REFUTED, withholding=S.SUPPORTED),
    }
    pair = ("bounded_innocence", "decision_relevant_information_contact")
    return {
        "classification": "FRAME synthetic countermodels; no person ranking",
        "cases": cases,
        "same_two_field_profile": all(
            cases["noncontact_with_refusal_available"][name]
            == cases["noncontact_with_authority_withholding"][name]
            for name in pair
        ),
        "innocence_rank": "UNKNOWN",
        "relative_culpability": "UNKNOWN",
        "real_world_application": "UNKNOWN",
        "limits": [
            "Each case supplies unauthenticated findings at the same declared coordinate.",
            "Refuted contact with one claim does not prove shelter from reality in general.",
            "Available refusal is not evidence that the person chose deferral.",
            "Matching preservation/contact results do not identify matching agency or opportunity.",
            "Choice and withholding findings do not establish actual consent or ethical net.",
        ],
    }


if __name__ == "__main__":
    result = run_experiment()
    print(json.dumps({
        "classification": result["classification"],
        "cases": {
            key: {
                "bounded_innocence": report["bounded_innocence"],
                "decision_relevant_information_contact": report[
                    "decision_relevant_information_contact"],
                "encounter_agency": {
                    name: finding["state"]
                    for name, finding in report["encounter_agency"].items()
                },
                "actual_consent": report["actual_consent"],
                "ethical_net": report["ethical_net"],
            }
            for key, report in result["cases"].items()
        },
        "same_two_field_profile": result["same_two_field_profile"],
        "innocence_rank": result["innocence_rank"],
        "relative_culpability": result["relative_culpability"],
        "real_world_application": result["real_world_application"],
        "limits": result["limits"],
    }, indent=2, sort_keys=True))
