"""FRAME: source-bound controlled access-mediator comparison for one act.

The paired observations and all validity findings are supplied. A conditional
response to a controlled mediator setting is not a natural indirect effect,
actual causal attribution, moral permission, culpability or ethical net.
Boolean event settings have no physical unit or moral magnitude.
"""

from dataclasses import dataclass

from .authority_conduct import AuthorityConductCase
from .causal_protocol import CausalEvidenceDossier, causal_evidence_report
from .formation import Evidence, EvidenceState, _findings, _json_value
from .ground import _name

VALIDITY_FINDINGS = (
    "operation_interpretation", "mediator_correspondence",
    "background_stability", "intervention_feasibility",
    "intervention_fidelity", "exclusion", "outcome_measurement",
    "pair_dossier_outcome_correspondence", "dossier_act_outcome_correspondence",
    "causal_standard_applicability",
)


@dataclass(frozen=True, slots=True)
class ControlledMediatorObservation:
    """One supplied outcome under a declared access-loss intervention.

    authority_action=True declares the exact case operation present. A locator
    identifies a source but cannot authenticate it or prove an intervention.
    """

    key: str
    background: str
    operation: str
    authority_action: bool
    access_lost: bool
    outcome: bool
    locator: str

    def __post_init__(self) -> None:
        for field in ("key", "background", "operation", "locator"):
            _name(getattr(self, field), field)
        if any(type(getattr(self, field)) is not bool for field in (
            "authority_action", "access_lost", "outcome",
        )):
            raise TypeError("action, access and outcome settings must be Boolean")


@dataclass(frozen=True, slots=True)
class ControlledMediatorAssessment:
    """Bind two mediator settings to one exact authority-conduct dossier.

    All ten validity findings are independent supplied premises. The two
    outcome-correspondence findings separately assess whether the observed
    event has the dossier's stated meaning and whether that meaning is the
    exact case act's wrongdoing. Measurement validity alone supplies neither.
    Exclusion
    concerns direct effects of the access intervention outside the named
    mediator; a competing natural route is reported separately and may mask
    one intervention response. Neither source list is authenticated here.
    """

    dossier: CausalEvidenceDossier
    intervention_definition: str
    mediator_definition: str
    axis: str
    domain: str
    restored: ControlledMediatorObservation
    unrestored: ControlledMediatorObservation
    observation_outcome_definition: str
    operation_interpretation: Evidence = Evidence()
    mediator_correspondence: Evidence = Evidence()
    background_stability: Evidence = Evidence()
    intervention_feasibility: Evidence = Evidence()
    intervention_fidelity: Evidence = Evidence()
    exclusion: Evidence = Evidence()
    outcome_measurement: Evidence = Evidence()
    pair_dossier_outcome_correspondence: Evidence = Evidence()
    dossier_act_outcome_correspondence: Evidence = Evidence()
    causal_standard_applicability: Evidence = Evidence()
    competing_route_assessment: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.dossier) is not CausalEvidenceDossier:
            raise TypeError("assessment needs an exact CausalEvidenceDossier")
        for field in ("intervention_definition", "mediator_definition", "domain",
                      "observation_outcome_definition"):
            _name(getattr(self, field), field)
        case = self.dossier.case
        if self.axis != case.authority_link.contexts.pair.axis:
            raise ValueError("mediator axis must match the exact authority access case")
        if self.domain != case.authority_link.contexts.before.inventory.definition:
            raise ValueError("mediator domain must match the exact authority access case")
        if (type(self.restored) is not ControlledMediatorObservation
                or type(self.unrestored) is not ControlledMediatorObservation):
            raise TypeError("assessment needs two ControlledMediatorObservation values")
        if self.restored.key == self.unrestored.key:
            raise ValueError("mediator observations require distinct keys")
        expected_background = self.dossier.target_background
        expected_operation = self.dossier.case.change.operation
        for observation in (self.restored, self.unrestored):
            if observation.background != expected_background:
                raise ValueError("mediator observation binds a different background")
            if observation.operation != expected_operation:
                raise ValueError("mediator observation binds a different operation")
            if observation.authority_action is not True:
                raise ValueError("mediator observation must hold the authority action present")
        if self.restored.access_lost is not False or self.unrestored.access_lost is not True:
            raise ValueError("mediator access settings must be restored=False, unrestored=True")
        _findings(self, VALIDITY_FINDINGS + ("competing_route_assessment",))


def controlled_mediator_report(
    case: AuthorityConductCase, assessment: ControlledMediatorAssessment,
) -> dict[str, object]:
    """Report a conditional controlled response without causal promotion."""
    if (type(case) is not AuthorityConductCase
            or type(assessment) is not ControlledMediatorAssessment):
        raise TypeError("report needs an AuthorityConductCase and ControlledMediatorAssessment")
    if assessment.dossier.case != case:
        raise ValueError("assessment binds a different authority-conduct case")
    source = causal_evidence_report(case, assessment.dossier)
    restored = assessment.restored.outcome
    unrestored = assessment.unrestored.outcome
    if restored and unrestored:
        raw = "EQUAL_TRUE"
    elif not restored and not unrestored:
        raw = "EQUAL_FALSE"
    elif unrestored:
        raw = "UNRESTORED_ONLY"
    else:
        raw = "RESTORED_ONLY"
    states = {name: getattr(assessment, name).state for name in VALIDITY_FINDINGS}
    if EvidenceState.CONFLICTED in states.values():
        conditional = "CONFLICTED"
    elif EvidenceState.REFUTED in states.values():
        conditional = "NOT_COMPARABLE"
    elif any(state is not EvidenceState.SUPPORTED for state in states.values()):
        conditional = "UNKNOWN"
    else:
        conditional = "NOT_DETECTED" if restored == unrestored else "PRESENT"
    return {
        "classification": "FRAME", "source_dossier": source,
        "intervention_definition": assessment.intervention_definition,
        "mediator_definition": assessment.mediator_definition,
        "observation_outcome_definition": assessment.observation_outcome_definition,
        "axis": assessment.axis, "domain": assessment.domain,
        "restored": _json_value(assessment.restored),
        "unrestored": _json_value(assessment.unrestored),
        "validity_findings": {name: _json_value(getattr(assessment, name))
                              for name in VALIDITY_FINDINGS},
        "competing_route_assessment": _json_value(assessment.competing_route_assessment),
        "unmet_gates": [name for name, state in states.items()
                        if state is not EvidenceState.SUPPORTED],
        "raw_pair_relation": raw,
        "conditional_controlled_access_response": conditional,
        "access_mediation_absent": "UNKNOWN",
        "natural_indirect_effect": "UNKNOWN",
        "actual_causal_attribution": "UNKNOWN",
        "harm": source["harm"],
        "relative_culpability": "UNKNOWN", "ethical_net": "UNKNOWN",
        "authorizes_external_action": False,
        "limitations": [
            "The pair and validity findings are supplied, not authenticated or experimentally verified.",
            "Measurement validity does not establish pair-to-dossier or dossier-to-act outcome identity.",
            "PRESENT concerns only this fixed-action, fixed-background controlled comparison.",
            "NOT_DETECTED cannot rule out a mediator effect masked by another route.",
            "A controlled response does not identify a natural indirect effect or actual cause.",
            "No intervention on a person is authorized by this receipt.",
            "Harm remains visible; blame and ethical net require separate premises.",
        ],
    }
