"""FRAME: conditional semantic correspondence for recorded formative paths.

This compares only supplied episode-facet patterns under explicit scope,
temporal and role abstractions. No locator is authenticated and no causal,
innocence, culpability or net-value comparison follows.
"""

from dataclasses import dataclass

from .formation import (
    EPISODE_FINDINGS,
    Evidence,
    EvidenceState,
    History,
    _findings,
    _json_value,
    _recorded_joint_pattern,
    compare_histories,
)
from .ground import _name

CORRESPONDENCE_FINDINGS = (
    "scope_alignment", "temporal_alignment", "facet_interpretation",
    "authority_role_abstraction", "system_role_abstraction",
)


@dataclass(frozen=True, slots=True)
class FacetCorrespondence:
    """Supplied alignment of one episode finding's meaning across histories."""

    facet: str
    left_meaning: str
    right_meaning: str
    alignment: Evidence

    def __post_init__(self) -> None:
        if self.facet not in EPISODE_FINDINGS:
            raise ValueError("facet must name an episode facet")
        _name(self.left_meaning, "left facet meaning")
        _name(self.right_meaning, "right facet meaning")
        _findings(self, ("alignment",))


@dataclass(frozen=True, slots=True)
class HistoryCorrespondence:
    """One proposed like-for-like reading of two exact declared histories.

    Scope and temporal alignment support comparing relative episode ranks for
    this purpose. Facet interpretation supports reading each common field the
    same way. The two role abstractions separately justify omitting authority
    and system labels when comparing the facet pattern; they do not assert
    that the authorities or systems themselves are ethically interchangeable.
    All findings are supplied evidence with unauthenticated locators.
    """

    left: History
    right: History
    purpose: str
    scope_definition: str
    temporal_definition: str
    facet_definition: str
    authority_role_definition: str
    system_role_definition: str
    scope_alignment: Evidence = Evidence()
    temporal_alignment: Evidence = Evidence()
    facet_interpretation: Evidence = Evidence()
    authority_role_abstraction: Evidence = Evidence()
    system_role_abstraction: Evidence = Evidence()
    facet_correspondences: tuple[FacetCorrespondence, ...] = ()

    def __post_init__(self) -> None:
        if type(self.left) is not History or type(self.right) is not History:
            raise TypeError("correspondence requires two exact History values")
        _name(self.purpose, "comparison purpose")
        for field in (
            "scope_definition", "temporal_definition", "facet_definition",
            "authority_role_definition", "system_role_definition",
        ):
            _name(getattr(self, field), field)
        _findings(self, CORRESPONDENCE_FINDINGS)
        if (type(self.facet_correspondences) is not tuple
                or any(type(item) is not FacetCorrespondence
                       for item in self.facet_correspondences)):
            raise TypeError("facet_correspondences must be a tuple of FacetCorrespondence")
        names = [item.facet for item in self.facet_correspondences]
        if len(names) != len(set(names)):
            raise ValueError("duplicate facet correspondence")


def _facet_pattern(history: History) -> tuple[tuple[object, ...], ...]:
    """Retain relative order and within-episode facets after role abstraction."""
    return tuple(sorted((rank, facets) for rank, _, _, facets
                        in _recorded_joint_pattern(history)))


def history_correspondence_report(
    left: History, right: History, assessment: HistoryCorrespondence,
) -> dict[str, object]:
    """Gate a descriptive path contrast on supplied correspondence findings."""
    if (type(left) is not History or type(right) is not History
            or type(assessment) is not HistoryCorrespondence):
        raise TypeError("report requires two Histories and a HistoryCorrespondence")
    if assessment.left != left or assessment.right != right:
        raise ValueError("correspondence binds different histories")
    raw = compare_histories(left, right)
    findings = {name: getattr(assessment, name) for name in CORRESPONDENCE_FINDINGS}
    facets = {item.facet: item for item in assessment.facet_correspondences}
    missing_facets = [name for name in EPISODE_FINDINGS if name not in facets]
    gates = {name: finding.state for name, finding in findings.items()}
    gates.update((f"facet:{name}", facets[name].alignment.state)
                 for name in EPISODE_FINDINGS if name in facets)
    gates.update((f"facet:{name}", EvidenceState.UNKNOWN) for name in missing_facets)
    gates["left_episode_coverage"] = left.coverage_complete.state
    gates["right_episode_coverage"] = right.coverage_complete.state
    unmet = [name for name, state in gates.items() if state is not EvidenceState.SUPPORTED]
    semantic_states = (tuple(finding.state for finding in findings.values())
                       + tuple(item.alignment.state for item in facets.values()))
    coverage_states = (left.coverage_complete.state, right.coverage_complete.state)
    if EvidenceState.CONFLICTED in (*semantic_states, *coverage_states):
        difference = "CONFLICTED"
    elif EvidenceState.REFUTED in semantic_states:
        difference = "NOT_COMPARABLE"
    elif (EvidenceState.UNKNOWN in semantic_states
          or missing_facets
          or any(state is not EvidenceState.SUPPORTED for state in coverage_states)):
        difference = "UNKNOWN"
    else:
        difference = "PRESENT" if _facet_pattern(left) != _facet_pattern(right) else "NOT_DETECTED"
    return {
        "classification": "FRAME", "purpose": assessment.purpose,
        "definitions": {
            name: getattr(assessment, name) for name in (
                "scope_definition", "temporal_definition", "facet_definition",
                "authority_role_definition", "system_role_definition",
            )
        },
        "raw_histories": raw,
        "correspondence_findings": {name: _json_value(finding)
                                    for name, finding in findings.items()},
        "facet_correspondences": [
            {"facet": name, "left_meaning": facets[name].left_meaning,
             "right_meaning": facets[name].right_meaning,
             "alignment": _json_value(facets[name].alignment)}
            for name in EPISODE_FINDINGS if name in facets
        ],
        "missing_facet_correspondences": missing_facets,
        "left_episode_coverage": _json_value(left.coverage_complete),
        "right_episode_coverage": _json_value(right.coverage_complete),
        "unmet_correspondence_gates": unmet,
        "comparable_joint_facet_difference": difference,
        "bounded_innocence_relation": "UNKNOWN", "causal_impact": "UNKNOWN",
        "ethical_net": "UNKNOWN", "relative_culpability": "UNKNOWN",
        "limitations": [
            "A supported abstraction licenses this one facet-pattern comparison, not role equivalence.",
            "Every compared facet needs separately supplied meaning alignment; words alone do not align it.",
            "Relative ordinal ranks are not shared durations or universal developmental stages.",
            "NOT_DETECTED means no difference in this declared pattern, not equivalent lives.",
            "All correspondence and episode findings are supplied, not authenticated.",
            "No formative causal effect, net magnitude or responsibility ranking is inferred.",
        ],
    }
