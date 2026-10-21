"""Recorded episode patterns need semantic and temporal correspondence."""

import json
from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import EPISODE_FINDINGS, Episode, Evidence, EvidenceState, History
from hyperethics.history_correspondence import (
    FacetCorrespondence,
    HistoryCorrespondence,
    history_correspondence_report,
)

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:history-correspondence",))


def histories(*, right_authority="outside-stewardship",
              right_chaos=S.SUPPORTED, right_coverage=S.SUPPORTED):
    model = canonical_model()
    left = History(model, "self-modeling-mind", "left declared interval",
                   evidence(), evidence(), (
                       Episode("left-event", 0, "inherited-practice", "open-system",
                               chaos=evidence()),
                   ))
    right = History(model, "self-modeling-mind", "right declared interval",
                    evidence(), evidence(right_coverage), (
                        Episode("right-event", 9, right_authority, "open-system",
                                chaos=evidence(right_chaos)),
                    ))
    return left, right


def correspondence(**changes):
    left, right = histories()
    facets = tuple(FacetCorrespondence(
        name, f"left meaning of {name}", f"right meaning of {name}", evidence(),
    ) for name in EPISODE_FINDINGS)
    return replace(HistoryCorrespondence(
        left, right, "Compare declared formative facet patterns",
        "Both declared intervals cover the same formative question",
        "Relative episode ranks refer to comparable stages for this question",
        "Each episode facet uses the same operational meaning",
        "Authority names may be ignored for this facet-only question",
        "System names may be ignored for this facet-only question",
        scope_alignment=evidence(), temporal_alignment=evidence(),
        facet_interpretation=evidence(), authority_role_abstraction=evidence(),
        system_role_abstraction=evidence(),
        facet_correspondences=facets,
    ), **changes)


@pytest.mark.parametrize("field", (
    "scope_definition", "temporal_definition", "facet_definition",
    "authority_role_definition", "system_role_definition",
))
def test_supported_flags_need_explicit_comparison_definitions(field):
    assessment = correspondence()
    with pytest.raises(ValueError, match="nonempty string"):
        replace(assessment, **{field: ""})


def test_different_labels_can_share_a_scoped_facet_pattern_without_proving_equal_lives():
    assessment = correspondence()
    report = history_correspondence_report(assessment.left, assessment.right, assessment)
    assert report["raw_histories"]["recorded_joint_pattern_difference"] == "PRESENT"
    assert report["comparable_joint_facet_difference"] == "NOT_DETECTED"
    assert report["definitions"]["authority_role_definition"] == (
        "Authority names may be ignored for this facet-only question")
    assert report["causal_impact"] == report["ethical_net"] == "UNKNOWN"
    json.dumps(report)


def test_supported_broad_flags_do_not_replace_nine_facet_meaning_checks():
    assessment = correspondence(facet_correspondences=())
    report = history_correspondence_report(assessment.left, assessment.right, assessment)
    assert report["correspondence_findings"]["facet_interpretation"]["state"] == "SUPPORTED"
    assert report["comparable_joint_facet_difference"] == "UNKNOWN"
    assert set(report["missing_facet_correspondences"]) == set(EPISODE_FINDINGS)
    base = correspondence()
    partial = replace(base, facet_correspondences=(base.facet_correspondences[0],))
    partial_report = history_correspondence_report(partial.left, partial.right, partial)
    assert partial_report["comparable_joint_facet_difference"] == "UNKNOWN"
    assert len(partial_report["missing_facet_correspondences"]) == len(EPISODE_FINDINGS) - 1


def test_one_incompatible_facet_blocks_identical_recorded_state_patterns():
    left, right = histories(right_authority="inherited-practice")
    base = correspondence()
    facets = tuple(replace(facet, alignment=evidence(S.REFUTED))
                   if facet.facet == "corruption" else facet
                   for facet in base.facet_correspondences)
    assessment = replace(base, left=left, right=right, facet_correspondences=facets)
    report = history_correspondence_report(left, right, assessment)
    assert report["raw_histories"]["recorded_joint_pattern_difference"] == "NOT_DETECTED"
    assert report["comparable_joint_facet_difference"] == "NOT_COMPARABLE"
    assert "facet:corruption" in report["unmet_correspondence_gates"]
    assert report["ethical_net"] == "UNKNOWN"
    conflicted = replace(assessment, facet_correspondences=tuple(
        replace(facet, alignment=evidence(S.CONFLICTED))
        if facet.facet == "corruption" else facet for facet in facets))
    assert history_correspondence_report(left, right, conflicted)[
        "comparable_joint_facet_difference"] == "CONFLICTED"


def test_different_facet_words_need_evidence_but_can_be_aligned_for_this_purpose():
    base = correspondence()
    unknown = tuple(replace(facet, alignment=Evidence())
                    if facet.facet == "pleasure_of_order" else facet
                    for facet in base.facet_correspondences)
    pending = replace(base, facet_correspondences=unknown)
    assert history_correspondence_report(pending.left, pending.right, pending)[
        "comparable_joint_facet_difference"] == "UNKNOWN"
    report = history_correspondence_report(base.left, base.right, base)
    assert report["comparable_joint_facet_difference"] == "NOT_DETECTED"
    pleasure = next(entry for entry in report["facet_correspondences"]
                    if entry["facet"] == "pleasure_of_order")
    assert pleasure["left_meaning"] != pleasure["right_meaning"]


def test_duplicate_or_unknown_facet_mapping_is_rejected():
    base = correspondence()
    with pytest.raises(ValueError, match="duplicate"):
        replace(base, facet_correspondences=(base.facet_correspondences[0],) * 2)
    with pytest.raises(ValueError, match="episode facet"):
        replace(base, facet_correspondences=(FacetCorrespondence(
            "invented", "left", "right", evidence()),))


def test_same_labels_cannot_substitute_for_scope_or_role_interpretation():
    left, right = histories(right_authority="inherited-practice")
    assessment = replace(correspondence(), left=left, right=right,
                         scope_alignment=Evidence(),
                         authority_role_abstraction=Evidence())
    report = history_correspondence_report(left, right, assessment)
    assert report["raw_histories"]["recorded_joint_pattern_difference"] == "NOT_DETECTED"
    assert report["comparable_joint_facet_difference"] == "UNKNOWN"
    assert {"scope_alignment", "authority_role_abstraction"} <= set(
        report["unmet_correspondence_gates"])


def test_matching_labels_do_not_override_refuted_role_abstraction():
    left, right = histories(right_authority="inherited-practice")
    assessment = replace(correspondence(), left=left, right=right,
                         authority_role_abstraction=evidence(S.REFUTED))
    report = history_correspondence_report(left, right, assessment)
    assert report["raw_histories"]["recorded_joint_pattern_difference"] == "NOT_DETECTED"
    assert report["comparable_joint_facet_difference"] == "NOT_COMPARABLE"


def test_supported_facet_difference_is_conditional_on_coverage_and_time_alignment():
    base = correspondence()
    left, right = histories(right_chaos=S.REFUTED)
    assessment = replace(base, left=left, right=right)
    report = history_correspondence_report(left, right, assessment)
    assert report["comparable_joint_facet_difference"] == "PRESENT"
    assert report["bounded_innocence_relation"] == "UNKNOWN"
    missing_time = replace(assessment, temporal_alignment=Evidence())
    assert history_correspondence_report(left, right, missing_time)[
        "comparable_joint_facet_difference"] == "UNKNOWN"
    right_incomplete = replace(right, coverage_complete=Evidence())
    incomplete = replace(assessment, right=right_incomplete)
    result = history_correspondence_report(left, right_incomplete, incomplete)
    assert result["comparable_joint_facet_difference"] == "UNKNOWN"
    assert "right_episode_coverage" in result["unmet_correspondence_gates"]


@pytest.mark.parametrize("state,expected", (
    (S.REFUTED, "NOT_COMPARABLE"), (S.CONFLICTED, "CONFLICTED"),
))
def test_refuted_and_conflicted_facet_interpretations_stay_distinct(state, expected):
    assessment = correspondence(facet_interpretation=evidence(state))
    report = history_correspondence_report(assessment.left, assessment.right, assessment)
    assert report["comparable_joint_facet_difference"] == expected


def test_changed_exact_history_rejects_reuse_of_correspondence():
    assessment = correspondence()
    changed = replace(assessment.right, scope="another interval")
    with pytest.raises(ValueError, match="different histories"):
        history_correspondence_report(assessment.left, changed, assessment)
