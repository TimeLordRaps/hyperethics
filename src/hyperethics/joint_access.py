"""FRAME: finite joint access relations with separately assessed completeness."""

from dataclasses import dataclass

from .access_measurement import AccessMeasurementLink, access_measurement_bounds
from .finite_measure import MeasurementAssessment, ReachabilityChange
from .formation import Evidence, EvidenceState, _findings, _json_value
from .ground import _name


@dataclass(frozen=True, slots=True)
class AccessScenario:
    """One complete before/after assignment over the bound declared domain."""

    before: frozenset[str]
    after: frozenset[str]

    def __post_init__(self) -> None:
        for value in (self.before, self.after):
            if type(value) is not frozenset or any(type(key) is not str for key in value):
                raise TypeError('scenario observations must be frozensets of keys')


@dataclass(frozen=True, slots=True)
class JointAccessRelation:
    """An explicit admissibility table; enumerating rows does not prove completeness.

    Correspondence assesses that the relation describes this exact source link
    and purpose. Coverage assesses that every admissible pair is represented.
    Neither finding follows from finite enumeration or a nonempty table.
    """

    link: AccessMeasurementLink
    definition: str
    scenarios: tuple[AccessScenario, ...]
    correspondence: Evidence = Evidence()
    coverage_complete: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.link) is not AccessMeasurementLink:
            raise TypeError('relation requires an AccessMeasurementLink')
        _name(self.definition, 'relation definition')
        _findings(self, ('correspondence', 'coverage_complete'))
        if type(self.scenarios) is not tuple or any(type(row) is not AccessScenario for row in self.scenarios):
            raise TypeError('scenarios must be a tuple of AccessScenario')
        if len(set(self.scenarios)) != len(self.scenarios):
            raise ValueError('duplicate scenario')
        for row in self.scenarios:
            self.link.change.measure.mass(row.before)
            self.link.change.measure.mass(row.after)


def joint_access_report(change: ReachabilityChange, assessment: MeasurementAssessment,
                        relation: JointAccessRelation, *, max_rows: int = 4096,
                        max_alternatives: int = 4096, max_cells: int = 65536) -> dict[str, object]:
    """Enumerate the supplied table, never an implicit Cartesian rectangle.

    Preflight bounds rows, alternatives and twice their product before report
    serialization. It does not bound input construction, equality comparison,
    source history, string lengths or rational bit sizes. All masses use the
    change's declared unit; row indices are dimensionless zero-based positions.
    """
    if type(relation) is not JointAccessRelation:
        raise TypeError('relation must be a JointAccessRelation')
    limits = {'rows': max_rows, 'alternatives': max_alternatives, 'cells': max_cells}
    if any(type(value) is not int or value < 0 for value in limits.values()):
        raise ValueError('limits must be nonnegative integers')
    if type(change) is not ReachabilityChange or type(assessment) is not MeasurementAssessment:
        raise TypeError('report requires a ReachabilityChange and MeasurementAssessment')
    if change != assessment.change or change != relation.link.change:
        raise ValueError('relation or assessment binds a different change')
    counts = {'rows': len(relation.scenarios), 'alternatives': len(change.measure.alternatives)}
    counts['cells'] = 2 * counts['rows'] * counts['alternatives']
    exceeded = [name + '_limit' for name, count in counts.items() if count > limits[name]]
    if exceeded:
        return {
            'classification': 'FRAME', 'computation_status': 'NOT_EVALUATED_LIMIT',
            'assessment_status': 'UNKNOWN', 'binding_checked': True,
            'option_assessment_status': 'UNKNOWN',
            'source_report': None, 'relation': {'scenarios': None},
            'counts': counts, 'limits': limits, 'max_rows': max_rows,
            'compatible_rows': None, 'listed_outcomes': None, 'assessed_outcomes': None,
            'listed_bounds': None, 'assessed_bounds': None, 'blocked_by': exceeded,
            'listed_option_existence': None, 'assessed_option_existence': None,
            'option_blocked_by': list(exceeded),
            'authorizes_external_action': False,
            'limitations': [
                'Input binding checked; evidence and outcomes not evaluated.',
                'Raw relation omitted without traversal; caller must retain the supplied input.',
                'No serialized identity digest or bounded cost for construction/equality/history is claimed.',
            ],
        }
    source = access_measurement_bounds(change, assessment, relation.link)
    blocked = list(source['blocked_by'])
    for name in ('correspondence', 'coverage_complete'):
        if getattr(relation, name).state is not EvidenceState.SUPPORTED:
            blocked.append('relation_' + name)
    option_conflict = (any(value == 'CONFLICTED' for key, value in source['gates'].items()
                          if key != 'mass_interpretation')
                or source['source_report']['derived_reachability'] == 'CONFLICTED'
                or source['source_report']['source_measurement']['findings']['reachability_supported']['state'] == 'CONFLICTED'
                or assessment.reachability_supported.state is EvidenceState.CONFLICTED
                or relation.correspondence.state is EvidenceState.CONFLICTED
                or relation.coverage_complete.state is EvidenceState.CONFLICTED)
    conflict = option_conflict or assessment.mass_interpretation.state is EvidenceState.CONFLICTED
    result = {
        'classification': 'FRAME', 'source_report': source,
        'binding_checked': True, 'counts': counts, 'limits': limits,
        'relation': {'definition': relation.definition,
                     'correspondence': _json_value(relation.correspondence),
                     'coverage_complete': _json_value(relation.coverage_complete),
                     'scenarios': [{'before': sorted(row.before), 'after': sorted(row.after)}
                                   for row in relation.scenarios]},
        'unit': change.measure.unit, 'max_rows': max_rows,
        'computation_status': 'NOT_EVALUATED_LIMIT',
        'assessment_status': 'CONFLICTED' if conflict else 'UNKNOWN',
        'option_assessment_status': 'CONFLICTED' if option_conflict else 'UNKNOWN',
        'compatible_rows': None, 'listed_outcomes': None, 'assessed_outcomes': None,
        'listed_bounds': None, 'assessed_bounds': None, 'blocked_by': blocked,
        'listed_option_existence': None, 'assessed_option_existence': None,
        'option_blocked_by': [reason for reason in blocked if reason != 'mass_interpretation'],
        'authorizes_external_action': False,
        'limitations': [
            'Rows are declared admissible assignments, not authenticated observations.',
            'Coverage and correspondence are independent findings, not consequences of enumeration.',
            'Empty compatible rows establish no numerical zero and no universal real-world impossibility.',
            'Outcome pairs preserve joint possibilities; marginal endpoints need not co-occur.',
            'Option existence quantifies over compatible rows, independently of numeric mass interpretation.',
            'Observation-level option existence does not establish applicability to a particular act.',
            'No probability, ethical net value, causal attribution or action authority is inferred.',
        ],
    }
    if source['listed_bounds'] is None:
        result.update(computation_status='CONFLICTED_ACCESS', assessment_status='CONFLICTED',
                      option_assessment_status='CONFLICTED')
        return result
    observations = source['source_report']
    states = [observations[side + '_observation']['candidate_states'] for side in ('before', 'after')]
    indices = []
    outcomes = set()
    for i, row in enumerate(relation.scenarios):
        if not all(all((state != 'SUPPORTED' or key in subset) and
                       (state != 'REFUTED' or key not in subset) for key, state in axis.items())
                   for subset, axis in zip((row.before, row.after), states)):
            continue
        indices.append(i)
        outcomes.add((change.measure.mass(row.after - row.before),
                      change.measure.mass(row.before - row.after)))
    result['compatible_rows'] = indices
    result['listed_outcomes'] = [[str(gain), str(loss)] for gain, loss in sorted(outcomes)]
    if not outcomes:
        result['computation_status'] = 'EMPTY_COMPATIBLE_RELATION'
        result['assessment_status'] = 'CONFLICTED' if conflict or not blocked else 'UNKNOWN'
        result['option_assessment_status'] = ('CONFLICTED' if option_conflict or not result['option_blocked_by']
                                               else 'UNKNOWN')
        blocked.append('empty_compatible_relation')
        result['option_blocked_by'].append('empty_compatible_relation')
        return result
    existence = {}
    for side in ('before', 'after'):
        present = [bool(getattr(relation.scenarios[i], side)) for i in indices]
        existence[side] = 'SUPPORTED' if all(present) else 'REFUTED' if not any(present) else 'UNKNOWN'
    result['listed_option_existence'] = existence
    if not result['option_blocked_by']:
        result['assessed_option_existence'] = existence
        result['option_assessment_status'] = 'SUPPORTED'
    bounds = {name: [str(min(pair[i] for pair in outcomes)), str(max(pair[i] for pair in outcomes))]
              for i, name in enumerate(('gain', 'loss'))}
    result.update(computation_status='EVALUATED', listed_bounds=bounds)
    if not blocked:
        result.update(assessment_status='SUPPORTED', assessed_bounds=bounds,
                      assessed_outcomes=result['listed_outcomes'])
    return result
