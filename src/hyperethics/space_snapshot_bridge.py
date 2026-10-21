"""FRAME: conditional comparison of native Space snapshots and finite access.

Both models are checked; their pairing, the operation's contribution and the
space-to-alternative representation are supplied findings. Neither candidate
direction law is selected here. Case consistency is not a native theorem.
"""

import hashlib
import json
from dataclasses import dataclass

from . import consent
from .access import AccessInventory
from .access_measurement import AccessMeasurementLink, access_measurement_report
from .finite_measure import MeasurementAssessment, ReachabilityChange, measurement_report
from .formation import Evidence, EvidenceState, _findings, _json_value
from .ground import _name


@dataclass(frozen=True, slots=True)
class SpaceSnapshotPair:
    """One declared before/after observation with a separate target model.

    The source model, mind, operation, positions, alternative domain and masses
    come from the exact change. The target model's validity does not establish
    that the source operation produced it. Axis is interpretive, not a conversion.
    """

    change: ReachabilityChange
    target_model: consent.ConsentModel
    axis: str

    def __post_init__(self) -> None:
        if type(self.change) is not ReachabilityChange or type(self.target_model) is not consent.ConsentModel:
            raise TypeError('pair requires a ReachabilityChange and ConsentModel')
        if not consent.is_model(self.target_model):
            raise consent.NotAConsentModel('target snapshot fails native model axioms')
        if self.change.history.subject not in self.target_model.base.minds:
            raise ValueError('target snapshot lacks the identified mind')
        if self.change.operation not in self.target_model.operations:
            raise ValueError('target snapshot lacks the identified operation')
        if self.axis not in ('practical', 'free_informed'):
            raise ValueError('axis must be practical or free_informed')


PAIR_FINDINGS = ('snapshot_correspondence', 'transition_supported', 'representation_supported')


@dataclass(frozen=True, slots=True)
class SpaceBridgeAssessment:
    """Supplied evidence bound to one exact snapshot pair.

    Correspondence concerns stable mind/operation/context identity across models.
    Transition concerns operation contribution to the target observation.
    Representation concerns the space-to-alternative reading on the named axis.
    These findings do not select either candidate meaning of the native sign.
    """

    pair: SpaceSnapshotPair
    snapshot_correspondence: Evidence = Evidence()
    transition_supported: Evidence = Evidence()
    representation_supported: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.pair) is not SpaceSnapshotPair:
            raise TypeError('bridge assessment requires a SpaceSnapshotPair')
        _findings(self, PAIR_FINDINGS)


@dataclass(frozen=True, slots=True)
class ContextObservation:
    """An identified local context at one exact access observation.

    The key identifies this snapshot, not an equivalence class of conditions.
    Its definition is supplied and cannot prove that those conditions occurred.
    The model and inventory are separately bound by ContextSnapshotPair.
    """

    model: consent.ConsentModel
    inventory: AccessInventory
    key: str
    definition: str

    def __post_init__(self) -> None:
        if type(self.model) is not consent.ConsentModel or type(self.inventory) is not AccessInventory:
            raise TypeError('context observation requires a ConsentModel and AccessInventory')
        if not consent.is_model(self.model):
            raise consent.NotAConsentModel('context model fails native model axioms')
        _name(self.key, 'context snapshot key')
        _name(self.definition, 'context definition')


@dataclass(frozen=True, slots=True)
class ContextSnapshotPair:
    """Bind two identified contexts to the exact models and access episodes."""

    pair: SpaceSnapshotPair
    access_link: AccessMeasurementLink
    before: ContextObservation
    after: ContextObservation

    def __post_init__(self) -> None:
        if (type(self.pair) is not SpaceSnapshotPair or type(self.access_link) is not AccessMeasurementLink
                or type(self.before) is not ContextObservation or type(self.after) is not ContextObservation):
            raise TypeError('contexts require a snapshot pair, access link and two observations')
        if self.access_link.change != self.pair.change:
            raise ValueError('context access link binds a different change')
        if self.access_link.axis != self.pair.axis:
            raise ValueError('context access link and snapshot pair axis differ')
        if self.before.model != self.pair.change.history.base:
            raise ValueError('before context binds a different source model')
        if self.after.model != self.pair.target_model:
            raise ValueError('after context binds a different target model')
        if self.before.inventory != self.access_link.before:
            raise ValueError('before inventory differs from the exact access link')
        if self.after.inventory != self.access_link.after:
            raise ValueError('after inventory differs from the exact access link')
        if self.before.key == self.after.key:
            raise ValueError('context snapshot keys must be distinct')


@dataclass(frozen=True, slots=True)
class ContextBridgeAssessment:
    """Supplied comparability and declared-condition identity for one exact pair.

    comparison_supported asks whether the contexts are comparable for this
    alternative domain and axis. same_declared_conditions SUPPORTED asserts the
    specified conditions are equivalent; REFUTED asserts they differ. The
    context definition must state their scope. It need not include a person's
    means, knowledge or refusal conditions, which remain separate access facets.
    Neither finding follows from the snapshot keys or definitions.
    """

    contexts: ContextSnapshotPair
    comparison_supported: Evidence = Evidence()
    same_declared_conditions: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.contexts) is not ContextSnapshotPair:
            raise TypeError('context assessment requires a ContextSnapshotPair')
        _findings(self, ('comparison_supported', 'same_declared_conditions'))


@dataclass(frozen=True, slots=True)
class CandidateLawHypothesis:
    """A proposed reading of one exact pair, never native law selection by default.

    asserted_as_native says the candidate is asserted as applicable in this
    case's scope. translation_supported concerns correspondence of the Python
    source direction to the intended native sign. Both are supplied findings;
    neither is verified by a locator or by this class.
    """

    pair: SpaceSnapshotPair
    candidate: str
    asserted_as_native: Evidence = Evidence()
    translation_supported: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.pair) is not SpaceSnapshotPair:
            raise TypeError('hypothesis requires a SpaceSnapshotPair')
        if self.candidate not in ('strict_set', 'measured_change'):
            raise ValueError('candidate must be strict_set or measured_change')
        _findings(self, ('asserted_as_native', 'translation_supported'))


def _conditional_case(condition: bool, gates: dict[str, EvidenceState]) -> dict[str, object]:
    states = tuple(gates.values())
    if EvidenceState.CONFLICTED in states:
        status = 'CONFLICTED'
    elif all(state is EvidenceState.SUPPORTED for state in states):
        status = 'SUPPORTED' if condition else 'REFUTED'
    else:
        status = 'UNKNOWN'
    return {
        'raw_condition': condition,
        'conditional_case_status': status,
        'blocked_by': [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
    }


def _space_only_mapping_case(
    source_space: str, target_space: str, assessment: SpaceBridgeAssessment,
    measurement: MeasurementAssessment, source_access: dict[str, object] | None,
) -> dict[str, object]:
    """Test a context-independent Space-only reading, not native semantics."""
    result: dict[str, object] = {
        'candidate': 'listed access on this axis is determined solely by native Space',
        'status': 'UNKNOWN', 'blocked_by': ['source_access'],
        'before_access': None, 'after_access': None,
        'space_changed': source_space != target_space, 'access_changed': None,
    }
    if source_access is None:
        return result
    before = source_access['before_observation']
    after = source_access['after_observation']
    left = before['definite_listed_set']
    right = after['definite_listed_set']
    gates = {
        'snapshot_correspondence': assessment.snapshot_correspondence.state,
        'alternative_identity': measurement.alternative_identity.state,
        'coverage_complete': measurement.coverage_complete.state,
        'reachability_supported': EvidenceState(
            source_access['source_measurement']['findings']['reachability_supported']['state']),
        'before_observation': EvidenceState(before['observation_support']),
        'after_observation': EvidenceState(after['observation_support']),
    }
    blocked = [name for name, state in gates.items() if state is not EvidenceState.SUPPORTED]
    if left is None or right is None:
        blocked.append('definite_listed_access')
    result.update(before_access=left, after_access=right, blocked_by=blocked,
                  access_changed=left != right if left is not None and right is not None else None)
    if EvidenceState.CONFLICTED in gates.values():
        result['status'] = 'CONFLICTED'
    elif not blocked:
        result['status'] = ('REFUTED_IN_CASE' if source_space == target_space and left != right
                            else 'NOT_REFUTED_IN_CASE')
    return result


def snapshot_bridge_report(change: ReachabilityChange, measurement: MeasurementAssessment,
                           pair: SpaceSnapshotPair, assessment: SpaceBridgeAssessment) -> dict[str, object]:
    """Evaluate both case-level readings while preserving all source findings."""
    return _snapshot_bridge_report(change, measurement, pair, assessment, None)


def snapshot_access_bridge_report(
    change: ReachabilityChange, measurement: MeasurementAssessment,
    pair: SpaceSnapshotPair, assessment: SpaceBridgeAssessment,
    access_link: AccessMeasurementLink,
) -> dict[str, object]:
    """Apply the existing access-to-measurement evidence rule to the snapshot cases."""
    if type(pair) is not SpaceSnapshotPair or type(access_link) is not AccessMeasurementLink:
        raise TypeError('source-aware report requires a snapshot pair and access link')
    if pair.axis != access_link.axis:
        raise ValueError('snapshot pair and access link axis differ')
    source_access = access_measurement_report(change, measurement, access_link)
    return _snapshot_bridge_report(change, measurement, pair, assessment, source_access)


def snapshot_context_bridge_report(
    change: ReachabilityChange, measurement: MeasurementAssessment,
    bridge: SpaceBridgeAssessment, contexts: ContextSnapshotPair,
    context_assessment: ContextBridgeAssessment,
) -> dict[str, object]:
    """Test a context-indexed candidate against bound access observations."""
    if type(contexts) is not ContextSnapshotPair or type(context_assessment) is not ContextBridgeAssessment:
        raise TypeError('context report requires a ContextSnapshotPair and ContextBridgeAssessment')
    if change != contexts.pair.change:
        raise ValueError('context report binds a different change')
    if contexts != context_assessment.contexts:
        raise ValueError('context findings bind a different context pair')
    assessed = snapshot_access_bridge_report(
        change, measurement, contexts.pair, bridge, contexts.access_link)
    static = assessed['space_only_mapping_case']
    comparison = context_assessment.comparison_supported.state
    same = context_assessment.same_declared_conditions.state
    blocked = list(static['blocked_by'])
    if comparison is not EvidenceState.SUPPORTED:
        blocked.append('comparison_supported')
    if same not in (EvidenceState.SUPPORTED, EvidenceState.REFUTED):
        blocked.append('same_declared_conditions')
    if ('CONFLICTED' == static['status'] or comparison is EvidenceState.CONFLICTED
            or same is EvidenceState.CONFLICTED):
        status = 'CONFLICTED'
    elif blocked:
        status = 'UNKNOWN'
    elif static['status'] == 'REFUTED_IN_CASE' and same is EvidenceState.SUPPORTED:
        status = 'REFUTED_IN_CASE'
    else:
        status = 'NOT_REFUTED_IN_CASE'
    before = contexts.before
    after = contexts.after
    before_witnesses = {item.alternative: item for item in before.inventory.candidates}
    after_witnesses = {item.alternative: item for item in after.inventory.candidates}
    witness_state_changes = [
        {'alternative': key, 'facet': facet,
         'before': getattr(before_witnesses[key], facet).state.value,
         'after': getattr(after_witnesses[key], facet).state.value}
        for key in sorted(before_witnesses)
        for facet in ('means', 'constraints_satisfied', 'informed',
                      'meaningful_refusal', 'formal_permission')
        if getattr(before_witnesses[key], facet).state
        is not getattr(after_witnesses[key], facet).state
    ]
    return {
        'classification': 'FRAME', 'assessed_case': assessed,
        'before_context': {'key': before.key, 'definition': before.definition,
                           'episode_key': before.inventory.episode_key},
        'after_context': {'key': after.key, 'definition': after.definition,
                          'episode_key': after.inventory.episode_key},
        'context_findings': {
            'comparison_supported': _json_value(context_assessment.comparison_supported),
            'same_declared_conditions': _json_value(context_assessment.same_declared_conditions),
        },
        'witness_state_changes': witness_state_changes,
        'context_indexed_mapping_case': {
            'candidate': 'listed access is determined by native Space and declared context on this axis',
            'status': status, 'blocked_by': blocked,
            'same_declared_conditions': same.value,
            'space_changed': static['space_changed'],
            'before_access': static['before_access'], 'after_access': static['after_access'],
        },
        'context_causal_contribution': 'UNKNOWN',
        'native_bridge_status': 'UNKNOWN', 'ethical_net_value': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'Different context snapshot keys do not establish different declared conditions.',
            'A non-refuted case does not establish a representation function or native law.',
            'A refutation concerns the declared context scope, not every possible context index.',
            'Comparable or different declared conditions do not establish why access changed.',
            'Witness-state changes compare supplied evidence states, not verified real conditions.',
            'Matching supplied findings and exact bindings do not authenticate real contexts.',
            'No innocence, harm, responsibility, ethical net or action authority follows.',
        ],
    }


def snapshot_law_falsification_report(
    change: ReachabilityChange, measurement: MeasurementAssessment,
    pair: SpaceSnapshotPair, assessment: SpaceBridgeAssessment,
    access_link: AccessMeasurementLink, hypothesis: CandidateLawHypothesis,
) -> dict[str, object]:
    """Conditionally test one asserted reading against an assessed exact case."""
    if type(hypothesis) is not CandidateLawHypothesis:
        raise TypeError('hypothesis must be a CandidateLawHypothesis')
    if pair != hypothesis.pair:
        raise ValueError('hypothesis binds a different snapshot pair')
    assessed = snapshot_access_bridge_report(change, measurement, pair, assessment, access_link)
    selected = assessed[f'{hypothesis.candidate}_case']
    case_status = EvidenceState(selected['conditional_case_status'])
    assertion = hypothesis.asserted_as_native.state
    translation = hypothesis.translation_supported.state
    if EvidenceState.CONFLICTED in (case_status, assertion, translation):
        falsification = EvidenceState.CONFLICTED
    elif assertion is not EvidenceState.SUPPORTED or translation is not EvidenceState.SUPPORTED:
        falsification = EvidenceState.UNKNOWN
    elif case_status is EvidenceState.REFUTED:
        falsification = EvidenceState.SUPPORTED
    elif case_status is EvidenceState.SUPPORTED:
        falsification = EvidenceState.REFUTED
    else:
        falsification = EvidenceState.UNKNOWN
    blocked = [name for name, state in (
        ('asserted_as_native', assertion), ('translation_supported', translation),
    ) if state is not EvidenceState.SUPPORTED]
    if case_status in (EvidenceState.UNKNOWN, EvidenceState.CONFLICTED):
        blocked.append('candidate_case')
    return {
        'classification': 'FRAME', 'candidate': hypothesis.candidate,
        'case_context': change.context, 'history_scope': change.history.scope,
        'asserted_as_native': _json_value(hypothesis.asserted_as_native),
        'translation_supported': _json_value(hypothesis.translation_supported),
        'candidate_case_status': case_status.value,
        'case_falsification_status': falsification.value,
        'blocked_by': blocked, 'assessed_case': assessed,
        'native_law_status': 'UNKNOWN', 'ethical_net_value': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'Falsification is conditional on supplied source, transition, representation and law findings.',
            'One case matching a candidate cannot establish a universal native direction law.',
            'A conditional counterexample does not authenticate a real transition or the native translation.',
            'The finite Python sign and alternative units are not a proved refinement of Lean Space.',
            'No harm, intent, responsibility, innocence degree or moral net follows from this receipt.',
        ],
    }


def _snapshot_bridge_report(
    change: ReachabilityChange, measurement: MeasurementAssessment,
    pair: SpaceSnapshotPair, assessment: SpaceBridgeAssessment,
    source_access: dict[str, object] | None,
) -> dict[str, object]:
    if (type(change) is not ReachabilityChange or type(measurement) is not MeasurementAssessment
            or type(pair) is not SpaceSnapshotPair or type(assessment) is not SpaceBridgeAssessment):
        raise TypeError('report requires exact change, measurement, pair and bridge types')
    if change != measurement.change or change != pair.change:
        raise ValueError('measurement or pair binds a different change')
    if pair != assessment.pair:
        raise ValueError('bridge evidence binds a different snapshot pair')

    source = measurement_report(change, measurement)
    source_model = change.history.base
    subject = change.history.subject
    source_space = source_model.space(subject)
    target_space = pair.target_model.space(subject)
    direction = source_model.direction(change.operation, source_space)
    before, after = change.before, change.after
    before_mass, after_mass = change.measure.mass(before), change.measure.mass(after)

    common_gates = {
        **{name: getattr(assessment, name).state for name in PAIR_FINDINGS},
        'alternative_identity': measurement.alternative_identity.state,
        'coverage_complete': measurement.coverage_complete.state,
        'reachability_supported': measurement.reachability_supported.state,
    }
    if source_access is not None:
        common_gates['reachability_supported'] = EvidenceState(
            source_access['source_measurement']['findings']['reachability_supported']['state'])
        common_gates['before_observation'] = EvidenceState(
            source_access['before_observation']['observation_support'])
        common_gates['after_observation'] = EvidenceState(
            source_access['after_observation']['observation_support'])
    set_condition = before < after if direction == 'provides' else after < before
    mass_condition = before_mass < after_mass if direction == 'provides' else after_mass < before_mass
    set_case = _conditional_case(set_condition, common_gates)
    mass_case = _conditional_case(mass_condition, {
        **common_gates, 'mass_interpretation': measurement.mass_interpretation.state})
    mapping_case = _space_only_mapping_case(
        source_space, target_space, assessment, measurement, source_access)
    target_raw = _json_value(pair.target_model)
    target_json = json.dumps(target_raw, sort_keys=True, separators=(',', ':'))

    return {
        'classification': 'FRAME', 'source_report': source,
        'source_access_report': source_access,
        'source_mode': 'ACCESS_ASSESSED' if source_access is not None else 'SUPPLIED_ONLY',
        'target_model': target_raw,
        'target_sha256': hashlib.sha256(target_json.encode('utf-8')).hexdigest(),
        'subject': subject, 'operation': change.operation, 'context': change.context,
        'before_position': change.before_position, 'after_position': change.after_position,
        'axis': pair.axis, 'source_space': source_space, 'target_space': target_space,
        'source_direction': direction,
        'pair_findings': {name: _json_value(getattr(assessment, name)) for name in PAIR_FINDINGS},
        'space_only_mapping_case': mapping_case,
        'strict_set_case': {'reading': 'proper inclusion for provides; proper contraction for reduces',
                            **set_case},
        'measured_change_case': {'reading': 'strict total mass increase for provides; decrease for reduces',
                                 'before_mass': str(before_mass), 'after_mass': str(after_mass),
                                 'unit': change.measure.unit, **mass_case},
        'native_bridge_status': 'UNKNOWN', 'ethical_net_value': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'Each status concerns one conditional case; neither direction law is selected or universalized.',
            'Two valid model snapshots and matching names do not establish an operation transition.',
            'Evidence locators do not authenticate correspondence, causation, representation or calibration.',
            'Set comparison needs identified and covered alternatives; mass comparison needs a justified unit.',
            'Local observation positions are dimensionless and do not prove native time ordering.',
            'No harm, intent, culpability, moral net or action authority follows from either candidate case.',
            'A Space-only mapping counterexample does not refute a context-indexed representation.',
        ],
    }
