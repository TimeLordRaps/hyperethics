"""FRAME: one bounded factual or direct encounter in a formative history.

This records a specified claim and condition without treating knowledge as
direct exposure, corruption, sufficient information, consent or moral value.
The native Layer 4 information carrier is unstructured and not time-indexed.
All episode and encounter findings remain supplied, unauthenticated evidence.
"""

from dataclasses import dataclass

from .formation import (
    Evidence,
    History,
    _all,
    _findings,
    _json_value,
    history_report,
)
from .ground import _name

ENCOUNTER_FINDINGS = (
    "claim_accuracy", "claim_received", "claim_understood", "provision_relevance",
    "direct_condition_experienced", "choice_to_encounter", "meaningful_refusal",
    "revisit_available", "authority_withholding",
)


@dataclass(frozen=True, slots=True)
class WorldContactCase:
    """Exact history episode and Layer 4 provision/information coordinate.

    The named claim and condition are separate candidates; neither implies
    the other occurred. Native information membership is model-relative and
    has no episode chronology. Choice, refusal, revisability and withholding
    are independent findings, not a computed verdict of voluntariness.
    """

    history: History
    episode_key: str
    provision: str
    information_state: str
    claim_definition: str
    condition_definition: str
    claim_accuracy: Evidence = Evidence()
    claim_received: Evidence = Evidence()
    claim_understood: Evidence = Evidence()
    provision_relevance: Evidence = Evidence()
    direct_condition_experienced: Evidence = Evidence()
    choice_to_encounter: Evidence = Evidence()
    meaningful_refusal: Evidence = Evidence()
    revisit_available: Evidence = Evidence()
    authority_withholding: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("world contact requires an exact History")
        for name in ("episode_key", "provision", "information_state",
                     "claim_definition", "condition_definition"):
            _name(getattr(self, name), name)
        if self.episode_key not in {episode.key for episode in self.history.episodes}:
            raise ValueError("world contact names an unknown episode")
        if self.provision not in self.history.base.provisions:
            raise ValueError("world contact names an unknown provision")
        if self.information_state not in self.history.base.informations:
            raise ValueError("world contact names an unknown information state")
        _findings(self, ENCOUNTER_FINDINGS)


def world_contact_report(case: WorldContactCase) -> dict[str, object]:
    """Keep specified contact, direct experience and L4 records separate."""
    if type(case) is not WorldContactCase:
        raise TypeError("report requires a WorldContactCase")
    history = history_report(case.history)
    episode = next(e for e in case.history.episodes if e.key == case.episode_key)
    information_contact = _all((case.claim_accuracy.state, case.claim_received.state,
                                case.claim_understood.state))
    relevant_contact = _all((information_contact, case.provision_relevance.state))
    model = case.history.base
    return {
        "classification": "FRAME", "history": history,
        "episode_key": case.episode_key, "episode": _json_value(episode),
        "provision": case.provision, "information_state": case.information_state,
        "claim_definition": case.claim_definition,
        "condition_definition": case.condition_definition,
        "encounter_findings": {name: _json_value(getattr(case, name))
                               for name in ENCOUNTER_FINDINGS},
        "accurate_information_contact": information_contact.value,
        "decision_relevant_information_contact": relevant_contact.value,
        "direct_condition_contact": case.direct_condition_experienced.state.value,
        "episode_chaos": episode.chaos.state.value,
        "episode_authority_contribution": episode.authority_contribution.state.value,
        "bounded_innocence": history["innocence"],
        "encounter_agency": {
            name: _json_value(getattr(case, name)) for name in (
                "choice_to_encounter", "meaningful_refusal", "revisit_available",
                "authority_withholding",
            )
        },
        "model_informed_recorded": (
            "RECORDED" if (case.history.subject, case.provision, case.information_state)
            in model.informed else "NOT_RECORDED"
        ),
        "model_sufficient_recorded": (
            "RECORDED" if (case.history.subject, case.provision)
            in model.sufficient else "NOT_RECORDED"
        ),
        "normative_information_sufficiency": "UNKNOWN",
        "actual_consent": "UNKNOWN", "ethical_net": "UNKNOWN",
        "limitations": [
            "The claim and condition definitions are scoped declarations, not verified world facts.",
            "A recorded native information relation is not dated contact or an adequacy criterion.",
            "Choice, refusal, revisability and withholding are separate supplied findings.",
            "Factual contact does not require direct exposure to the condition or episode chaos.",
            "An episode's chaos finding does not establish the named authority's contribution.",
            "Direct contact alone does not establish corruption, consent or ethical net.",
        ],
    }
