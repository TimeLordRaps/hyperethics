"""FRAME: assess an exact authority-chaos-context-access candidate path.

Observation, operation identity and each causal step remain distinct findings.
This module makes no native Space direction, culpability or ethical net claim.
"""

from dataclasses import dataclass

from .finite_measure import MeasurementAssessment, ReachabilityChange
from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name
from .space_snapshot_bridge import (
    ContextBridgeAssessment,
    ContextSnapshotPair,
    SpaceBridgeAssessment,
    snapshot_context_bridge_report,
)


@dataclass(frozen=True, slots=True)
class AuthorityContextLink:
    """Tie one intervening authority-chaos episode to an exact comparison.

    operation_correspondence says the named native operation is the event
    described by the episode. chaos_to_context concerns its contribution to the
    difference in declared conditions. context_to_access concerns the latter's
    contribution to listed access contraction. Their evidence is supplied, not
    inferred from order, source labels, changed facets or authority intent.
    """

    contexts: ContextSnapshotPair
    context_assessment: ContextBridgeAssessment
    episode_key: str
    operation_correspondence: Evidence = Evidence()
    chaos_to_context: Evidence = Evidence()
    context_to_access: Evidence = Evidence()

    def __post_init__(self) -> None:
        if (type(self.contexts) is not ContextSnapshotPair
                or type(self.context_assessment) is not ContextBridgeAssessment):
            raise TypeError('authority context link needs exact contexts and assessment')
        if self.contexts != self.context_assessment.contexts:
            raise ValueError('context assessment binds a different context pair')
        _name(self.episode_key, 'episode key')
        change = self.contexts.pair.change
        episodes = {episode.key: episode for episode in change.history.episodes}
        if self.episode_key not in episodes:
            raise ValueError('unknown authority chaos episode')
        if not change.before_position < episodes[self.episode_key].position < change.after_position:
            raise ValueError('authority chaos episode must be strictly between observations')
        _findings(self, ('operation_correspondence', 'chaos_to_context', 'context_to_access'))


def authority_context_access_report(
    change: ReachabilityChange, measurement: MeasurementAssessment,
    bridge: SpaceBridgeAssessment, link: AuthorityContextLink,
) -> dict[str, object]:
    """Test strict listed-access contraction through an explicitly sourced path."""
    if type(link) is not AuthorityContextLink:
        raise TypeError('report requires an AuthorityContextLink')
    if change != link.contexts.pair.change:
        raise ValueError('authority context report binds a different change')
    context = snapshot_context_bridge_report(
        change, measurement, bridge, link.contexts, link.context_assessment)
    episode = next(e for e in change.history.episodes if e.key == link.episode_key)
    static = context['assessed_case']['space_only_mapping_case']
    comparison = link.context_assessment.comparison_supported.state
    if static['status'] == 'CONFLICTED' or comparison is EvidenceState.CONFLICTED:
        contraction = EvidenceState.CONFLICTED
    elif static['status'] == 'UNKNOWN' or comparison is not EvidenceState.SUPPORTED:
        contraction = EvidenceState.UNKNOWN
    else:
        before = set(static['before_access'])
        after = set(static['after_access'])
        contraction = EvidenceState.SUPPORTED if after < before else EvidenceState.REFUTED
    same = link.context_assessment.same_declared_conditions.state
    declared_difference = {
        EvidenceState.SUPPORTED: EvidenceState.REFUTED,
        EvidenceState.REFUTED: EvidenceState.SUPPORTED,
        EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
        EvidenceState.CONFLICTED: EvidenceState.CONFLICTED,
    }[same]
    snapshot_correspondence = bridge.snapshot_correspondence.state
    if EvidenceState.CONFLICTED in (declared_difference, comparison, snapshot_correspondence):
        context_changed = EvidenceState.CONFLICTED
    elif (comparison is not EvidenceState.SUPPORTED
          or snapshot_correspondence is not EvidenceState.SUPPORTED):
        context_changed = EvidenceState.UNKNOWN
    else:
        context_changed = declared_difference
    gates = {
        'chaos': episode.chaos.state,
        'unnecessary': episode.unnecessary.state,
        'authority_contribution': episode.authority_contribution.state,
        'operation_correspondence': link.operation_correspondence.state,
        'context_changed': context_changed,
        'listed_access_contracted': contraction,
        'chaos_to_context': link.chaos_to_context.state,
        'context_to_access': link.context_to_access.state,
    }
    path = _all(tuple(gates.values()))
    return {
        'classification': 'FRAME', 'context_report': context,
        'subject': change.history.subject, 'authority': episode.authority,
        'operation': change.operation, 'episode_key': episode.key,
        'episode': _json_value(episode),
        'episode_findings': {
            name: _json_value(getattr(episode, name))
            for name in ('chaos', 'unnecessary', 'authority_contribution', 'negative_intent')
        },
        'causal_findings': {
            name: _json_value(getattr(link, name))
            for name in ('operation_correspondence', 'chaos_to_context', 'context_to_access')
        },
        'context_changed': context_changed.value,
        'listed_access_contracted': contraction.value,
        'authority_chaos_context_access_contraction': path.value,
        'blocked_by': [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
        'harm': 'UNKNOWN', 'culpability': 'UNKNOWN',
        'native_bridge_status': 'UNKNOWN', 'ethical_net_value': 'UNKNOWN',
        'authorizes_external_action': False,
        'limitations': [
            'This path concerns a strict reduction in listed access on the declared axis and domain.',
            'Separate supplied causal findings are not authenticated by exact structural binding.',
            'Chronology, changed conditions and lost access alone cannot establish any causal step.',
            'Negative intent is preserved but does not gate the assessed effect.',
            'No corruption, conduct, harm, culpability, native law or ethical net is inferred.',
        ],
    }
