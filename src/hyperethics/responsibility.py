"""FRAME: an exact-act evidence profile, not a rule assigning blame.

L4 norm-responsible concerns an authority/system relation whose content remains
open. op-responsibility is a distinct operation. Neither is defined by this
application's awareness/control conjunction, nor does it confer standing.
"""

from dataclasses import dataclass

from .finite_measure import MeasurementAssessment
from .formation import (
    Conduct,
    Evidence,
    EvidenceState,
    History,
    _all,
    _findings,
    _json_value,
    conduct_report,
)
from .formative_case import FormativeCase, case_report
from .ground import _name
from .joint_conduct import JointConductLink, joint_conduct_report


@dataclass(frozen=True, slots=True)
class ConductAgency:
    """Supplied act-specific findings, without physical units or moral scores.

    consequence names the precise consequence or risk being assessed.
    awareness concerns the actor's awareness of that consequence at the act,
    not an observer's hindsight or whether the consequence actually occurred.
    behavioral_control concerns capacity to intentionally execute or withhold
    the act in this context; it does not establish freedom from coercion.
    Neither property is inferred from an accessible or informed alternative.
    """

    history: History
    conduct: Conduct
    consequence: str
    awareness: Evidence = Evidence()
    behavioral_control: Evidence = Evidence()

    def __post_init__(self) -> None:
        conduct_report(self.history, self.conduct, ())
        _name(self.consequence, "consequence")
        _findings(self, ("awareness", "behavioral_control"))


@dataclass(frozen=True, slots=True)
class ResponsibilityProfile:
    """Join existing formative evidence and separately supplied act agency."""

    case: FormativeCase
    agency: ConductAgency

    def __post_init__(self) -> None:
        if type(self.case) is not FormativeCase or type(self.agency) is not ConductAgency:
            raise TypeError("profile must bind a FormativeCase and ConductAgency")
        if (self.agency.history != self.case.history
                or self.agency.conduct != self.case.conduct):
            raise ValueError("agency binds a different history or conduct")


def responsibility_report(profile: ResponsibilityProfile) -> dict[str, object]:
    """Keep descriptive conjunction, causal paths and normative conclusions apart."""
    if type(profile) is not ResponsibilityProfile:
        raise TypeError("profile must be a ResponsibilityProfile")
    agency = profile.agency
    conjunction = _all((agency.awareness.state, agency.behavioral_control.state))
    return {
        "classification": "FRAME", "case": case_report(profile.case),
        "agency": _json_value(agency), "aware_controlled_conduct": conjunction.value,
        "alternatives_exhaustively_assessed": "UNKNOWN",
        "culpability": "UNKNOWN", "exculpation": "UNKNOWN",
        "l4_responsibility_from_profile": "UNKNOWN", "l4_standing_from_profile": "UNKNOWN",
        "limitations": [
            "Awareness/control conjunction is descriptive, not sufficient or necessary culpability criteria.",
            "Unawareness alone does not establish an excuse, negligence or an obligation to know.",
            "Behavioral control is not freedom from coercion; act-access reports retain refusal findings.",
            "Formation and agency can coexist; neither offsets harm nor erases the other.",
            "Access inventories cover declared domains, not necessarily every relevant alternative.",
            "No bridge to L4 norm-responsible, op-responsibility or authority standing is supplied.",
            "Evidence locators and exact bindings do not authenticate observations or causal claims.",
        ],
    }


def responsibility_joint_access_report(
    profile: ResponsibilityProfile, measurement: MeasurementAssessment, access_link: JointConductLink,
    *, max_rows: int = 4096, max_alternatives: int = 4096, max_cells: int = 65536,
) -> dict[str, object]:
    """FRAME: retain the profile and exact-act access as separate evidence.

    Domain coverage in an access report is not completeness over every relevant
    alternative for responsibility. This join adopts no new normative rule.
    """
    if type(profile) is not ResponsibilityProfile or type(access_link) is not JointConductLink:
        raise TypeError('join requires a ResponsibilityProfile and JointConductLink')
    change = access_link.relation.link.change
    if change.history != profile.case.history or access_link.conduct != profile.case.conduct:
        raise ValueError('joint access binds a different history or conduct')
    access = joint_conduct_report(change, measurement, access_link.relation,
                                   profile.case.conduct, access_link, max_rows=max_rows,
                                   max_alternatives=max_alternatives, max_cells=max_cells)
    return {
        'classification': 'FRAME', 'responsibility': responsibility_report(profile),
        'joint_act_access': access, 'alternatives_exhaustively_assessed': 'UNKNOWN',
        'culpability': 'UNKNOWN', 'exculpation': 'UNKNOWN', 'authorizes_external_action': False,
        'limitations': [
            'Access does not supply consequence awareness, behavioral control or freedom from coercion.',
            'Exact bindings do not authenticate the supplied evidence.',
            'Declared-domain coverage does not establish every responsibility-relevant alternative.',
            'The original profile is retained; no harm cancellation or normative route is added.',
        ],
    }


@dataclass(frozen=True, slots=True)
class ResponsibilityProposal:
    """FRAME: one named response to one named harm concerning a declared party.

    party is an explicit referent, not inferred to be the profile's actor or an
    authority. Identity and its connection to the profile need assessed evidence.
    harm_definition names the harm targeted by this proposal; the profile's
    aggregate harm finding does not automatically establish its occurrence.
    """

    profile: ResponsibilityProfile
    key: str
    kind: str
    party: str
    harm_definition: str
    description: str

    def __post_init__(self) -> None:
        if type(self.profile) is not ResponsibilityProfile:
            raise TypeError("profile must be a ResponsibilityProfile")
        for field in ("key", "party", "harm_definition", "description"):
            _name(getattr(self, field), field)
        if self.kind not in ("answerability", "repair"):
            raise ValueError("kind must be answerability or repair")


ROUTE_FINDINGS = (
    "normative_applicability", "harm_occurrence", "harm_contribution",
    "participation_capacity", "feasibility", "authorization", "proportionality",
)


@dataclass(frozen=True, slots=True)
class RouteAssessment:
    """Findings bind the entire proposal, including profile and named party.

    harm_contribution concerns this party and this specific harm, not merely
    shaping another actor. participation_capacity includes the proposed safe,
    proportionate accounting process. Repair findings concern this exact route.
    normative_applicability asserts the proposed principle applies in this scope;
    it neither establishes universal normative truth nor grants tool authority.
    """

    proposal: ResponsibilityProposal
    normative_applicability: Evidence = Evidence()
    harm_occurrence: Evidence = Evidence()
    harm_contribution: Evidence = Evidence()
    participation_capacity: Evidence = Evidence()
    feasibility: Evidence = Evidence()
    authorization: Evidence = Evidence()
    proportionality: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.proposal) is not ResponsibilityProposal:
            raise TypeError("proposal must be a ResponsibilityProposal")
        _findings(self, ROUTE_FINDINGS)


def responsibility_route_report(
    proposal: ResponsibilityProposal, assessment: RouteAssessment,
) -> dict[str, object]:
    """Evaluate one sufficient proposed route; failure is not absence of all duty."""
    if type(assessment) is not RouteAssessment:
        raise TypeError("assessment must be a RouteAssessment")
    if proposal != assessment.proposal:
        raise ValueError("findings bind a different proposal")
    required = ("harm_occurrence", "harm_contribution") + (
        ("participation_capacity",) if proposal.kind == "answerability"
        else ("feasibility", "authorization", "proportionality"))
    factual = _all(tuple(getattr(assessment, field).state for field in required))
    gate = assessment.normative_applicability.state
    conditional = {
        EvidenceState.SUPPORTED: factual.value,
        EvidenceState.REFUTED: "NOT_APPLICABLE",
        EvidenceState.UNKNOWN: "UNKNOWN",
        EvidenceState.CONFLICTED: "CONFLICTED",
    }[gate]
    return {
        "classification": "FRAME", "principle_status": "PROPOSED",
        "principle": "responsibility-principles/checkpoint-32",
        "proposal": _json_value(proposal), "profile": responsibility_report(proposal.profile),
        "findings": {field: _json_value(getattr(assessment, field)) for field in ROUTE_FINDINGS},
        "required_findings": list(required),
        "conflicted_findings": sorted(field for field in ROUTE_FINDINGS
                                      if getattr(assessment, field).state is EvidenceState.CONFLICTED),
        "factual_prerequisites": factual.value, "conditional_route": conditional,
        "authorizes_external_action": False,
        "culpability": "UNKNOWN", "standing": "UNKNOWN", "all_responsibility_absent": "UNKNOWN",
        "limitations": [
            "A supported route is a conditional proposed reason, not an adopted duty or verdict.",
            "A failed sufficient route does not refute other grounds for responsibility or repair.",
            "Named-harm occurrence and this party's contribution require their own findings.",
            "Formative contribution, malice, comfort and agency do not supply harm contribution.",
            "Authorization evidence describes the proposal; this report grants no external-action authority.",
            "Raw conflicts remain visible even when another required premise refutes the conjunction.",
        ],
    }
