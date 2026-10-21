"""FRAME: diagnostic evidence protocol for one authority-to-conduct claim.

Recorded within-background contrasts and named rival screens are necessary
questions, not a causal identification method. Every record and review finding
is supplied; neither structural binding nor a locator authenticates it.
"""

from dataclasses import dataclass

from .authority_conduct import AuthorityConductCase, authority_conduct_report
from .formation import Evidence, EvidenceState, _findings, _json_value
from .ground import _name


@dataclass(frozen=True, slots=True)
class CausalObservation:
    """One declared natural observation, not an intervention or causal effect.

    authority_action and outcome are dimensionless event flags. The outcome's
    meaning comes from the dossier. The locator identifies a source but does
    not authenticate it or make differently scoped observations comparable.
    """

    key: str
    background: str
    authority_action: bool
    outcome: bool
    locator: str

    def __post_init__(self) -> None:
        for field in ('key', 'background', 'locator'):
            _name(getattr(self, field), field)
        if type(self.authority_action) is not bool or type(self.outcome) is not bool:
            raise TypeError('authority action and outcome must be Boolean')


@dataclass(frozen=True, slots=True)
class RivalMechanism:
    """Supplied compatibility of one named alternative explanation.

    REFUTED only says this named rival was assessed as incompatible under its
    declared definition. It does not establish that other rivals were found.
    """

    key: str
    definition: str
    compatible: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, 'rival key')
        _name(self.definition, 'rival definition')
        _findings(self, ('compatible',))


REVIEW_FINDINGS = (
    'observation_correspondence', 'background_comparability',
    'background_sufficiency', 'measurement_validity',
    'intervention_applicability', 'causal_standard_applicability',
    'rival_search_coverage',
)


@dataclass(frozen=True, slots=True)
class CausalEvidenceDossier:
    """Bind a descriptive support screen to one exact authority-conduct case.

    The intervention and causal-standard definitions are disclosed proposals,
    not validated operations or moral rules. The review findings require
    independent assessment; even all SUPPORTED findings do not verify cause.
    """

    case: AuthorityConductCase
    background_definition: str
    target_background: str
    outcome_definition: str
    intervention_definition: str
    causal_standard_definition: str
    observations: tuple[CausalObservation, ...] = ()
    rivals: tuple[RivalMechanism, ...] = ()
    observation_correspondence: Evidence = Evidence()
    background_comparability: Evidence = Evidence()
    background_sufficiency: Evidence = Evidence()
    measurement_validity: Evidence = Evidence()
    intervention_applicability: Evidence = Evidence()
    causal_standard_applicability: Evidence = Evidence()
    rival_search_coverage: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.case) is not AuthorityConductCase:
            raise TypeError('dossier requires an exact AuthorityConductCase')
        for field in ('background_definition', 'target_background', 'outcome_definition',
                      'intervention_definition', 'causal_standard_definition'):
            _name(getattr(self, field), field)
        if type(self.observations) is not tuple or any(
            type(row) is not CausalObservation for row in self.observations
        ):
            raise TypeError('observations must be a tuple of CausalObservation values')
        if len({row.key for row in self.observations}) != len(self.observations):
            raise ValueError('duplicate observation key')
        if type(self.rivals) is not tuple or any(
            type(rival) is not RivalMechanism for rival in self.rivals
        ):
            raise TypeError('rivals must be a tuple of RivalMechanism values')
        if len({rival.key for rival in self.rivals}) != len(self.rivals):
            raise ValueError('duplicate rival key')
        _findings(self, REVIEW_FINDINGS)


def causal_evidence_report(
    case: AuthorityConductCase, dossier: CausalEvidenceDossier,
) -> dict[str, object]:
    """Expose support gaps and rival explanations without a causal verdict."""
    if type(case) is not AuthorityConductCase or type(dossier) is not CausalEvidenceDossier:
        raise TypeError('report needs an AuthorityConductCase and CausalEvidenceDossier')
    if dossier.case != case:
        raise ValueError('dossier binds a different authority-conduct case')
    source = authority_conduct_report(case)
    target = [row for row in dossier.observations
              if row.background == dossier.target_background]
    by_action = {
        False: [row.outcome for row in target if not row.authority_action],
        True: [row.outcome for row in target if row.authority_action],
    }
    contrast = (EvidenceState.SUPPORTED if all(by_action.values())
                else EvidenceState.REFUTED)
    compatible = sorted(rival.key for rival in dossier.rivals
                        if rival.compatible.state is EvidenceState.SUPPORTED)
    conflicted = sorted(rival.key for rival in dossier.rivals
                        if rival.compatible.state is EvidenceState.CONFLICTED)
    unresolved = sorted(rival.key for rival in dossier.rivals
                        if rival.compatible.state is EvidenceState.UNKNOWN)
    if compatible:
        rival_screen = 'COMPATIBLE_RIVAL_PRESENT'
    elif conflicted:
        rival_screen = 'CONFLICTED'
    elif unresolved:
        rival_screen = 'UNRESOLVED'
    elif dossier.rivals:
        rival_screen = 'NO_COMPATIBLE_NAMED_RIVAL_IN_SUPPLIED_SET'
    else:
        rival_screen = 'NO_RIVALS_NAMED'
    unmet = [name for name in REVIEW_FINDINGS
             if getattr(dossier, name).state is not EvidenceState.SUPPORTED]
    if source['authority_access_path'] != EvidenceState.SUPPORTED.value:
        unmet.append('authority_access_path')
    if case.joint_path_to_conduct.state is not EvidenceState.SUPPORTED:
        unmet.append('joint_path_to_conduct')
    if case.formative_case.conduct.wrongdoing.state is not EvidenceState.SUPPORTED:
        unmet.append('wrongdoing')
    if contrast is not EvidenceState.SUPPORTED:
        unmet.append('recorded_action_contrast')
    if not dossier.rivals:
        unmet.append('named_rivals')
    unmet.extend(f'compatible_rival:{key}' for key in compatible)
    unmet.extend(f'conflicted_rival:{key}' for key in conflicted)
    unmet.extend(f'unresolved_rival:{key}' for key in unresolved)
    return {
        'classification': 'FRAME', 'authority_conduct_case': source,
        'background_definition': dossier.background_definition,
        'target_background': dossier.target_background,
        'outcome_definition': dossier.outcome_definition,
        'intervention_definition': dossier.intervention_definition,
        'causal_standard_definition': dossier.causal_standard_definition,
        'observations': _json_value(dossier.observations),
        'rivals': _json_value(dossier.rivals),
        'review_findings': {name: _json_value(getattr(dossier, name))
                            for name in REVIEW_FINDINGS},
        'target_action_counts': {str(action).lower(): len(rows)
                                 for action, rows in by_action.items()},
        'descriptive_outcomes_by_action': {str(action).lower(): sorted(set(rows))
                                           for action, rows in by_action.items()},
        'recorded_action_contrast': contrast.value,
        'named_rival_screen': rival_screen,
        'compatible_rivals': compatible, 'conflicted_rivals': conflicted,
        'unresolved_rivals': unresolved, 'unmet_review_gates': unmet,
        'joint_path_supplied': case.joint_path_to_conduct.state.value,
        'negative_intent': source['negative_intent'], 'harm': source['harm'],
        'causal_identification_gate': 'UNKNOWN',
        'real_world_causal_attribution': 'UNKNOWN',
        'culpability': 'UNKNOWN', 'ethical_net_value': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'Counts and outcome sets describe supplied records, not randomized interventions.',
            'Two recorded action values in a declared stratum do not prove comparability.',
            'Natural action contrasts do not identify an access-mediator response or its intervention validity.',
            'Rival compatibility and coverage are supplied assessments, not verified exclusions.',
            'No finite named rival list proves that all alternative mechanisms were considered.',
            'Even all review gates marked SUPPORTED do not authenticate causation or moral judgment.',
        ],
    }
