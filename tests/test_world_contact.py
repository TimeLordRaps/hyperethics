"""A specified truth encounter is not direct harm, consent or innocence loss."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.world_contact import WorldContactCase, world_contact_report

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:world-contact",))


def case(*, chaos=S.REFUTED, authority_contribution=S.UNKNOWN, **changes):
    history = History(
        canonical_model(), "high-tom-mind", "specified world-contact interval",
        baseline_uncorrupted=evidence(), coverage_complete=evidence(),
        episodes=(Episode(
            "encounter", 0, "inherited-practice", "open-system",
            chaos=evidence(chaos), authority_contribution=evidence(authority_contribution),
            corruption=evidence(S.REFUTED),
        ),),
    )
    return replace(WorldContactCase(
        history, "encounter", "given-provision", "partial-account",
        "Specified claim about the provision", "Specified real-world condition",
        claim_accuracy=evidence(), claim_received=evidence(), claim_understood=evidence(),
        provision_relevance=evidence(), direct_condition_experienced=evidence(S.REFUTED),
        choice_to_encounter=evidence(), meaningful_refusal=evidence(),
        revisit_available=evidence(), authority_withholding=evidence(S.REFUTED),
    ), **changes)


def test_accurate_information_can_be_encountered_without_direct_condition_or_corruption():
    report = world_contact_report(case())
    assert report["accurate_information_contact"] == "SUPPORTED"
    assert report["decision_relevant_information_contact"] == "SUPPORTED"
    assert report["direct_condition_contact"] == "REFUTED"
    assert report["episode_chaos"] == "REFUTED"
    assert "authority_chaos" not in report
    assert report["bounded_innocence"] == "SUPPORTED"
    assert report["model_informed_recorded"] == "RECORDED"
    assert report["model_sufficient_recorded"] == "NOT_RECORDED"
    assert report["normative_information_sufficiency"] == "UNKNOWN"


def test_chaos_does_not_gain_authority_causation_from_the_episode_label():
    report = world_contact_report(case(chaos=S.SUPPORTED,
                                       authority_contribution=S.REFUTED))
    assert report["episode_chaos"] == "SUPPORTED"
    assert report["episode_authority_contribution"] == "REFUTED"
    assert report["episode"]["authority_contribution"]["state"] == "REFUTED"
    assert "authority_chaos" not in report
    assert report["bounded_innocence"] == "SUPPORTED"


def test_direct_condition_and_withholding_do_not_require_accurate_information():
    encounter = case(claim_received=evidence(S.REFUTED),
                     direct_condition_experienced=evidence(),
                     authority_withholding=evidence(),
                     choice_to_encounter=evidence(S.REFUTED),
                     meaningful_refusal=evidence(S.REFUTED))
    report = world_contact_report(encounter)
    assert report["accurate_information_contact"] == "REFUTED"
    assert report["direct_condition_contact"] == "SUPPORTED"
    assert report["encounter_agency"]["authority_withholding"]["state"] == "SUPPORTED"
    assert report["bounded_innocence"] == "SUPPORTED"
    assert report["actual_consent"] == report["ethical_net"] == "UNKNOWN"


def test_native_sufficient_record_does_not_supply_actual_consent_or_world_contact():
    encounter = case(provision="withheld-provision", information_state="full-account",
                     claim_received=Evidence(), direct_condition_experienced=Evidence())
    report = world_contact_report(encounter)
    assert report["model_informed_recorded"] == "RECORDED"
    assert report["model_sufficient_recorded"] == "RECORDED"
    assert report["accurate_information_contact"] == "UNKNOWN"
    assert report["actual_consent"] == "UNKNOWN"
    assert report["normative_information_sufficiency"] == "UNKNOWN"


def test_supplied_contact_does_not_insert_a_native_informed_relation():
    report = world_contact_report(case(information_state="full-account",
                                       choice_to_encounter=evidence(S.REFUTED)))
    assert report["accurate_information_contact"] == "SUPPORTED"
    assert report["model_informed_recorded"] == "NOT_RECORDED"
    assert report["encounter_agency"]["choice_to_encounter"]["state"] == "REFUTED"
    assert report["actual_consent"] == report["ethical_net"] == "UNKNOWN"


def test_claim_accuracy_and_relevance_are_independent_gates():
    inaccurate = world_contact_report(case(claim_accuracy=evidence(S.REFUTED)))
    irrelevant = world_contact_report(case(provision_relevance=evidence(S.REFUTED)))
    assert inaccurate["accurate_information_contact"] == "REFUTED"
    assert irrelevant["accurate_information_contact"] == "SUPPORTED"
    assert irrelevant["decision_relevant_information_contact"] == "REFUTED"


def test_exact_episode_and_native_carriers_are_required():
    with pytest.raises(ValueError, match="episode"):
        case(episode_key="other")
    with pytest.raises(ValueError, match="provision"):
        case(provision="other")
    with pytest.raises(ValueError, match="information state"):
        case(information_state="other")
