"""Withholding, lost informed choice, and later wrongdoing remain separate claims."""

import json
from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness, ConductAccessLink
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, FormationLink, History
from hyperethics.formative_case import FormativeCase
from hyperethics.information_opportunity import (
    InformationOpportunityLink,
    information_opportunity_report,
)
from hyperethics.opportunity_order import OpportunityComparison
from hyperethics.responsibility import ConductAgency, ResponsibilityProfile
from hyperethics.world_contact import WorldContactCase

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:information-conduct",))


def case(*, retained=False, joint=S.UNKNOWN, scope="bounded school interval",
         act_position=3, with_act_link=True):
    from hyperethics.information_conduct import InformationConductCase

    history = History(canonical_model(), "high-tom-mind", scope, episodes=(
        Episode("chaos", 0, "inherited-practice", "open-system",
                chaos=evidence(), unnecessary=evidence(), authority_contribution=evidence(),
                corruption=evidence(), chaos_contribution=evidence(),
                negative_intent=evidence(S.REFUTED)),
        Episode("after", 2, "inherited-practice", "open-system",
                negative_intent=evidence(S.REFUTED)),
    ))
    contact = WorldContactCase(
        history, "after", "withheld-provision", "full-account",
        "Accurate account needed to assess study", "Exposure avoided earlier",
        claim_accuracy=evidence(),
        claim_received=evidence(S.SUPPORTED if retained else S.REFUTED),
        claim_understood=evidence(S.SUPPORTED if retained else S.REFUTED),
        provision_relevance=evidence(),
        authority_withholding=evidence(S.REFUTED if retained else S.SUPPORTED),
    )

    def inventory(key, informed):
        witness = AccessWitness(history, key, "study", "Pursue study",
                                means=evidence(), constraints_satisfied=evidence(),
                                informed=evidence(informed), meaningful_refusal=evidence())
        return AccessInventory(history, key, "Declared study decision",
                               (witness,), coverage_complete=evidence())

    opportunities = OpportunityComparison(
        inventory("chaos", S.SUPPORTED),
        inventory("after", S.SUPPORTED if retained else S.REFUTED), evidence(),
    )
    information = InformationOpportunityLink(
        contact, opportunities, "study", meaning_correspondence=evidence(),
        claim_required=evidence(), withholding_contribution=evidence(),
        withholding_authority="inherited-practice", authority_correspondence=evidence(),
    )
    conduct = Conduct("later-wrongdoing", act_position,
                      wrongdoing=evidence(), harm=evidence())
    act_link = ConductAccessLink(
        opportunities.right, conduct, decision_correspondence=evidence(),
        conditions_applicable=Evidence(), coverage_applicable=evidence(),
    ) if with_act_link else None
    formative = FormativeCase(
        history, conduct,
        chaos_links=(FormationLink(history, conduct, "chaos", evidence()),),
        conduct_access_links=(act_link,) if act_link is not None else (),
    )
    profile = ResponsibilityProfile(
        formative, ConductAgency(history, conduct, "Named harm",
                                 awareness=evidence(), behavioral_control=evidence()),
    )
    return InformationConductCase(
        information, profile, joint_path_to_conduct=evidence(joint) if joint is not S.UNKNOWN
        else Evidence(), at_act=act_link,
    )


def test_local_paths_and_benign_intent_do_not_supply_the_joint_path():
    from hyperethics.information_conduct import information_conduct_report

    report = information_conduct_report(case())
    assert report["information"]["conditional_withholding_to_named_option_loss"] == "SUPPORTED"
    assert report["responsibility"]["case"]["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert report["later_conduct"]["wrongdoing"] == "SUPPORTED"
    assert report["after_inventory_at_act"]["free_informed_option_at_act"] == "UNKNOWN"
    assert report["joint_path_to_conduct"]["state"] == "UNKNOWN"
    assert report["withholding_shaped_wrongdoing"] == "UNKNOWN"
    assert report["before_episode_negative_intent"] == "REFUTED"
    assert report["recorded_authority_name_relation"] == "SAME"
    assert report["withholding_negative_intent"] == "UNKNOWN"
    assert report["harm"] == "SUPPORTED"
    assert report["culpability"] == report["ethical_net"] == "UNKNOWN"
    assert report["authorizes_external_action"] is False
    json.dumps(report)


@pytest.mark.parametrize("joint,expected", (
    (S.SUPPORTED, "SUPPORTED"), (S.REFUTED, "REFUTED"),
    (S.UNKNOWN, "UNKNOWN"), (S.CONFLICTED, "CONFLICTED"),
))
def test_whole_path_is_independent_and_conditional(joint, expected):
    from hyperethics.information_conduct import information_conduct_report

    report = information_conduct_report(case(joint=joint))
    assert report["withholding_shaped_wrongdoing"] == expected
    assert report["harm"] == "SUPPORTED"
    assert report["culpability"] == report["ethical_net"] == "UNKNOWN"


def test_retained_claim_refutes_the_named_loss_even_with_a_joint_claim():
    from hyperethics.information_conduct import information_conduct_report

    source = case(retained=True, joint=S.SUPPORTED)
    assert information_opportunity_report(source.information)[
        "conditional_withholding_to_named_option_loss"] == "REFUTED"
    report = information_conduct_report(source)
    assert report["withholding_shaped_wrongdoing"] == "REFUTED"
    assert report["dependency_tensions"] == [
        "joint_support_vs_refuted_withholding_to_option_loss"]
    assert report["harm"] == "SUPPORTED"


def test_semantically_unmatched_claim_cannot_become_a_conduct_cause():
    from hyperethics.information_conduct import information_conduct_report

    source = case(joint=S.SUPPORTED)
    mismatched = replace(source, information=replace(
        source.information, meaning_correspondence=evidence(S.REFUTED)))
    report = information_conduct_report(mismatched)
    assert report["information"]["conditional_withholding_to_named_option_loss"] == (
        "NOT_COMPARABLE")
    assert report["withholding_shaped_wrongdoing"] == "NOT_COMPARABLE"
    assert report["culpability"] == report["ethical_net"] == "UNKNOWN"


def test_distinct_recorded_authorities_do_not_transfer_intent():
    from hyperethics.information_conduct import information_conduct_report

    source = case(joint=S.SUPPORTED)
    other_actor = replace(source, information=replace(
        source.information, withholding_authority="outside-stewardship"))
    report = information_conduct_report(other_actor)
    assert report["recorded_authority_name_relation"] == "DIFFERENT"
    assert report["before_episode_negative_intent"] == "REFUTED"
    assert report["withholding_negative_intent"] == "UNKNOWN"
    assert report["withholding_shaped_wrongdoing"] == "SUPPORTED"


def test_exact_history_and_later_act_are_required():
    from hyperethics.information_conduct import InformationConductCase

    source = case()
    other = case(scope="other bounded interval")
    with pytest.raises(ValueError, match="different history"):
        replace(source, information=other.information)
    with pytest.raises(ValueError, match="later act"):
        case(act_position=2)
    assert type(source) is InformationConductCase


def test_at_act_access_is_optional_and_cannot_be_substituted():
    from hyperethics.information_conduct import information_conduct_report

    source = case(joint=S.SUPPORTED)
    absent = case(joint=S.SUPPORTED, with_act_link=False)
    assert information_conduct_report(absent)["after_inventory_at_act"] is None
    assert information_conduct_report(absent)["withholding_shaped_wrongdoing"] == "SUPPORTED"
    with pytest.raises(ValueError, match="after inventory"):
        replace(source, at_act=replace(source.at_act,
                                       inventory=source.information.opportunities.left))
