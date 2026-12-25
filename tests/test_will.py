"""Current L2 point contract; obsolete six slots are rejected."""
import itertools
from dataclasses import fields

import pytest

import hyperethics
import hyperethics.will as will
from hyperethics.will import (
    ELECTROPHYSICS_LIVES_IN,
    PROFILES,
    Axis,
    Invariance,
    InvariantSource,
    Progression,
    ProgressionKind,
    Relation,
    TimeAxis,
    WillPoint,
    WillProfile,
    axes,
    invariances,
    is_habit,
    is_lifelong_vow,
    is_passing_mood,
    is_true_moral_operator,
    self_representation_does_not_entail_self_sourcing,
    temporal_chain,
)


def test_product_roundtrips_every_finite_fixture():
    assert axes() == tuple(Axis)
    assert [a.value for a in axes()] == ["time", "relation", "invariance"]
    assert temporal_chain() == tuple(TimeAxis)
    assert not hasattr(hyperethics, "will_dynamics")
    assert invariances() == tuple(Invariance)
    assert [f.name for f in fields(WillPoint)] == ["time", "relation", "invariance"]
    progressions = (Progression.ephemeral(), Progression.indefinite(), Progression.periodic(0),
                    Progression.periodic(3))
    for t, p, i in itertools.product(TimeAxis, progressions, Invariance):
        coordinates = (t, Relation(p, ("coherence", "resonance")), i)
        point = WillPoint.of_triple(coordinates)
        assert point.to_triple() == coordinates
        assert WillPoint.of_triple(point.to_triple()) == point


@pytest.mark.parametrize("n", [-1, 1.0, True, None, "1"])
def test_periodic_frequency_is_natural(n):
    with pytest.raises(ValueError):
        Progression.periodic(n)


def test_axes_independent_and_regions():
    q = "same"
    vow = WillPoint(TimeAxis.PAST, Relation(Progression.indefinite(), q), Invariance.INVARIANT)
    mood = WillPoint(TimeAxis.PRESENT, Relation(Progression.ephemeral(), q), Invariance.VARIABLE)
    assert is_lifelong_vow(vow) and not is_passing_mood(vow)
    assert is_passing_mood(mood) and not is_lifelong_vow(mood)
    for t, i in itertools.product(TimeAxis, Invariance):
        h = WillPoint(t, Relation(Progression.periodic(4), q), i)
        assert is_habit(h) and not is_lifelong_vow(h) and not is_passing_mood(h)


def test_old_shape_not_active():
    from hyperethics import legacy_will
    for name in ("Component", "NativeComponent", "NativeWill", "Role", "ROLE_OF",
                 "WILL_CONCORDANCE", "role_of", "components_with_role", "operational_view"):
        assert not hasattr(will, name) and not hasattr(hyperethics, name)
    legacy = legacy_will.NativeWill("P", "N", "F", "I", "V", "R")
    with pytest.raises(ValueError):
        WillPoint.of_triple(("P", "N", "F", "I", "V", "R"))
    with pytest.raises(ValueError):
        WillPoint.of_triple(legacy)
    with pytest.raises(TypeError):
        WillPoint(legacy_will.Component.PAST, Relation(Progression.ephemeral(), None),
                  Invariance.VARIABLE)
    with pytest.raises(TypeError):
        WillPoint(TimeAxis.PAST, legacy, Invariance.VARIABLE)
    with pytest.raises(TypeError):
        WillPoint(TimeAxis.PAST, Relation(Progression.ephemeral(), None), "variable")


def test_nonperiodic_frequency_rejected():
    with pytest.raises(ValueError):
        Progression(ProgressionKind.INDEFINITE, 1)
    with pytest.raises(TypeError):
        Progression("periodic", 1)


# --- the moral-operator discriminator ---------------------------------------


def test_self_representation_does_not_entail_a_self_sourced_invariant():
    """The conclusive refutation: one countermodel settles a universal claim."""
    witness = self_representation_does_not_entail_self_sourcing()
    assert witness.represents_as_creator is True
    assert is_true_moral_operator(witness) is False


def test_the_true_moral_operator_is_the_self_sourced_one():
    operator = next(p for p in PROFILES if p.entity == "true-moral-operator")
    assert operator.invariant_source is InvariantSource.SELF_SOURCED
    assert is_true_moral_operator(operator) is True


def test_exactly_one_canonical_profile_is_a_true_moral_operator():
    assert sum(1 for p in PROFILES if is_true_moral_operator(p)) == 1


def test_self_representation_is_cheap_and_spans_both_verdicts():
    """Representing as creator is near-universal, so it cannot discriminate."""
    representing = [p for p in PROFILES if p.represents_as_creator]
    assert len(representing) >= 2
    assert {is_true_moral_operator(p) for p in representing} == {True, False}


def test_the_source_alone_decides_the_verdict():
    """Two profiles differing only in source get opposite verdicts."""
    self_sourced = WillProfile("x", InvariantSource.SELF_SOURCED, False)
    externally = WillProfile("x", InvariantSource.EXTERNALLY_SOURCED, False)
    assert is_true_moral_operator(self_sourced) is True
    assert is_true_moral_operator(externally) is False


def test_absent_invariant_will_is_not_self_sourced():
    assert is_true_moral_operator(WillProfile("none", InvariantSource.ABSENT, True)) is False


def test_a_profile_rejects_a_non_enum_source():
    with pytest.raises(TypeError, match="InvariantSource"):
        WillProfile("x", "SELF_SOURCED", True)


def test_a_profile_rejects_an_empty_entity():
    with pytest.raises(ValueError, match="nonempty"):
        WillProfile("   ", InvariantSource.SELF_SOURCED, True)


def test_a_profile_rejects_a_non_boolean_self_representation():
    with pytest.raises(TypeError, match="bool"):
        WillProfile("x", InvariantSource.SELF_SOURCED, 1)


# --- what this layer deliberately does not contain --------------------------


def test_the_electrical_reading_is_not_in_this_layer():
    """Per the declared placement, the combination field holds all of it.

    Checked rather than documented: a foundation that kept a private copy of the
    correspondence would drift from the field that declares the bridges, which is
    exactly the failure the citation discipline exists to prevent.
    """
    import hyperethics.will as module

    for absent in (
        "CORRESPONDENCE", "Correspondence", "Termformer", "TERMFORMERS", "Term",
        "atom", "Equation", "DERIVED_EQUATIONS", "ConstantWill", "resonant_rate",
        "damping_ratio", "regime", "reciprocal_binding",
    ):
        assert not hasattr(module, absent), f"{absent} belongs to {ELECTROPHYSICS_LIVES_IN}"


def test_the_layer_names_where_the_electrical_reading_went():
    assert ELECTROPHYSICS_LIVES_IN == "metamathethicology.will_electrophysics"


def test_the_vocabulary_of_this_layer_is_will_native():
    """No enum member or public name here borrows an electrical term."""
    import hyperethics.will as module

    borrowed = ("induct", "ohm", "henry", "farad", "volt", "capacit", "resist")
    names = [n for n in dir(module) if not n.startswith("_")]
    for name in names:
        assert not any(word in name.lower() for word in borrowed), name
    for source in InvariantSource:
        assert not any(word in source.value.lower() for word in borrowed)


def test_this_package_does_not_import_its_combination_field():
    """The dependency runs one way; importing it back would cycle the stack."""
    import hyperethics

    assert not hasattr(hyperethics, "electrophysics_space")
    assert "metamathethicology" not in getattr(hyperethics, "__dict__", {})
