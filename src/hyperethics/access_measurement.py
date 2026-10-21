"""FRAME: bind finite measurement to exact assessed access observations."""

from dataclasses import dataclass, replace

from .access import AccessInventory, DomainMembership, inventory_report
from .finite_measure import MeasurementAssessment, ReachabilityChange, measurement_report
from .formation import Evidence, EvidenceState, _findings, _json_value
from .opportunity_order import _axis


@dataclass(frozen=True, slots=True)
class AccessMeasurementLink:
    """Source evidence for one exact change, with independently supplied correspondence.

    Correspondence asserts each inventory's domain, conditions and coverage refer
    to this measurement observation and purpose. Equal coordinates and definitions
    are structural checks, not proof of that assertion. Membership None retains
    the access contract's explicit STIPULATED mode; a tuple uses assessed membership.
    """

    change: ReachabilityChange
    before: AccessInventory
    after: AccessInventory
    axis: str
    before_correspondence: Evidence = Evidence()
    after_correspondence: Evidence = Evidence()
    before_memberships: tuple[DomainMembership, ...] | None = None
    after_memberships: tuple[DomainMembership, ...] | None = None

    def __post_init__(self) -> None:
        if type(self.change) is not ReachabilityChange:
            raise TypeError("link requires a ReachabilityChange")
        if self.axis not in ("practical", "free_informed"):
            raise ValueError("axis must be practical or free_informed")
        _findings(self, ("before_correspondence", "after_correspondence"))
        meanings = {a.key: a.definition for a in self.change.measure.alternatives}
        for side, position in (("before", self.change.before_position), ("after", self.change.after_position)):
            source = getattr(self, side)
            if type(source) is not AccessInventory:
                raise TypeError("sources must be AccessInventory values")
            if source.history != self.change.history:
                raise ValueError("source binds a different history")
            episode = next(e for e in source.history.episodes if e.key == source.episode_key)
            if episode.position != position:
                raise ValueError("source episode must match the exact observation position")
            if {c.alternative: c.definition for c in source.candidates} != meanings:
                raise ValueError("source alternatives must match measurement keys and definitions")
            inventory_report(source, memberships=getattr(self, f"{side}_memberships"))
        if self.before.definition != self.after.definition:
            raise ValueError("source domain definitions must match")


def _observation(source, expected, correspondence, field):
    """Reuse membership/feasibility conjunction; never map unknown to absence."""
    states = {key: finding.state for key, finding in _axis(source, field)}
    definite = all(state in (EvidenceState.SUPPORTED, EvidenceState.REFUTED) for state in states.values())
    listed = {key for key, state in states.items() if state is EvidenceState.SUPPORTED} if definite else None
    disagreements = sorted(key for key, state in states.items()
                           if (state is EvidenceState.SUPPORTED and key not in expected)
                           or (state is EvidenceState.REFUTED and key in expected))
    coverage = EvidenceState(source["coverage_complete"]["state"])
    if correspondence.state is EvidenceState.CONFLICTED or coverage is EvidenceState.CONFLICTED:
        status = EvidenceState.CONFLICTED
    elif correspondence.state is not EvidenceState.SUPPORTED:
        status = EvidenceState.UNKNOWN
    elif (EvidenceState.CONFLICTED in states.values()
          or disagreements
          or source["episode_access_consistency"] in ("CONFLICTED", "DISAGREEMENT")):
        status = EvidenceState.CONFLICTED
    elif not definite:
        status = EvidenceState.UNKNOWN
    elif coverage is not EvidenceState.SUPPORTED:
        status = EvidenceState.UNKNOWN
    else:
        status = EvidenceState.SUPPORTED
    return {"candidate_states": {k: s.value for k, s in states.items()},
            "definite_listed_set": sorted(listed) if listed is not None else None,
            "declared_set": sorted(expected), "correspondence": _json_value(correspondence),
            "declared_set_disagreements": disagreements,
            "observation_support": status.value}


def access_measurement_report(
    change: ReachabilityChange, assessment: MeasurementAssessment, link: AccessMeasurementLink,
) -> dict[str, object]:
    """Derive reachability support while preserving supplied findings and full sources."""
    if type(link) is not AccessMeasurementLink:
        raise TypeError("link must be an AccessMeasurementLink")
    if link.change != change:
        raise ValueError("access link binds a different change")
    original = measurement_report(change, assessment)
    before = inventory_report(link.before, memberships=link.before_memberships)
    after = inventory_report(link.after, memberships=link.after_memberships)
    field = "practical_access" if link.axis == "practical" else "free_informed_option"
    left = _observation(before, change.before, link.before_correspondence, field)
    right = _observation(after, change.after, link.after_correspondence, field)
    states = (left["observation_support"], right["observation_support"])
    derived = (EvidenceState.CONFLICTED if "CONFLICTED" in states else
               EvidenceState.UNKNOWN if "UNKNOWN" in states else EvidenceState.SUPPORTED)
    supplied = assessment.reachability_supported.state
    if supplied is EvidenceState.CONFLICTED or derived is EvidenceState.CONFLICTED:
        combined = EvidenceState.CONFLICTED
    elif supplied is EvidenceState.REFUTED:
        combined = EvidenceState.CONFLICTED if derived is EvidenceState.SUPPORTED else EvidenceState.REFUTED
    else:
        combined = derived
    projected = replace(assessment, reachability_supported=Evidence(
        combined, ("computed:access-measurement",),
        "Derived from the exact before/after source reports retained with this result."))
    return {
        "classification": "FRAME", "axis": link.axis,
        "input_measurement": original, "before_source": before, "after_source": after,
        "before_observation": left, "after_observation": right,
        "derived_reachability": derived.value,
        "source_measurement": measurement_report(change, projected),
        "authorizes_external_action": False,
        "limitations": [
            "The original supplied measurement and derived interpretation remain distinct reports.",
            "Source support does not supply identity, measurement-wide coverage or mass interpretation.",
            "Known source disagreement is exposed; unknown candidates are never silently excluded.",
            "Membership/feasibility uses the existing conjunction policy; raw conflicting facets remain in sources.",
            "Matching histories, positions and labels does not authenticate semantic correspondence.",
            "Refuted correspondence is unusable evidence, not proof of inaccessible alternatives.",
            "No operation causation, native sign bridge, ethical net value or action authority is inferred.",
        ],
    }


def access_measurement_bounds(
    change: ReachabilityChange, assessment: MeasurementAssessment, link: AccessMeasurementLink,
) -> dict[str, object]:
    """FRAME: marginal outer bounds over Boolean completions of listed access.

    Unknown membership admits either value; conflict admits no completion.
    Dependencies may narrow these envelopes. Separate endpoints need not be
    jointly attainable. Declared exact sets remain in the source report and
    are not established by producing an interval.
    """
    source = access_measurement_report(change, assessment, link)
    left = source['before_observation']['candidate_states']
    right = source['after_observation']['candidate_states']
    listed = None
    endpoint_sets = None
    if 'CONFLICTED' not in (*left.values(), *right.values()):
        before_lo = {key for key, state in left.items() if state == 'SUPPORTED'}
        before_hi = {key for key, state in left.items() if state != 'REFUTED'}
        after_lo = {key for key, state in right.items() if state == 'SUPPORTED'}
        after_hi = {key for key, state in right.items() if state != 'REFUTED'}
        # Same predicates as Lean gainBounds/lossBounds; correspondence is tested,
        # not a machine-checked refinement of this Python program.
        endpoint_sets = {
            'gain': {'guaranteed': sorted(after_lo - before_hi),
                     'possible': sorted(after_hi - before_lo)},
            'loss': {'guaranteed': sorted(before_lo - after_hi),
                     'possible': sorted(before_hi - after_lo)},
        }
        listed = {name: [str(change.measure.mass(frozenset(sets[kind])))
                         for kind in ('guaranteed', 'possible')]
                  for name, sets in endpoint_sets.items()}
    gates = {
        'alternative_identity': assessment.alternative_identity.state.value,
        'mass_interpretation': assessment.mass_interpretation.state.value,
        'measurement_coverage': assessment.coverage_complete.state.value,
        'before_coverage': link.before.coverage_complete.state.value,
        'after_coverage': link.after.coverage_complete.state.value,
        'before_correspondence': link.before_correspondence.state.value,
        'after_correspondence': link.after_correspondence.state.value,
    }
    blocked = [name for name, state in gates.items() if state != 'SUPPORTED']
    if listed is None:
        blocked.append('candidate_conflict')
    if source['derived_reachability'] == 'CONFLICTED':
        blocked.append('source_disagreement')
    if assessment.reachability_supported.state in (EvidenceState.REFUTED, EvidenceState.CONFLICTED):
        blocked.append('supplied_reachability_opposition')
    return {
        'classification': 'FRAME', 'source_report': source,
        'listed_bounds': listed, 'assessed_bounds': None if blocked else listed,
        'listed_endpoint_sets': endpoint_sets,
        'assessed_endpoint_sets': None if blocked else endpoint_sets,
        'gates': gates, 'blocked_by': blocked, 'unit': change.measure.unit,
        'authorizes_external_action': False,
        'limitations': [
            'Listed bounds concern only enumerated alternatives; incomplete coverage gives no exhaustive bound.',
            'Assessed bounds require supported identity, interpretation, coverage and correspondence.',
            'These are marginal outer bounds, not probabilities or jointly attainable rectangles.',
            'Endpoint sets describe unrestricted compatible completions; added dependencies may narrow possibility.',
            'Unrepresented dependence constraints can narrow the Boolean completion envelope.',
            'Exact declared sets, causal attribution and ethical net value are not established by bounds.',
        ],
    }
