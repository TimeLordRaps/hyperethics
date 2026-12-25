from __future__ import annotations

from dataclasses import replace

import pytest

from hyperethics.legacy_will import NativeComponent, operational_view
from hyperethics.legacy_will_dynamics import (
    AdaptationTimescale,
    CoherenceRelation,
    ContextualAdaptation,
    Meaning,
    RelationalWill,
    RelationTarget,
    SixWillState,
    WillEffect,
    WillIdentity,
    apply_change,
    observe_will,
    propose_change,
)


def meaning(name: str, version: str = "1") -> Meaning:
    return Meaning(name, version, f"sha256:{name}:{version}")


def context(environment: str = "lab", version: str = "1") -> ContextualAdaptation:
    return ContextualAdaptation(
        environment,
        version,
        AdaptationTimescale.EPISODIC,
        meaning("self-adaptation", version),
        meaning("social-adaptation", version),
        meaning("self-representation", version),
        meaning("social-reception", version),
    )


def relations(version: str = "1") -> RelationalWill:
    return RelationalWill(
        (
            CoherenceRelation(
                "p-to-n",
                RelationTarget.COMPONENT,
                NativeComponent.LIVE_AGENCY.value,
                meaning("component-coherence", version),
            ),
            CoherenceRelation("peer", RelationTarget.AGENT, "agent-b", meaning("peer", version)),
            CoherenceRelation("operator", RelationTarget.HUMAN, "human-a", meaning("human", version)),
        )
    )


def state() -> SixWillState:
    return SixWillState(
        WillIdentity("agent-a", "lineage-a", "force-of-will@0999577"),
        0,
        meaning("evidence"),
        meaning("decision"),
        meaning("protected-direction"),
        meaning("intrinsic-invariant"),
        context(),
        relations(),
    )


@pytest.mark.parametrize(
    ("effect", "component", "replacement"),
    [
        (WillEffect.HISTORICAL_EVIDENCE, NativeComponent.EVIDENTIAL_PAST, meaning("evidence", "2")),
        (WillEffect.PRESENT_DECISION, NativeComponent.LIVE_AGENCY, meaning("decision", "2")),
        (WillEffect.FUTURE_CONSTRAINT, NativeComponent.PROTECTED_DIRECTION, meaning("direction", "2")),
        (WillEffect.INVARIANT_REVISION, NativeComponent.CONSERVED_AGENCY, meaning("invariant", "2")),
        (WillEffect.CONTEXTUAL_ADAPTATION, NativeComponent.CONTEXTUAL_ADAPTATION, context("field", "2")),
        (WillEffect.RELATIONAL_CHANGE, NativeComponent.COHERENCE_RELATIONS, relations("2")),
    ],
)
def test_each_effect_changes_exactly_its_named_component(effect, component, replacement):
    before = state()
    change = propose_change(
        before,
        proposal_id=f"proposal-{effect.value}",
        effect=effect,
        replacement=replacement,
        actor_id="agent-a",
        authority_id="authority-a",
        evidence_digest="sha256:evidence",
    )
    after = apply_change(before, change)

    assert after.revision == before.revision + 1
    assert after.component(component) == replacement
    for other in NativeComponent:
        if other is not component:
            assert after.component(other) == before.component(other)
    receipt = after.provenance[-1]
    assert receipt.component is component
    assert receipt.source_state_digest == before.digest
    assert receipt.before_digest != receipt.after_digest


def test_context_preserves_environment_timescale_and_self_social_distinctions():
    variable = state().contextual_adaptation
    assert variable.environment_id == "lab"
    assert variable.timescale is AdaptationTimescale.EPISODIC
    assert variable.self_adaptation != variable.social_adaptation
    assert variable.self_representation != variable.social_reception


def test_relational_will_covers_components_agents_and_humans():
    relational = state().coherence_relations
    assert relational.targets(RelationTarget.COMPONENT) == (NativeComponent.LIVE_AGENCY.value,)
    assert relational.targets(RelationTarget.AGENT) == ("agent-b",)
    assert relational.targets(RelationTarget.HUMAN) == ("human-a",)


def test_stale_change_cannot_be_replayed_after_an_intervening_change():
    before = state()
    stale = propose_change(
        before,
        proposal_id="stale",
        effect=WillEffect.PRESENT_DECISION,
        replacement=meaning("decision", "2"),
        actor_id="agent-a",
        authority_id="authority-a",
        evidence_digest="sha256:evidence",
    )
    intervening = propose_change(
        before,
        proposal_id="context",
        effect=WillEffect.CONTEXTUAL_ADAPTATION,
        replacement=context("field", "2"),
        actor_id="agent-a",
        authority_id="authority-a",
        evidence_digest="sha256:context",
    )
    current = apply_change(before, intervening)
    with pytest.raises(ValueError, match="exact predecessor"):
        apply_change(current, stale)


def test_changed_meaning_under_same_definition_name_changes_state_identity():
    before = state()
    changed = replace(before, conserved_agency=meaning("intrinsic-invariant", "2"))
    assert changed.digest != before.digest


def test_observation_is_bound_to_observer_state_and_selected_projection():
    current = state()
    observation = observe_will(
        current,
        observer_id="human-reviewer",
        components=(NativeComponent.LIVE_AGENCY, NativeComponent.COHERENCE_RELATIONS),
    )
    assert observation.observer_id == "human-reviewer"
    assert observation.state_digest == current.digest
    assert tuple(component for component, _ in observation.values) == (
        NativeComponent.LIVE_AGENCY,
        NativeComponent.COHERENCE_RELATIONS,
    )


def test_owner_projection_and_operational_view_remain_separate_steps():
    current = state()
    owner_form = current.native_view()
    adopted = operational_view(owner_form)
    assert owner_form.protected_direction is current.protected_direction
    assert adopted  # the adopted view exists, but is not stored as the native state
    assert not hasattr(current, "future_derivative")


def test_effect_rejects_wrong_replacement_carrier():
    current = state()
    with pytest.raises(TypeError, match="ContextualAdaptation"):
        propose_change(
            current,
            proposal_id="bad",
            effect=WillEffect.CONTEXTUAL_ADAPTATION,
            replacement=meaning("not-a-context"),
            actor_id="agent-a",
            authority_id="authority-a",
            evidence_digest="sha256:bad",
        )


def test_component_relations_reject_non_component_targets():
    with pytest.raises(ValueError, match="NativeComponent"):
        CoherenceRelation("bad", RelationTarget.COMPONENT, "not-a-component", meaning("bad"))


def test_duplicate_relations_are_rejected():
    item = CoherenceRelation("peer", RelationTarget.AGENT, "agent-b", meaning("peer"))
    with pytest.raises(ValueError, match="unique"):
        RelationalWill((item, item))
