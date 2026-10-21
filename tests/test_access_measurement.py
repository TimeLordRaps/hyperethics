"""Access uncertainty must not become an unqualified measured change."""

import json
from dataclasses import replace
from fractions import Fraction
from itertools import product

import pytest

from hyperethics.access import AccessInventory, AccessWitness, DomainMembership
from hyperethics.consent import canonical_model
from hyperethics.finite_measure import (
    AlternativeMass,
    FiniteMeasure,
    MeasurementAssessment,
    ReachabilityChange,
)
from hyperethics.formation import Episode, Evidence, EvidenceState, History

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:access-measure",))


def fixture():
    from hyperethics.access_measurement import AccessMeasurementLink
    episodes = tuple(Episode(k, i, "inherited-practice", "open-system")
                     for i, k in enumerate(("before", "after")))
    history = History(canonical_model(), "self-modeling-mind", "scope", episodes=episodes)
    mass = FiniteMeasure("Declared unit", (AlternativeMass("study", "Pursue study", Fraction(3, 2)),))
    change = ReachabilityChange(history, "op-authority", "Domain change", 0, 1,
                                mass, frozenset(), frozenset({"study"}))
    def inventory(key, state):
        candidate = AccessWitness(history, key, "study", "Pursue study", means=ev(state),
                                  constraints_satisfied=ev(), informed=ev(), meaningful_refusal=ev())
        return AccessInventory(history, key, "Study options", (candidate,), ev())
    link = AccessMeasurementLink(change, inventory("before", S.REFUTED), inventory("after", S.SUPPORTED),
                                 "practical", before_correspondence=ev(), after_correspondence=ev())
    a = MeasurementAssessment(change, alternative_identity=ev(), coverage_complete=ev(), mass_interpretation=ev())
    return a, link


def report(a, link):
    from hyperethics.access_measurement import access_measurement_report
    return access_measurement_report(a.change, a, link)


def test_sources_supply_missing_reachability_without_supplying_ethical_value():
    a, link = fixture()
    r = json.loads(json.dumps(report(a, link)))
    assert r["input_measurement"]["measurement_applicability"] == "UNKNOWN"
    assert r["derived_reachability"] == "SUPPORTED"
    assert r["source_measurement"]["assessed_gain"] == "3/2"
    assert r["source_measurement"]["ethical_net_value"] == "UNKNOWN"


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.CONFLICTED,"CONFLICTED"),
                                           (S.REFUTED,"CONFLICTED")])
def test_uncertain_or_opposed_candidate_blocks_definite_gain(state, expected):
    a, link = fixture()
    after = replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(state)),))
    r = report(a, replace(link, after=after))
    assert r["derived_reachability"] == expected
    assert r["source_measurement"]["assessed_gain"] is None
    assert r["source_measurement"]["numerical"]["gain"] == "3/2"


@pytest.mark.parametrize("side", ("before", "after"))
@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_source_coverage_cannot_be_replaced_by_measurement_coverage(side, state):
    a, link = fixture()
    link = replace(link, **{side: replace(getattr(link, side), coverage_complete=ev(state))})
    r = report(a, link)
    assert r["derived_reachability"] == ("CONFLICTED" if state is S.CONFLICTED else "UNKNOWN")
    assert r["source_measurement"]["assessed_gain"] is None


@pytest.mark.parametrize("field", ("before_correspondence", "after_correspondence"))
def test_coordinate_matching_does_not_supply_semantic_correspondence(field):
    a, link = fixture()
    assert report(a, replace(link, **{field: Evidence()}))["derived_reachability"] == "UNKNOWN"


def test_practical_and_free_informed_axes_are_distinct():
    a, link = fixture()
    after = replace(link.after, candidates=(replace(link.after.candidates[0], meaningful_refusal=Evidence()),))
    link = replace(link, after=after)
    assert report(a, link)["derived_reachability"] == "SUPPORTED"
    assert report(a, replace(link, axis="free_informed"))["derived_reachability"] == "UNKNOWN"


def test_membership_evidence_remains_load_bearing():
    a, link = fixture()
    membership = DomainMembership(link.after, "study", ev(S.UNKNOWN))
    r = report(a, replace(link, after_memberships=(membership,)))
    assert r["derived_reachability"] == "UNKNOWN"
    assert r["after_source"]["membership_mode"] == "ASSESSED"


def test_supplied_reachability_refutation_is_not_overwritten_by_sources():
    a, link = fixture()
    r = report(replace(a, reachability_supported=ev(S.REFUTED)), link)
    assert r["derived_reachability"] == "SUPPORTED"
    assert r["source_measurement"]["measurement_applicability"] == "CONFLICTED"
    assert r["input_measurement"]["findings"]["reachability_supported"]["state"] == "REFUTED"


def test_source_does_not_supply_mass_interpretation_or_identity():
    a, link = fixture()
    for field in ("alternative_identity", "coverage_complete", "mass_interpretation"):
        assert report(replace(a, **{field: Evidence()}), link)["source_measurement"]["assessed_gain"] is None


def test_changed_change_or_mismatched_source_coordinate_definition_rejects():
    from hyperethics.access_measurement import access_measurement_report
    a, link = fixture()
    changed = replace(a.change, context="different context")
    with pytest.raises(ValueError, match="different change"):
        access_measurement_report(changed, replace(a, change=changed), link)
    with pytest.raises(ValueError):
        replace(link, before=link.after)
    with pytest.raises(ValueError):
        replace(link, after=replace(link.after, candidates=(replace(link.after.candidates[0], definition="Other meaning"),)))
    with pytest.raises(ValueError):
        replace(link, axis="cardinal")


def test_all_two_observation_candidate_states_preserve_unknown_and_disagreement():
    a, link = fixture()
    for left, right in product(S, repeat=2):
        before = replace(link.before, candidates=(replace(link.before.candidates[0], means=ev(left)),))
        after = replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(right)),))
        expected = ("CONFLICTED" if S.CONFLICTED in (left, right) or left is S.SUPPORTED or right is S.REFUTED
                    else "UNKNOWN" if S.UNKNOWN in (left, right) else "SUPPORTED")
        r = report(replace(a, reachability_supported=ev()), replace(link, before=before, after=after))
        assert r["derived_reachability"] == expected
        assert r["source_measurement"]["assessed_gain"] == ("3/2" if expected == "SUPPORTED" else None)


def test_refuted_correspondence_does_not_establish_absence():
    a, link = fixture()
    r = report(a, replace(link, after_correspondence=ev(S.REFUTED)))
    assert r["derived_reachability"] == "UNKNOWN"
    assert r["after_observation"]["definite_listed_set"] == ["study"]


def test_supplied_episode_disagreement_remains_visible_and_blocks_projection():
    a, link = fixture()
    old = a.change.history
    history = replace(old, episodes=(old.episodes[0], replace(old.episodes[1], available_opportunity=ev(S.REFUTED))))
    change = replace(a.change, history=history)
    def rebind(inventory):
        return replace(inventory, history=history,
                       candidates=tuple(replace(c, history=history) for c in inventory.candidates))
    link = replace(link, change=change, before=rebind(link.before),
                   after=replace(rebind(link.after), episode_correspondence=ev()))
    r = report(replace(a, change=change), link)
    assert r["after_source"]["episode_access_consistency"] == "DISAGREEMENT"
    assert r["derived_reachability"] == "CONFLICTED"


def bridge_fixture():
    from hyperethics.space_snapshot_bridge import SpaceBridgeAssessment, SpaceSnapshotPair

    assessment, link = fixture()
    pair = SpaceSnapshotPair(assessment.change, assessment.change.history.base, link.axis)
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev(),
                                   transition_supported=ev(), representation_supported=ev())
    return assessment, link, pair, bridge


def bridge_report(assessment, link, pair, bridge):
    from hyperethics.space_snapshot_bridge import snapshot_access_bridge_report

    return snapshot_access_bridge_report(assessment.change, assessment, pair, bridge, link)


def test_access_sources_supply_only_the_missing_reachability_bridge_gate():
    from hyperethics.space_snapshot_bridge import snapshot_bridge_report

    assessment, link, pair, bridge = bridge_fixture()
    assert snapshot_bridge_report(assessment.change, assessment, pair, bridge)[
        'strict_set_case']['conditional_case_status'] == 'UNKNOWN'
    result = bridge_report(assessment, link, pair, bridge)
    assert result['source_access_report']['derived_reachability'] == 'SUPPORTED'
    assert result['source_access_report']['input_measurement']['findings'][
        'reachability_supported']['state'] == 'UNKNOWN'
    assert result['strict_set_case']['conditional_case_status'] == 'REFUTED'
    assert result['measured_change_case']['conditional_case_status'] == 'REFUTED'
    assert result['native_bridge_status'] == 'UNKNOWN'
    assert result['ethical_net_value'] == 'UNKNOWN'


@pytest.mark.parametrize('state,expected', ((S.UNKNOWN, 'UNKNOWN'),
                                            (S.CONFLICTED, 'CONFLICTED')))
def test_access_source_uncertainty_or_conflict_blocks_both_cases(state, expected):
    assessment, link, pair, bridge = bridge_fixture()
    after = replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(state)),))
    result = bridge_report(assessment, replace(link, after=after), pair, bridge)
    assert result['strict_set_case']['conditional_case_status'] == expected
    assert result['measured_change_case']['conditional_case_status'] == expected
    assert result['source_access_report']['after_observation']['observation_support'] == expected


def test_opposed_supplied_reachability_conflicts_with_supported_access_sources():
    assessment, link, pair, bridge = bridge_fixture()
    assessment = replace(assessment, reachability_supported=ev(S.REFUTED))
    result = bridge_report(assessment, link, pair, bridge)
    assert result['source_access_report']['derived_reachability'] == 'SUPPORTED'
    assert result['source_access_report']['source_measurement']['findings'][
        'reachability_supported']['state'] == 'CONFLICTED'
    assert result['strict_set_case']['conditional_case_status'] == 'CONFLICTED'


def test_supplied_support_cannot_override_unknown_source_or_mass_interpretation():
    assessment, link, pair, bridge = bridge_fixture()
    assessment = replace(assessment, reachability_supported=ev(), mass_interpretation=Evidence())
    after = replace(link.after, candidates=(replace(link.after.candidates[0], means=Evidence()),))
    result = bridge_report(assessment, replace(link, after=after), pair, bridge)
    assert result['strict_set_case']['raw_condition'] is False
    assert result['strict_set_case']['conditional_case_status'] == 'UNKNOWN'
    assert result['measured_change_case']['conditional_case_status'] == 'UNKNOWN'
    assert 'after_observation' in result['strict_set_case']['blocked_by']
    assert 'mass_interpretation' in result['measured_change_case']['blocked_by']


def test_access_bridge_rejects_axis_or_change_mismatch():
    assessment, link, pair, bridge = bridge_fixture()
    with pytest.raises(ValueError, match='axis'):
        bridge_report(assessment, replace(link, axis='free_informed'), pair, bridge)
    changed = replace(assessment.change, context='other')
    with pytest.raises(ValueError, match='different change'):
        bridge_report(assessment, replace(link, change=changed), pair, bridge)
