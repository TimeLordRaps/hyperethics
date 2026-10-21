"""FRAME: exact-episode interpretation of one authority alternative witness.

A candidate can conditionally support a declared reading of `unnecessary` only
when that reading, its scope, and the candidate's sources are separately tied
to the exact recorded episode. This does not alter Episode.unnecessary, prove
source authenticity, exhaust alternatives, or determine net impact or blame.
"""

from dataclasses import dataclass, fields

from .authority_alternative import (
    ALTERNATIVE_FINDINGS,
    AuthorityAlternative,
    authority_alternative_report,
)
from .formation import Episode, Evidence, EvidenceState, _all, _findings, _json_value
from .ground import _name


@dataclass(frozen=True, slots=True)
class ClaimCoordinate:
    """Declared meaning of one necessity claim, not proof of its source.

    Interval and population define whose burdens at which comparison window
    are assessed. They are prose identifiers, with no physical unit or
    implied completeness. Exact text identity prevents accidental projection;
    semantic adequacy remains a separate evidence question.
    """

    purpose_definition: str
    burden_scope_definition: str
    comparison_interval_definition: str
    affected_population_definition: str
    unnecessary_definition: str

    def __post_init__(self) -> None:
        for field in fields(self):
            _name(getattr(self, field.name), field.name)


@dataclass(frozen=True, slots=True)
class EpisodeAlternativeBridge:
    """Bind a candidate to the exact recorded episode and claim meaning.

    definition_alignment says the episode's `unnecessary` finding uses this
    purpose, burden scope and criterion. witness_suffices_for_definition says
    the candidate witness is sufficient under that declared criterion, not
    under every ethical reading of necessity. source_applicability concerns
    whether the cited findings apply to this exact episode and comparison;
    it does not authenticate the references.
    """

    alternative: AuthorityAlternative
    episode: Episode
    purpose_definition: str
    burden_scope_definition: str
    unnecessary_definition: str
    definition_alignment: Evidence = Evidence()
    witness_suffices_for_definition: Evidence = Evidence()
    source_applicability: Evidence = Evidence()
    recorded_claim: ClaimCoordinate | None = None
    candidate_claim: ClaimCoordinate | None = None

    def __post_init__(self) -> None:
        if type(self.alternative) is not AuthorityAlternative or type(self.episode) is not Episode:
            raise TypeError("bridge requires an AuthorityAlternative and exact Episode")
        for name in ("purpose_definition", "burden_scope_definition", "unnecessary_definition"):
            _name(getattr(self, name), name)
        source_episode = next(e for e in self.alternative.history.episodes
                              if e.key == self.alternative.episode_key)
        if self.episode != source_episode:
            raise ValueError("episode must equal the candidate's exact recorded episode")
        if self.purpose_definition != self.alternative.purpose_definition:
            raise ValueError("purpose_definition must match the candidate")
        if self.burden_scope_definition != self.alternative.burden_scope_definition:
            raise ValueError("burden_scope_definition must match the candidate")
        _findings(self, (
            "definition_alignment", "witness_suffices_for_definition", "source_applicability",
        ))
        for name in ("recorded_claim", "candidate_claim"):
            value = getattr(self, name)
            if value is not None and type(value) is not ClaimCoordinate:
                raise TypeError(f"{name} must be a ClaimCoordinate or None")
        if self.candidate_claim is not None:
            for name in ("purpose_definition", "burden_scope_definition", "unnecessary_definition"):
                if getattr(self.candidate_claim, name) != getattr(self, name):
                    raise ValueError(f"candidate_claim {name} must match the bridge")


def episode_alternative_report(bridge: EpisodeAlternativeBridge) -> dict[str, object]:
    """Keep one conditional sufficiency path distinct from the recorded claim."""
    if type(bridge) is not EpisodeAlternativeBridge:
        raise TypeError("report requires an EpisodeAlternativeBridge")
    candidate = authority_alternative_report(bridge.alternative)
    witness = EvidenceState(candidate["alternative_avoids_declared_chaos"])
    if bridge.recorded_claim is None or bridge.candidate_claim is None:
        coordinate_alignment = EvidenceState.UNKNOWN
        differences: list[str] = []
    else:
        differences = [field.name for field in fields(ClaimCoordinate)
                       if getattr(bridge.recorded_claim, field.name)
                       != getattr(bridge.candidate_claim, field.name)]
        coordinate_alignment = (EvidenceState.REFUTED if differences
                                else EvidenceState.SUPPORTED)
    gates = {
        "candidate_witness": witness,
        "claim_coordinate_alignment": coordinate_alignment,
        "definition_alignment": bridge.definition_alignment.state,
        "witness_suffices_for_definition": bridge.witness_suffices_for_definition.state,
        "source_applicability": bridge.source_applicability.state,
    }
    conditional = _all(tuple(gates.values()))
    candidate_references = set(bridge.episode.chaos.references)
    candidate_references.update(bridge.episode.authority_contribution.references)
    for name in ALTERNATIVE_FINDINGS:
        candidate_references.update(getattr(bridge.alternative, name).references)
    return {
        "classification": "FRAME", "assessment": _json_value(bridge),
        "candidate": candidate, "subject": bridge.alternative.history.subject,
        "episode_key": bridge.episode.key, "authority": bridge.episode.authority,
        "purpose_definition": bridge.purpose_definition,
        "burden_scope_definition": bridge.burden_scope_definition,
        "unnecessary_definition": bridge.unnecessary_definition,
        "candidate_witness": witness.value,
        "claim_coordinate_alignment": coordinate_alignment.value,
        "claim_coordinate_differences": differences,
        "declared_alignment_tension": (
            coordinate_alignment is EvidenceState.REFUTED
            and bridge.definition_alignment.state is EvidenceState.SUPPORTED
        ),
        "shared_source_references": sorted(
            candidate_references.intersection(bridge.episode.unnecessary.references)
        ),
        "independent_corroboration": "UNKNOWN",
        "interpretation_gates": {name: state.value for name, state in gates.items()},
        "blocked_by": [name for name, state in gates.items()
                       if state is not EvidenceState.SUPPORTED],
        "conditional_unnecessary_under_declared_definition": conditional.value,
        "recorded_episode_unnecessary": bridge.episode.unnecessary.state.value,
        "opposed_recorded_unnecessary": (
            conditional is EvidenceState.SUPPORTED
            and bridge.episode.unnecessary.state is EvidenceState.REFUTED
        ),
        "negative_intent": bridge.episode.negative_intent.state.value,
        "source_authenticity": "UNKNOWN", "actual_necessity": "UNKNOWN",
        "ethical_net": "UNKNOWN", "culpability": "UNKNOWN",
        "authorizes_external_action": False,
        "limitations": [
            "A failed candidate path does not prove the episode's chaos necessary.",
            "Matching source locators do not establish matching claim coordinates or independent corroboration.",
            "Recorded and candidate claim coordinates must be supplied and match before conditional projection.",
            "The purpose, burden scope, criterion and source applicability are supplied, not authenticated.",
            "A supported path is conditional and does not rewrite the recorded unnecessary finding.",
            "An opposed finding is a same-claim review tension, not a resolved factual verdict.",
            "Intent, corruption, whole-life net, culpability and action authority remain independent.",
        ],
    }
