"""FRAME: conditional composition of proposed responses, without selection.

Plan identity includes the ordered entries, target declarations and context.
Order is an identity convention, not an inferred chronology or priority ranking.
Findings are supplied evidence; this module authenticates no real-world claim.
"""

from dataclasses import dataclass

from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name
from .responsibility import RouteAssessment, responsibility_route_report


@dataclass(frozen=True, slots=True)
class HarmTarget:
    """A declared target identity, with no physical unit or harm magnitude."""

    key: str
    definition: str

    def __post_init__(self) -> None:
        _name(self.key, "harm key")
        _name(self.definition, "harm definition")


@dataclass(frozen=True, slots=True)
class PlanEntry:
    """Bind an individual route to one declared plan target, not a new harm."""

    route: RouteAssessment
    harm_key: str

    def __post_init__(self) -> None:
        if type(self.route) is not RouteAssessment:
            raise TypeError("entry route must be a RouteAssessment")
        _name(self.harm_key, "harm key")


@dataclass(frozen=True, slots=True)
class ResponsePlan:
    """One nonempty candidate; no claim of exhaustive options or unique best plan.

    context declares timing, resources and affected-party scope as applicable.
    It is supplied text, not an executable schedule. Entries and harms use exact
    tuple order for conservative binding; changing either order requires a newly
    bound assessment, even when the author considers the plans equivalent.
    Proposal keys are unique in this plan. Semantic aliases are not detected.
    """

    key: str
    context: str
    harms: tuple[HarmTarget, ...]
    entries: tuple[PlanEntry, ...]

    def __post_init__(self) -> None:
        _name(self.key, "plan key")
        _name(self.context, "plan context")
        if type(self.harms) is not tuple or any(type(h) is not HarmTarget for h in self.harms):
            raise TypeError("harms must be a tuple of HarmTarget")
        if type(self.entries) is not tuple or any(type(e) is not PlanEntry for e in self.entries):
            raise TypeError("entries must be a tuple of PlanEntry")
        if not self.harms or not self.entries:
            raise ValueError("plan must have nonempty harms and entries")
        keys = [h.key for h in self.harms]
        routes = [e.route.proposal.key for e in self.entries]
        if len(set(keys)) != len(keys) or len(set(routes)) != len(routes):
            raise ValueError("duplicate target or proposal key")
        if set(keys) != {e.harm_key for e in self.entries}:
            raise ValueError("every target must be used and every entry target declared")


PLAN_FINDINGS = (
    "context_applicability", "harm_correspondence", "joint_feasibility",
    "joint_permission", "joint_proportionality",
)


@dataclass(frozen=True, slots=True)
class ResponsePlanAssessment:
    """Findings about the entire exact plan, not inferred from individual routes.

    context_applicability: all individual route assessments remain applicable in
    this combined execution context. harm_correspondence: the declared target
    mapping correctly represents the named harms, including proposed identities
    shared across entries. Joint gates concern the whole combined response,
    including affected parties and interaction burdens; pairwise gates do not
    supply them. No finding is an instruction or permission for a tool action.
    """

    plan: ResponsePlan
    context_applicability: Evidence = Evidence()
    harm_correspondence: Evidence = Evidence()
    joint_feasibility: Evidence = Evidence()
    joint_permission: Evidence = Evidence()
    joint_proportionality: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.plan) is not ResponsePlan:
            raise TypeError("assessment must bind a ResponsePlan")
        _findings(self, PLAN_FINDINGS)


def response_plan_report(plan: ResponsePlan, assessment: ResponsePlanAssessment) -> dict[str, object]:
    """Screen one candidate under proposed principles; never choose or authorize.

    NOT_APPLICABLE individual routes refute this all-routes-supported screen only.
    Their original status remains in routes and inapplicable_routes. A negative
    screen is not a contrary moral verdict or the absence of all responsibility.
    """
    if type(plan) is not ResponsePlan or type(assessment) is not ResponsePlanAssessment:
        raise TypeError("report requires a ResponsePlan and ResponsePlanAssessment")
    if assessment.plan != plan:
        raise ValueError("joint findings bind a different plan")
    routes = [responsibility_route_report(e.route.proposal, e.route) for e in plan.entries]
    states = [EvidenceState.REFUTED if r["conditional_route"] == "NOT_APPLICABLE"
              else EvidenceState(r["conditional_route"]) for r in routes]
    joint = [getattr(assessment, field).state for field in PLAN_FINDINGS]
    return {
        "classification": "FRAME", "principle_status": "PROPOSED",
        "plan": _json_value(plan), "routes": routes,
        "findings": {field: _json_value(getattr(assessment, field)) for field in PLAN_FINDINGS},
        "targeted_by": {h.key: [e.route.proposal.key for e in plan.entries if e.harm_key == h.key]
                        for h in plan.harms},
        "inapplicable_routes": [e.route.proposal.key for e, r in zip(plan.entries, routes)
                                if r["conditional_route"] == "NOT_APPLICABLE"],
        "conflicted_joint_findings": sorted(field for field in PLAN_FINDINGS
                                            if getattr(assessment, field).state is EvidenceState.CONFLICTED),
        "joint_prerequisites": _all(tuple(joint)).value,
        "combined_route_screen": _all(tuple(states + joint)).value,
        "selected_plan": None, "authorizes_external_action": False,
        "harm_magnitude": "UNKNOWN", "repair_completed": "UNKNOWN",
        "culpability": "UNKNOWN", "standing": "UNKNOWN", "all_responsibility_absent": "UNKNOWN",
        "limitations": [
            "Supported means this conditional screen passed, not that the plan is best or obligatory.",
            "Failure of this sufficient screen does not refute all responses or responsibilities.",
            "Supplied context and harm correspondence are not authenticated by exact binding.",
            "Target sharing supplies no magnitude, blame allocation, duplication verdict or completed repair.",
            "Joint findings concern this whole plan; individual or pairwise findings cannot substitute.",
            "Renamed semantic aliases are not detected; proposed identities require assessment.",
            "Raw route and joint conflicts remain visible even when a refutation determines the screen.",
        ],
    }
