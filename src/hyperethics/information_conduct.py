"""FRAME: bind one withheld informed option to a later act and agency profile.

The information-to-option path and a later wrongdoing may both be supported
without establishing that this whole path contributed to the act. A separate
joint finding is required. This report does not decide culpability, excuse,
native Layer 4 responsibility, or lifetime net effect.
"""

from dataclasses import dataclass

from .access import ConductAccessLink, conduct_access_report
from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .information_opportunity import InformationOpportunityLink, information_opportunity_report
from .net_formation import NetComparison, net_comparison_report
from .responsibility import ResponsibilityProfile, responsibility_report


@dataclass(frozen=True, slots=True)
class InformationConductCase:
    """One exact history, withheld claim, later act, and independent whole path.

    `joint_path_to_conduct` assesses contribution of this exact withheld-claim
    and lost-option pathway to the named wrongdoing. It does not follow from
    the source path, chronological order, an access change, or a local chaos
    link. `at_act` optionally projects the after inventory to the later act;
    its findings do not erase an earlier formative effect.
    """

    information: InformationOpportunityLink
    profile: ResponsibilityProfile
    joint_path_to_conduct: Evidence = Evidence()
    at_act: ConductAccessLink | None = None

    def __post_init__(self) -> None:
        if (type(self.information) is not InformationOpportunityLink
                or type(self.profile) is not ResponsibilityProfile):
            raise TypeError("case needs an InformationOpportunityLink and ResponsibilityProfile")
        _findings(self, ("joint_path_to_conduct",))
        if self.information.contact.history != self.profile.case.history:
            raise ValueError("information and responsibility bind a different history")
        positions = {episode.key: episode.position
                     for episode in self.profile.case.history.episodes}
        if self.profile.case.conduct.position <= positions[self.information.contact.episode_key]:
            raise ValueError("later act must follow the information observation")
        if self.at_act is not None:
            if type(self.at_act) is not ConductAccessLink:
                raise TypeError("at_act must be ConductAccessLink or None")
            if self.at_act.inventory != self.information.opportunities.right:
                raise ValueError("at_act must bind the exact after inventory")
            if self.at_act.conduct != self.profile.case.conduct:
                raise ValueError("at_act must bind the exact later conduct")
            if self.at_act not in self.profile.case.conduct_access_links:
                raise ValueError("at_act must occur in the responsibility case")


def information_conduct_report(case: InformationConductCase) -> dict[str, object]:
    """Report a conditional named mediation without promoting it to blame."""
    if type(case) is not InformationConductCase:
        raise TypeError("report requires an InformationConductCase")
    information = information_opportunity_report(case.information)
    responsibility = responsibility_report(case.profile)
    conduct = case.profile.case.conduct
    named = information["conditional_withholding_to_named_option_loss"]
    gates = {
        "withholding_to_named_option_loss": named,
        "joint_path_to_conduct": case.joint_path_to_conduct.state.value,
        "wrongdoing": conduct.wrongdoing.state.value,
    }
    if named == "NOT_COMPARABLE":
        mediated = "NOT_COMPARABLE"
    else:
        mediated = _all(tuple(EvidenceState(value) for value in gates.values())).value
    tensions = []
    if case.joint_path_to_conduct.state is EvidenceState.SUPPORTED:
        if named == "REFUTED":
            tensions.append("joint_support_vs_refuted_withholding_to_option_loss")
        if conduct.wrongdoing.state is EvidenceState.REFUTED:
            tensions.append("joint_support_vs_refuted_wrongdoing")
    before_key = case.information.opportunities.left.episode_key
    before = next(episode for episode in case.profile.case.history.episodes
                  if episode.key == before_key)
    withholding_authority = case.information.withholding_authority
    actor_relation = (
        "UNKNOWN" if withholding_authority is None
        else "SAME" if withholding_authority == before.authority else "DIFFERENT"
    )
    at_act = (conduct_access_report(case.at_act.inventory, conduct, case.at_act)
              if case.at_act is not None else None)
    return {
        "classification": "FRAME", "information": information,
        "responsibility": responsibility,
        "later_conduct": {"key": conduct.key, "position": conduct.position,
                          "wrongdoing": conduct.wrongdoing.state.value,
                          "harm": conduct.harm.state.value},
        "joint_path_to_conduct": _json_value(case.joint_path_to_conduct),
        "after_inventory_at_act": at_act,
        "before_episode_authority": before.authority,
        "withholding_authority": withholding_authority,
        "recorded_authority_name_relation": actor_relation,
        "before_episode_negative_intent": before.negative_intent.state.value,
        "withholding_negative_intent": "UNKNOWN",
        "gates": gates,
        "blocked_by": [name for name, state in gates.items() if state != "SUPPORTED"],
        "withholding_shaped_wrongdoing": mediated,
        "dependency_tensions": tensions,
        "harm": conduct.harm.state.value,
        "culpability": "UNKNOWN", "exculpation": "UNKNOWN",
        "relative_culpability": "UNKNOWN", "ethical_net": "UNKNOWN",
        "l4_responsibility_from_path": "UNKNOWN",
        "authorizes_external_action": False,
        "limitations": [
            "Exact binding does not authenticate supplied evidence or identify causal effects.",
            "Local withholding, option-loss, chaos and conduct findings do not supply the joint path.",
            "A before episode's intent finding does not determine the intent of withholding.",
            "Matching declared authority names do not authenticate actor identity or common cause.",
            "Act access is a separately supplied projection and does not erase earlier formation.",
            "A named option path is not whole-domain loss, a lifetime net or a blame comparison.",
            "Supported harm stays visible; neither culpability nor excuse follows from this join.",
        ],
    }


@dataclass(frozen=True, slots=True)
class InformationConductComparison:
    """Bind an existing declared net comparison to two exact joined cases.

    The net components carry their own source and direction premises. This
    binding supplies neither their effect identity nor a bridge from the two
    information paths to those components. In particular, two component keys
    do not establish two distinct formative effects.
    """

    left: InformationConductCase
    right: InformationConductCase
    net: NetComparison

    def __post_init__(self) -> None:
        if (type(self.left) is not InformationConductCase
                or type(self.right) is not InformationConductCase
                or type(self.net) is not NetComparison):
            raise TypeError("comparison needs two InformationConductCase values and a NetComparison")
        if (self.net.frame.left != self.left.profile.case
                or self.net.frame.right != self.right.profile.case):
            raise ValueError("net frame must bind the exact left and right formative cases")


def information_conduct_comparison_report(
    comparison: InformationConductComparison,
) -> dict[str, object]:
    """Display the exact cases and conditional component order without blame."""
    if type(comparison) is not InformationConductComparison:
        raise TypeError("report requires an InformationConductComparison")
    left = information_conduct_report(comparison.left)
    right = information_conduct_report(comparison.right)
    net = net_comparison_report(comparison.net)
    return {
        "classification": "FRAME", "left": left, "right": right,
        "declared_net": net,
        "equal_harm": net["cases"]["equal_harm"],
        "distinct_effects_from_witnesses": "UNKNOWN",
        "net_components_from_information_paths": "UNKNOWN",
        "actual_lifetime_net": "UNKNOWN",
        "relative_culpability": "UNKNOWN",
        "authorizes_external_action": False,
        "limitations": [
            "Exact frame binding does not authenticate sources or establish that cases concern distinct persons.",
            "The declared net components are not inferred from the two withholding paths.",
            "Different component keys or locators do not prove independent or distinct effects.",
            "A conditional weak order on declared components is not a lifetime net or strict benefit.",
            "Matching harm states do not establish equal harm, excuse, or relative culpability.",
        ],
    }
