"""FRAME: set-inclusion comparisons of matched opportunity alternatives.

Reuses the formation-order completion algorithm, with opportunity-native output
labels. No opportunity is represented as corruption and no utility is assigned.
"""

from dataclasses import dataclass

from .access import AccessInventory, DomainMembership, inventory_report
from .formation import Evidence, EvidenceState, _all, _json_value
from .formation_order import AxisOrder, Order, _compare_axis, _same_coordinate

RELATIONS = {
    Order.LESS_AFFECTED: "LEFT_STRICT_SUBSET",
    Order.MORE_AFFECTED: "RIGHT_STRICT_SUBSET",
    Order.EQUAL: "EQUAL", Order.INCOMPARABLE: "INCOMPARABLE",
    Order.UNKNOWN: "UNKNOWN", Order.CONFLICTED: "CONFLICTED",
    Order.NOT_COMPARABLE: "NOT_COMPARABLE",
}


@dataclass(frozen=True, slots=True)
class OpportunityComparison:
    """Exact matched domain meanings with a separately supplied comparison basis.

    Left/right need not denote temporal order; no causal effect follows. Missing
    alternatives must be represented explicitly, never silently treated absent.
    """

    left: AccessInventory
    right: AccessInventory
    basis: Evidence
    left_memberships: tuple[DomainMembership, ...] | None = None
    right_memberships: tuple[DomainMembership, ...] | None = None

    def __post_init__(self) -> None:
        if type(self.left) is not AccessInventory or type(self.right) is not AccessInventory:
            raise TypeError("left and right must be AccessInventory values")
        if type(self.basis) is not Evidence:
            raise TypeError("basis must be Evidence")
        if self.left.definition != self.right.definition:
            raise ValueError("comparison requires matching domain definitions")
        def meanings(inventory):
            return {c.alternative: c.definition for c in inventory.candidates}
        if meanings(self.left) != meanings(self.right):
            raise ValueError("comparison requires identical alternative meanings and keys")
        inventory_report(self.left, memberships=self.left_memberships)
        inventory_report(self.right, memberships=self.right_memberships)


def _axis(report: dict[str, object], field: str):
    membership = {m["alternative"]: EvidenceState(m["finding"]["state"])
                  for m in report["memberships"]}
    return tuple((candidate["witness"]["alternative"], Evidence(
        _all((membership.get(candidate["witness"]["alternative"], EvidenceState.SUPPORTED),
              EvidenceState(candidate[field]))), ("computed:membership-and-feasibility",)))
                 for candidate in report["candidates"])


def opportunity_comparison_report(comparison: OpportunityComparison) -> dict[str, object]:
    """Compare listed sets and separately gate claims about the whole domain."""
    if type(comparison) is not OpportunityComparison:
        raise TypeError("comparison must be an OpportunityComparison")
    left = inventory_report(comparison.left, memberships=comparison.left_memberships)
    right = inventory_report(comparison.right, memberships=comparison.right_memberships)
    same_coordinate = (comparison.left.history == comparison.right.history
                       and comparison.left.episode_key == comparison.right.episode_key)
    algorithm = _same_coordinate if same_coordinate else _compare_axis
    gate = {EvidenceState.UNKNOWN: Order.UNKNOWN, EvidenceState.REFUTED: Order.NOT_COMPARABLE,
            EvidenceState.CONFLICTED: Order.CONFLICTED}
    coverage = (comparison.left.coverage_complete.state, comparison.right.coverage_complete.state)
    result = {"classification": "FRAME", "left": left, "right": right,
              "basis": _json_value(comparison.basis), "net_value": "UNKNOWN",
              "causal_explanation": "UNKNOWN"}
    for axis, field in (("practical", "practical_access"),
                        ("free_informed", "free_informed_option")):
        order = (AxisOrder(gate[comparison.basis.state]) if comparison.basis.state in gate
                 else algorithm(_axis(left, field), _axis(right, field)))
        relation = RELATIONS[order.order]
        if comparison.basis.state is not EvidenceState.SUPPORTED:
            domain = relation
        elif EvidenceState.CONFLICTED in coverage:
            domain = "CONFLICTED"
        elif any(state is not EvidenceState.SUPPORTED for state in coverage):
            domain = "UNKNOWN"
        else:
            domain = relation
        result[f"listed_{axis}_relation"] = relation
        result[f"possible_listed_{axis}_relations"] = [RELATIONS[o] for o in order.possible]
        result[f"domain_{axis}_relation"] = domain
    result["limitations"] = [
        "Matched meanings and comparison basis are declared, not independently verified.",
        "Whole-domain relations require supported coverage on both sides.",
        "Inclusion is not cardinal utility, moral rank, causal restriction or magnitude.",
        "Different coordinates use independent unknown completions; dependencies are not inferred.",
    ]
    return result
