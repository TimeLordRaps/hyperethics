"""FRAME: exact simultaneous resource constraints for a declared response plan.

Each pool has its own declared unit. Quantities are nonnegative integer counts
of that unit; no cross-pool sum, implicit conversion, replenishment, scheduling,
sharing or moral magnitude is introduced. Empirical applicability is supplied.
"""

from dataclasses import dataclass

from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name
from .response_plan import ResponsePlan, ResponsePlanAssessment, response_plan_report


def _quantity(value: int) -> None:
    if type(value) is not int:
        raise TypeError("resource quantity must be an exact integer count of its declared unit")
    if value < 0:
        raise ValueError("resource quantity must be nonnegative")


@dataclass(frozen=True, slots=True)
class ResourcePool:
    """Available capacity in one declared resource quantum, not a rate."""

    key: str
    unit: str
    capacity: int

    def __post_init__(self) -> None:
        _name(self.key, "resource key")
        _name(self.unit, "resource unit")
        _quantity(self.capacity)


@dataclass(frozen=True, slots=True)
class ResourceDemand:
    """One route's simultaneous exclusive allocation in the referenced pool's unit."""

    proposal_key: str
    resource_key: str
    amount: int

    def __post_init__(self) -> None:
        _name(self.proposal_key, "proposal key")
        _name(self.resource_key, "resource key")
        _quantity(self.amount)


RESOURCE_FINDINGS = ("model_applicability", "quantities_supported", "coverage_complete")


@dataclass(frozen=True, slots=True)
class SimultaneousResourceWitness:
    """Exact plan plus a complete rectangular matrix for the declared pools.

    Explicit zeros distinguish assessed zero demand from a missing matrix cell.
    model_applicability concerns simultaneous additive exclusive allocations and
    correct pool/route correspondence in this exact context. quantities_supported
    concerns exact capacities and demands in their stated units, not bounds or
    estimates. coverage_complete asserts all relevant resource constraints are
    listed, not that non-resource feasibility conditions have been assessed.
    """

    plan: ResponsePlan
    pools: tuple[ResourcePool, ...]
    demands: tuple[ResourceDemand, ...]
    model_applicability: Evidence = Evidence()
    quantities_supported: Evidence = Evidence()
    coverage_complete: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.plan) is not ResponsePlan:
            raise TypeError("witness must bind a ResponsePlan")
        if type(self.pools) is not tuple or any(type(p) is not ResourcePool for p in self.pools):
            raise TypeError("pools must be a tuple of ResourcePool")
        if type(self.demands) is not tuple or any(type(d) is not ResourceDemand for d in self.demands):
            raise TypeError("demands must be a tuple of ResourceDemand")
        keys = [p.key for p in self.pools]
        if not keys or len(keys) != len(set(keys)):
            raise ValueError("resource pools must be nonempty with unique keys")
        expected = {(e.route.proposal.key, key) for e in self.plan.entries for key in keys}
        cells = [(d.proposal_key, d.resource_key) for d in self.demands]
        if len(cells) != len(set(cells)) or set(cells) != expected:
            raise ValueError("demands must contain exactly one cell per proposal and pool")
        _findings(self, RESOURCE_FINDINGS)


def resource_report(plan: ResponsePlan, witness: SimultaneousResourceWitness) -> dict[str, object]:
    """Compute listed constraints and separately gate their evidence interpretation."""
    if type(plan) is not ResponsePlan or type(witness) is not SimultaneousResourceWitness:
        raise TypeError("report requires a ResponsePlan and SimultaneousResourceWitness")
    if plan != witness.plan:
        raise ValueError("resource witness binds a different plan")
    totals = dict.fromkeys((p.key for p in witness.pools), 0)
    for demand in witness.demands:
        totals[demand.resource_key] += demand.amount
    rows = [{"key": p.key, "unit": p.unit, "capacity": p.capacity,
             "demand": totals[p.key], "residual_capacity": p.capacity - totals[p.key],
             "overloaded": totals[p.key] > p.capacity} for p in witness.pools]
    fits = not any(row["overloaded"] for row in rows)
    conflicts = sorted(f for f in RESOURCE_FINDINGS
                       if getattr(witness, f).state is EvidenceState.CONFLICTED)
    if conflicts:
        state = EvidenceState.CONFLICTED
    elif any(getattr(witness, f).state is not EvidenceState.SUPPORTED
             for f in ("model_applicability", "quantities_supported")):
        state = EvidenceState.UNKNOWN
    elif not fits:
        state = EvidenceState.REFUTED
    elif witness.coverage_complete.state is EvidenceState.SUPPORTED:
        state = EvidenceState.SUPPORTED
    else:
        state = EvidenceState.UNKNOWN
    return {
        "classification": "FRAME application; exact integer arithmetic",
        "witness": _json_value(witness), "resources": rows,
        "findings": {f: _json_value(getattr(witness, f)) for f in RESOURCE_FINDINGS},
        "conflicted_findings": conflicts,
        "mathematical_constraints_satisfied": fits,
        "resource_constraints": state.value,
        "overall_feasibility": "UNKNOWN", "authorizes_external_action": False,
        "limitations": [
            "Arithmetic on supplied integers does not authenticate quantities, units or applicability.",
            "Refuted applicability or quantities makes this witness unusable, not the plan impossible.",
            "Known overload suffices without full coverage; no overload needs coverage for support.",
            "Resources cannot offset across pools; rate, scheduling and replenishment models are absent.",
            "Shared harm targets do not merge route resource allocations.",
            "Resource constraints alone establish neither overall feasibility nor ethical priority.",
        ],
    }


def resource_plan_report(
    plan: ResponsePlan, assessment: ResponsePlanAssessment, witness: SimultaneousResourceWitness,
) -> dict[str, object]:
    """Preserve both reports; expose a contradiction rather than overwrite evidence."""
    joint = response_plan_report(plan, assessment)
    resources = resource_report(plan, witness)
    constraint = EvidenceState(resources["resource_constraints"])
    conflict = (assessment.joint_feasibility.state is EvidenceState.SUPPORTED
                and constraint is EvidenceState.REFUTED)
    screen = (EvidenceState.CONFLICTED if conflict else
              _all((EvidenceState(joint["combined_route_screen"]), constraint)))
    return {
        "classification": "FRAME", "plan_report": joint, "resource_report": resources,
        "joint_feasibility_consistency": "CONFLICTED" if conflict else "UNKNOWN",
        "combined_resource_screen": screen.value,
        "selected_plan": None, "authorizes_external_action": False,
        "limitations": [
            "No detected contradiction is not independent proof of agreement.",
            "A supported resource witness never supplies missing joint findings.",
            "A refuted whole-plan feasibility claim can coexist with adequate resources.",
            "The combined screen retains proposed principles and grants no action authority.",
        ],
    }
