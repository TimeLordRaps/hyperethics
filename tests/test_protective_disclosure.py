"""Matched protective variants must expose information and risk tradeoffs."""

import importlib.util
from dataclasses import dataclass, replace
from pathlib import Path

import pytest

from hyperethics.consent import canonical_model, is_model
from hyperethics.formation import Evidence, EvidenceState
from hyperethics.net_formation import ComponentRelation
from hyperethics.protective_disclosure import (
    ProtectiveDisclosureComparison,
    protective_disclosure_report,
)

S = EvidenceState
R = ComponentRelation


@dataclass(frozen=True)
class NativeCandidate:
    """Type-correct proposed association; it supplies no semantic bridge."""

    option: str
    medium: str
    freedom: str
    removal: str


def candidate_is_typed(pair, candidate):
    model = pair.with_information.contact.history.base
    return (candidate.option == pair.with_information.alternative
            and candidate.medium == pair.with_information.contact.history.subject
            and candidate.freedom in model.freedoms
            and candidate.removal in model.removals)


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:protective-disclosure",))


def _information_fixture():
    path = Path(__file__).with_name("test_information_opportunity.py")
    spec = importlib.util.spec_from_file_location("information_case_fixture", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.linked_case


def branch(*, informed, after_key, crossing=False, base=None):
    source = _information_fixture()(retained=informed, crossing=crossing, base=base)
    if informed and crossing:
        right = replace(source.opportunities.right, candidates=tuple(
            replace(candidate, informed=evidence(S.REFUTED))
            if candidate.alternative == "apply" else candidate
            for candidate in source.opportunities.right.candidates))
        opportunities = replace(source.opportunities, right=right)
        source = replace(source, opportunities=opportunities,
                         shielding=replace(source.shielding, opportunities=opportunities))

    old = source.contact.history
    history = replace(old, episodes=(old.episodes[0],
                                    replace(old.episodes[1], key=after_key)))

    def inventory(item):
        key = after_key if item.episode_key == "after" else item.episode_key
        return replace(item, history=history, episode_key=key, candidates=tuple(
            replace(candidate, history=history, episode_key=key)
            for candidate in item.candidates))

    opportunities = replace(source.opportunities,
                            left=inventory(source.opportunities.left),
                            right=inventory(source.opportunities.right))
    intervention = source.shielding.intervention
    comparison = intervention.comparison
    comparison = replace(comparison,
                         left=replace(comparison.left, history=history),
                         right=replace(comparison.right, history=history))
    intervention = replace(intervention, comparison=comparison)
    shielding = replace(source.shielding, intervention=intervention,
                        opportunities=opportunities)
    return replace(source, contact=replace(source.contact, history=history,
                                           episode_key=after_key),
                   opportunities=opportunities, shielding=shielding)


def matched(*, risk=R.EQUAL, crossing=False, base=None, **changes):
    pair = ProtectiveDisclosureComparison(
        branch(informed=True, after_key="after-informed", crossing=crossing,
               base=base),
        branch(informed=False, after_key="after-withheld", crossing=crossing,
               base=base),
        "Both policies address the same authority-chaos exposure and study decision",
        "Risk of disclosure to other declared freedoms",
        risk,
        counterfactual_alignment=evidence(), feasible_pair=evidence(),
        protection_equivalence=evidence(), opportunity_correspondence=evidence(),
        risk_comparison_basis=evidence(), risk_scope_complete=evidence(),
        risk_direction_basis=evidence(),
        preference_for_safe_informed_freedom=evidence(),
    )
    return replace(pair, **changes)


def test_equal_protection_and_no_extra_risk_give_conditional_no_worse_result():
    result = protective_disclosure_report(matched())
    assert result["with_information"]["shielding"]["shielding"][
        "caused_exposure_reduction"] == "SUPPORTED"
    assert result["withheld"]["shielding"]["shielding"][
        "caused_exposure_reduction"] == "SUPPORTED"
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "LEFT_NO_WORSE"
    assert result["conditional_withholding_explanation"] == "SUPPORTED"
    assert result["strict_net_benefit"] == result["actual_consent"] == "UNKNOWN"
    assert result["authority_action_warrant"] == "UNKNOWN"


def test_disclosure_risk_crosses_the_information_advantage_without_net_score():
    result = protective_disclosure_report(matched(risk=R.LEFT_MORE))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "CROSSING"
    assert result["strict_net_benefit"] == result["cardinal_net_difference"] == "UNKNOWN"


def test_risk_difference_without_preferred_direction_cannot_be_called_crossing():
    result = protective_disclosure_report(matched(
        risk=R.LEFT_MORE, risk_direction_basis=Evidence()))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "UNKNOWN"
    assert "risk_direction_basis" in result["blocked_by"]


def test_information_advantage_without_preference_does_not_set_outcome_order():
    result = protective_disclosure_report(matched(
        preference_for_safe_informed_freedom=Evidence()))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "UNKNOWN"
    assert "preference_for_safe_informed_freedom" in result["blocked_by"]


def test_missing_risk_coverage_blocks_whole_outcome_promotion():
    result = protective_disclosure_report(matched(risk_scope_complete=Evidence()))
    assert result["paired_opportunities"]["listed_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "UNKNOWN"
    assert "risk_scope_complete" in result["blocked_by"]


@pytest.mark.parametrize("premise,expected", (
    ("risk_comparison_basis", "UNKNOWN"),
    ("risk_scope_complete", "UNKNOWN"),
    ("risk_direction_basis", "NOT_COMPARABLE"),
))
def test_refuted_risk_premise_keeps_its_own_epistemic_meaning(premise, expected):
    """Invalid direction blocks ordering; unsupported relation/scope stay unknown."""
    result = protective_disclosure_report(matched(**{premise: evidence(S.REFUTED)}))
    assert result["conditional_declared_outcome_relation"] == expected
    assert premise in result["blocked_by"]
    assert result["strict_net_benefit"] == "UNKNOWN"


def test_crossing_opportunity_sets_block_single_option_dominance():
    result = protective_disclosure_report(matched(crossing=True))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "INCOMPARABLE")
    assert result["conditional_declared_outcome_relation"] == "CROSSING"
    assert result["strict_net_benefit"] == "UNKNOWN"


def test_standing_is_not_inferred_from_protection_or_preference():
    result = protective_disclosure_report(matched(authority_standing=Evidence()))
    assert result["conditional_declared_outcome_relation"] == "LEFT_NO_WORSE"
    assert result["authority_standing"]["state"] == "UNKNOWN"
    assert result["authority_action_warrant"] == "UNKNOWN"


def test_changed_claim_or_missing_shielding_rejects_pair_reuse():
    source = matched()
    with pytest.raises(ValueError, match="claim"):
        replace(source, withheld=replace(source.withheld, contact=replace(
            source.withheld.contact, claim_definition="Different claim")))
    with pytest.raises(ValueError, match="shielding"):
        replace(source, withheld=replace(source.withheld, shielding=None))


def test_refuted_protection_equivalence_does_not_relabel_information_gain_as_net():
    result = protective_disclosure_report(matched(
        protection_equivalence=evidence(S.REFUTED)))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "NOT_COMPARABLE"
    assert result["strict_net_benefit"] == "UNKNOWN"


def test_declared_information_branch_with_refuted_receipt_cannot_win_by_label():
    pair = matched()
    left = replace(pair.with_information, contact=replace(
        pair.with_information.contact, claim_received=evidence(S.REFUTED)))
    result = protective_disclosure_report(replace(pair, with_information=left))
    assert result["paired_opportunities"]["domain_free_informed_relation"] == (
        "RIGHT_STRICT_SUBSET")
    assert result["conditional_declared_outcome_relation"] == "NOT_COMPARABLE"
    assert "left_claim_received" in result["blocked_by"]


def test_declared_withholding_branch_with_refuted_authority_path_cannot_count():
    pair = matched()
    right = replace(pair.withheld, contact=replace(
        pair.withheld.contact, authority_withholding=evidence(S.REFUTED)))
    result = protective_disclosure_report(replace(pair, withheld=right))
    assert result["conditional_declared_outcome_relation"] == "NOT_COMPARABLE"
    assert "right_authority_withholding" in result["blocked_by"]


@pytest.mark.parametrize("risk,expected", (
    (R.EQUAL, "LEFT_NO_WORSE"),
    (R.LEFT_MORE, "CROSSING"),
))
def test_native_limits_can_change_while_applied_protection_and_opportunity_hold(
    risk, expected,
):
    native_positive = canonical_model()
    native_negative = replace(
        native_positive, name="different-native-limits",
        provides_freedom=frozenset({("high-tom-mind", "guarded-freedom")}),
        ultimate_good=frozenset(),
        justification_of=(("unjustified-removal", "risk-reduction"),
                          ("safety-removal", "definitional-safety")),
        net_negative=frozenset(),
    )
    assert is_model(native_positive) and is_model(native_negative)
    positive_pair = matched(base=native_positive, risk=risk)
    negative_pair = matched(base=native_negative, risk=risk)
    candidate = NativeCandidate("study", "high-tom-mind", "specified-freedom",
                                "unjustified-removal")
    assert candidate_is_typed(positive_pair, candidate)
    assert candidate_is_typed(negative_pair, candidate)
    assert not candidate_is_typed(positive_pair, replace(candidate, freedom="not-native"))
    positive = protective_disclosure_report(positive_pair)
    negative = protective_disclosure_report(negative_pair)
    assert (positive["conditional_declared_outcome_relation"]
            == negative["conditional_declared_outcome_relation"] == expected)
    assert (positive["conditional_withholding_explanation"]
            == negative["conditional_withholding_explanation"] == "SUPPORTED")
    assert positive["gates"] == negative["gates"]
    assert (positive["paired_opportunities"]["domain_free_informed_relation"]
            == negative["paired_opportunities"]["domain_free_informed_relation"]
            == "RIGHT_STRICT_SUBSET")
    assert ("high-tom-mind", "specified-freedom") in native_positive.ultimate_good
    assert ("high-tom-mind", "specified-freedom") not in native_negative.ultimate_good
    assert native_positive.justification("unjustified-removal") == "none"
    assert native_negative.justification("unjustified-removal") == "risk-reduction"
    assert "unjustified-removal" in native_positive.net_negative
    assert "unjustified-removal" not in native_negative.net_negative
    assert (positive["native_l4_removal_justification"]
            == negative["native_l4_removal_justification"] == "UNKNOWN")


def test_native_standing_can_change_without_authorizing_the_applied_action():
    with_standing = canonical_model()
    pair = ("inherited-practice", "open-system")
    without_standing = replace(with_standing, name="standing-absent",
                               standing=with_standing.standing - {pair})
    assert pair in with_standing.responsible
    assert pair in with_standing.standing and pair not in without_standing.standing
    assert is_model(with_standing) and is_model(without_standing)
    first = protective_disclosure_report(matched(base=with_standing))
    second = protective_disclosure_report(matched(base=without_standing))
    assert (first["conditional_declared_outcome_relation"]
            == second["conditional_declared_outcome_relation"] == "LEFT_NO_WORSE")
    assert first["authority_action_warrant"] == second["authority_action_warrant"] == "UNKNOWN"
