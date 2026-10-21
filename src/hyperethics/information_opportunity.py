"""FRAME: one supplied withholding path to a named informed option.

The bridge binds exact contact and opportunity coordinates, yet keeps
meaning, necessity and causal contribution as independent supplied findings.
Competing information routes and authority identity can challenge the named
path without erasing a separately observed loss of informed opportunity.
Losing one named informed option does not imply whole-domain contraction,
actual consent, a degree of innocence or ethical net impact.
"""

from dataclasses import dataclass

from .access import AccessWitness, access_report
from .formation import Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name
from .opportunity_order import OpportunityComparison, opportunity_comparison_report
from .shielding import ShieldingOpportunityLink, shielding_opportunity_report
from .world_contact import WorldContactCase, world_contact_report


def _opposite(state: EvidenceState) -> EvidenceState:
    return {
        EvidenceState.SUPPORTED: EvidenceState.REFUTED,
        EvidenceState.REFUTED: EvidenceState.SUPPORTED,
        EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
        EvidenceState.CONFLICTED: EvidenceState.CONFLICTED,
    }[state]


def _candidate(inventory, alternative: str) -> AccessWitness:
    return next(candidate for candidate in inventory.candidates
                if candidate.alternative == alternative)


@dataclass(frozen=True, slots=True)
class AlternativeInformationRoute:
    """A competing claim contact, with separately assessed substitutability.

    A route can answer the exact target claim's decision role without establishing
    every piece of information needed for the option. Its occurrence and
    retention must be tied to the right opportunity observation separately.
    """

    key: str
    target_contact: WorldContactCase
    contact: WorldContactCase
    substitutes_for_claim: Evidence = Evidence()
    retained_at_observation: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, "route key")
        if (type(self.target_contact) is not WorldContactCase
                or type(self.contact) is not WorldContactCase):
            raise TypeError("route target and contact must be WorldContactCase values")
        _findings(self, ("substitutes_for_claim", "retained_at_observation"))


def _route_report(route: AlternativeInformationRoute, right_position: int) -> dict[str, object]:
    contact = world_contact_report(route.contact)
    target = route.target_contact
    candidate = route.contact
    claim_fields = ("claim_accuracy", "claim_received", "claim_understood",
                    "provision_relevance")
    same_coordinate = all(getattr(target, name) == getattr(candidate, name)
                          for name in ("history", "episode_key", "provision",
                                       "information_state", "claim_definition"))
    tensions = [name for name in claim_fields if same_coordinate and {
        getattr(target, name).state, getattr(candidate, name).state
    } == {EvidenceState.SUPPORTED, EvidenceState.REFUTED}]
    target_refs = {ref for name in claim_fields for ref in getattr(target, name).references}
    candidate_refs = {ref for name in claim_fields for ref in getattr(candidate, name).references}
    position = next(e.position for e in route.contact.history.episodes
                    if e.key == route.contact.episode_key)
    temporal = (EvidenceState.SUPPORTED if position <= right_position
                else EvidenceState.REFUTED)
    effective = _all((
        route.contact.claim_accuracy.state, route.contact.claim_received.state,
        route.contact.claim_understood.state, route.contact.provision_relevance.state,
        route.substitutes_for_claim.state, route.retained_at_observation.state,
        temporal,
    ))
    if tensions:
        effective = _all((effective, EvidenceState.CONFLICTED))
    return {
        "key": route.key, "contact": contact,
        "declared_same_claim_coordinate": same_coordinate,
        "recorded_contact_tensions": tensions,
        "shared_contact_references": sorted(target_refs & candidate_refs),
        "source_independence": "UNKNOWN",
        "substitutes_for_claim": _json_value(route.substitutes_for_claim),
        "retained_at_observation": _json_value(route.retained_at_observation),
        "route_not_later_than_observation": temporal.value,
        "effective_substitute_at_observation": effective.value,
    }


def _route_counterevidence(states: tuple[EvidenceState, ...],
                           coverage: EvidenceState) -> EvidenceState:
    if EvidenceState.SUPPORTED in states:
        return EvidenceState.SUPPORTED
    if EvidenceState.CONFLICTED in states or coverage is EvidenceState.CONFLICTED:
        return EvidenceState.CONFLICTED
    if EvidenceState.UNKNOWN in states or coverage is not EvidenceState.SUPPORTED:
        return EvidenceState.UNKNOWN
    return EvidenceState.REFUTED


def _necessity_with_routes(required: EvidenceState,
                           counter: EvidenceState) -> EvidenceState:
    if counter is EvidenceState.SUPPORTED:
        return (EvidenceState.CONFLICTED if required in (
            EvidenceState.SUPPORTED, EvidenceState.CONFLICTED) else EvidenceState.REFUTED)
    if counter is EvidenceState.CONFLICTED and required is EvidenceState.SUPPORTED:
        return EvidenceState.CONFLICTED
    return required


@dataclass(frozen=True, slots=True)
class InformationOpportunityLink:
    """One claim at the right observation, one named option, optional shielding.

    meaning_correspondence says that the contact's provision-specific claim is
    the claim assessed for this option. claim_required says receiving this claim
    was necessary for that option's informedness, including the absence of an
    adequate substitute. withholding_contribution concerns the named authority's
    contribution to this option's loss of informedness. authority_correspondence
    binds the contact's generic withholding finding to that named authority.
    route_coverage concerns completeness of the declared competing-route set.
    None follows from names, chronology, native sufficiency or observed loss.
    """

    contact: WorldContactCase
    opportunities: OpportunityComparison
    alternative: str
    meaning_correspondence: Evidence = Evidence()
    claim_required: Evidence = Evidence()
    withholding_contribution: Evidence = Evidence()
    shielding: ShieldingOpportunityLink | None = None
    withholding_authority: str | None = None
    authority_correspondence: Evidence = Evidence()
    alternative_routes: tuple[AlternativeInformationRoute, ...] = ()
    route_coverage: Evidence = Evidence()

    def __post_init__(self) -> None:
        if (type(self.contact) is not WorldContactCase
                or type(self.opportunities) is not OpportunityComparison):
            raise TypeError("link needs exact contact and opportunity comparison")
        _name(self.alternative, "alternative")
        _findings(self, ("meaning_correspondence", "claim_required",
                         "withholding_contribution", "authority_correspondence",
                         "route_coverage"))
        if self.withholding_authority is not None:
            _name(self.withholding_authority, "withholding authority")
            if self.withholding_authority not in self.contact.history.base.authorities:
                raise ValueError("unknown withholding authority")
        if type(self.alternative_routes) is not tuple or any(
            type(route) is not AlternativeInformationRoute for route in self.alternative_routes
        ):
            raise TypeError("alternative routes must be a tuple of AlternativeInformationRoute")
        if len({route.key for route in self.alternative_routes}) != len(self.alternative_routes):
            raise ValueError("duplicate route key")
        for route in self.alternative_routes:
            if route.target_contact != self.contact:
                raise ValueError("route target must match the exact withheld claim contact")
            if route.contact.history != self.contact.history:
                raise ValueError("route history must match exactly")
        left, right = self.opportunities.left, self.opportunities.right
        if left.history != right.history or right.history != self.contact.history:
            raise ValueError("contact and opportunities must bind the same exact history")
        if self.contact.episode_key != right.episode_key:
            raise ValueError("contact must bind the after episode")
        positions = {episode.key: episode.position for episode in self.contact.history.episodes}
        if positions[left.episode_key] >= positions[right.episode_key]:
            raise ValueError("opportunity comparison must move to a later episode")
        for inventory in (left, right):
            if self.alternative not in {candidate.alternative
                                        for candidate in inventory.candidates}:
                raise ValueError("named alternative must occur at both observations")
        if self.shielding is not None:
            if (type(self.shielding) is not ShieldingOpportunityLink
                    or self.shielding.opportunities != self.opportunities
                    or self.shielding.axis != "free_informed"):
                raise ValueError("shielding must bind this free-informed comparison")


def information_opportunity_report(link: InformationOpportunityLink) -> dict[str, object]:
    """Report a conditional named path and a separate whole-domain result."""
    if type(link) is not InformationOpportunityLink:
        raise TypeError("report requires an InformationOpportunityLink")
    contact = world_contact_report(link.contact)
    opportunities = opportunity_comparison_report(link.opportunities)
    left = _candidate(link.opportunities.left, link.alternative)
    right = _candidate(link.opportunities.right, link.alternative)
    left_report, right_report = access_report(left), access_report(right)
    right_position = next(e.position for e in link.contact.history.episodes
                          if e.key == right.episode_key)
    routes = [_route_report(route, right_position) for route in link.alternative_routes]
    route_counter = _route_counterevidence(tuple(EvidenceState(
        route["effective_substitute_at_observation"]) for route in routes),
        link.route_coverage.state)
    necessity = _necessity_with_routes(link.claim_required.state, route_counter)
    gates = {
        "meaning_correspondence": link.meaning_correspondence.state,
        "claim_required_after_routes": necessity,
        "withholding_contribution": link.withholding_contribution.state,
        "withholding_authority_named": (EvidenceState.SUPPORTED
                                        if link.withholding_authority is not None
                                        else EvidenceState.UNKNOWN),
        "authority_correspondence": link.authority_correspondence.state,
        "comparison_basis": link.opportunities.basis.state,
        "claim_accuracy": link.contact.claim_accuracy.state,
        "provision_relevance": link.contact.provision_relevance.state,
        "claim_not_received": _opposite(link.contact.claim_received.state),
        "claim_not_understood": _opposite(link.contact.claim_understood.state),
        "authority_withholding": link.contact.authority_withholding.state,
        "left_practical": EvidenceState(left_report["practical_access"]),
        "right_practical": EvidenceState(right_report["practical_access"]),
        "left_refusal": left.meaningful_refusal.state,
        "right_refusal": right.meaningful_refusal.state,
        "left_informed": left.informed.state,
        "right_not_informed": _opposite(right.informed.state),
        "left_free_informed": EvidenceState(left_report["free_informed_option"]),
        "right_not_free_informed": _opposite(EvidenceState(
            right_report["free_informed_option"])),
    }
    meaning = link.meaning_correspondence.state
    if meaning is EvidenceState.REFUTED:
        named = "NOT_COMPARABLE"
    elif meaning is EvidenceState.CONFLICTED:
        named = "CONFLICTED"
    else:
        named = _all(tuple(gates.values())).value
    relation = opportunities["domain_free_informed_relation"]
    if named == "NOT_COMPARABLE" or relation == "NOT_COMPARABLE":
        whole = "NOT_COMPARABLE"
    else:
        relation_state = {
            "RIGHT_STRICT_SUBSET": EvidenceState.SUPPORTED,
            "CONFLICTED": EvidenceState.CONFLICTED,
            "UNKNOWN": EvidenceState.UNKNOWN,
        }.get(relation, EvidenceState.REFUTED)
        whole = _all((EvidenceState(named), relation_state)).value
    if link.shielding is None or link.withholding_authority is None:
        actor_relation = "UNKNOWN"
    else:
        actor_relation = ("SAME" if link.withholding_authority ==
                          link.shielding.intervention.authority else "DIFFERENT")
    return {
        "classification": "FRAME", "alternative": link.alternative,
        "contact": contact, "opportunities": opportunities,
        "left_option": left_report, "right_option": right_report,
        "meaning_correspondence": _json_value(link.meaning_correspondence),
        "claim_required": _json_value(link.claim_required),
        "claim_necessity_after_routes": necessity.value,
        "withholding_contribution": _json_value(link.withholding_contribution),
        "withholding_authority": link.withholding_authority,
        "authority_correspondence": _json_value(link.authority_correspondence),
        "protective_and_withholding_authority": actor_relation,
        "routes": routes, "route_coverage": _json_value(link.route_coverage),
        "available_substitute_counterevidence": route_counter.value,
        "gates": {name: state.value for name, state in gates.items()},
        "blocked_by": [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
        "conditional_withholding_to_named_option_loss": named,
        "conditional_withholding_to_domain_contraction": whole,
        "shielding": (shielding_opportunity_report(link.shielding)
                      if link.shielding is not None else None),
        "actual_consent": "UNKNOWN", "innocence_rank": "UNKNOWN",
        "ethical_net": "UNKNOWN",
        "limitations": [
            "Every meaning, necessity and causal contribution finding is supplied, not verified.",
            "A competing route challenges exclusive necessity, not the whole informedness assessment.",
            "Opposed findings at one declared claim coordinate block a clean substitute.",
            "Shared reference names neither authenticate findings nor settle source independence.",
            "Route coverage is separately supplied; an empty route list is not proof of absence.",
            "A named shared authority does not show protection caused withholding.",
            "The path concerns one claim and one named option, not all information or opportunities.",
            "A named option can be lost while the whole domain is crossing or unknown.",
            "Revisability does not automatically restore access at the current observation.",
            "Native sufficient membership is not a criterion or gate for this path.",
            "Protective intent and reduced chaos exposure do not supply the withholding path.",
        ],
    }
