"""Historic six-slot reproduction only; not current L2."""
from __future__ import annotations

import pytest

from hyperethics.legacy_will import (
    ROLE_OF,
    WILL_CONCORDANCE,
    Component,
    NativeComponent,
    NativeWill,
    Role,
    components_with_role,
    operational_component,
    operational_view,
    role_of,
    temporal_chain,
)

# --- the tensor -------------------------------------------------------------


def test_the_tensor_has_exactly_the_six_declared_components():
    assert [c.value for c in Component] == [
        "past", "present", "future", "relational", "invariant", "variable",
    ]


def test_every_component_has_exactly_one_role():
    assert set(ROLE_OF) == set(Component)
    assert all(type(role) is Role for role in ROLE_OF.values())


def test_the_roles_divide_the_tensor_three_two_one():
    """Three states, two dispositions, one driving term."""
    assert components_with_role(Role.STATE) == (
        Component.PAST, Component.PRESENT, Component.FUTURE,
    )
    assert components_with_role(Role.COEFFICIENT) == (
        Component.RELATIONAL, Component.INVARIANT,
    )
    assert components_with_role(Role.DRIVING) == (Component.VARIABLE,)


def test_every_role_is_occupied():
    for role in Role:
        assert components_with_role(role)


def test_role_lookup_rejects_a_non_component():
    with pytest.raises(TypeError, match="Component"):
        role_of("past")


def test_components_with_role_rejects_a_non_role():
    with pytest.raises(TypeError, match="Role"):
        components_with_role("state")


def test_the_temporal_components_are_ordered_not_merely_listed():
    """The layer's one non-stipulated structural claim."""
    assert temporal_chain() == (Component.PAST, Component.PRESENT, Component.FUTURE)
    assert all(role_of(c) is Role.STATE for c in temporal_chain())


def test_the_temporal_chain_is_exactly_the_states():
    assert temporal_chain() == components_with_role(Role.STATE)


def test_owner_form_and_operational_tensor_remain_distinct_and_total():
    assert NativeComponent is not Component
    assert {item.native for item in WILL_CONCORDANCE} == set(NativeComponent)
    assert {item.operational for item in WILL_CONCORDANCE} == set(Component)
    assert all(item.status == "ADOPTED_INTERFACE" for item in WILL_CONCORDANCE)


def test_native_six_will_has_the_declared_owner_order_and_typed_view():
    will = NativeWill("P", "N", "F", "I", "V", "R")
    assert [will.component(item) for item in NativeComponent] == ["P", "N", "F", "I", "V", "R"]
    view = operational_view(will)
    assert view[Component.PAST] == "P"
    assert view[Component.PRESENT] == "N"
    assert view[Component.FUTURE] == "F"
    assert view[Component.INVARIANT] == "I"
    assert view[Component.VARIABLE] == "V"
    assert view[Component.RELATIONAL] == "R"


def test_concordance_refuses_untyped_lookup():
    with pytest.raises(TypeError, match="NativeComponent"):
        operational_component("evidential_past")
