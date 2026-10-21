"""FRAME: integrated formative cases retaining distinct causal assessments.

This composes existing assessments; it adds no causal aggregation, measure,
ethical ranking, or lower-layer axiom. Matching evidence states are not matching
amounts of harm, and recorded differences do not prove different actual lives.
"""

from dataclasses import dataclass

from .access import (
    ConductAccessLink,
    OpportunityFormationLink,
    conduct_access_report,
    opportunity_conduct_report,
)
from .formation import (
    Conduct,
    FormationLink,
    History,
    PositiveFormationLink,
    compare_histories,
    conduct_report,
    opportunity_report,
    positive_conduct_report,
)


@dataclass(frozen=True, slots=True)
class FormativeCase:
    """One exact history and act, with separately nominated candidate causes."""

    history: History
    conduct: Conduct
    chaos_links: tuple[FormationLink, ...] = ()
    opportunity_links: tuple[OpportunityFormationLink, ...] = ()
    positive_links: tuple[PositiveFormationLink, ...] = ()
    conduct_access_links: tuple[ConductAccessLink, ...] = ()

    def __post_init__(self) -> None:
        # Existing validators remain authoritative for their own contracts.
        conduct_report(self.history, self.conduct, self.chaos_links)
        if type(self.opportunity_links) is not tuple or any(
            type(link) is not OpportunityFormationLink for link in self.opportunity_links
        ):
            raise TypeError("opportunity_links must be a tuple of OpportunityFormationLink values")
        seen = []
        for link in self.opportunity_links:
            if link.inventory.history != self.history:
                raise ValueError("opportunity link binds a different history")
            if link in seen:
                raise ValueError("duplicate opportunity path")
            seen.append(link)
            opportunity_conduct_report(link.inventory, self.conduct, link)
        if type(self.positive_links) is not tuple or any(
            type(link) is not PositiveFormationLink for link in self.positive_links
        ):
            raise TypeError("positive_links must be a tuple of PositiveFormationLink values")
        keys = [(link.episode_key, link.source) for link in self.positive_links]
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate positive formation path")
        for link in self.positive_links:
            positive_conduct_report(self.history, self.conduct, link)
        if type(self.conduct_access_links) is not tuple or any(
            type(link) is not ConductAccessLink for link in self.conduct_access_links
        ):
            raise TypeError("conduct_access_links must be a tuple of ConductAccessLink values")
        seen_access = []
        for link in self.conduct_access_links:
            if link.inventory.history != self.history:
                raise ValueError("conduct access binds a different history")
            if link.inventory in seen_access:
                raise ValueError("duplicate conduct access inventory")
            seen_access.append(link.inventory)
            conduct_access_report(link.inventory, self.conduct, link)


def case_report(case: FormativeCase) -> dict[str, object]:
    """Retain all source findings; missing candidate paths do not mean no cause."""
    if type(case) is not FormativeCase:
        raise TypeError("case must be a FormativeCase")
    return {
        "classification": "FRAME",
        "chaos": conduct_report(case.history, case.conduct, case.chaos_links),
        "positive_paths": [positive_conduct_report(case.history, case.conduct, link)
                           for link in sorted(case.positive_links,
                                              key=lambda link: (link.episode_key, link.source))],
        "opportunity_paths": [opportunity_conduct_report(link.inventory, case.conduct, link)
                              for link in case.opportunity_links],
        "conduct_access": [conduct_access_report(link.inventory, case.conduct, link)
                           for link in case.conduct_access_links],
        "opportunity_profiles": [opportunity_report(case.history, episode.key)
                                 for episode in sorted(case.history.episodes,
                                                       key=lambda e: (e.position, e.key))],
        "harm": case.conduct.harm.state.value, "culpability": "UNKNOWN",
        "exclusive_cause": "UNKNOWN", "causal_coverage": "UNKNOWN",
        "net_assessment": "UNKNOWN",
        "limitations": [
            "Paths can overlap; no addition, cancellation, independence or exclusive cause inferred.",
            "Positive experiences remain visible without offsetting deprivation, corruption or harm.",
            "Candidate path lists are not exhaustive causal explanations.",
        ],
    }


def compare_cases(left: FormativeCase, right: FormativeCase) -> dict[str, object]:
    """A paired evidence display, not a ranking of persons or responsibility."""
    left_report, right_report = case_report(left), case_report(right)
    return {
        "classification": "FRAME", "left": left_report, "right": right_report,
        "histories": compare_histories(left.history, right.history),
        "equal_harm": "UNKNOWN", "relative_culpability": "UNKNOWN", "net_order": "UNKNOWN",
        "comparison_limit": (
            "Matching harm states do not establish equal harm; differing recorded histories "
            "do not by themselves establish relative causal burden or culpability."
        ),
    }
