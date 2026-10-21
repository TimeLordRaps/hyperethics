"""A purpose-preserving alternative can witness avoidable chaos without malice."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History, assess_episode

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:authority-alternative",))


def scenario(*, unnecessary=S.UNKNOWN, intent=S.REFUTED, chaos=S.SUPPORTED):
    from hyperethics.authority_alternative import AuthorityAlternative

    episode = Episode(
        "closure", 1, "inherited-practice", "open-system",
        chaos=evidence(chaos), unnecessary=evidence(unnecessary),
        authority_contribution=evidence(), corruption=evidence(),
        chaos_contribution=evidence(), negative_intent=evidence(intent),
    )
    history = History(canonical_model(), "self-modeling-mind", "declared term",
                      episodes=(episode,))
    alternative = AuthorityAlternative(
        history, "closure", "scheduled-notice",
        "Keep the named space safe during the closure",
        "All relevant effects on safety, access and disruption during the term",
        context_alignment=evidence(), purpose_preserved=evidence(),
        alternative_feasible=evidence(), alternative_authorized=evidence(),
        choice_available_to_authority=evidence(),
        chaos_strictly_lower=evidence(), other_burdens_no_worse=evidence(),
        burden_scope_complete=evidence(), comparison_validity=evidence(),
    )
    return history, episode, alternative


@pytest.mark.parametrize("intent", tuple(S))
def test_supported_alternative_witness_does_not_require_negative_intent_or_rewrite_episode(intent):
    from hyperethics.authority_alternative import authority_alternative_report

    history, episode, alternative = scenario(intent=intent)
    report = authority_alternative_report(alternative)
    assert report["alternative_avoids_declared_chaos"] == "SUPPORTED"
    assert report["negative_intent"] == intent.value
    assert report["episode_unnecessary"] == "UNKNOWN"
    assert assess_episode(episode).authority_corruption is S.UNKNOWN
    assert report["actual_necessity"] == report["ethical_net"] == "UNKNOWN"
    assert report["culpability"] == "UNKNOWN"
    assert report["authorizes_external_action"] is False
    assert history == alternative.history


@pytest.mark.parametrize("failed_gate", (
    "purpose_preserved", "alternative_feasible", "alternative_authorized",
    "other_burdens_no_worse",
))
def test_one_failed_candidate_does_not_prove_original_chaos_necessary(failed_gate):
    from hyperethics.authority_alternative import authority_alternative_report

    _, _, candidate = scenario(unnecessary=S.SUPPORTED)
    report = authority_alternative_report(replace(candidate, **{failed_gate: evidence(S.REFUTED)}))
    assert report["alternative_avoids_declared_chaos"] == "REFUTED"
    assert report["episode_unnecessary"] == "SUPPORTED"
    assert report["actual_necessity"] == "UNKNOWN"


def test_incomplete_burden_scope_and_conflicted_comparison_remain_distinct():
    from hyperethics.authority_alternative import authority_alternative_report

    _, _, candidate = scenario()
    unknown = authority_alternative_report(replace(candidate, burden_scope_complete=Evidence()))
    conflicted = authority_alternative_report(
        replace(candidate, comparison_validity=evidence(S.CONFLICTED)))
    assert unknown["alternative_avoids_declared_chaos"] == "UNKNOWN"
    assert conflicted["alternative_avoids_declared_chaos"] == "CONFLICTED"
    assert unknown["ethical_net"] == conflicted["ethical_net"] == "UNKNOWN"


def test_alternative_outside_authoritys_choice_cannot_show_its_chaos_avoidable():
    from hyperethics.authority_alternative import authority_alternative_report

    _, _, candidate = scenario()
    outside_choice = replace(candidate, choice_available_to_authority=Evidence())
    report = authority_alternative_report(outside_choice)
    assert report["alternative_avoids_declared_chaos"] == "UNKNOWN"
    assert report["gates"]["choice_available_to_authority"] == "UNKNOWN"


def test_no_chaos_or_authority_contribution_blocks_the_named_witness():
    from hyperethics.authority_alternative import authority_alternative_report

    _, _, absent_chaos = scenario(chaos=S.REFUTED)
    assert authority_alternative_report(absent_chaos)["alternative_avoids_declared_chaos"] == "REFUTED"
    history, _, candidate = scenario()
    episode = replace(history.episodes[0], authority_contribution=evidence(S.REFUTED))
    changed = replace(history, episodes=(episode,))
    result = authority_alternative_report(replace(candidate, history=changed))
    assert result["alternative_avoids_declared_chaos"] == "REFUTED"


def test_candidate_binds_one_exact_history_episode_and_purpose():
    from hyperethics.authority_alternative import authority_alternative_report

    history, _, candidate = scenario()
    with pytest.raises(ValueError, match="episode"):
        replace(candidate, episode_key="other")
    with pytest.raises(ValueError, match="episode"):
        replace(candidate, history=replace(history, episodes=()))
    with pytest.raises(ValueError, match="alternative"):
        replace(candidate, alternative_key="closure")
    with pytest.raises(ValueError, match="purpose"):
        replace(candidate, purpose_definition=" ")
    assert authority_alternative_report(candidate)["episode_key"] == "closure"
