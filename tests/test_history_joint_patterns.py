"""Per-facet tallies cannot identify the way formative findings coexist."""

from dataclasses import replace

from hyperethics.consent import canonical_model
from hyperethics.formation import (
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    History,
    assess_history,
    compare_histories,
)
from hyperethics.formation_order import Aspect, Comparison, Snapshot, compare_snapshots
from hyperethics.formative_case import FormativeCase
from hyperethics.net_formation import (
    AspectComponent,
    ComparisonFrame,
    ComponentDirection,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:joint-pattern",))


def episode(key, position, states):
    names = ("chaos", "unnecessary", "authority_contribution", "corruption",
             "chaos_contribution")
    return Episode(key, position, "inherited-practice", "open-system",
                   **{name: evidence(state) for name, state in zip(names, states)})


def histories():
    model = canonical_model()
    left = History(model, "self-modeling-mind", "left declared interval",
                   evidence(), evidence(), (
                       episode("first", 0, (S.SUPPORTED,) * 5),
                       episode("second", 1, (S.UNKNOWN,) * 5),
                   ))
    right = History(model, "self-modeling-mind", "right declared interval",
                    evidence(), evidence(), (
                        episode("first", 0, (S.SUPPORTED,) * 4 + (S.UNKNOWN,)),
                        episode("second", 1, (S.UNKNOWN,) * 4 + (S.SUPPORTED,)),
                    ))
    return left, right


def test_same_facet_multisets_can_have_different_joint_paths_and_preservation():
    left, right = histories()
    assert assess_history(left).innocence is S.REFUTED
    assert assess_history(right).innocence is S.UNKNOWN
    result = compare_histories(left, right)
    assert result["different_recorded_facets"] == []
    assert result["recorded_joint_pattern_difference"] == "PRESENT"
    assert result["net_order"] == "UNKNOWN"


def test_ordinal_renumbering_does_not_invent_a_pattern_difference():
    left, _ = histories()
    shifted = replace(left, scope="other declared interval", episodes=(
        replace(left.episodes[0], key="alpha", position=5),
        replace(left.episodes[1], key="beta", position=10),
    ))
    assert compare_histories(left, shifted)["recorded_joint_pattern_difference"] == "NOT_DETECTED"


def test_reversing_distinct_episode_profiles_changes_the_declared_path():
    left, _ = histories()
    reversed_path = replace(left, episodes=(
        replace(left.episodes[0], position=1),
        replace(left.episodes[1], position=0),
    ))
    result = compare_histories(left, reversed_path)
    assert result["different_recorded_facets"] == []
    assert result["recorded_joint_pattern_difference"] == "PRESENT"


def test_matching_current_aspects_do_not_erase_different_recorded_histories():
    left, right = histories()
    aspects = (Aspect("current", "Current declared corruption and exposure"),)
    def snapshot(history):
        return Snapshot(history, 2, aspects,
                        (("current", evidence(S.REFUTED)),),
                        (("current", evidence(S.REFUTED)),))
    left_snapshot, right_snapshot = snapshot(left), snapshot(right)
    source = Comparison(left_snapshot, right_snapshot, evidence())
    assert compare_snapshots(source).corruption.order.value == "EQUAL"
    frame = ComparisonFrame(FormativeCase(left, Conduct("act", 3)),
                            FormativeCase(right, Conduct("act", 3)),
                            "Current declared aspect only")
    component = AspectComponent(frame, "current-corruption", "Current corruption",
                                ComponentDirection.LOWER_PREFERRED, source,
                                "corruption", evidence(), evidence())
    result = net_comparison_report(NetComparison(frame, (component,), evidence(), evidence()))
    assert result["whole_scope_relation"] == "COMPONENTWISE_EQUAL"
    assert result["cases"]["histories"]["recorded_joint_pattern_difference"] == "PRESENT"
    assert result["cardinal_net_difference"] == "UNKNOWN"
    assert result["relative_culpability"] == "UNKNOWN"
