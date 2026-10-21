"""FRAME: one purpose-relative witness of avoidable authority-caused chaos.

The alternative is assessed, not generated or recommended. Every comparison
and feasibility finding is supplied and remains unauthenticated. A supported
witness does not rewrite an Episode's independent `unnecessary` finding or
establish a global necessity, culpability, or whole-life net judgment.
"""

from dataclasses import dataclass

from .formation import Evidence, History, _all, _findings, _json_value
from .ground import _name

ALTERNATIVE_FINDINGS = (
    "context_alignment", "purpose_preserved", "alternative_feasible",
    "alternative_authorized", "choice_available_to_authority", "chaos_strictly_lower",
    "other_burdens_no_worse", "burden_scope_complete", "comparison_validity",
)


@dataclass(frozen=True, slots=True)
class AuthorityAlternative:
    """One exact episode and a declared alternative under the same purpose.

    Context alignment includes affected subject, timing and relevant background.
    Purpose preservation concerns the authority's named aim, not its legitimacy.
    The burden findings concern only the declared scope and do not define an
    exchange rate between chaos, opportunity, safety or other values.
    """

    history: History
    episode_key: str
    alternative_key: str
    purpose_definition: str
    burden_scope_definition: str
    context_alignment: Evidence = Evidence()
    purpose_preserved: Evidence = Evidence()
    alternative_feasible: Evidence = Evidence()
    alternative_authorized: Evidence = Evidence()
    choice_available_to_authority: Evidence = Evidence()
    chaos_strictly_lower: Evidence = Evidence()
    other_burdens_no_worse: Evidence = Evidence()
    burden_scope_complete: Evidence = Evidence()
    comparison_validity: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("alternative must bind an exact History")
        _name(self.episode_key, "episode key")
        _name(self.alternative_key, "alternative key")
        _name(self.purpose_definition, "purpose definition")
        _name(self.burden_scope_definition, "burden scope definition")
        if self.alternative_key == self.episode_key:
            raise ValueError("alternative key must differ from the episode key")
        if self.episode_key not in {e.key for e in self.history.episodes}:
            raise ValueError("alternative binds an unknown episode")
        _findings(self, ALTERNATIVE_FINDINGS)


def authority_alternative_report(candidate: AuthorityAlternative) -> dict[str, object]:
    """Report one conditional witness, without inferring malice or necessity."""
    if type(candidate) is not AuthorityAlternative:
        raise TypeError("report requires an AuthorityAlternative")
    episode = next(e for e in candidate.history.episodes
                   if e.key == candidate.episode_key)
    gates = {
        "chaos": episode.chaos.state,
        "authority_contribution": episode.authority_contribution.state,
        **{name: getattr(candidate, name).state for name in ALTERNATIVE_FINDINGS},
    }
    witness = _all(tuple(gates.values()))
    return {
        "classification": "FRAME", "assessment": _json_value(candidate),
        "subject": candidate.history.subject, "episode_key": episode.key,
        "authority": episode.authority, "system": episode.system,
        "negative_intent": episode.negative_intent.state.value,
        "episode_unnecessary": episode.unnecessary.state.value,
        "gates": {name: state.value for name, state in gates.items()},
        "blocked_by": [name for name, state in gates.items()
                       if state.value != "SUPPORTED"],
        "alternative_avoids_declared_chaos": witness.value,
        "actual_necessity": "UNKNOWN", "ethical_net": "UNKNOWN",
        "culpability": "UNKNOWN", "authorizes_external_action": False,
        "limitations": [
            "This is one alternative under one declared purpose and burden scope, not an exhaustive search.",
            "Refuting this candidate does not prove the original chaos necessary; another alternative may exist.",
            "A supported witness does not automatically change the episode's separately supplied unnecessary finding.",
            "Preserving a named purpose does not establish that the purpose or authority is legitimate.",
            "Feasibility, permission, authority choice, comparison validity, burden coverage and direction are supplied, not authenticated.",
            "Negative intent is not a gate; absence of malice cannot erase an effect or establish blame.",
            "No real-world intervention, lifetime net, relative culpability or authority to act follows.",
        ],
    }
