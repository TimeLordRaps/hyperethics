"""FRAME: shielding interventions without conflating purpose and effects.

Snapshot ordering is reused. Opportunity restriction remains a separately
supplied finding, not a magnitude inferred from exposure or corruption.
"""

from dataclasses import dataclass

from .formation import Evidence, EvidenceState, _all, _findings, _json_value, _position
from .formation_order import Comparison, Order, compare_snapshots, trajectory_report
from .ground import _name
from .opportunity_order import OpportunityComparison, opportunity_comparison_report


@dataclass(frozen=True, slots=True)
class ShieldingIntervention:
    """A named intervention strictly between two observations of one history.

    Position is a declared dimensionless ordinal, not elapsed time. Each
    contribution finding concerns this exact intervention and comparison.
    Protective intent is descriptive, not a prerequisite or ethical verdict.
    """

    key: str
    authority: str
    position: int
    comparison: Comparison
    occurred: Evidence = Evidence()
    protective_intent: Evidence = Evidence()
    exposure_contribution: Evidence = Evidence()
    corruption_contribution: Evidence = Evidence()
    opportunity_restricted: Evidence = Evidence()
    restriction_contribution: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, "intervention key")
        _name(self.authority, "authority")
        _position(self.position)
        if type(self.comparison) is not Comparison:
            raise TypeError("comparison must be a Comparison")
        trajectory_report(self.comparison)
        if not self.comparison.left.position < self.position < self.comparison.right.position:
            raise ValueError("intervention must be strictly between the observations")
        if self.authority not in self.comparison.left.history.base.authorities:
            raise ValueError("unknown authority")
        _findings(self, ("occurred", "protective_intent", "exposure_contribution",
                         "corruption_contribution", "opportunity_restricted",
                         "restriction_contribution"))


def _decreased(order: Order) -> EvidenceState:
    # Comparison is before against after: MORE_AFFECTED means a strict decrease.
    if order is Order.MORE_AFFECTED:
        return EvidenceState.SUPPORTED
    if order in (Order.EQUAL, Order.LESS_AFFECTED, Order.INCOMPARABLE):
        return EvidenceState.REFUTED
    if order is Order.CONFLICTED:
        return EvidenceState.CONFLICTED
    return EvidenceState.UNKNOWN


def shielding_report(intervention: ShieldingIntervention) -> dict[str, object]:
    """Conditional effects, with no net benefit or causal prevention inferred."""
    if type(intervention) is not ShieldingIntervention:
        raise TypeError("intervention must be a ShieldingIntervention")
    comparison = compare_snapshots(intervention.comparison)
    trajectory = trajectory_report(intervention.comparison)
    exposure = _decreased(comparison.exposure.order)
    corruption = _decreased(comparison.corruption.order)
    causal_corruption = corruption
    if trajectory["history_consistency"] == "CONFLICTED":
        causal_corruption = EvidenceState.CONFLICTED
    return {
        "classification": "FRAME", "intervention": _json_value(intervention),
        "trajectory": trajectory,
        "exposure_reduced": exposure.value, "corruption_reduced": corruption.value,
        "opportunity_restricted": _json_value(intervention.opportunity_restricted),
        "caused_exposure_reduction": _all((intervention.occurred.state, exposure,
                                          intervention.exposure_contribution.state)).value,
        "caused_corruption_reduction": _all((intervention.occurred.state, causal_corruption,
                                            intervention.corruption_contribution.state)).value,
        "caused_opportunity_restriction": _all((intervention.occurred.state,
                                               intervention.opportunity_restricted.state,
                                               intervention.restriction_contribution.state)).value,
        "prevented_corruption": "UNKNOWN", "net_assessment": "UNKNOWN",
        "limitations": [
            "Reduction means strict subset of affected aspects, not intensity or net magnitude.",
            "Crossing aspect sets can include local restoration without a strict overall reduction.",
            "Uncorrupted endpoints do not prove preservation throughout the interval or prevention.",
            "Opportunity restriction is supplied evidence, not derived from the snapshots.",
            "Purpose, occurrence and each causal contribution remain separate findings.",
        ],
    }


@dataclass(frozen=True, slots=True)
class ShieldingOpportunityLink:
    """Exact coordinate binding plus explicit restriction-meaning correspondence.

    axis selects practical or free_informed options. correspondence asserts
    that strict reduction in that whole domain means the intervention's supplied
    opportunity_restricted proposition. Coordinate agreement alone cannot do so.
    """

    intervention: ShieldingIntervention
    opportunities: OpportunityComparison
    axis: str
    correspondence: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.intervention) is not ShieldingIntervention:
            raise TypeError("intervention must be a ShieldingIntervention")
        if type(self.opportunities) is not OpportunityComparison:
            raise TypeError("opportunities must be an OpportunityComparison")
        if self.axis not in ("practical", "free_informed"):
            raise ValueError("axis must be practical or free_informed")
        _findings(self, ("correspondence",))
        for inventory, snapshot in ((self.opportunities.left, self.intervention.comparison.left),
                                    (self.opportunities.right, self.intervention.comparison.right)):
            if inventory.history != snapshot.history:
                raise ValueError("opportunity and shielding history must match exactly")
            episode = next(e for e in inventory.history.episodes if e.key == inventory.episode_key)
            if episode.position != snapshot.position:
                raise ValueError("opportunity episode position must match shielding snapshot")


def shielding_opportunity_report(link: ShieldingOpportunityLink) -> dict[str, object]:
    """Preserve observed restriction, supplied restriction and causal evidence."""
    if type(link) is not ShieldingOpportunityLink:
        raise TypeError("link must be a ShieldingOpportunityLink")
    shielding = shielding_report(link.intervention)
    opportunities = opportunity_comparison_report(link.opportunities)
    relation = opportunities[f"domain_{link.axis}_relation"]
    restriction = {
        "RIGHT_STRICT_SUBSET": EvidenceState.SUPPORTED,
        "LEFT_STRICT_SUBSET": EvidenceState.REFUTED,
        "EQUAL": EvidenceState.REFUTED, "INCOMPARABLE": EvidenceState.REFUTED,
        "CONFLICTED": EvidenceState.CONFLICTED,
    }.get(relation, EvidenceState.UNKNOWN)
    bridge = link.correspondence.state
    if bridge is not EvidenceState.SUPPORTED:
        restriction = (EvidenceState.CONFLICTED if bridge is EvidenceState.CONFLICTED
                       else EvidenceState.UNKNOWN)
    supplied = link.intervention.opportunity_restricted.state
    if bridge is EvidenceState.REFUTED:
        consistency = "NOT_COMPARABLE"
    elif bridge is EvidenceState.UNKNOWN:
        consistency = "UNKNOWN"
    elif EvidenceState.CONFLICTED in (restriction, supplied):
        consistency = "CONFLICTED"
    elif EvidenceState.UNKNOWN in (restriction, supplied):
        consistency = "UNKNOWN"
    else:
        consistency = "AGREEMENT" if restriction is supplied else "DISAGREEMENT"
    causal_restriction = (EvidenceState.CONFLICTED
                          if consistency in ("DISAGREEMENT", "CONFLICTED") else restriction)
    return {
        "classification": "FRAME", "shielding": shielding, "opportunities": opportunities,
        "axis": link.axis, "correspondence": _json_value(link.correspondence),
        "restriction_from_comparison": restriction.value, "restriction_consistency": consistency,
        "caused_restriction_from_comparison": _all((link.intervention.occurred.state,
            causal_restriction, link.intervention.restriction_contribution.state)).value,
        "net_assessment": "UNKNOWN",
        "limitations": [
            "Restriction here means strict set reduction; crossing sets may still lose options.",
            "Observation and semantic correspondence do not establish causal contribution.",
            "Supplied restriction remains visible; disagreement never silently selects a source.",
        ],
    }
