"""A viable alternative needs an exact episode and declared interpretation."""

from dataclasses import replace

import pytest

from hyperethics.authority_alternative import AuthorityAlternative
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History, assess_episode

S = EvidenceState
PURPOSE = "Keep the named space safe during its closure"
BURDENS = "Safety, practical options and disruption during the declared term"
MEANING = "Avoidable authority-caused disruption under this purpose and burden scope"
INTERVAL = "The declared closure term at ordinal position one"
POPULATION = "The subject and other affected occupants of the named space"


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:episode-alternative-bridge",))


def scenario(*, unnecessary=S.UNKNOWN, intent=S.REFUTED, with_coordinates=True):
    from hyperethics.episode_alternative import ClaimCoordinate, EpisodeAlternativeBridge

    episode = Episode(
        "closure", 1, "inherited-practice", "open-system",
        chaos=evidence(), unnecessary=evidence(unnecessary),
        authority_contribution=evidence(), corruption=evidence(),
        chaos_contribution=evidence(), negative_intent=evidence(intent),
    )
    history = History(canonical_model(), "self-modeling-mind", "declared term",
                      episodes=(episode,))
    alternative = AuthorityAlternative(
        history, episode.key, "scheduled-notice", PURPOSE, BURDENS,
        context_alignment=evidence(), purpose_preserved=evidence(),
        alternative_feasible=evidence(), alternative_authorized=evidence(),
        choice_available_to_authority=evidence(), chaos_strictly_lower=evidence(),
        other_burdens_no_worse=evidence(), burden_scope_complete=evidence(),
        comparison_validity=evidence(),
    )
    coordinate = ClaimCoordinate(PURPOSE, BURDENS, INTERVAL, POPULATION, MEANING)
    bridge = EpisodeAlternativeBridge(
        alternative, episode, PURPOSE, BURDENS, MEANING,
        definition_alignment=evidence(), witness_suffices_for_definition=evidence(),
        source_applicability=evidence(),
        recorded_claim=coordinate if with_coordinates else None,
        candidate_claim=coordinate if with_coordinates else None,
    )
    return episode, bridge


@pytest.mark.parametrize("intent", tuple(S))
def test_aligned_supported_candidate_is_only_conditional_episode_support(intent):
    from hyperethics.episode_alternative import episode_alternative_report

    episode, bridge = scenario(intent=intent)
    report = episode_alternative_report(bridge)
    assert report["candidate_witness"] == "SUPPORTED"
    assert report["conditional_unnecessary_under_declared_definition"] == "SUPPORTED"
    assert report["recorded_episode_unnecessary"] == "UNKNOWN"
    assert report["opposed_recorded_unnecessary"] is False
    assert report["negative_intent"] == intent.value
    assert report["actual_necessity"] == report["ethical_net"] == "UNKNOWN"
    assert report["culpability"] == "UNKNOWN"
    assert assess_episode(episode).authority_corruption is S.UNKNOWN


@pytest.mark.parametrize("field,state,expected", (
    ("alternative_feasible", S.REFUTED, "REFUTED"),
    ("choice_available_to_authority", S.UNKNOWN, "UNKNOWN"),
    ("purpose_preserved", S.REFUTED, "REFUTED"),
    ("burden_scope_complete", S.UNKNOWN, "UNKNOWN"),
))
def test_failed_or_unassessed_candidate_cannot_support_episode(field, state, expected):
    from hyperethics.episode_alternative import episode_alternative_report

    _, bridge = scenario(unnecessary=S.SUPPORTED)
    changed = replace(bridge.alternative, **{field: evidence(state)})
    report = episode_alternative_report(replace(bridge, alternative=changed))
    assert report["candidate_witness"] == expected
    assert report["conditional_unnecessary_under_declared_definition"] == expected
    assert report["recorded_episode_unnecessary"] == "SUPPORTED"
    assert report["actual_necessity"] == "UNKNOWN"
    assert report["opposed_recorded_unnecessary"] is False


@pytest.mark.parametrize("gate", (
    "definition_alignment", "witness_suffices_for_definition", "source_applicability",
))
def test_interpretation_or_source_gap_blocks_projection(gate):
    from hyperethics.episode_alternative import episode_alternative_report

    _, bridge = scenario(unnecessary=S.REFUTED)
    report = episode_alternative_report(replace(bridge, **{gate: Evidence()}))
    assert report["candidate_witness"] == "SUPPORTED"
    assert report["conditional_unnecessary_under_declared_definition"] == "UNKNOWN"
    assert report["opposed_recorded_unnecessary"] is False
    assert report["source_authenticity"] == "UNKNOWN"


def test_aligned_candidate_opposes_a_refuted_recorded_claim_without_rewriting_it():
    from hyperethics.episode_alternative import episode_alternative_report

    episode, bridge = scenario(unnecessary=S.REFUTED)
    report = episode_alternative_report(bridge)
    assert report["opposed_recorded_unnecessary"] is True
    assert report["recorded_episode_unnecessary"] == "REFUTED"
    assert episode.unnecessary.state is S.REFUTED
    assert report["actual_necessity"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("purpose_definition", "burden_scope_definition"))
def test_bridge_rejects_a_different_purpose_or_burden_scope(field):
    from hyperethics.episode_alternative import EpisodeAlternativeBridge

    _, bridge = scenario()
    with pytest.raises(ValueError, match=field):
        EpisodeAlternativeBridge(
            bridge.alternative, bridge.episode,
            "different purpose" if field == "purpose_definition" else PURPOSE,
            "different burdens" if field == "burden_scope_definition" else BURDENS,
            MEANING,
        )


def test_bridge_rejects_an_episode_changed_after_the_candidate_was_recorded():
    from hyperethics.episode_alternative import EpisodeAlternativeBridge

    episode, bridge = scenario()
    changed = replace(episode, unnecessary=evidence(S.SUPPORTED))
    with pytest.raises(ValueError, match="episode"):
        EpisodeAlternativeBridge(bridge.alternative, changed, PURPOSE, BURDENS, MEANING)


def test_shared_locator_without_recorded_claim_coordinate_cannot_establish_same_claim():
    from hyperethics.episode_alternative import episode_alternative_report

    episode, bridge = scenario(unnecessary=S.REFUTED, with_coordinates=False)
    assert episode.unnecessary.references == bridge.alternative.context_alignment.references
    report = episode_alternative_report(bridge)
    assert report["conditional_unnecessary_under_declared_definition"] == "UNKNOWN"
    assert report["opposed_recorded_unnecessary"] is False
    assert report["claim_coordinate_alignment"] == "UNKNOWN"
    assert report["independent_corroboration"] == "UNKNOWN"


@pytest.mark.parametrize("field", (
    "purpose_definition", "burden_scope_definition", "comparison_interval_definition",
    "affected_population_definition", "unnecessary_definition",
))
def test_shared_locator_cannot_bridge_different_claim_coordinates(field):
    from hyperethics.episode_alternative import episode_alternative_report

    episode, bridge = scenario(unnecessary=S.REFUTED)
    changed_claim = replace(bridge.recorded_claim, **{field: "a different declared value"})
    report = episode_alternative_report(replace(bridge, recorded_claim=changed_claim))
    assert episode.unnecessary.references == bridge.alternative.context_alignment.references
    assert report["claim_coordinate_alignment"] == "REFUTED"
    assert report["claim_coordinate_differences"] == [field]
    assert report["declared_alignment_tension"] is True
    assert report["conditional_unnecessary_under_declared_definition"] == "REFUTED"
    assert report["opposed_recorded_unnecessary"] is False
    assert report["independent_corroboration"] == "UNKNOWN"


def test_matched_claim_coordinates_still_do_not_authenticate_shared_sources():
    from hyperethics.episode_alternative import episode_alternative_report

    _, bridge = scenario()
    report = episode_alternative_report(bridge)
    assert report["claim_coordinate_alignment"] == "SUPPORTED"
    assert "synthetic:episode-alternative-bridge" in report["shared_source_references"]
    assert report["independent_corroboration"] == "UNKNOWN"
    assert report["source_authenticity"] == "UNKNOWN"


@pytest.mark.parametrize("missing", ("recorded_claim", "candidate_claim"))
def test_either_missing_claim_coordinate_blocks_projection(missing):
    from hyperethics.episode_alternative import episode_alternative_report

    _, bridge = scenario(unnecessary=S.REFUTED)
    report = episode_alternative_report(replace(bridge, **{missing: None}))
    assert report["claim_coordinate_alignment"] == "UNKNOWN"
    assert report["conditional_unnecessary_under_declared_definition"] == "UNKNOWN"
    assert report["opposed_recorded_unnecessary"] is False


@pytest.mark.parametrize("field", (
    "purpose_definition", "burden_scope_definition", "unnecessary_definition",
))
def test_candidate_claim_cannot_rebind_the_alternative_to_another_meaning(field):
    from hyperethics.episode_alternative import EpisodeAlternativeBridge

    _, bridge = scenario()
    forged = replace(bridge.candidate_claim, **{field: "a different declared value"})
    with pytest.raises(ValueError, match=field):
        EpisodeAlternativeBridge(
            bridge.alternative, bridge.episode, PURPOSE, BURDENS, MEANING,
            candidate_claim=forged,
        )
