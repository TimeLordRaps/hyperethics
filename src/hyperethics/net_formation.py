"""FRAME: conditional componentwise net comparison, without exchange weights.

Relations are supplied or source-bound comparisons, never evidence-state magnitudes.
Coverage and monotonicity are explicit premises. See docs/net_formation_contract.md.
"""

from dataclasses import dataclass
from enum import Enum

from .capacity_outcome import FormativeCapacityObservation
from .formation import Evidence, EvidenceState, _findings, _json_value
from .formation_order import Comparison, _history_consistency, compare_snapshots
from .formative_case import FormativeCase, compare_cases
from .ground import _name
from .history_correspondence import HistoryCorrespondence, history_correspondence_report
from .opportunity_order import OpportunityComparison, opportunity_comparison_report


class ComponentRelation(str, Enum):
    LEFT_LESS = "LEFT_LESS"
    EQUAL = "EQUAL"
    LEFT_MORE = "LEFT_MORE"
    CROSSING = "CROSSING"
    UNKNOWN = "UNKNOWN"
    CONFLICTED = "CONFLICTED"
    NOT_COMPARABLE = "NOT_COMPARABLE"

    def __bool__(self):
        raise TypeError("ComponentRelation has no truth value")


class ComponentDirection(str, Enum):
    LOWER_PREFERRED = "LOWER_PREFERRED"
    HIGHER_PREFERRED = "HIGHER_PREFERRED"


@dataclass(frozen=True, slots=True)
class ComparisonFrame:
    left: FormativeCase
    right: FormativeCase
    scope: str

    def __post_init__(self) -> None:
        if type(self.left) is not FormativeCase or type(self.right) is not FormativeCase:
            raise TypeError("frame must bind two FormativeCase values")
        _name(self.scope, "comparison scope")


@dataclass(frozen=True, slots=True)
class ComponentComparison:
    """Declared component order and preferred direction for one exact frame.

    No physical unit or magnitude is supplied. Meaning must identify what is
    compared; direction_basis must justify the selected preference for this
    scope. comparison_basis supports the declared relation, not mere occurrence.
    """

    frame: ComparisonFrame
    key: str
    meaning: str
    direction: ComponentDirection
    relation: ComponentRelation
    comparison_basis: Evidence = Evidence()
    direction_basis: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.frame) is not ComparisonFrame:
            raise TypeError("frame must be a ComparisonFrame")
        _name(self.key, "component key")
        _name(self.meaning, "component meaning")
        if type(self.direction) is not ComponentDirection:
            raise TypeError("direction must be a ComponentDirection")
        if type(self.relation) is not ComponentRelation:
            raise TypeError("relation must be a ComponentRelation")
        _findings(self, ("comparison_basis", "direction_basis"))


@dataclass(frozen=True, slots=True)
class OpportunityComponent:
    """FRAME: interpret a whole-domain inclusion order in one exact case frame.

    Interpretation supports using the named source domain and selected axis as
    this component for this scope. Direction remains a separate ethical premise.
    Neither finding establishes formative causation or cardinal magnitude.
    """

    frame: ComparisonFrame
    key: str
    meaning: str
    direction: ComponentDirection
    source: OpportunityComparison
    axis: str
    interpretation: Evidence = Evidence()
    direction_basis: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.frame) is not ComparisonFrame:
            raise TypeError("frame must be a ComparisonFrame")
        if type(self.source) is not OpportunityComparison:
            raise TypeError("source must be an OpportunityComparison")
        if (self.source.left.history != self.frame.left.history
                or self.source.right.history != self.frame.right.history):
            raise ValueError("opportunity source histories must match ordered case histories")
        if self.axis not in ("practical", "free_informed"):
            raise ValueError("axis must be practical or free_informed")
        _name(self.key, "component key")
        _name(self.meaning, "component meaning")
        if type(self.direction) is not ComponentDirection:
            raise TypeError("direction must be a ComponentDirection")
        _findings(self, ("interpretation", "direction_basis"))


@dataclass(frozen=True, slots=True)
class AspectComponent:
    """FRAME: interpret the inclusion order of declared snapshot aspects.

    The component concerns current corruption or exposure on exactly these
    aspects. Interpretation must support using that observation for the frame's
    purpose; it cannot establish historical preservation or causal contribution.
    """

    frame: ComparisonFrame
    key: str
    meaning: str
    direction: ComponentDirection
    source: Comparison
    axis: str
    interpretation: Evidence = Evidence()
    direction_basis: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.frame) is not ComparisonFrame:
            raise TypeError("frame must be a ComparisonFrame")
        if type(self.source) is not Comparison:
            raise TypeError("source must be a Comparison")
        if (self.source.left.history != self.frame.left.history
                or self.source.right.history != self.frame.right.history):
            raise ValueError("aspect source histories must match ordered case histories")
        if self.axis not in ("corruption", "exposure"):
            raise ValueError("axis must be corruption or exposure")
        _name(self.key, "component key")
        _name(self.meaning, "component meaning")
        if type(self.direction) is not ComponentDirection:
            raise TypeError("direction must be a ComponentDirection")
        _findings(self, ("interpretation", "direction_basis"))


@dataclass(frozen=True, slots=True)
class HistoricalPathComponent:
    """FRAME: a supplied effect contrast bound to a comparable formative path.

    Correspondence establishes only a descriptive path difference. Separate
    findings must support interpreting that difference as the named component
    and its causal contribution to the supplied effect contrast. The effect's
    own comparison and direction premises remain independent gates.
    """

    effect: ComponentComparison
    source: HistoryCorrespondence
    path_interpretation: Evidence = Evidence()
    causal_contribution: Evidence = Evidence()

    @property
    def frame(self) -> ComparisonFrame:
        return self.effect.frame

    @property
    def key(self) -> str:
        return self.effect.key

    @property
    def meaning(self) -> str:
        return self.effect.meaning

    @property
    def direction_basis(self) -> Evidence:
        return self.effect.direction_basis

    def __post_init__(self) -> None:
        if type(self.effect) is not ComponentComparison:
            raise TypeError("effect must be a ComponentComparison")
        if type(self.source) is not HistoryCorrespondence:
            raise TypeError("source must be a HistoryCorrespondence")
        if (self.source.left != self.frame.left.history
                or self.source.right != self.frame.right.history):
            raise ValueError("path source histories must match ordered case histories")
        if self.effect.relation is ComponentRelation.EQUAL:
            raise ValueError("historical path effect must declare a difference or uncertainty")
        _findings(self, ("path_interpretation", "causal_contribution"))


CAPACITY_FINDINGS = (
    "left_measurement", "right_measurement", "outcome_alignment",
    "temporal_alignment", "transportability", "effect_correspondence",
    "path_capacity_contribution",
)


@dataclass(frozen=True, slots=True)
class CapacityPathComponent:
    """FRAME: one named capability contrast bound to an exact historical path.

    The raw Boolean pair is descriptive. Cross-history outcome meaning, timing,
    transport, measurement and identity with the declared effect need separate
    findings; the historical path's own causal and ethical findings also remain
    load-bearing. This is not Layer 4's capacity to rescind or whole-life net.
    """

    historical: HistoricalPathComponent
    left: FormativeCapacityObservation
    right: FormativeCapacityObservation
    left_measurement: Evidence = Evidence()
    right_measurement: Evidence = Evidence()
    outcome_alignment: Evidence = Evidence()
    temporal_alignment: Evidence = Evidence()
    transportability: Evidence = Evidence()
    effect_correspondence: Evidence = Evidence()
    path_capacity_contribution: Evidence = Evidence()

    @property
    def frame(self) -> ComparisonFrame:
        return self.historical.frame

    @property
    def key(self) -> str:
        return self.historical.key

    @property
    def meaning(self) -> str:
        return self.historical.meaning

    @property
    def direction_basis(self) -> Evidence:
        return self.historical.direction_basis

    def __post_init__(self) -> None:
        if type(self.historical) is not HistoricalPathComponent:
            raise TypeError("capacity path needs a HistoricalPathComponent")
        if (type(self.left) is not FormativeCapacityObservation
                or type(self.right) is not FormativeCapacityObservation):
            raise TypeError("capacity path needs two FormativeCapacityObservation values")
        if (self.left.history != self.frame.left.history
                or self.right.history != self.frame.right.history):
            raise ValueError("capacity observations bind different histories")
        if self.left.key != self.right.key:
            raise ValueError("capacity key must match across histories")
        _findings(self, CAPACITY_FINDINGS)


@dataclass(frozen=True, slots=True)
class NetComparison:
    frame: ComparisonFrame
    components: tuple[
        ComponentComparison | OpportunityComponent | AspectComponent
        | HistoricalPathComponent | CapacityPathComponent, ...
    ]
    coverage: Evidence = Evidence()
    monotonicity: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.frame) is not ComparisonFrame:
            raise TypeError("frame must be a ComparisonFrame")
        if type(self.components) is not tuple or any(
            type(c) not in (ComponentComparison, OpportunityComponent, AspectComponent,
                            HistoricalPathComponent, CapacityPathComponent)
            for c in self.components
        ):
            raise TypeError("components must be a tuple of supported component values")
        if not self.components:
            raise ValueError("component inventory must be nonempty")
        if (len({c.key for c in self.components}) != len(self.components)
                or len({c.meaning for c in self.components}) != len(self.components)):
            raise ValueError("duplicate component key or meaning")
        if any(c.frame != self.frame for c in self.components):
            raise ValueError("component evidence binds a different frame")
        for kind, label in ((OpportunityComponent, "opportunity"), (AspectComponent, "aspect")):
            sources = [(c.source, c.axis) for c in self.components if type(c) is kind]
            if any(source in sources[:i] for i, source in enumerate(sources)):
                raise ValueError(f"duplicate {label} source and axis")
        _findings(self, ("coverage", "monotonicity"))


def _oriented(component: ComponentComparison) -> str:
    states = (component.comparison_basis.state, component.direction_basis.state)
    if EvidenceState.CONFLICTED in states or component.relation is ComponentRelation.CONFLICTED:
        return "CONFLICTED"
    if (component.direction_basis.state is EvidenceState.REFUTED
            or component.relation is ComponentRelation.NOT_COMPARABLE):
        return "NOT_COMPARABLE"
    if any(s is not EvidenceState.SUPPORTED for s in states):
        return "UNKNOWN"
    relation = component.relation
    if relation in (ComponentRelation.UNKNOWN, ComponentRelation.CROSSING):
        return relation.value
    if relation is ComponentRelation.EQUAL:
        return "EQUAL"
    left_preferred = ((relation is ComponentRelation.LEFT_MORE)
                      == (component.direction is ComponentDirection.HIGHER_PREFERRED))
    return "LEFT" if left_preferred else "RIGHT"


def _capacity_raw_relation(component: CapacityPathComponent) -> ComponentRelation:
    if component.left.present == component.right.present:
        return ComponentRelation.EQUAL
    return (ComponentRelation.LEFT_MORE if component.left.present
            else ComponentRelation.LEFT_LESS)


def _component_report(
    component: ComponentComparison | OpportunityComponent | AspectComponent
    | HistoricalPathComponent | CapacityPathComponent,
) -> dict[str, object]:
    if type(component) is ComponentComparison:
        return {"comparison": _json_value(component), "oriented_relation": _oriented(component)}
    if type(component) is CapacityPathComponent:
        historical = _component_report(component.historical)
        raw = _capacity_raw_relation(component)
        states = {name: getattr(component, name).state for name in CAPACITY_FINDINGS}
        source_orientation = historical["oriented_relation"]
        relation_ready = (
            all(state is EvidenceState.SUPPORTED for name, state in states.items()
                if name != "path_capacity_contribution")
            and component.historical.effect.comparison_basis.state is EvidenceState.SUPPORTED
            and component.historical.effect.relation in (
                ComponentRelation.LEFT_LESS, ComponentRelation.LEFT_MORE))
        relation_mismatch = (relation_ready
                             and raw is not component.historical.effect.relation)
        if (source_orientation == "CONFLICTED"
                or EvidenceState.CONFLICTED in states.values()):
            oriented = "CONFLICTED"
        elif (source_orientation == "NOT_COMPARABLE"
              or EvidenceState.REFUTED in states.values()):
            oriented = "NOT_COMPARABLE"
        elif relation_mismatch:
            oriented = "CONFLICTED"
        elif (source_orientation == "UNKNOWN"
              or any(state is not EvidenceState.SUPPORTED for state in states.values())):
            oriented = "UNKNOWN"
        elif raw is not component.historical.effect.relation:
            oriented = "CONFLICTED"
        else:
            oriented = source_orientation
        return {
            "comparison": _json_value(component.historical.effect),
            "oriented_relation": oriented,
            "raw_capacity_relation": raw.value,
            "raw_effect_relation_consistency": (
                "DISAGREEMENT" if relation_mismatch else
                "AGREEMENT" if relation_ready else "UNKNOWN"),
            "unmet_capacity_gates": [name for name, state in states.items()
                                     if state is not EvidenceState.SUPPORTED],
            "source_binding": _json_value(component),
            "source_report": historical["source_report"],
            "historical_component_report": historical,
            "capacity_limit": (
                "A named capability under stated conditions is not general agency, "
                "Layer 4 consent capacity, or a whole-life outcome."
            ),
        }
    if type(component) is HistoricalPathComponent:
        source = history_correspondence_report(
            component.source.left, component.source.right, component.source)
        difference = source["comparable_joint_facet_difference"]
        states = (component.path_interpretation.state, component.causal_contribution.state,
                  component.effect.comparison_basis.state, component.effect.direction_basis.state)
        if (difference == "CONFLICTED" or EvidenceState.CONFLICTED in states
                or component.effect.relation is ComponentRelation.CONFLICTED):
            oriented = "CONFLICTED"
        elif (difference == "NOT_COMPARABLE"
              or component.path_interpretation.state is EvidenceState.REFUTED
              or component.effect.relation is ComponentRelation.NOT_COMPARABLE):
            oriented = "NOT_COMPARABLE"
        elif (difference != "PRESENT"
              or any(state is not EvidenceState.SUPPORTED for state in states)):
            oriented = "UNKNOWN"
        else:
            oriented = _oriented(component.effect)
        return {"comparison": _json_value(component.effect),
                "oriented_relation": oriented,
                "source_binding": _json_value(component), "source_report": source}
    if type(component) is OpportunityComponent:
        source = opportunity_comparison_report(component.source)
        raw_relation = source[f"domain_{component.axis}_relation"]
    else:
        source = _json_value(compare_snapshots(component.source))
        source["left_history_consistency"] = _history_consistency(component.source.left).value
        source["right_history_consistency"] = _history_consistency(component.source.right).value
        raw_relation = source[component.axis]["order"]
        if (component.axis == "corruption" and "CONFLICTED" in
                (source["left_history_consistency"], source["right_history_consistency"])):
            raw_relation = "CONFLICTED"
    relation = {
        "LEFT_STRICT_SUBSET": ComponentRelation.LEFT_LESS,
        "RIGHT_STRICT_SUBSET": ComponentRelation.LEFT_MORE,
        "LESS_AFFECTED": ComponentRelation.LEFT_LESS,
        "MORE_AFFECTED": ComponentRelation.LEFT_MORE,
        "EQUAL": ComponentRelation.EQUAL,
        "INCOMPARABLE": ComponentRelation.CROSSING,
        "UNKNOWN": ComponentRelation.UNKNOWN,
        "CONFLICTED": ComponentRelation.CONFLICTED,
        "NOT_COMPARABLE": ComponentRelation.NOT_COMPARABLE,
    }[raw_relation]
    resolved = ComponentComparison(component.frame, component.key, component.meaning,
                                   component.direction, relation, component.interpretation,
                                   component.direction_basis)
    return {"comparison": _json_value(resolved), "oriented_relation": _oriented(resolved),
            "source_binding": _json_value(component), "source_report": source}


def _comparison_premises_supported(
    component: ComponentComparison | OpportunityComponent | AspectComponent
    | HistoricalPathComponent | CapacityPathComponent,
) -> bool:
    """A descriptive contrast does not require a preferred direction."""
    if type(component) is ComponentComparison:
        premises = (component.comparison_basis,)
    elif type(component) is CapacityPathComponent:
        return (_comparison_premises_supported(component.historical)
                and _capacity_raw_relation(component) is component.historical.effect.relation
                and all(getattr(component, name).state is EvidenceState.SUPPORTED
                        for name in CAPACITY_FINDINGS))
    elif type(component) is HistoricalPathComponent:
        source = history_correspondence_report(
            component.source.left, component.source.right, component.source)
        return (source["comparable_joint_facet_difference"] == "PRESENT"
                and all(finding.state is EvidenceState.SUPPORTED for finding in (
                    component.path_interpretation, component.causal_contribution,
                    component.effect.comparison_basis)))
    else:
        premises = (component.interpretation, component.source.basis)
        if type(component) is OpportunityComponent:
            premises += (component.source.left.coverage_complete,
                         component.source.right.coverage_complete)
    return all(p.state is EvidenceState.SUPPORTED for p in premises)


def _ordering_premises_supported(
    component: ComponentComparison | OpportunityComponent | AspectComponent
    | HistoricalPathComponent | CapacityPathComponent,
) -> bool:
    """Unknown order values differ from unsupported comparison or direction."""
    return (_comparison_premises_supported(component)
            and component.direction_basis.state is EvidenceState.SUPPORTED)


def net_comparison_report(comparison: NetComparison) -> dict[str, object]:
    """Whole-scope conclusions are conditional on all declared premises."""
    if type(comparison) is not NetComparison:
        raise TypeError("comparison must be a NetComparison")
    components = sorted(comparison.components, key=lambda c: c.key)
    reports = [_component_report(c) for c in components]
    orientations = [r["oriented_relation"] for r in reports]
    difference_relations = {"LEFT_LESS", "LEFT_MORE", "CROSSING"}
    difference_witnesses = [
        c.key for c, r in zip(components, reports)
        if (r["comparison"]["relation"] in difference_relations
            and _comparison_premises_supported(c))
    ]
    crossing = next(([c.key] for c, o in zip(components, orientations) if o == "CROSSING"), [])
    if not crossing and {"LEFT", "RIGHT"}.issubset(orientations):
        crossing = sorted(next(c.key for c, o in zip(components, orientations) if o == direction)
                          for direction in ("LEFT", "RIGHT"))
    unknown_premises_supported = all(
        _ordering_premises_supported(c) for c, o in zip(components, orientations) if o == "UNKNOWN")
    if "CONFLICTED" in orientations:
        listed = "CONFLICTED"
    elif "NOT_COMPARABLE" in orientations:
        listed = "NOT_COMPARABLE"
    elif crossing and unknown_premises_supported:
        listed = "CROSSING"
    elif "UNKNOWN" in orientations:
        listed = "UNKNOWN"
    elif "LEFT" in orientations:
        listed = "LEFT_NO_WORSE"
    elif "RIGHT" in orientations:
        listed = "RIGHT_NO_WORSE"
    else:
        listed = "COMPONENTWISE_EQUAL"
    premises = (comparison.coverage.state, comparison.monotonicity.state)
    whole = listed
    if EvidenceState.CONFLICTED in premises:
        whole = "CONFLICTED"
    elif any(s is not EvidenceState.SUPPORTED for s in premises):
        whole = "UNKNOWN"
    return {
        "classification": "FRAME", "scope": comparison.frame.scope,
        "cases": compare_cases(comparison.frame.left, comparison.frame.right),
        "components": reports,
        "coverage": _json_value(comparison.coverage),
        "monotonicity": _json_value(comparison.monotonicity),
        "listed_component_relation": listed, "whole_scope_relation": whole,
        "supplied_difference_witness_components": difference_witnesses,
        "crossing_witness_components": crossing,
        "strict_net_benefit": "UNKNOWN", "cardinal_net_difference": "UNKNOWN",
        "relative_culpability": "UNKNOWN",
        "limitations": [
            "Weak relations require supplied comparisons or interpreted source orders and justified directions.",
            "Opportunity inclusion does not establish formative causation or cardinal magnitude.",
            "A named capability observation is not general agency or a whole-life capacity measure.",
            "A capacity-path comparison needs outcome, time, transport, causal and ethical premises.",
            "Snapshot aspects do not establish historical innocence or total exposure/corruption.",
            "Crossing does not mean equal value; no exchange weights or strict benefit inferred.",
            "Crossing witnesses survive unknown order values, not missing ordering premises.",
            "Difference witnesses name supplied, scoped component contrasts, not net value differences.",
            "Witness keys name a supported subprofile; they do not override conflicts or coverage gates.",
            "Matching component meanings do not prove independence or exhaustive coverage.",
            "Distinct keys or evidence locators do not prove distinct effects; witness count is not benefit magnitude.",
            "Opposed directions for one actual effect need semantic review; CROSSING describes only the declared profile.",
            "Constructing a new assessment does not authenticate reused evidence locators.",
        ],
    }
