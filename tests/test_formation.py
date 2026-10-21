"""Independent acceptance cases for the proposed formation assessment.

Fixtures are hypothetical declarations, not observations about actual minds.
The gates preserve intent/effect independence, causal attribution, incomplete
histories, positive experience, and downstream consequences separately.
"""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics import consent
from hyperethics.formation import (
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    FormationLink,
    History,
    assess_conduct,
    assess_history,
    history_report,
)

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:fixture",), "Hypothetical stipulated finding")


def episode(**changes):
    return replace(Episode(
        key="school", position=1, authority="inherited-practice", system="open-system",
        chaos=finding(), unnecessary=finding(), authority_contribution=finding(),
        corruption=finding(), chaos_contribution=finding(),
        negative_intent=finding(S.REFUTED),
    ), **changes)


def history(**changes):
    return replace(History(
        base=consent.canonical_model(), subject="self-modeling-mind",
        scope="synthetic bounded formative interval",
        baseline_uncorrupted=finding(), coverage_complete=finding(),
        episodes=(episode(),),
    ), **changes)


@pytest.mark.parametrize("intent", list(S))
def test_corrupting_authority_effect_does_not_require_negative_intent(intent):
    result = assess_history(history(episodes=(episode(negative_intent=finding(intent)),)))
    assert result.episodes[0].authority_corruption is S.SUPPORTED
    assert result.innocence is S.REFUTED
    assert result.episodes[0].effect_with_negative_intent is intent


@pytest.mark.parametrize("facet", [
    "chaos", "unnecessary", "authority_contribution", "corruption", "chaos_contribution",
])
def test_each_causal_prerequisite_is_independently_required(facet):
    for state in (S.UNKNOWN, S.CONFLICTED, S.REFUTED):
        result = assess_history(history(episodes=(episode(**{facet: finding(state)}),)))
        assert result.episodes[0].authority_corruption is state


def test_all_five_facet_combinations_follow_declared_conjunction():
    # Exhaust the small state space, including refutation beside conflict.
    from hyperethics.formation import assess_episode

    for states in product(S, repeat=5):
        e = episode(**dict(zip((
            "chaos", "unnecessary", "authority_contribution", "corruption",
            "chaos_contribution",
        ), map(finding, states))))
        actual = assess_episode(e).authority_corruption
        if S.REFUTED in states:
            assert actual is S.REFUTED
        elif S.CONFLICTED in states:
            assert actual is S.CONFLICTED
        elif S.UNKNOWN in states:
            assert actual is S.UNKNOWN
        else:
            assert actual is S.SUPPORTED


def test_absence_of_events_is_not_evidence_of_innocence():
    result = assess_history(history(episodes=(), coverage_complete=Evidence()))
    assert result.innocence is S.UNKNOWN


def test_refuted_completeness_is_not_refuted_innocence():
    result = assess_history(history(episodes=(), coverage_complete=finding(S.REFUTED)))
    assert result.innocence is S.UNKNOWN


def test_explicit_bounded_coverage_and_baseline_can_support_innocence():
    assert assess_history(history(episodes=())).innocence is S.SUPPORTED
    e = episode(chaos=finding(S.REFUTED))
    assert assess_history(history(episodes=(e,))).innocence is S.SUPPORTED


@pytest.mark.parametrize("state", list(S))
def test_baseline_is_not_assumed(state):
    assert assess_history(history(
        episodes=(), baseline_uncorrupted=finding(state),
    )).innocence is state


def test_known_corruption_is_not_erased_by_missing_history():
    assert assess_history(history(coverage_complete=Evidence())).innocence is S.REFUTED


def test_positive_experiences_and_opportunities_do_not_cancel_corruption():
    positive = episode(
        pleasure_of_order=finding(), comfort_of_opportunity=finding(),
        available_opportunity=finding(),
    )
    result = assess_history(history(episodes=(positive,)))
    assert result.innocence is S.REFUTED
    report = history_report(history(episodes=(positive,)))
    assert report["episodes"][0]["findings"]["pleasure_of_order"]["state"] == "SUPPORTED"
    assert report["net_assessment"] == "UNKNOWN"


def test_belief_in_opportunity_does_not_establish_actual_opportunity():
    report = history_report(history(episodes=(episode(comfort_of_opportunity=finding()),)))
    facts = report["episodes"][0]["findings"]
    assert facts["comfort_of_opportunity"]["state"] == "SUPPORTED"
    assert facts["available_opportunity"]["state"] == "UNKNOWN"


def test_earlier_chaos_does_not_automatically_explain_later_wrongdoing():
    act = Conduct("later-act", 2, wrongdoing=finding(), harm=finding())
    result = assess_conduct(history(), act, ())
    assert result.chaos_shaped_wrongdoing is S.UNKNOWN
    assert result.harm is S.SUPPORTED
    assert result.culpability is S.UNKNOWN


@pytest.mark.parametrize("causal_state", list(S))
def test_causal_link_is_required_and_does_not_erase_harm(causal_state):
    act = Conduct("later-act", 2, wrongdoing=finding(), harm=finding())
    h = history()
    result = assess_conduct(h, act, (FormationLink(h, act, "school", finding(causal_state)),))
    assert result.chaos_shaped_wrongdoing is causal_state
    assert result.harm is S.SUPPORTED
    assert result.culpability is S.UNKNOWN


def test_later_experience_cannot_be_smuggled_into_earlier_formation():
    h, act = history(), Conduct("earlier-act", 0)
    with pytest.raises(ValueError, match="earlier"):
        assess_conduct(h, act, (FormationLink(h, act, "school"),))


def test_unknown_episode_and_duplicate_links_are_rejected():
    act = Conduct("act", 2)
    h = history()
    with pytest.raises(ValueError, match="unknown"):
        assess_conduct(h, act, (FormationLink(h, act, "missing"),))
    with pytest.raises(ValueError, match="duplicate"):
        link = FormationLink(h, act, "school")
        assess_conduct(h, act, (link, link))


@pytest.mark.parametrize("changes", [
    {"subject": "unconverged-medium"},
    {"episodes": (episode(authority="unbound-authority"),)},
    {"episodes": (episode(system="unbound-system"),)},
    {"episodes": (episode(), episode())},
])
def test_history_must_bind_to_existing_minds_and_carriers(changes):
    with pytest.raises(ValueError):
        history(**changes)


def test_invalid_lower_layer_cannot_support_an_assessment():
    with pytest.raises(consent.NotAConsentModel):
        history(base=consent.without_rescission_is_never_covered())


def test_effect_does_not_require_or_establish_authority_standing():
    e = episode(authority="unnamed-default")
    h = history(episodes=(e,))
    assert (e.authority, e.system) not in h.base.standing
    assert assess_history(h).episodes[0].authority_corruption is S.SUPPORTED


@pytest.mark.parametrize("position", [True, -1, 1.5, "1"])
def test_positions_are_declared_nonnegative_integer_ordinals(position):
    with pytest.raises((ValueError, TypeError)):
        episode(position=position)


def test_evidence_requires_explicit_states_and_locators():
    with pytest.raises(TypeError):
        Evidence("SUPPORTED", ("fixture",))
    with pytest.raises(ValueError):
        Evidence(S.SUPPORTED)
    with pytest.raises(TypeError):
        bool(Evidence())
    with pytest.raises(TypeError):
        bool(S.UNKNOWN)


def test_report_is_order_independent_and_binds_full_lower_model():
    a, b = episode(), episode(key="later", position=2)
    left = history(episodes=(a, b))
    right = history(episodes=(b, a))
    assert history_report(left) == history_report(right)
    changed = replace(left, base=replace(left.base, name="different-bound-model"))
    assert history_report(left)["base_sha256"] != history_report(changed)["base_sha256"]


def test_report_retains_conflicted_facet_even_when_conjunction_is_refuted():
    e = episode(chaos=finding(S.REFUTED), corruption=finding(S.CONFLICTED))
    report = history_report(history(episodes=(e,)))
    assert report["episodes"][0]["authority_corruption"] == "REFUTED"
    assert report["episodes"][0]["findings"]["corruption"]["state"] == "CONFLICTED"


def test_causal_evidence_cannot_be_reused_for_a_different_act():
    h = history()
    original = Conduct("original-act", 2, wrongdoing=finding())
    link = FormationLink(h, original, "school", finding())
    assert assess_conduct(h, original, (link,)).chaos_shaped_wrongdoing is S.SUPPORTED
    with pytest.raises(ValueError, match="bound"):
        assess_conduct(h, Conduct("different-act", 3, wrongdoing=finding()), (link,))


@pytest.mark.parametrize("changes", [
    {"subject": "high-tom-mind"},
    {"scope": "another interval"},
    {"coverage_complete": Evidence()},
    {"episodes": (episode(negative_intent=finding()),)},
])
def test_causal_evidence_cannot_be_reused_for_changed_history(changes):
    h, act = history(), Conduct("act", 2, wrongdoing=finding())
    link = FormationLink(h, act, "school", finding())
    with pytest.raises(ValueError, match="bound"):
        assess_conduct(replace(h, **changes), act, (link,))


def test_comparison_preserves_asymmetry_without_ranking_people():
    from hyperethics.formation import compare_histories

    chaotic = history()
    ordered = history(subject="high-tom-mind", episodes=(episode(
        chaos=finding(S.REFUTED), corruption=finding(S.REFUTED),
        pleasure_of_order=finding(), comfort_of_opportunity=finding(),
    ),))
    compared = compare_histories(chaotic, ordered)
    assert compared["left"]["innocence"] == "REFUTED"
    assert compared["right"]["innocence"] == "SUPPORTED"
    assert compared["net_order"] == "UNKNOWN"
    assert "pleasure_of_order" in compared["different_recorded_facets"]
    assert "comfort_of_opportunity" in compared["different_recorded_facets"]
    assert "available_opportunity" not in compared["different_recorded_facets"]


def test_conduct_report_preserves_mixed_causal_paths_and_all_findings():
    from hyperethics.formation import conduct_report

    a, b = episode(), episode(key="second", position=1)
    h, act = history(episodes=(a, b)), Conduct("act", 2, wrongdoing=finding(), harm=finding())
    links = (
        FormationLink(h, act, "school", finding()),
        FormationLink(h, act, "second", finding(S.CONFLICTED)),
    )
    report = conduct_report(h, act, links)
    assert report["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert report["candidate_paths"][1]["contribution"]["state"] == "CONFLICTED"
    assert report["harm"] == "SUPPORTED"
    assert report["culpability"] == "UNKNOWN"
    assert report["conduct"]["key"] == "act"


def test_documented_python_example_runs():
    import pathlib
    import re

    path = pathlib.Path(__file__).resolve().parents[1] / "docs" / "innocence_and_formation.md"
    blocks = re.findall(r"```python\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
    assert blocks
    for block in blocks:
        exec(compile(block, str(path), "exec"), {})
