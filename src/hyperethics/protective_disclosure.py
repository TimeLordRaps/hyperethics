"""FRAME: compare matched protective variants without a native net measure.

The assessment joins existing protection and information receipts at two
declared counterfactual branches. Cross-branch alignment, feasible choice,
equal protection, risk comparison and preference for informed freedom are
additional supplied premises. No Layer 4 axiom compares these branches.
The declared informed and withheld roles must also agree with their contact
findings; opportunity inventories alone cannot establish those roles.
"""

from dataclasses import dataclass

from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name
from .information_opportunity import (
    InformationOpportunityLink,
    _opposite,
    information_opportunity_report,
)
from .net_formation import ComponentRelation
from .opportunity_order import OpportunityComparison, opportunity_comparison_report


def _opportunity_orientation(relation: str) -> str:
    return {
        "RIGHT_STRICT_SUBSET": "LEFT", "LEFT_STRICT_SUBSET": "RIGHT",
        "EQUAL": "EQUAL", "INCOMPARABLE": "CROSSING",
        "UNKNOWN": "UNKNOWN", "CONFLICTED": "CONFLICTED",
        "NOT_COMPARABLE": "NOT_COMPARABLE",
    }[relation]


def _risk_orientation(relation: ComponentRelation) -> str:
    return {
        ComponentRelation.LEFT_LESS: "LEFT",
        ComponentRelation.LEFT_MORE: "RIGHT",
        ComponentRelation.EQUAL: "EQUAL",
        ComponentRelation.CROSSING: "CROSSING",
        ComponentRelation.UNKNOWN: "UNKNOWN",
        ComponentRelation.CONFLICTED: "CONFLICTED",
        ComponentRelation.NOT_COMPARABLE: "NOT_COMPARABLE",
    }[relation]


def _profile_relation(opportunity: str, risk: str) -> str:
    orientations = {opportunity, risk}
    if "CONFLICTED" in orientations:
        return "CONFLICTED"
    if "NOT_COMPARABLE" in orientations:
        return "NOT_COMPARABLE"
    if "CROSSING" in orientations or {"LEFT", "RIGHT"} <= orientations:
        return "CROSSING"
    if "UNKNOWN" in orientations:
        return "UNKNOWN"
    if "LEFT" in orientations:
        return "LEFT_NO_WORSE"
    if "RIGHT" in orientations:
        return "RIGHT_NO_WORSE"
    return "COMPONENTWISE_EQUAL"


@dataclass(frozen=True, slots=True)
class ProtectiveDisclosureComparison:
    """Left preserves the claim; right withholds it under matched protection.

    Risk relation compares declared risk burdens: LEFT_LESS means disclosure
    carries less risk; LEFT_MORE means it carries more. The direction premise
    that less of this risk is preferable, the relation, complete risk scope,
    and preference for safe informed freedom are supplied, not derived from
    native Layer 4 signs or evidence locators. No physical unit or cardinal
    moral magnitude is present.
    """

    with_information: InformationOpportunityLink
    withheld: InformationOpportunityLink
    context_definition: str
    risk_definition: str
    risk_relation: ComponentRelation
    counterfactual_alignment: Evidence = Evidence()
    feasible_pair: Evidence = Evidence()
    protection_equivalence: Evidence = Evidence()
    opportunity_correspondence: Evidence = Evidence()
    risk_comparison_basis: Evidence = Evidence()
    risk_scope_complete: Evidence = Evidence()
    risk_direction_basis: Evidence = Evidence()
    preference_for_safe_informed_freedom: Evidence = Evidence()
    authority_standing: Evidence = Evidence()

    def __post_init__(self) -> None:
        if (type(self.with_information) is not InformationOpportunityLink
                or type(self.withheld) is not InformationOpportunityLink):
            raise TypeError("variants must be InformationOpportunityLink values")
        _name(self.context_definition, "counterfactual context definition")
        _name(self.risk_definition, "risk definition")
        if type(self.risk_relation) is not ComponentRelation:
            raise TypeError("risk relation must be ComponentRelation")
        _findings(self, (
            "counterfactual_alignment", "feasible_pair", "protection_equivalence",
            "opportunity_correspondence", "risk_comparison_basis", "risk_scope_complete",
            "risk_direction_basis",
            "preference_for_safe_informed_freedom", "authority_standing",
        ))
        left, right = self.with_information, self.withheld
        if left.shielding is None or right.shielding is None:
            raise ValueError("both variants require exact shielding links")
        lh, rh = left.contact.history, right.contact.history
        if (lh.base != rh.base or lh.subject != rh.subject or lh.scope != rh.scope
                or lh == rh):
            raise ValueError("variants require distinct matched histories")
        if (left.alternative != right.alternative
                or left.contact.claim_definition != right.contact.claim_definition
                or left.contact.provision != right.contact.provision
                or left.contact.information_state != right.contact.information_state
                or left.contact.condition_definition != right.contact.condition_definition):
            raise ValueError("variants must bind the same claim, condition and alternative")
        if left.opportunities.left.episode_key != right.opportunities.left.episode_key:
            raise ValueError("variants must share the declared before episode key")
        li, ri = left.shielding.intervention, right.shielding.intervention
        if (li.authority != ri.authority or li.position != ri.position
                or li.comparison.left.position != ri.comparison.left.position
                or li.comparison.right.position != ri.comparison.right.position):
            raise ValueError("protective authority and observation ordinals must match")
        OpportunityComparison(left.opportunities.right, right.opportunities.right,
                              self.opportunity_correspondence)


def protective_disclosure_report(pair: ProtectiveDisclosureComparison) -> dict[str, object]:
    """Conditional component order, with no native or cardinal net verdict."""
    if type(pair) is not ProtectiveDisclosureComparison:
        raise TypeError("report requires a ProtectiveDisclosureComparison")
    left = information_opportunity_report(pair.with_information)
    right = information_opportunity_report(pair.withheld)
    opportunities = opportunity_comparison_report(OpportunityComparison(
        pair.with_information.opportunities.right,
        pair.withheld.opportunities.right,
        pair.opportunity_correspondence,
    ))
    protection_left = EvidenceState(left["shielding"]["shielding"][
        "caused_exposure_reduction"])
    protection_right = EvidenceState(right["shielding"]["shielding"][
        "caused_exposure_reduction"])
    informed_contact = pair.with_information.contact
    withheld_contact = pair.withheld.contact
    role_gates = {
        "left_claim_accuracy": informed_contact.claim_accuracy.state,
        "left_claim_received": informed_contact.claim_received.state,
        "left_claim_understood": informed_contact.claim_understood.state,
        "left_claim_relevance": informed_contact.provision_relevance.state,
        "left_no_authority_withholding": _opposite(
            informed_contact.authority_withholding.state),
        "right_claim_accuracy": withheld_contact.claim_accuracy.state,
        "right_claim_relevance": withheld_contact.provision_relevance.state,
        "right_claim_not_received": _opposite(withheld_contact.claim_received.state),
        "right_claim_not_understood": _opposite(withheld_contact.claim_understood.state),
        "right_authority_withholding": withheld_contact.authority_withholding.state,
        "right_withholding_authority_named": EvidenceState(
            right["gates"]["withholding_authority_named"]),
        "right_authority_correspondence": EvidenceState(
            right["gates"]["authority_correspondence"]),
    }
    gates = {
        "counterfactual_alignment": pair.counterfactual_alignment.state,
        "feasible_pair": pair.feasible_pair.state,
        "protection_equivalence": pair.protection_equivalence.state,
        "left_protection": protection_left,
        "right_protection": protection_right,
        "opportunity_correspondence": pair.opportunity_correspondence.state,
        "left_opportunity_coverage": pair.with_information.opportunities.right.coverage_complete.state,
        "right_opportunity_coverage": pair.withheld.opportunities.right.coverage_complete.state,
        "risk_comparison_basis": pair.risk_comparison_basis.state,
        "risk_scope_complete": pair.risk_scope_complete.state,
        "risk_direction_basis": pair.risk_direction_basis.state,
        "preference_for_safe_informed_freedom": (
            pair.preference_for_safe_informed_freedom.state),
        **role_gates,
    }
    semantic_gates = ("counterfactual_alignment", "feasible_pair",
                      "protection_equivalence", "left_protection", "right_protection",
                      "opportunity_correspondence", "risk_direction_basis",
                      "preference_for_safe_informed_freedom",
                      *role_gates)
    if EvidenceState.CONFLICTED in gates.values():
        relation = "CONFLICTED"
    elif any(gates[name] is EvidenceState.REFUTED for name in semantic_gates):
        relation = "NOT_COMPARABLE"
    elif any(state is not EvidenceState.SUPPORTED for state in gates.values()):
        relation = "UNKNOWN"
    else:
        relation = _profile_relation(
            _opportunity_orientation(opportunities["domain_free_informed_relation"]),
            _risk_orientation(pair.risk_relation),
        )
    right_path = right["conditional_withholding_to_named_option_loss"]
    path_state = (EvidenceState(right_path) if right_path in EvidenceState._value2member_map_
                  else EvidenceState.UNKNOWN)
    withholding_explanation = _all((
        pair.with_information.contact.claim_accuracy.state,
        pair.with_information.contact.claim_received.state,
        pair.with_information.contact.claim_understood.state,
        pair.with_information.contact.provision_relevance.state,
        path_state,
    ))
    return {
        "classification": "FRAME", "context_definition": pair.context_definition,
        "risk_definition": pair.risk_definition, "risk_relation": pair.risk_relation.value,
        "with_information": left, "withheld": right,
        "paired_opportunities": opportunities,
        "gates": {name: state.value for name, state in gates.items()},
        "blocked_by": [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
        "conditional_declared_outcome_relation": relation,
        "conditional_withholding_explanation": withholding_explanation.value,
        "authority_standing": _json_value(pair.authority_standing),
        "authority_action_warrant": "UNKNOWN", "actual_consent": "UNKNOWN",
        "native_l4_removal_justification": "UNKNOWN",
        "strict_net_benefit": "UNKNOWN", "cardinal_net_difference": "UNKNOWN",
        "limitations": [
            "The two branches are declared counterfactuals, not observed paired outcomes.",
            "Equal protection, feasible alternatives, risk scope, risk direction and preference are supplied.",
            "An opportunity inclusion order is not a Layer 4 order or measure on Space.",
            "Risk and opportunity can cross; no exchange rate or strict net value is inferred.",
            "Standing, actual consent and action warrant do not follow from outcome order.",
            "No native Freedom, Removal or Justification is inferred from access evidence.",
        ],
    }
