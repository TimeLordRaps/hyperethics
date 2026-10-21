"""Independent finite-measure laws and evidence-binding counterexamples."""

import json
from dataclasses import replace
from fractions import Fraction
from itertools import product

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Evidence, EvidenceState, History

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:measure",))


def measure(weights=(Fraction(1), Fraction(1, 2), Fraction(2))):
    from hyperethics.finite_measure import AlternativeMass, FiniteMeasure
    return FiniteMeasure("Declared example unit", tuple(
        AlternativeMass(k, f"Alternative {k}", w) for k, w in zip(("a", "b", "c"), weights)))


def assessment():
    from hyperethics.finite_measure import MeasurementAssessment, ReachabilityChange
    h = History(canonical_model(), "self-modeling-mind", "scope")
    c = ReachabilityChange(h, "op-authority", "One declared intervention", 0, 1,
                           measure(), frozenset({"a", "b"}), frozenset({"b", "c"}))
    return MeasurementAssessment(c, alternative_identity=ev(), coverage_complete=ev(),
                                 reachability_supported=ev(), mass_interpretation=ev())


def report(a):
    from hyperethics.finite_measure import measurement_report
    return measurement_report(a.change, a)


def test_exact_gain_and_loss_are_retained_without_ethical_net():
    r = json.loads(json.dumps(report(assessment())))
    assert r["numerical"] == {"before_mass": "3/2", "after_mass": "5/2",
                              "gain": "2", "loss": "1", "gained": ["c"], "lost": ["a"]}
    assert r["assessed_gain"] == "2" and r["assessed_loss"] == "1"
    assert r["causal_attribution"] == r["ethical_net_value"] == r["native_sign_bridge"] == "UNKNOWN"
    assert r["authorizes_external_action"] is False
    assert r["binding"]["measure"]["alternatives"][1]["mass"] == "1/2"


def test_empty_domain_exposes_vacuous_all_positive_without_inventing_an_alternative():
    from hyperethics.finite_measure import FiniteMeasure

    base = assessment()
    empty = replace(base.change, measure=FiniteMeasure("Declared example unit", ()),
                    before=frozenset(), after=frozenset())
    result = report(replace(base, change=empty))
    assert result["strictly_positive_masses"] is True  # universal over no entries
    assert result["positive_mass_alternative_exists"] is False
    assert result["numerical"]["gain"] == result["numerical"]["loss"] == "0"
    assert result["ethical_net_value"] == "UNKNOWN"
    assert report(base)["positive_mass_alternative_exists"] is True
    zero = replace(base.change, measure=measure((Fraction(0), Fraction(0), Fraction(0))))
    assert report(replace(base, change=zero))["positive_mass_alternative_exists"] is False


def test_finite_additivity_inclusion_and_empty_set_for_all_small_cases():
    keys = ("a", "b", "c")
    subsets = [frozenset(k for k, bit in zip(keys, bits) if bit) for bits in product((0, 1), repeat=3)]
    for weights in product((Fraction(0), Fraction(1, 2), Fraction(2)), repeat=3):
        m = measure(weights)
        assert m.mass(frozenset()) == 0
        for left, right in product(subsets, repeat=2):
            expected = sum((w for k, w in zip(keys, weights) if k in left), Fraction(0))
            assert m.mass(left) == expected
            if left <= right:
                assert m.mass(left) <= m.mass(right)
            if not left & right:
                assert m.mass(left | right) == m.mass(left) + m.mass(right)


def test_relabeling_and_reordering_preserve_computed_measure():
    from hyperethics.finite_measure import AlternativeMass, FiniteMeasure
    a = assessment()
    names = {"a": "renamed-a", "b": "renamed-b", "c": "renamed-c"}
    m = FiniteMeasure(a.change.measure.unit, tuple(AlternativeMass(names[x.key], x.definition, x.mass)
                                                   for x in reversed(a.change.measure.alternatives)))
    changed = replace(a.change, measure=m, before=frozenset(names[k] for k in a.change.before),
                      after=frozenset(names[k] for k in a.change.after))
    r = report(replace(a, change=changed))
    assert (r["numerical"]["gain"], r["numerical"]["loss"]) == ("2", "1")


def test_mass_preserving_refinement_does_not_inflate_gain():
    from hyperethics.finite_measure import AlternativeMass, FiniteMeasure
    a = assessment()
    m = a.change.measure
    refined = FiniteMeasure(m.unit, (*m.alternatives[:2], *(AlternativeMass(
        f"c-{i}", f"Refinement {i} of c", Fraction(2, 3)) for i in range(3))))
    c = replace(a.change, measure=refined, after=frozenset({"b", "c-0", "c-1", "c-2"}))
    r = report(replace(a, change=c))
    assert r["numerical"]["gain"] == "2"
    inflated = replace(refined, alternatives=(*refined.alternatives[:2], *(
        replace(x, mass=Fraction(2)) for x in refined.alternatives[2:])))
    assert report(replace(a, change=replace(c, measure=inflated)))["numerical"]["gain"] == "6"


def test_all_evidence_combinations_gate_interpretation_without_erasing_arithmetic():
    a = assessment()
    fields = ("alternative_identity", "coverage_complete", "reachability_supported", "mass_interpretation")
    for states in product(S, repeat=4):
        r = report(replace(a, **dict(zip(fields, map(ev, states)))))
        expected = next((s.value for s in (S.REFUTED, S.CONFLICTED, S.UNKNOWN) if s in states), "SUPPORTED")
        assert r["measurement_applicability"] == expected
        assert r["numerical"]["gain"] == "2"
        assert r["assessed_gain"] == ("2" if expected == "SUPPORTED" else None)
        assert r["assessed_loss"] == ("1" if expected == "SUPPORTED" else None)
        assert r["conflicted_findings"] == sorted(f for f, s in zip(fields, states) if s is S.CONFLICTED)


def test_changed_context_observations_weights_history_or_operation_rejects_reuse():
    from hyperethics.finite_measure import measurement_report
    a = assessment()
    c = a.change
    modified_mass = replace(c.measure.alternatives[0], mass=Fraction(100))
    changes = [replace(c, context="other context"), replace(c, operation="op-goodness"),
        replace(c, before_position=1, after_position=2), replace(c, before=frozenset()),
        replace(c, after=frozenset()), replace(c, history=replace(c.history, scope="different scope")),
        replace(c, measure=replace(c.measure, unit="different unit")),
        replace(c, measure=replace(c.measure, alternatives=(modified_mass, *c.measure.alternatives[1:])))]
    for changed in changes:
        with pytest.raises(ValueError, match="different change"):
            measurement_report(changed, a)


@pytest.mark.parametrize("value", (True, 1, 0.5, float("nan"), Fraction(-1)))
def test_masses_require_nonnegative_exact_rationals(value):
    from hyperethics.finite_measure import AlternativeMass
    with pytest.raises((TypeError, ValueError)):
        AlternativeMass("x", "X", value)


def test_domain_and_order_validation():
    from hyperethics.finite_measure import FiniteMeasure
    a = assessment()
    m = a.change.measure
    with pytest.raises(ValueError):
        replace(m, alternatives=(*m.alternatives, m.alternatives[0]))
    with pytest.raises(ValueError):
        m.mass(frozenset({"foreign"}))
    with pytest.raises(TypeError):
        m.mass({"a"})
    with pytest.raises(ValueError):
        replace(a.change, after=frozenset({"foreign"}))
    with pytest.raises(ValueError):
        replace(a.change, after_position=0)
    with pytest.raises(ValueError):
        replace(a.change, operation="imaginary-operation")
    assert FiniteMeasure("unit", ()).mass(frozenset()) == 0


def test_zero_mass_alternative_does_not_imply_absent_expansion():
    a = assessment()
    c = replace(a.change, measure=measure((Fraction(1), Fraction(1, 2), Fraction(0))))
    r = report(replace(a, change=c))
    assert r["numerical"]["gained"] == ["c"] and r["numerical"]["gain"] == "0"
    assert r["strictly_positive_masses"] is False


def test_positive_gain_matches_a_new_positive_weight_alternative():
    keys = ("a", "b", "c")
    subsets = tuple(frozenset(k for k, bit in zip(keys, bits) if bit)
                    for bits in product((False, True), repeat=3))
    for weights in product((Fraction(0), Fraction(1, 2), Fraction(2)), repeat=3):
        m = measure(weights)
        assigned = dict(zip(keys, weights))
        for before, after in product(subsets, repeat=2):
            newly_reachable = after - before
            expected = any(assigned[k] > 0 for k in newly_reachable)
            assert (m.mass(newly_reachable) > 0) is expected


def test_gain_loss_reversal_and_balance_identity_for_every_observation_pair():
    a = assessment()
    keys = ("a", "b", "c")
    subsets = [frozenset(k for k, bit in zip(keys, bits) if bit) for bits in product((0, 1), repeat=3)]
    for before, after in product(subsets, repeat=2):
        forward = report(replace(a, change=replace(a.change, before=before, after=after)))["numerical"]
        reverse = report(replace(a, change=replace(a.change, before=after, after=before)))["numerical"]
        assert forward["gain"] == reverse["loss"] and forward["loss"] == reverse["gain"]
        assert Fraction(forward["after_mass"]) - Fraction(forward["before_mass"]) == (
            Fraction(forward["gain"]) - Fraction(forward["loss"]))


def test_other_mind_cannot_reuse_measurement_findings():
    from hyperethics.finite_measure import measurement_report
    a = assessment()
    others = set(a.change.history.base.base.minds) - {a.change.history.subject}
    assert others
    for subject in others:
        changed = replace(a.change, history=replace(a.change.history, subject=subject))
        with pytest.raises(ValueError, match="different change"):
            measurement_report(changed, a)


def test_common_denominator_representation_preserves_every_subset_mass():
    from hyperethics.finite_measure import FiniteMeasure
    for weights in product((Fraction(0), Fraction(2, 3), Fraction(7, 11)), repeat=3):
        m = measure(weights)
        denominator, numerators = m.integer_scale()
        assert type(denominator) is int and denominator > 0
        assert all(type(n) is int and n >= 0 for _, n in numerators)
        for bits in product((False, True), repeat=3):
            subset = frozenset(k for k, bit in zip(("a", "b", "c"), bits) if bit)
            assert Fraction(sum(n for k, n in numerators if k in subset), denominator) == m.mass(subset)
    assert FiniteMeasure("unit", ()).integer_scale() == (1, ())
