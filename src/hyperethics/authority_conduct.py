"""FRAME: join one authority-linked access change to one later conduct case.

Exact binding prevents juxtaposition across different histories or observations.
The mediated contribution remains a separately supplied finding; independent
local paths cannot silently establish it. No culpability or ethical net follows.
"""

from dataclasses import dataclass

from .access import ConductAccessLink, conduct_access_report
from .authority_context import AuthorityContextLink, authority_context_access_report
from .finite_measure import MeasurementAssessment, ReachabilityChange
from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .formative_case import FormativeCase, case_report
from .space_snapshot_bridge import SpaceBridgeAssessment


@dataclass(frozen=True, slots=True)
class AuthorityConductCase:
    """One exact authority/context/access observation and later act.

    joint_path_to_conduct concerns whether *this entire authority-linked access
    change* contributed to the exact conduct. It is not derived from a local
    chaos-to-conduct link or from the change in access. after_act_link selects
    an optional exact after-inventory assessment of alternatives at the act;
    formative effects can exist without that projection.
    """

    change: ReachabilityChange
    measurement: MeasurementAssessment
    bridge: SpaceBridgeAssessment
    authority_link: AuthorityContextLink
    formative_case: FormativeCase
    joint_path_to_conduct: Evidence = Evidence()
    after_act_link: ConductAccessLink | None = None

    def __post_init__(self) -> None:
        if (type(self.change) is not ReachabilityChange
                or type(self.measurement) is not MeasurementAssessment
                or type(self.bridge) is not SpaceBridgeAssessment
                or type(self.authority_link) is not AuthorityContextLink
                or type(self.formative_case) is not FormativeCase):
            raise TypeError('case needs exact change, measurement, bridge, authority and formation')
        if self.measurement.change != self.change:
            raise ValueError('measurement binds a different change')
        if self.authority_link.contexts.pair.change != self.change:
            raise ValueError('authority link binds a different change')
        if self.bridge.pair != self.authority_link.contexts.pair:
            raise ValueError('snapshot bridge binds a different pair')
        if self.formative_case.history != self.change.history:
            raise ValueError('formative case binds a different history')
        if self.formative_case.conduct.position <= self.change.after_position:
            raise ValueError('later act must follow the after observation')
        _findings(self, ('joint_path_to_conduct',))
        if self.after_act_link is not None:
            if type(self.after_act_link) is not ConductAccessLink:
                raise TypeError('after-act link must be ConductAccessLink or None')
            if self.after_act_link.inventory != self.authority_link.contexts.after.inventory:
                raise ValueError('after-act link binds a different after inventory')
            if self.after_act_link.conduct != self.formative_case.conduct:
                raise ValueError('after-act link binds a different later act')
            if self.after_act_link not in self.formative_case.conduct_access_links:
                raise ValueError('after-act link must occur in the formative case')


def authority_conduct_report(case: AuthorityConductCase) -> dict[str, object]:
    """Keep authority, formative, and at-act evidence separate in one receipt."""
    if type(case) is not AuthorityConductCase:
        raise TypeError('report requires an AuthorityConductCase')
    authority = authority_context_access_report(
        case.change, case.measurement, case.bridge, case.authority_link)
    formation = case_report(case.formative_case)
    at_act = None
    if case.after_act_link is not None:
        at_act = conduct_access_report(
            case.after_act_link.inventory, case.formative_case.conduct, case.after_act_link)
    gates = {
        'authority_access_path': EvidenceState(
            authority['authority_chaos_context_access_contraction']),
        'joint_path_to_conduct': case.joint_path_to_conduct.state,
        'wrongdoing': case.formative_case.conduct.wrongdoing.state,
    }
    mediated = _all(tuple(gates.values()))
    dependency_tensions = []
    if (gates['joint_path_to_conduct'] is EvidenceState.SUPPORTED
            and gates['authority_access_path'] is EvidenceState.REFUTED):
        dependency_tensions.append('joint_path_support_vs_refuted_authority_access_path')
    return {
        'classification': 'FRAME',
        'authority_context_access': authority,
        'formation': formation,
        'after_inventory_at_act': at_act,
        'joint_path_to_conduct': _json_value(case.joint_path_to_conduct),
        'authority_access_path': gates['authority_access_path'].value,
        'authority_access_shaped_wrongdoing': mediated.value,
        'blocked_by': [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
        'dependency_tensions': dependency_tensions,
        'negative_intent': authority['episode_findings']['negative_intent']['state'],
        'harm': formation['harm'],
        'culpability': 'UNKNOWN', 'exclusive_cause': 'UNKNOWN',
        'ethical_net_value': 'UNKNOWN', 'authorizes_external_action': False,
        'limitations': [
            'Exact structural binding does not authenticate any supplied causal evidence.',
            'Supported local authority/access and chaos/conduct paths do not supply the joint path.',
            'A supported whole-path claim against a refuted authority/access prerequisite is a supplied-evidence tension.',
            'An after-inventory option at the act neither proves uptake nor blocks earlier formation.',
            'The mediated path is conditional, not exclusive or inevitable causation.',
            'Harm stays visible; no blame, excuse, repair duty or ethical net is inferred.',
        ],
    }
