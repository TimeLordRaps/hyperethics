"""Shielding purpose, effects and contributions must remain distinct."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Evidence, EvidenceState, History
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.shielding import ShieldingIntervention, shielding_report

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:shielding",))


def intervention(before_corruption=S.REFUTED, after_corruption=S.REFUTED,
                 before_exposure=S.SUPPORTED, after_exposure=S.REFUTED, **changes):
    history = History(canonical_model(), "self-modeling-mind", "bounded interval")
    aspect = Aspect("trust", "Declared trust-related distortion and exposure")
    def snapshot(position, corruption, exposure):
        return Snapshot(history, position, (aspect,), (("trust", evidence(corruption)),),
                        (("trust", evidence(exposure)),))
    comparison = Comparison(snapshot(0, before_corruption, before_exposure),
                            snapshot(2, after_corruption, after_exposure), evidence())
    return replace(ShieldingIntervention("protect", "inherited-practice", 1, comparison,
                                        occurred=evidence()), **changes)


def test_less_exposure_does_not_establish_restoration():
    report = shielding_report(intervention())
    assert report["exposure_reduced"] == "SUPPORTED"
    assert report["corruption_reduced"] == "REFUTED"
    assert report["trajectory"]["restored_aspects"] == []


def test_uncorrupted_endpoint_can_coexist_with_restricted_horizons():
    report = shielding_report(intervention(opportunity_restricted=evidence()))
    assert report["trajectory"]["current_uncorrupted"] == "SUPPORTED"
    assert report["opportunity_restricted"]["state"] == "SUPPORTED"
    assert report["net_assessment"] == "UNKNOWN"


@pytest.mark.parametrize("intent", tuple(S))
def test_protective_intent_cannot_erase_restriction(intent):
    report = shielding_report(intervention(protective_intent=evidence(intent),
                                          opportunity_restricted=evidence(),
                                          restriction_contribution=evidence()))
    assert report["caused_opportunity_restriction"] == "SUPPORTED"


def test_observed_improvement_does_not_supply_causal_contribution():
    report = shielding_report(intervention(S.SUPPORTED, S.REFUTED))
    assert report["corruption_reduced"] == "SUPPORTED"
    assert report["caused_corruption_reduction"] == "UNKNOWN"
    assert report["caused_exposure_reduction"] == "UNKNOWN"


def test_more_exposure_without_corruption_remains_representable():
    report = shielding_report(intervention(before_exposure=S.REFUTED, after_exposure=S.SUPPORTED))
    assert report["exposure_reduced"] == "REFUTED"
    assert report["trajectory"]["current_uncorrupted"] == "SUPPORTED"


def test_changed_history_and_reverse_chronology_rejected():
    source = intervention()
    comparison = source.comparison
    with pytest.raises(ValueError, match="same exact history"):
        replace(source, comparison=replace(comparison, right=replace(
            comparison.right, history=replace(comparison.right.history, scope="other"))))
    with pytest.raises(ValueError, match="earlier"):
        replace(source, comparison=replace(comparison, left=comparison.right, right=comparison.left))


def test_changed_aspect_meaning_is_rejected():
    source = intervention()
    with pytest.raises(ValueError, match="aspect meanings"):
        replace(source.comparison, right=replace(source.comparison.right,
                aspects=(Aspect("trust", "Different meaning"),)))


@pytest.mark.parametrize("position", (0, 2, 3))
def test_intervention_must_be_between_observations(position):
    with pytest.raises(ValueError, match="between"):
        intervention(position=position)


def test_unknown_comparability_blocks_effect_claim():
    source = intervention()
    report = shielding_report(replace(source, comparison=replace(source.comparison, basis=Evidence()),
                                      exposure_contribution=evidence()))
    assert report["exposure_reduced"] == "UNKNOWN"
    assert report["caused_exposure_reduction"] == "UNKNOWN"
