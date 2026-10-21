"""A recorded formative path needs separate causal and normative premises."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import (
    EPISODE_FINDINGS,
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    FormationLink,
    History,
)
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.formative_case import FormativeCase
from hyperethics.history_correspondence import FacetCorrespondence, HistoryCorrespondence
from hyperethics.net_formation import (
    AspectComponent,
    ComparisonFrame,
    ComponentComparison,
    ComponentDirection,
    ComponentRelation,
    HistoricalPathComponent,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState
R = ComponentRelation
D = ComponentDirection


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:historical-path-net",))


def paired(*, same_path=False):
    model = canonical_model()
    left_episode = Episode(
        "formation", 0, "inherited-practice", "open-system",
        chaos=evidence(), unnecessary=evidence(), authority_contribution=evidence(),
        corruption=evidence(), chaos_contribution=evidence(),
        negative_intent=evidence(S.REFUTED),
    )
    right_episode = replace(
        left_episode,
        chaos=evidence(S.REFUTED), unnecessary=evidence(S.REFUTED),
        authority_contribution=evidence(S.REFUTED), corruption=evidence(S.REFUTED),
        chaos_contribution=evidence(S.REFUTED), pleasure_of_order=evidence(),
        comfort_of_opportunity=evidence(),
    ) if not same_path else left_episode
    left = History(model, "self-modeling-mind", "left declared interval",
                   evidence(), evidence(), (left_episode,))
    right = History(model, "self-modeling-mind", "right declared interval",
                    evidence(), evidence(), (right_episode,))
    conduct = Conduct("same-act", 2, wrongdoing=evidence(), harm=evidence())

    def case(history):
        return FormativeCase(history, conduct, chaos_links=(
            FormationLink(history, conduct, "formation", evidence()),))

    frame = ComparisonFrame(case(left), case(right), "Same act; declared formative paths")
    facets = tuple(FacetCorrespondence(name, f"left {name}", f"right {name}", evidence())
                   for name in EPISODE_FINDINGS)
    source = HistoryCorrespondence(
        left, right, "Compare the formative paths relevant to this act",
        "The intervals answer the same bounded question",
        "Their relative episode ranks correspond",
        "Each named facet has the assessed common meaning",
        "Authority names can be abstracted for this facet pattern",
        "System names can be abstracted for this facet pattern",
        scope_alignment=evidence(), temporal_alignment=evidence(),
        facet_interpretation=evidence(), authority_role_abstraction=evidence(),
        system_role_abstraction=evidence(), facet_correspondences=facets,
    )
    current = Aspect("current", "Current corruption and exposure")

    def snapshot(history):
        return Snapshot(history, 1, (current,), (("current", evidence(S.REFUTED)),),
                        (("current", evidence(S.REFUTED)),))

    aspects = Comparison(snapshot(left), snapshot(right), evidence())
    current_component = AspectComponent(
        frame, "current", "Current declared corruption", D.LOWER_PREFERRED,
        aspects, "corruption", evidence(), evidence(),
    )
    effect = ComponentComparison(
        frame, "path", "Adverse formative effect attributable to the compared path",
        D.LOWER_PREFERRED, R.LEFT_MORE, evidence(), evidence(),
    )
    path_component = HistoricalPathComponent(effect, source, evidence(), evidence())
    return frame, current_component, path_component


def result(*, same_path=False, **changes):
    frame, current, path = paired(same_path=same_path)
    path = replace(path, **changes)
    return net_comparison_report(NetComparison(frame, (current, path), evidence(), evidence()))


def test_matched_historical_effect_can_conditionally_change_weak_net_order():
    report = result()
    assert report["cases"]["left"]["harm"] == report["cases"]["right"]["harm"] == (
        "SUPPORTED")
    assert report["cases"]["equal_harm"] == "UNKNOWN"
    assert report["components"][0]["oriented_relation"] == "EQUAL"
    path = report["components"][1]
    assert path["source_report"]["comparable_joint_facet_difference"] == "PRESENT"
    assert path["oriented_relation"] == "RIGHT"
    assert report["supplied_difference_witness_components"] == ["path"]
    assert report["whole_scope_relation"] == "RIGHT_NO_WORSE"
    assert report["strict_net_benefit"] == report["relative_culpability"] == "UNKNOWN"


@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED))
def test_recorded_path_without_causal_support_does_not_enter_net_order(state):
    report = result(causal_contribution=evidence(state))
    assert report["components"][1]["source_report"][
        "comparable_joint_facet_difference"] == "PRESENT"
    assert report["components"][1]["oriented_relation"] == "UNKNOWN"
    assert report["supplied_difference_witness_components"] == []
    assert report["whole_scope_relation"] == "UNKNOWN"


def test_missing_facet_correspondence_blocks_effect_despite_supplied_cause():
    frame, current, path = paired()
    source = replace(path.source,
                     facet_correspondences=path.source.facet_correspondences[:-1])
    report = net_comparison_report(NetComparison(
        frame, (current, replace(path, source=source)), evidence(), evidence()))
    assert report["components"][1]["source_report"][
        "comparable_joint_facet_difference"] == "UNKNOWN"
    assert report["whole_scope_relation"] == "UNKNOWN"


def test_unknown_preference_keeps_effect_difference_but_blocks_ethical_order():
    frame, current, path = paired()
    path = replace(path, effect=replace(path.effect, direction_basis=Evidence()))
    report = net_comparison_report(NetComparison(frame, (current, path), evidence(), evidence()))
    assert report["supplied_difference_witness_components"] == ["path"]
    assert report["whole_scope_relation"] == "UNKNOWN"
    assert report["strict_net_benefit"] == "UNKNOWN"


def test_no_recorded_path_difference_does_not_prove_equal_effect():
    report = result(same_path=True)
    assert report["components"][1]["source_report"][
        "comparable_joint_facet_difference"] == "NOT_DETECTED"
    assert report["supplied_difference_witness_components"] == []
    assert report["whole_scope_relation"] == "UNKNOWN"


def test_refuted_semantic_alignment_blocks_a_favorable_effect():
    frame, current, path = paired()
    source = replace(path.source, facet_interpretation=evidence(S.REFUTED))
    report = net_comparison_report(NetComparison(
        frame, (current, replace(path, source=source)), evidence(), evidence()))
    assert report["components"][1]["source_report"][
        "comparable_joint_facet_difference"] == "NOT_COMPARABLE"
    assert report["supplied_difference_witness_components"] == []
    assert report["whole_scope_relation"] == "NOT_COMPARABLE"


@pytest.mark.parametrize("relation", (R.CONFLICTED, R.NOT_COMPARABLE))
def test_invalid_effect_relation_survives_an_unknown_causal_premise(relation):
    frame, current, path = paired()
    path = replace(path, effect=replace(path.effect, relation=relation),
                   causal_contribution=Evidence())
    report = net_comparison_report(NetComparison(frame, (current, path), evidence(), evidence()))
    assert report["components"][1]["oriented_relation"] == relation.value
    assert report["whole_scope_relation"] == relation.value


def test_changed_history_or_equal_effect_claim_rejects_path_component():
    _, _, path = paired()
    with pytest.raises(ValueError, match="histories"):
        replace(path, source=replace(path.source,
                                     right=replace(path.source.right, scope="changed")))
    with pytest.raises(ValueError, match="difference"):
        replace(path, effect=replace(path.effect, relation=R.EQUAL))


def test_second_label_for_one_path_effect_does_not_create_strict_or_cardinal_gain():
    frame, _, path = paired()
    alias = replace(path.effect, key="path-alias",
                    meaning="Second label for the same adverse formative effect")
    report = net_comparison_report(NetComparison(frame, (path, alias), evidence(), evidence()))
    assert [item["oriented_relation"] for item in report["components"]] == ["RIGHT", "RIGHT"]
    assert report["supplied_difference_witness_components"] == ["path", "path-alias"]
    assert report["whole_scope_relation"] == "RIGHT_NO_WORSE"
    assert report["strict_net_benefit"] == report["cardinal_net_difference"] == "UNKNOWN"


def test_opposed_preferences_for_one_path_effect_are_a_declared_crossing():
    frame, _, path = paired()
    alias = replace(path.effect, key="opposed-path-label",
                    meaning="Same adverse formative effect under opposed preference",
                    direction=D.HIGHER_PREFERRED)
    report = net_comparison_report(NetComparison(frame, (path, alias), evidence(), evidence()))
    assert report["crossing_witness_components"] == ["opposed-path-label", "path"]
    assert report["whole_scope_relation"] == "CROSSING"
    assert report["strict_net_benefit"] == report["relative_culpability"] == "UNKNOWN"
