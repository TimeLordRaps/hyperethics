"""FRAME: proposed, evidence-indexed assessment of innocence and formation.

This is an application ABOVE the five declared layers, not a sixth grounded
layer or an empirical detector. It consumes a valid L4 ConsentModel; it does
not infer observations from that model. Evidence states are supplied findings
with locators, not verified truths. See docs/innocence_and_formation.md.

The contract distinguishes corrupting effects from negative intent, and
experienced order and comfort from actual opportunity. It never computes a
net moral score, culpability, or a mandate to act. Ordinal episode positions
are additional declared structure, dimensionless and unrelated to L3 Index.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum

from . import consent
from .ground import _name


class EvidenceState(str, Enum):
    """Support for a bounded proposition; no implicit conversion to truth."""

    SUPPORTED = "SUPPORTED"
    REFUTED = "REFUTED"
    UNKNOWN = "UNKNOWN"
    CONFLICTED = "CONFLICTED"

    def __bool__(self) -> bool:
        raise TypeError("EvidenceState has no truth value; compare states explicitly")


@dataclass(frozen=True, slots=True)
class Evidence:
    """An externally assessed finding. Locators do not authenticate evidence."""

    state: EvidenceState = EvidenceState.UNKNOWN
    references: tuple[str, ...] = ()
    note: str = ""

    def __post_init__(self) -> None:
        if type(self.state) is not EvidenceState:
            raise TypeError("state must be an EvidenceState")
        if type(self.references) is not tuple:
            raise TypeError("references must be a tuple")
        for ref in self.references:
            _name(ref, "evidence reference")
        if len(set(self.references)) != len(self.references):
            raise ValueError("duplicate evidence references")
        if self.state is not EvidenceState.UNKNOWN and not self.references:
            raise ValueError("a non-UNKNOWN finding needs an evidence locator")
        if type(self.note) is not str:
            raise TypeError("note must be a string")

    def __bool__(self) -> bool:
        raise TypeError("Evidence has no truth value; compare .state explicitly")


def _position(position: int) -> None:
    if type(position) is not int:
        raise TypeError("position must be an integer ordinal, not a physical time")
    if position < 0:
        raise ValueError("position must be nonnegative")


def _findings(value: object, names: tuple[str, ...]) -> None:
    for name in names:
        if type(getattr(value, name)) is not Evidence:
            raise TypeError(f"{name} must be Evidence")


EPISODE_FINDINGS = (
    "chaos", "unnecessary", "authority_contribution", "corruption",
    "chaos_contribution", "negative_intent", "pleasure_of_order",
    "comfort_of_opportunity", "available_opportunity",
)


@dataclass(frozen=True, slots=True)
class Episode:
    """One bounded experience within its owning History's subject and scope.

    authority_contribution concerns the authority's contribution to the chaos;
    chaos_contribution concerns that chaos's contribution to the corruption.
    Neither follows from temporal succession, model membership or standing.
    unnecessary requires a contextual assessment of purpose and alternatives.
    corruption is the experienced distortion, not the subject's culpability.
    """

    key: str
    position: int
    authority: str
    system: str
    chaos: Evidence = Evidence()
    unnecessary: Evidence = Evidence()
    authority_contribution: Evidence = Evidence()
    corruption: Evidence = Evidence()
    chaos_contribution: Evidence = Evidence()
    negative_intent: Evidence = Evidence()
    pleasure_of_order: Evidence = Evidence()
    comfort_of_opportunity: Evidence = Evidence()
    available_opportunity: Evidence = Evidence()

    def __post_init__(self) -> None:
        for name in ("key", "authority", "system"):
            _name(getattr(self, name), name)
        _position(self.position)
        _findings(self, EPISODE_FINDINGS)


@dataclass(frozen=True, slots=True)
class History:
    """A bounded history bound to one L3 mind through a valid L4 model.

    baseline_uncorrupted means freedom from unnecessary authority-induced
    corruption at the start of scope. coverage_complete asserts that every
    relevant subsequent episode in that scope is accounted for. These are
    independently supplied findings, not consequences of an empty episode list.
    They support only retrospective preservation, not repair or present recovery.
    """

    base: consent.ConsentModel
    subject: str
    scope: str
    baseline_uncorrupted: Evidence = Evidence()
    coverage_complete: Evidence = Evidence()
    episodes: tuple[Episode, ...] = ()

    def __post_init__(self) -> None:
        if type(self.base) is not consent.ConsentModel:
            raise TypeError("base must be a ConsentModel")
        if not consent.is_model(self.base):
            raise consent.NotAConsentModel(
                "invalid underlying layers: " + ", ".join(consent.failed_axioms(self.base))
            )
        _name(self.scope, "scope")
        _name(self.subject, "subject")
        if self.subject not in self.base.base.minds:
            raise ValueError("subject must be a mind in the underlying model")
        _findings(self, ("baseline_uncorrupted", "coverage_complete"))
        if type(self.episodes) is not tuple or any(type(e) is not Episode for e in self.episodes):
            raise TypeError("episodes must be a tuple of Episode values")
        if len({e.key for e in self.episodes}) != len(self.episodes):
            raise ValueError("duplicate episode keys")
        for episode in self.episodes:
            if episode.authority not in self.base.authorities:
                raise ValueError(f"unknown authority {episode.authority!r}")
            if episode.system not in self.base.systems:
                raise ValueError(f"unknown system {episode.system!r}")


def _all(states: tuple[EvidenceState, ...]) -> EvidenceState:
    """Taxonomy-style conjunction; retain original conflicting facets in reports."""
    for state in (EvidenceState.REFUTED, EvidenceState.CONFLICTED, EvidenceState.UNKNOWN):
        if state in states:
            return state
    return EvidenceState.SUPPORTED


@dataclass(frozen=True, slots=True)
class EpisodeAssessment:
    key: str
    authority_corruption: EvidenceState
    effect_with_negative_intent: EvidenceState


def assess_episode(episode: Episode) -> EpisodeAssessment:
    """Combine declared findings; no claim that their evidence is correct.

    effect_with_negative_intent additionally requires negative intent.
    It is not a deception assessment, and benevolent deception is not excluded.
    """
    if type(episode) is not Episode:
        raise TypeError("episode must be an Episode")
    effect = _all(tuple(getattr(episode, name).state for name in EPISODE_FINDINGS[:5]))
    return EpisodeAssessment(episode.key, effect, _all((effect, episode.negative_intent.state)))


@dataclass(frozen=True, slots=True)
class HistoryAssessment:
    innocence: EvidenceState
    episodes: tuple[EpisodeAssessment, ...]


def assess_history(history: History) -> HistoryAssessment:
    """Whether bounded innocence was preserved THROUGHOUT the declared scope.

    This is neither an all-life character verdict nor an estimate of present
    recoverability. Incomplete coverage cannot erase an established episode.
    """
    if type(history) is not History:
        raise TypeError("history must be a History")
    episodes = tuple(assess_episode(e) for e in sorted(
        history.episodes, key=lambda e: (e.position, e.key),
    ))
    complement = {
        EvidenceState.SUPPORTED: EvidenceState.REFUTED,
        EvidenceState.REFUTED: EvidenceState.SUPPORTED,
        EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
        EvidenceState.CONFLICTED: EvidenceState.CONFLICTED,
    }
    coverage = history.coverage_complete.state
    if coverage is EvidenceState.REFUTED:
        coverage = EvidenceState.UNKNOWN
    state = _all((history.baseline_uncorrupted.state, coverage) + tuple(
        complement[e.authority_corruption] for e in episodes
    ))
    return HistoryAssessment(state, episodes)


@dataclass(frozen=True, slots=True)
class Conduct:
    """Conduct by the history's subject; judgments are inputs, never derived."""

    key: str
    position: int
    wrongdoing: Evidence = Evidence()
    harm: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, "conduct key")
        _position(self.position)
        _findings(self, ("wrongdoing", "harm"))


@dataclass(frozen=True, slots=True)
class FormationLink:
    """Evidence that a named episode's chaos contributed to specific conduct.

    The entire immutable history and conduct are bound here. A changed actor,
    scope, model, finding or act invalidates reuse. This binding does not verify
    that the cited evidence actually establishes the supplied contribution.
    """

    history: History
    conduct: Conduct
    episode_key: str
    contribution: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History or type(self.conduct) is not Conduct:
            raise TypeError("a formation link must bind a History and Conduct")
        _name(self.episode_key, "episode key")
        _findings(self, ("contribution",))


@dataclass(frozen=True, slots=True)
class ConductAssessment:
    chaos_shaped_wrongdoing: EvidenceState
    harm: EvidenceState
    culpability: EvidenceState = EvidenceState.UNKNOWN


def assess_conduct(
    history: History, conduct: Conduct, links: tuple[FormationLink, ...],
) -> ConductAssessment:
    """Assess the specified candidate causal paths; never blame or net offsets.

    A refutation covers these candidate paths only, not every possible cause.
    Empty paths give UNKNOWN. Sequence checks rule out a reversed formative
    path, but do not supply its causal contribution.
    """
    if type(history) is not History or type(conduct) is not Conduct:
        raise TypeError("history and conduct must be History and Conduct")
    if type(links) is not tuple or any(type(link) is not FormationLink for link in links):
        raise TypeError("links must be a tuple of FormationLink values")
    if len({link.episode_key for link in links}) != len(links):
        raise ValueError("duplicate formation links")
    by_key = {episode.key: episode for episode in history.episodes}
    paths = []
    for link in links:
        if link.history != history or link.conduct != conduct:
            raise ValueError("formation evidence is bound to a different history or conduct")
        if link.episode_key not in by_key:
            raise ValueError(f"unknown episode {link.episode_key!r}")
        episode = by_key[link.episode_key]
        if episode.position >= conduct.position:
            raise ValueError("a formative episode must be earlier than the conduct")
        paths.append(_all((episode.chaos.state, episode.unnecessary.state,
                           episode.authority_contribution.state, link.contribution.state,
                           conduct.wrongdoing.state)))
    # Existential support over explicitly nominated paths; missing paths are
    # not a closed-world claim that the subject had no relevant formation.
    result = EvidenceState.UNKNOWN
    if paths:
        result = EvidenceState.REFUTED
        for candidate in (EvidenceState.SUPPORTED, EvidenceState.CONFLICTED, EvidenceState.UNKNOWN):
            if candidate in paths:
                result = candidate
                break
    return ConductAssessment(result, conduct.harm.state)


def _json_value(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value) and not isinstance(value, type):
        return {f.name: _json_value(getattr(value, f.name)) for f in fields(value)}
    if isinstance(value, (set, frozenset)):
        return sorted((_json_value(v) for v in value), key=lambda v: json.dumps(v, sort_keys=True))
    if isinstance(value, tuple):
        return [_json_value(v) for v in value]
    return value


def history_report(history: History) -> dict[str, object]:
    """Portable report retaining all input facets and the full model's digest.

    SHA-256 means Secure Hash Algorithm, 256-bit output. It identifies the
    serialized model; it does not certify either that model or the evidence.
    """
    assessment = assess_history(history)
    raw_base = json.dumps(_json_value(history.base), sort_keys=True, separators=(",", ":"))
    assessed = {e.key: e for e in assessment.episodes}
    episodes = []
    for episode in sorted(history.episodes, key=lambda e: (e.position, e.key)):
        episodes.append({
            "key": episode.key, "position": episode.position,
            "authority": episode.authority, "system": episode.system,
            "findings": {name: _json_value(getattr(episode, name)) for name in EPISODE_FINDINGS},
            "authority_corruption": assessed[episode.key].authority_corruption.value,
            "effect_with_negative_intent": assessed[episode.key].effect_with_negative_intent.value,
        })
    return {
        "classification": "FRAME", "subject": history.subject, "scope": history.scope,
        "base_sha256": hashlib.sha256(raw_base.encode("utf-8")).hexdigest(),
        "baseline_uncorrupted": _json_value(history.baseline_uncorrupted),
        "coverage_complete": _json_value(history.coverage_complete),
        "innocence": assessment.innocence.value, "episodes": episodes,
        "net_assessment": "UNKNOWN",
        "limitations": [
            "Conditional on supplied findings; evidence locators are not evidence verification.",
            "Innocence means preservation throughout this scope, not present recovery or guilt.",
            "No measure, cross-person ranking, causal discovery, or culpability rule supplied.",
        ],
    }


def conduct_report(
    history: History, conduct: Conduct, links: tuple[FormationLink, ...],
) -> dict[str, object]:
    """Keep each candidate path visible beside the aggregate assessment."""
    result = assess_conduct(history, conduct, links)
    return {
        "classification": "FRAME", "history": history_report(history),
        "conduct": _json_value(conduct),
        "candidate_paths": [
            {
                "episode_key": link.episode_key,
                "contribution": _json_value(link.contribution),
                "chaos_shaped_wrongdoing":
                    assess_conduct(history, conduct, (link,)).chaos_shaped_wrongdoing.value,
            }
            for link in sorted(links, key=lambda link: link.episode_key)
        ],
        "chaos_shaped_wrongdoing": result.chaos_shaped_wrongdoing.value,
        "harm": result.harm.value, "culpability": result.culpability.value,
        "scope_limit": "Only these candidate paths; not exclusive or inevitable causation.",
    }


def opportunity_report(history: History, episode_key: str) -> dict[str, object]:
    """FRAME: classify comfort and access within one explicitly named episode.

    The existing comfort finding concerns comfort IN belief, not belief alone.
    Its refutation therefore cannot establish disbelief. Access is externally
    assessed for this episode; model standing and consent do not establish it.
    These profiles are nominal categories, not an ordering or a moral score.
    """
    if type(history) is not History:
        raise TypeError("history must be a History")
    _name(episode_key, "episode key")
    episode = next((e for e in history.episodes if e.key == episode_key), None)
    if episode is None:
        raise ValueError(f"unknown episode {episode_key!r}")
    pair = (episode.comfort_of_opportunity.state, episode.available_opportunity.state)
    if EvidenceState.CONFLICTED in pair:
        profile = "CONFLICTED"
    elif EvidenceState.UNKNOWN in pair:
        profile = "UNKNOWN"
    else:
        comfort, access = (state is EvidenceState.SUPPORTED for state in pair)
        profile = {
            (True, True): "COMFORT_WITH_ACCESS",
            (True, False): "COMFORT_WITHOUT_ACCESS",
            (False, True): "ACCESS_WITHOUT_COMFORT",
            (False, False): "NEITHER_COMFORT_NOR_ACCESS",
        }[comfort, access]
    return {
        "classification": "FRAME", "history": history_report(history),
        "episode_key": episode.key, "position": episode.position,
        "comfort_of_opportunity": _json_value(episode.comfort_of_opportunity),
        "available_opportunity": _json_value(episode.available_opportunity),
        "pleasure_of_order": _json_value(episode.pleasure_of_order),
        "profile": profile, "belief_in_opportunity": "UNKNOWN",
        "deception": "UNKNOWN", "consent": "UNKNOWN", "culpability": "UNKNOWN",
        "net_order": "UNKNOWN",
        "limitations": [
            "Belief alone is not separately assessed; absent comfort does not mean disbelief.",
            "Access is a supplied episode finding, not established by this classification.",
            "Comfort without access does not establish misrepresentation or malicious intent.",
            "Opportunity profiles neither cancel harm nor establish responsibility or consent.",
        ],
    }


@dataclass(frozen=True, slots=True)
class PositiveFormationLink:
    """Contribution of a named favorable condition, not a morally good cause.

    Source selects pleasure, comfort, or actual opportunity exactly as defined
    in Episode. It does not supply either of the other source findings. The
    immutable history and act bind this particular contribution assessment.
    """

    history: History
    conduct: Conduct
    episode_key: str
    source: str
    contribution: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History or type(self.conduct) is not Conduct:
            raise TypeError("link must bind a History and Conduct")
        _name(self.episode_key, "episode key")
        if self.source not in ("pleasure_of_order", "comfort_of_opportunity", "available_opportunity"):
            raise ValueError("source must name pleasure, comfort, or available opportunity")
        _findings(self, ("contribution",))
        episode = next((e for e in self.history.episodes if e.key == self.episode_key), None)
        if episode is None:
            raise ValueError(f"unknown episode {self.episode_key!r}")
        if episode.position >= self.conduct.position:
            raise ValueError("a formative episode must be earlier than the conduct")


def positive_conduct_report(
    history: History, conduct: Conduct, link: PositiveFormationLink,
) -> dict[str, object]:
    """Conditional positive-context contribution without a normative upgrade."""
    if type(link) is not PositiveFormationLink:
        raise TypeError("link must be a PositiveFormationLink")
    if link.history != history or link.conduct != conduct:
        raise ValueError("positive formation evidence binds a different history or conduct")
    episode = next(e for e in history.episodes if e.key == link.episode_key)
    source = getattr(episode, link.source)
    shaped = _all((source.state, link.contribution.state))
    return {
        "classification": "FRAME", "history": history_report(history),
        "conduct": _json_value(conduct), "episode_key": link.episode_key,
        "source": link.source, "source_finding": _json_value(source),
        "contribution": _json_value(link.contribution),
        "opportunity_profile": opportunity_report(history, link.episode_key),
        "condition_shaped_conduct": shaped.value,
        "condition_shaped_wrongdoing": _all((shaped, conduct.wrongdoing.state)).value,
        "harm": conduct.harm.state.value, "morally_good_conduct": "UNKNOWN",
        "culpability": "UNKNOWN", "net_assessment": "UNKNOWN",
        "limitations": [
            "Positive names a formative condition, not the moral value of its consequences.",
            "A nominated act and supplied causal finding are not independent causal discovery.",
            "Pleasure, comfort and access neither imply one another nor cancel adverse formation.",
            "This link concerns conduct, not an unmeasured general improvement in agency.",
        ],
    }


def _recorded_joint_pattern(history: History) -> tuple[tuple[object, ...], ...]:
    """Within-history ordinal ranks and co-occurring supplied episode states."""
    ranks = {position: rank for rank, position in enumerate(sorted(
        {episode.position for episode in history.episodes}
    ))}
    return tuple(sorted(
        (ranks[episode.position], episode.authority, episode.system,
         tuple(getattr(episode, name).state.value for name in EPISODE_FINDINGS))
        for episode in history.episodes
    ))


def compare_histories(left: History, right: History) -> dict[str, object]:
    """Expose unequal recorded profiles without assigning net moral rank.

    The facet list compares marginal multisets of finding states. The joint
    pattern retains within-episode co-occurrence and relative ordinal position,
    along with declared authority and system. Episode keys and arbitrary
    numerical gaps between positions are ignored. Both are indexes into the
    full reports, not measures or findings about actual experiential equivalence.
    """
    left_report, right_report = history_report(left), history_report(right)
    different = []
    for name in EPISODE_FINDINGS:
        lhs = sorted(getattr(e, name).state.value for e in left.episodes)
        rhs = sorted(getattr(e, name).state.value for e in right.episodes)
        if lhs != rhs:
            different.append(name)
    joint_difference = (_recorded_joint_pattern(left)
                        != _recorded_joint_pattern(right))
    return {
        "classification": "FRAME", "left": left_report, "right": right_report,
        "different_recorded_facets": different,
        "recorded_joint_pattern_difference": (
            "PRESENT" if joint_difference else "NOT_DETECTED"
        ),
        "net_order": "UNKNOWN",
        "comparison_limit": (
            "Facet tallies and relative episode patterns describe supplied records, not measured impact. "
            "NOT_DETECTED does not establish equal lives, equivalent scopes, equal innocence "
            "or equal responsibility."
        ),
    }
