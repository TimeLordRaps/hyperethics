"""FRAME: applicability of a joint access relation to one exact act."""

from dataclasses import dataclass

from .finite_measure import MeasurementAssessment, ReachabilityChange
from .formation import Conduct, Evidence, EvidenceState, _findings, _json_value
from .joint_access import JointAccessRelation, joint_access_report


@dataclass(frozen=True, slots=True)
class JointConductLink:
    """Coverage is required for both outcomes: existence can depend on every row.

    Conditions applicability includes the relation's dependencies at the act,
    not merely the persistence of individual candidate findings.
    """

    relation: JointAccessRelation
    conduct: Conduct
    observation: str
    decision_correspondence: Evidence = Evidence()
    conditions_applicable: Evidence = Evidence()
    coverage_applicable: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.relation) is not JointAccessRelation or type(self.conduct) is not Conduct:
            raise TypeError('link requires a JointAccessRelation and Conduct')
        if self.observation not in ('before', 'after'):
            raise ValueError('observation must be before or after')
        _findings(self, ('decision_correspondence', 'conditions_applicable', 'coverage_applicable'))
        position = getattr(self.relation.link.change, self.observation + '_position')
        if position > self.conduct.position:
            raise ValueError('selected observation must not be after the conduct')


def joint_conduct_report(change: ReachabilityChange, assessment: MeasurementAssessment,
                         relation: JointAccessRelation, conduct: Conduct, link: JointConductLink,
                         *, max_rows: int = 4096, max_alternatives: int = 4096,
                         max_cells: int = 65536) -> dict[str, object]:
    """Project only the selected axis and observation, retaining the source report."""
    if type(link) is not JointConductLink:
        raise TypeError('link must be a JointConductLink')
    if relation != link.relation or conduct != link.conduct:
        raise ValueError('applicability binds a different relation or conduct')
    source = joint_access_report(change, assessment, relation, max_rows=max_rows,
                                 max_alternatives=max_alternatives, max_cells=max_cells)
    names = ('decision_correspondence', 'conditions_applicable', 'coverage_applicable')
    states = tuple(getattr(link, name).state for name in names)
    status = 'UNKNOWN'
    if EvidenceState.CONFLICTED in states:
        status = 'CONFLICTED'
    elif all(state is EvidenceState.SUPPORTED for state in states):
        options = source['assessed_option_existence']
        if options is not None:
            status = options[link.observation]
        elif source['option_assessment_status'] == 'CONFLICTED':
            status = 'CONFLICTED'
    return {
        'classification': 'FRAME', 'source_report': source,
        'conduct': _json_value(conduct), 'observation': link.observation,
        'axis': relation.link.axis,
        'applicability': {name: _json_value(getattr(link, name)) for name in names},
        'option_at_act': status, 'harm': conduct.harm.state.value,
        'culpability': 'UNKNOWN', 'causal_contribution': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'Relation dependencies, domain and conditions require independent applicability to this act.',
            'Temporal ordering does not prove that access persisted until the act.',
            'Refuted applicability does not prove unavailable options.',
            'The selected axis is preserved; practical access does not establish free informed access.',
            'Option existence neither identifies an option nor proves uptake, guilt or causal contribution.',
        ],
    }
