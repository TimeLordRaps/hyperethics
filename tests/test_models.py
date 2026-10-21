"""Tests for the declared structures, above all the axiom independence result."""

from __future__ import annotations

import pytest

from hyperethics import (
    AXIOM_NAMES,
    INDEPENDENCE_MODELS,
    L0_AXIOM_NAMES,
    MODELS,
    OPERATION_INDEPENDENCE_MODELS,
    Status,
    check_axioms,
    failed_axioms,
    failed_l0_axioms,
    is_l0_model,
    is_model,
    minimal_model,
    non_archetypal_bearers,
    one_realm_model,
    orbit_model,
    other_is_nonidentity,
    separating_model,
    with_operations,
)


def test_every_axiom_has_an_independence_countermodel():
    """Section III claims four axioms with no redundancy. This is that claim.

    (Noted 2026-09-23: the four creation axioms. Section III has declared five
    since that day; the fifth's countermodel is below.)
    """
    assert set(INDEPENDENCE_MODELS) == set(AXIOM_NAMES)


def test_every_l0_axiom_has_an_independence_countermodel():
    """All five, in declaration order. `fiveAxiomsAreIndependent`."""
    assert tuple(OPERATION_INDEPENDENCE_MODELS) == L0_AXIOM_NAMES


@pytest.mark.parametrize("axiom", L0_AXIOM_NAMES)
def test_each_operation_countermodel_fails_exactly_its_own_axiom(axiom):
    """No L0 axiom follows from the other four. The first four structures keep
    the fifth, which `with_operations` supplies on any realms. The last keeps
    the four and fails the fifth."""
    model = OPERATION_INDEPENDENCE_MODELS[axiom]()
    assert failed_l0_axioms(model) == (axiom,)
    assert not is_l0_model(model)


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f.__name__)
def test_every_declared_model_extends_to_all_five_with_its_realms_unchanged(factory):
    """`withOperationsIsL0Model` and `withOperationsKeepsTheRealms`."""
    realms = factory()
    model = with_operations(realms)
    assert is_l0_model(model), failed_l0_axioms(model)
    assert model.realm_model is realms
    assert model.name == f"with-operations({realms.name})"


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f.__name__)
def test_operation_models_are_hashable_and_reconstructible(factory):
    first, second = with_operations(factory()), with_operations(factory())
    assert first == second
    assert hash(first) == hash(second)


@pytest.mark.parametrize("axiom", AXIOM_NAMES)
def test_each_countermodel_fails_exactly_its_own_axiom(axiom):
    """No L0 axiom follows from the other three: each fails while the rest hold.

    This is the conclusive half of the epistemic contract. One finite structure
    per axiom settles the independence of that axiom.
    """
    model = INDEPENDENCE_MODELS[axiom]()
    assert failed_axioms(model) == (axiom,)
    holding = [v.claim for v in check_axioms(model) if v.status is Status.HOLDS_IN_MODEL]
    assert len(holding) == 3
    assert axiom not in holding


@pytest.mark.parametrize("axiom", AXIOM_NAMES)
def test_an_independence_countermodel_is_not_a_model(axiom):
    assert not is_model(INDEPENDENCE_MODELS[axiom]())


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f.__name__)
def test_declared_models_are_models(factory):
    assert is_model(factory())


def test_the_one_realm_model_is_the_smallest_declared_one():
    """One realm is the fewest a model can have, and one declared model has it.

    UNTIL 2026-09-23 THIS WAS `test_minimal_model_is_the_smallest_declared_one`,
    and it asserted that every declared model has at least two realms. That held
    only because no one-realm model had been declared, and the docstring of
    `minimal_model` read it as a fact about the axioms.
    """
    assert len(one_realm_model().realms) == 1
    assert min(len(f().realms) for f in MODELS) == 1


def test_under_nonidentity_the_minimal_model_is_the_smallest_declared_one():
    """Once `other` is read as nonidentity, two realms are the fewest."""
    assert len(minimal_model().realms) == 2
    assert other_is_nonidentity(minimal_model()).status is Status.HOLDS_IN_MODEL
    for factory in MODELS:
        model = factory()
        if other_is_nonidentity(model).status is Status.HOLDS_IN_MODEL:
            assert len(model.realms) >= 2


def test_even_the_minimal_model_contains_a_bearer_that_is_not_self_contained():
    """Plurality of standing shows up at two realms; it is not an artifact of size."""
    assert non_archetypal_bearers(minimal_model()) == ("world",)


def test_the_one_realm_model_has_no_bearer_that_is_not_self_contained():
    """Its one realm is the archetype, which is self-contained. So such a bearer
    is not forced at the smallest size, which `minimal_model`'s docstring said
    it was until 2026-09-23."""
    assert non_archetypal_bearers(one_realm_model()) == ()


def test_the_separating_model_distinguishes_the_archetype_from_another_creator():
    model = separating_model()
    assert "rival" in model.realms
    assert model.create("rival") == "world"
    assert ("rival", "world") not in model.inhabits
    assert (model.archetype, "world") in model.inhabits


def test_the_orbit_model_actually_cycles():
    model = orbit_model()
    assert model.create("first") == "second"
    assert model.create("second") == "first"
    assert model.create(model.create("first")) == "first"


@pytest.mark.parametrize("factory", MODELS, ids=lambda f: f.__name__)
def test_models_are_hashable_and_reconstructible(factory):
    """Frozen structures let a result be bound to the exact structure it came from."""
    first, second = factory(), factory()
    assert first == second
    assert hash(first) == hash(second)


def test_created_is_the_image_of_create_without_duplicates():
    model = separating_model()
    assert model.created == ("world",)
    assert minimal_model().created == ("world",)
    assert orbit_model().created == ("first", "second")
