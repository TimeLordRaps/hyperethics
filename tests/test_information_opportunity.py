"""Protection and withheld information need independent opportunity links."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.information_opportunity import (
    AlternativeInformationRoute,
    InformationOpportunityLink,
    information_opportunity_report,
)
from hyperethics.opportunity_order import OpportunityComparison
from hyperethics.shielding import ShieldingIntervention, ShieldingOpportunityLink
from hyperethics.world_contact import WorldContactCase

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:information-opportunity",))


def linked_case(*, retained=False, crossing=False, with_shield=True, base=None):
    history = History(
        canonical_model() if base is None else base,
        "high-tom-mind", "bounded information and protection interval",
        baseline_uncorrupted=evidence(), coverage_complete=evidence(),
        episodes=(
            Episode("before", 0, "inherited-practice", "open-system",
                    chaos=evidence(), corruption=evidence(S.REFUTED)),
            Episode("after", 2, "inherited-practice", "open-system",
                    chaos=evidence(S.REFUTED), corruption=evidence(S.REFUTED)),
        ),
    )
    contact = WorldContactCase(
        history, "after", "withheld-provision", "full-account",
        "Accurate claim needed to assess the study option",
        "Direct condition avoided by protection",
        claim_accuracy=evidence(),
        claim_received=evidence(S.SUPPORTED if retained else S.REFUTED),
        claim_understood=evidence(S.SUPPORTED if retained else S.REFUTED),
        provision_relevance=evidence(),
        direct_condition_experienced=evidence(S.REFUTED),
        revisit_available=evidence(),
        authority_withholding=evidence(S.REFUTED if retained else S.SUPPORTED),
    )

    def witness(key, alternative, informed):
        return AccessWitness(history, key, alternative, f"Pursue {alternative}",
                             means=evidence(), constraints_satisfied=evidence(),
                             informed=evidence(informed), meaningful_refusal=evidence())

    def inventory(key, study_informed, other_informed):
        candidates = [witness(key, "study", study_informed)]
        if crossing:
            candidates.append(witness(key, "apply", other_informed))
        return AccessInventory(history, key, "Declared learning options",
                               tuple(candidates), evidence())

    opportunities = OpportunityComparison(
        inventory("before", S.SUPPORTED, S.REFUTED),
        inventory("after", S.SUPPORTED if retained else S.REFUTED, S.SUPPORTED),
        evidence(),
    )
    shield_link = None
    if with_shield:
        aspect = Aspect("trust", "Exposure to authority chaos and trust distortion")

        def snapshot(position, exposed):
            return Snapshot(history, position, (aspect,),
                            (("trust", evidence(S.REFUTED)),),
                            (("trust", evidence(exposed)),))

        shielding = ShieldingIntervention(
            "protect", "inherited-practice", 1,
            Comparison(snapshot(0, S.SUPPORTED), snapshot(2, S.REFUTED), evidence()),
            occurred=evidence(), protective_intent=evidence(),
            exposure_contribution=evidence(),
            opportunity_restricted=evidence(S.REFUTED if retained else S.SUPPORTED),
        )
        shield_link = ShieldingOpportunityLink(
            shielding, opportunities, "free_informed", evidence())
    return InformationOpportunityLink(
        contact, opportunities, "study", meaning_correspondence=evidence(),
        claim_required=evidence(), withholding_contribution=evidence(),
        shielding=shield_link, withholding_authority="inherited-practice",
        authority_correspondence=evidence(),
    )


def test_protection_and_withheld_claim_can_conditionally_contract_informed_options():
    report = information_opportunity_report(linked_case())
    assert report["contact"]["model_sufficient_recorded"] == "RECORDED"
    assert report["contact"]["decision_relevant_information_contact"] == "REFUTED"
    assert report["opportunities"]["domain_practical_relation"] == "EQUAL"
    assert report["opportunities"]["domain_free_informed_relation"] == "RIGHT_STRICT_SUBSET"
    assert report["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    assert report["conditional_withholding_to_domain_contraction"] == "SUPPORTED"
    assert report["shielding"]["shielding"]["caused_exposure_reduction"] == "SUPPORTED"
    assert report["shielding"]["caused_restriction_from_comparison"] == "UNKNOWN"
    assert report["actual_consent"] == report["ethical_net"] == "UNKNOWN"


def test_accessible_claim_leaves_protection_but_refutes_information_loss():
    report = information_opportunity_report(linked_case(retained=True))
    assert report["shielding"]["shielding"]["caused_exposure_reduction"] == "SUPPORTED"
    assert report["opportunities"]["domain_free_informed_relation"] == "EQUAL"
    assert report["conditional_withholding_to_named_option_loss"] == "REFUTED"
    assert report["conditional_withholding_to_domain_contraction"] == "REFUTED"


def test_future_revisability_does_not_erase_current_loss_or_supply_causal_evidence():
    source = linked_case()
    assert source.contact.revisit_available.state is S.SUPPORTED
    report = information_opportunity_report(replace(
        source, withholding_contribution=Evidence()))
    assert report["conditional_withholding_to_named_option_loss"] == "UNKNOWN"
    assert information_opportunity_report(source)[
        "conditional_withholding_to_named_option_loss"] == "SUPPORTED"


def test_native_sufficiency_does_not_replace_a_missing_claim_requirement():
    report = information_opportunity_report(replace(linked_case(),
                                                  claim_required=Evidence()))
    assert report["contact"]["model_sufficient_recorded"] == "RECORDED"
    assert report["conditional_withholding_to_named_option_loss"] == "UNKNOWN"


def test_named_loss_survives_incomplete_domain_but_whole_contraction_does_not():
    source = linked_case(with_shield=False)
    incomplete = replace(source.opportunities,
                         right=replace(source.opportunities.right,
                                       coverage_complete=Evidence()))
    report = information_opportunity_report(replace(source, opportunities=incomplete))
    assert report["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    assert report["opportunities"]["listed_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert report["opportunities"]["domain_free_informed_relation"] == "UNKNOWN"
    assert report["conditional_withholding_to_domain_contraction"] == "UNKNOWN"


def test_named_loss_can_survive_crossing_domain_without_whole_contraction():
    report = information_opportunity_report(linked_case(crossing=True, with_shield=False))
    assert report["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    assert report["opportunities"]["domain_free_informed_relation"] == "INCOMPARABLE"
    assert report["conditional_withholding_to_domain_contraction"] == "REFUTED"


def test_semantic_mismatch_and_exact_coordinate_transfer_are_rejected():
    source = linked_case()
    mismatch = replace(source, meaning_correspondence=evidence(S.REFUTED))
    assert information_opportunity_report(mismatch)[
        "conditional_withholding_to_named_option_loss"] == (
        "NOT_COMPARABLE")
    with pytest.raises(ValueError, match="history"):
        replace(source, contact=replace(source.contact, history=replace(
            source.contact.history, scope="other interval")))
    with pytest.raises(ValueError, match="after episode"):
        replace(source, contact=replace(source.contact, episode_key="before"))
    with pytest.raises(ValueError, match="shielding"):
        replace(source, shielding=replace(source.shielding, axis="practical"))


def equivalent_route(source, *, episode_key="after", substitution=S.SUPPORTED,
                     retained=S.SUPPORTED):
    contact = replace(
        source.contact, episode_key=episode_key,
        claim_definition="Equivalent risk and benefit account from another source",
        claim_received=evidence(), claim_understood=evidence(),
        authority_withholding=evidence(S.REFUTED),
    )
    return AlternativeInformationRoute(
        "independent-source", source.contact, contact,
        substitutes_for_claim=evidence(substitution),
        retained_at_observation=evidence(retained),
    )


def test_equivalent_received_route_conflicts_with_supported_exclusive_necessity():
    source = linked_case()
    report = information_opportunity_report(replace(
        source, alternative_routes=(equivalent_route(source),)))
    assert report["routes"][0]["effective_substitute_at_observation"] == "SUPPORTED"
    assert report["claim_necessity_after_routes"] == "CONFLICTED"
    assert report["conditional_withholding_to_named_option_loss"] == "CONFLICTED"
    assert report["left_option"]["free_informed_option"] == "SUPPORTED"
    assert report["right_option"]["free_informed_option"] == "REFUTED"
    assert report["ethical_net"] == "UNKNOWN"


def test_unproven_substitution_cannot_erase_supplied_necessity():
    source = linked_case()
    report = information_opportunity_report(replace(
        source, alternative_routes=(equivalent_route(source, substitution=S.UNKNOWN),)))
    assert report["routes"][0]["effective_substitute_at_observation"] == "UNKNOWN"
    assert report["claim_necessity_after_routes"] == "SUPPORTED"
    assert report["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    assert report["route_coverage"]["state"] == "UNKNOWN"


def test_future_route_does_not_erase_earlier_loss_but_records_later_recovery():
    source = linked_case(with_shield=False)
    old_history = source.contact.history
    history = replace(old_history, episodes=old_history.episodes + (
        Episode("future", 4, "inherited-practice", "open-system"),))

    def rebind(inventory):
        return replace(inventory, history=history, candidates=tuple(
            replace(candidate, history=history) for candidate in inventory.candidates))

    opportunities = replace(source.opportunities,
                            left=rebind(source.opportunities.left),
                            right=rebind(source.opportunities.right))
    source = replace(source, contact=replace(source.contact, history=history),
                     opportunities=opportunities)
    route = equivalent_route(source, episode_key="future")
    earlier = information_opportunity_report(replace(source, alternative_routes=(route,)))
    assert earlier["routes"][0]["effective_substitute_at_observation"] == "REFUTED"
    assert earlier["conditional_withholding_to_named_option_loss"] == "SUPPORTED"

    recovered = replace(opportunities.right, episode_key="future", candidates=tuple(
        replace(candidate, episode_key="future", informed=evidence())
        for candidate in opportunities.right.candidates))
    later_opportunities = replace(opportunities, left=opportunities.right, right=recovered)
    later = replace(source, contact=replace(source.contact, episode_key="future"),
                    opportunities=later_opportunities,
                    alternative_routes=(replace(route, target_contact=replace(
                        source.contact, episode_key="future")),))
    later_report = information_opportunity_report(later)
    assert later_report["routes"][0]["effective_substitute_at_observation"] == "SUPPORTED"
    assert later_report["opportunities"]["domain_free_informed_relation"] == (
        "LEFT_STRICT_SUBSET")
    assert later_report["conditional_withholding_to_named_option_loss"] == "REFUTED"
    assert later_report["ethical_net"] == "UNKNOWN"


def test_protective_and_withholding_authority_identity_is_explicit():
    source = linked_case()
    same = information_opportunity_report(source)
    assert same["protective_and_withholding_authority"] == "SAME"
    different = information_opportunity_report(replace(
        source, withholding_authority="outside-stewardship"))
    assert different["protective_and_withholding_authority"] == "DIFFERENT"
    assert different["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    unknown = information_opportunity_report(replace(
        source, withholding_authority=None, authority_correspondence=Evidence()))
    assert unknown["protective_and_withholding_authority"] == "UNKNOWN"
    assert unknown["conditional_withholding_to_named_option_loss"] == "UNKNOWN"
    assert unknown["shielding"]["shielding"]["caused_exposure_reduction"] == "SUPPORTED"


def test_alternate_route_must_bind_exact_history_and_unique_source():
    source = linked_case()
    route = equivalent_route(source)
    with pytest.raises(ValueError, match="route history"):
        replace(source, alternative_routes=(replace(
            route, contact=replace(route.contact, history=replace(
                route.contact.history, scope="another history"))),))
    with pytest.raises(ValueError, match="route target"):
        replace(source, contact=replace(source.contact,
                                        claim_definition="Different target claim"),
                alternative_routes=(route,))
    with pytest.raises(ValueError, match="duplicate route"):
        replace(source, alternative_routes=(route, route))
    with pytest.raises(ValueError, match="unknown withholding authority"):
        replace(source, withholding_authority="invented authority")


def test_inaccurate_or_unreceived_competing_claim_does_not_refute_necessity():
    source = linked_case()
    route = equivalent_route(source)
    for contact in (replace(route.contact, claim_accuracy=evidence(S.REFUTED)),
                    replace(route.contact, claim_received=evidence(S.UNKNOWN))):
        report = information_opportunity_report(replace(
            source, alternative_routes=(replace(route, contact=contact),)))
        assert report["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
        assert report["available_substitute_counterevidence"] == "UNKNOWN"


def test_exhaustive_refuted_routes_do_not_invent_a_missing_necessity_finding():
    source = linked_case()
    route = equivalent_route(source)
    inaccurate = replace(route, contact=replace(
        route.contact, claim_accuracy=evidence(S.REFUTED)))
    report = information_opportunity_report(replace(
        source, claim_required=Evidence(), route_coverage=evidence(),
        alternative_routes=(inaccurate,)))
    assert report["available_substitute_counterevidence"] == "REFUTED"
    assert report["claim_necessity_after_routes"] == "UNKNOWN"
    assert report["conditional_withholding_to_named_option_loss"] == "UNKNOWN"


def test_refuted_actor_correspondence_blocks_named_path_without_undoing_protection():
    source = linked_case()
    report = information_opportunity_report(replace(
        source, authority_correspondence=evidence(S.REFUTED)))
    assert report["conditional_withholding_to_named_option_loss"] == "REFUTED"
    assert report["protective_and_withholding_authority"] == "SAME"
    assert report["shielding"]["shielding"]["caused_exposure_reduction"] == "SUPPORTED"


def test_route_order_does_not_change_claim_conflict_or_hide_a_bad_route():
    source = linked_case()
    good = equivalent_route(source)
    bad = replace(good, key="inaccurate-source", contact=replace(
        good.contact, claim_accuracy=evidence(S.REFUTED)))
    first = information_opportunity_report(replace(
        source, alternative_routes=(good, bad), route_coverage=evidence()))
    reversed_order = information_opportunity_report(replace(
        source, alternative_routes=(bad, good), route_coverage=evidence()))
    for report in (first, reversed_order):
        assert report["available_substitute_counterevidence"] == "SUPPORTED"
        assert report["claim_necessity_after_routes"] == "CONFLICTED"
        assert report["conditional_withholding_to_named_option_loss"] == "CONFLICTED"
        assert {route["key"]: route["effective_substitute_at_observation"]
                for route in report["routes"]} == {
                    "independent-source": "SUPPORTED", "inaccurate-source": "REFUTED"}


def test_same_declared_claim_opposed_receipt_is_not_a_clean_substitute():
    source = linked_case()
    route = equivalent_route(source)
    same_claim = replace(route, contact=replace(
        route.contact, claim_definition=source.contact.claim_definition))
    report = information_opportunity_report(replace(
        source, alternative_routes=(same_claim,)))
    route_report = report["routes"][0]
    assert route_report["declared_same_claim_coordinate"] is True
    assert route_report["recorded_contact_tensions"] == [
        "claim_received", "claim_understood"]
    assert route_report["shared_contact_references"] == [
        "synthetic:information-opportunity"]
    assert route_report["effective_substitute_at_observation"] == "CONFLICTED"
    assert report["available_substitute_counterevidence"] == "CONFLICTED"
    assert report["contact"]["normative_information_sufficiency"] == "UNKNOWN"
    assert report["actual_consent"] == report["ethical_net"] == "UNKNOWN"


def test_reused_locator_across_different_declared_claims_is_not_itself_a_conflict():
    source = linked_case()
    report = information_opportunity_report(replace(
        source, alternative_routes=(equivalent_route(source),)))
    route_report = report["routes"][0]
    assert route_report["declared_same_claim_coordinate"] is False
    assert route_report["shared_contact_references"] == [
        "synthetic:information-opportunity"]
    assert route_report["recorded_contact_tensions"] == []
    assert route_report["effective_substitute_at_observation"] == "SUPPORTED"
    assert route_report["source_independence"] == "UNKNOWN"


def test_same_declared_claim_tension_persists_with_distinct_locators():
    source = linked_case()
    route = equivalent_route(source)
    independent_locator = ("synthetic:second-record",)
    contact = replace(
        route.contact, claim_definition=source.contact.claim_definition,
        claim_accuracy=Evidence(S.SUPPORTED, independent_locator),
        claim_received=Evidence(S.SUPPORTED, independent_locator),
        claim_understood=Evidence(S.SUPPORTED, independent_locator),
        provision_relevance=Evidence(S.SUPPORTED, independent_locator),
    )
    report = information_opportunity_report(replace(
        source, alternative_routes=(replace(route, contact=contact),)))
    assert report["routes"][0]["shared_contact_references"] == []
    assert report["routes"][0]["recorded_contact_tensions"] == [
        "claim_received", "claim_understood"]
    assert report["routes"][0]["effective_substitute_at_observation"] == "CONFLICTED"
    assert report["routes"][0]["source_independence"] == "UNKNOWN"
