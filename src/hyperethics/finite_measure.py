"""FRAME: an exact finite measure candidate, not an adopted ethical scale.

Rational masses use one declared unit per measure. No unit conversion, moral
aggregation, causal inference or native sign bridge is implicit. The finite
algebra is distinct from supplied evidence interpreting a reachability change.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import lcm

from .formation import Evidence, EvidenceState, History, _all, _findings, _json_value, _position
from .ground import _name


@dataclass(frozen=True, slots=True)
class AlternativeMass:
    """One declared semantic alternative and its mass in the owning measure's unit."""

    key: str
    definition: str
    mass: Fraction

    def __post_init__(self) -> None:
        _name(self.key, "alternative key")
        _name(self.definition, "alternative definition")
        if type(self.mass) is not Fraction:
            raise TypeError("mass must be an exact Fraction, not an implicit numeric conversion")
        if self.mass < 0:
            raise ValueError("mass must be nonnegative")


@dataclass(frozen=True, slots=True)
class FiniteMeasure:
    """Nonnegative finitely additive mass on subsets of the declared alternatives.

    Zero masses and an empty domain are allowed. Duplicate keys are rejected;
    semantic aliases under different keys require identity assessment. Masses
    need not sum to one and are not probabilities or evidence-confidence values.
    """

    unit: str
    alternatives: tuple[AlternativeMass, ...]

    def __post_init__(self) -> None:
        _name(self.unit, "measure unit")
        if type(self.alternatives) is not tuple or any(type(a) is not AlternativeMass for a in self.alternatives):
            raise TypeError("alternatives must be a tuple of AlternativeMass")
        if len({a.key for a in self.alternatives}) != len(self.alternatives):
            raise ValueError("duplicate alternative key")

    def mass(self, subset: frozenset[str]) -> Fraction:
        """Exact sum in this measure's unit; foreign or mutable subsets reject."""
        if type(subset) is not frozenset or any(type(key) is not str for key in subset):
            raise TypeError("subset must be a frozenset of alternative keys")
        if not subset <= {a.key for a in self.alternatives}:
            raise ValueError("subset contains an undeclared alternative")
        return sum((a.mass for a in self.alternatives if a.key in subset), Fraction(0))

    def integer_scale(self) -> tuple[int, tuple[tuple[str, int], ...]]:
        """Exact common-denominator representation; no change of declared mass unit.

        The empty measure has denominator one. Numerators retain alternative
        order. This supplies a computational bridge to the Lean numerator model,
        not a formal refinement proof of Python or ethical calibration.
        """
        denominator = lcm(*(a.mass.denominator for a in self.alternatives))
        numerators = tuple((a.key, a.mass.numerator * (denominator // a.mass.denominator))
                           for a in self.alternatives)
        return denominator, numerators


@dataclass(frozen=True, slots=True)
class ReachabilityChange:
    """Two declared observations; naming an operation establishes no causal link.

    Positions are dimensionless local ordinals, not native L3 order or physical
    time. The entire history, measure and observation pair bind the assessment.
    Alternative membership is declared here; its empirical support is separate.
    """

    history: History
    operation: str
    context: str
    before_position: int
    after_position: int
    measure: FiniteMeasure
    before: frozenset[str]
    after: frozenset[str]

    def __post_init__(self) -> None:
        if type(self.history) is not History or type(self.measure) is not FiniteMeasure:
            raise TypeError("change requires a History and FiniteMeasure")
        _name(self.operation, "operation")
        _name(self.context, "context")
        if self.operation not in self.history.base.operations:
            raise ValueError("operation must belong to the bound native model")
        _position(self.before_position)
        _position(self.after_position)
        if self.before_position >= self.after_position:
            raise ValueError("before position must precede after position")
        self.measure.mass(self.before)
        self.measure.mass(self.after)


MEASUREMENT_FINDINGS = (
    "alternative_identity", "coverage_complete", "reachability_supported", "mass_interpretation",
)


@dataclass(frozen=True, slots=True)
class MeasurementAssessment:
    """Supplied support for interpreting a complete, exact observation pair.

    alternative_identity assesses the intended semantic alternatives rather than
    label multiplicity. coverage_complete concerns this declared scope at both
    observations. reachability_supported concerns the stated before/after sets;
    mass_interpretation concerns the suitability of these exact masses and unit
    for the named measurement purpose. None establishes ethical net value.
    """

    change: ReachabilityChange
    alternative_identity: Evidence = Evidence()
    coverage_complete: Evidence = Evidence()
    reachability_supported: Evidence = Evidence()
    mass_interpretation: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.change) is not ReachabilityChange:
            raise TypeError("assessment must bind a ReachabilityChange")
        _findings(self, MEASUREMENT_FINDINGS)


def measurement_report(change: ReachabilityChange, assessment: MeasurementAssessment) -> dict[str, object]:
    """Separate exact finite arithmetic from conditional interpretation and ethics."""
    if type(change) is not ReachabilityChange or type(assessment) is not MeasurementAssessment:
        raise TypeError("report requires a ReachabilityChange and MeasurementAssessment")
    if change != assessment.change:
        raise ValueError("measurement findings bind a different change")
    measure = change.measure
    gained, lost = change.after - change.before, change.before - change.after
    gain, loss = measure.mass(gained), measure.mass(lost)
    state = _all(tuple(getattr(assessment, f).state for f in MEASUREMENT_FINDINGS))
    return {
        "classification": "FRAME finite measure candidate",
        "binding": {
            "history": _json_value(change.history), "operation": change.operation,
            "context": change.context, "before_position": change.before_position,
            "after_position": change.after_position,
            "measure": {"unit": measure.unit, "alternatives": [
                {"key": a.key, "definition": a.definition, "mass": str(a.mass)}
                for a in measure.alternatives]},
            "before": sorted(change.before), "after": sorted(change.after),
        },
        "numerical": {"before_mass": str(measure.mass(change.before)),
                      "after_mass": str(measure.mass(change.after)),
                      "gain": str(gain), "loss": str(loss),
                      "gained": sorted(gained), "lost": sorted(lost)},
        "findings": {f: _json_value(getattr(assessment, f)) for f in MEASUREMENT_FINDINGS},
        "conflicted_findings": sorted(f for f in MEASUREMENT_FINDINGS
                                      if getattr(assessment, f).state is EvidenceState.CONFLICTED),
        "measurement_applicability": state.value,
        "assessed_gain": str(gain) if state is EvidenceState.SUPPORTED else None,
        "assessed_loss": str(loss) if state is EvidenceState.SUPPORTED else None,
        "strictly_positive_masses": all(a.mass > 0 for a in measure.alternatives),
        "positive_mass_alternative_exists": any(a.mass > 0 for a in measure.alternatives),
        "causal_attribution": "UNKNOWN", "ethical_net_value": "UNKNOWN",
        "native_sign_bridge": "UNKNOWN", "authorizes_external_action": False,
        "limitations": [
            "Rational strings preserve exact numbers in the declared unit, not calibrated ethical value.",
            "Refuted applicability rejects this measurement interpretation, not the possibility of change.",
            "Raw arithmetic is over declared alternatives; it does not establish practical reachability.",
            "Exact binding does not authenticate reused evidence or detect renamed semantic aliases.",
            "Gain and loss remain separate; no cross-person aggregation or compensation is supplied.",
            "Zero mass does not imply an absent alternative or unchanged reachable set.",
            "All listed masses positive is vacuous for an empty domain; existence is separate.",
            "Native direction and operation labels do not establish transition causation or this measure.",
        ],
    }
