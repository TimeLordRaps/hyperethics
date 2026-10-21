"""An exact authority/access/act case needs its own mediated-cause finding."""

import json
from dataclasses import replace
from fractions import Fraction

import pytest

from hyperethics.access import AccessInventory, AccessWitness, ConductAccessLink
from hyperethics.access_measurement import AccessMeasurementLink
from hyperethics.authority_conduct import AuthorityConductCase, authority_conduct_report
from hyperethics.authority_context import AuthorityContextLink
from hyperethics.consent import canonical_model
from hyperethics.finite_measure import (
    AlternativeMass,
    FiniteMeasure,
    MeasurementAssessment,
    ReachabilityChange,
)
from hyperethics.formation import (
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    FormationLink,
    History,
    PositiveFormationLink,
)
from hyperethics.formative_case import FormativeCase
from hyperethics.space_snapshot_bridge import (
    ContextBridgeAssessment,
    ContextObservation,
    ContextSnapshotPair,
    SpaceBridgeAssessment,
    SpaceSnapshotPair,
)

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ('synthetic:authority-conduct-case',))


def case(*, authority_cause=S.SUPPORTED, joint_cause=S.UNKNOWN, with_act_link=True):
    model = canonical_model()
    history = History(model, 'high-tom-mind', 'Synthetic formation and later act', episodes=(
        Episode('before', 0, 'inherited-practice', 'open-system'),
        Episode('chaos', 1, 'inherited-practice', 'open-system',
                chaos=ev(), unnecessary=ev(), authority_contribution=ev(),
                negative_intent=ev(S.REFUTED)),
        Episode('after', 2, 'inherited-practice', 'open-system',
                pleasure_of_order=ev(), comfort_of_opportunity=ev()),
    ))
    definitions = {'study': 'Pursue a study option', 'decline': 'Decline the later act'}
    measure = FiniteMeasure('illustrative option unit', tuple(
        AlternativeMass(key, definition, Fraction(1))
        for key, definition in definitions.items()))
    change = ReachabilityChange(history, 'op-authority', 'Synthetic authority operation',
                                0, 2, measure, frozenset(definitions), frozenset({'decline'}))
    measurement = MeasurementAssessment(
        change, alternative_identity=ev(), coverage_complete=ev())

    def inventory(episode_key, study_means):
        return AccessInventory(history, episode_key, 'Declared two-option domain', tuple(
            AccessWitness(history, episode_key, key, definition,
                          means=ev(study_means if key == 'study' else S.SUPPORTED),
                          constraints_satisfied=ev(), informed=ev(), meaningful_refusal=ev())
            for key, definition in definitions.items()), ev())

    before = inventory('before', S.SUPPORTED)
    after = inventory('after', S.REFUTED)
    access = AccessMeasurementLink(change, before, after, 'practical',
                                   before_correspondence=ev(), after_correspondence=ev())
    pair = SpaceSnapshotPair(change, model, 'practical')
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev())
    contexts = ContextSnapshotPair(
        pair, access,
        ContextObservation(model, before, 'before-context', 'Declared conditions before'),
        ContextObservation(model, after, 'after-context', 'Declared conditions after'))
    authority = AuthorityContextLink(
        contexts, ContextBridgeAssessment(
            contexts, comparison_supported=ev(), same_declared_conditions=ev(S.REFUTED)),
        'chaos', operation_correspondence=ev(),
        chaos_to_context=ev(authority_cause), context_to_access=ev(authority_cause))
    conduct = Conduct('later-act', 3, wrongdoing=ev(), harm=ev())
    act_link = ConductAccessLink(after, conduct, decision_correspondence=ev(),
                                 conditions_applicable=ev(), coverage_applicable=ev())
    formative = FormativeCase(history, conduct,
                             chaos_links=(FormationLink(history, conduct, 'chaos', ev()),),
                             positive_links=(PositiveFormationLink(
                                 history, conduct, 'after', 'comfort_of_opportunity', ev()),),
                             conduct_access_links=(act_link,) if with_act_link else ())
    return AuthorityConductCase(
        change, measurement, bridge, authority, formative,
        joint_path_to_conduct=ev(joint_cause),
        after_act_link=act_link if with_act_link else None)


def test_supported_local_paths_do_not_supply_mediated_cause_or_culpability():
    report = authority_conduct_report(case())
    assert report['authority_access_path'] == 'SUPPORTED'
    assert report['formation']['chaos']['chaos_shaped_wrongdoing'] == 'SUPPORTED'
    assert report['formation']['positive_paths'][0]['condition_shaped_wrongdoing'] == 'SUPPORTED'
    assert report['formation']['net_assessment'] == 'UNKNOWN'
    assert report['after_inventory_at_act']['practical_option_at_act'] == 'SUPPORTED'
    assert report['authority_access_shaped_wrongdoing'] == 'UNKNOWN'
    assert report['negative_intent'] == 'REFUTED'
    assert report['harm'] == 'SUPPORTED'
    assert report['culpability'] == report['ethical_net_value'] == 'UNKNOWN'
    assert report['authorizes_external_action'] is False
    json.dumps(report)


@pytest.mark.parametrize('joint,expected', (
    (S.SUPPORTED, 'SUPPORTED'), (S.REFUTED, 'REFUTED'),
    (S.UNKNOWN, 'UNKNOWN'), (S.CONFLICTED, 'CONFLICTED'),
))
def test_joint_mediated_cause_is_independent_and_conditional(joint, expected):
    report = authority_conduct_report(case(joint_cause=joint))
    assert report['authority_access_shaped_wrongdoing'] == expected
    assert report['culpability'] == report['ethical_net_value'] == 'UNKNOWN'


def test_unknown_authority_path_blocks_mediated_support_even_with_joint_finding():
    report = authority_conduct_report(case(authority_cause=S.UNKNOWN,
                                           joint_cause=S.SUPPORTED))
    assert report['authority_access_path'] == 'UNKNOWN'
    assert report['authority_access_shaped_wrongdoing'] == 'UNKNOWN'
    assert report['formation']['chaos']['chaos_shaped_wrongdoing'] == 'SUPPORTED'


def test_supported_joint_claim_against_refuted_prerequisite_names_the_tension():
    report = authority_conduct_report(case(authority_cause=S.REFUTED,
                                           joint_cause=S.SUPPORTED))
    assert report['authority_access_path'] == 'REFUTED'
    assert report['joint_path_to_conduct']['state'] == 'SUPPORTED'
    assert report['authority_access_shaped_wrongdoing'] == 'REFUTED'
    assert report['dependency_tensions'] == [
        'joint_path_support_vs_refuted_authority_access_path'
    ]
    assert report['culpability'] == report['ethical_net_value'] == 'UNKNOWN'


def test_refuted_joint_claim_with_supported_prerequisite_is_not_a_tension():
    report = authority_conduct_report(case(joint_cause=S.REFUTED))
    assert report['dependency_tensions'] == []


def test_act_access_is_optional_and_not_a_prerequisite_for_formative_cause():
    report = authority_conduct_report(case(joint_cause=S.SUPPORTED, with_act_link=False))
    assert report['after_inventory_at_act'] is None
    assert report['authority_access_shaped_wrongdoing'] == 'SUPPORTED'
    assert report['culpability'] == 'UNKNOWN'


def test_exact_source_history_and_act_mismatches_rejected():
    source = case()
    with pytest.raises(ValueError, match='measurement'):
        replace(source, measurement=replace(source.measurement,
                                            change=replace(source.change, context='other')))
    with pytest.raises(ValueError, match='snapshot'):
        replace(source, bridge=replace(source.bridge, pair=replace(
            source.bridge.pair, axis='free_informed')))
    other_change = replace(source.change, context='Different declared operation context')
    other_contexts = replace(
        source.authority_link.contexts,
        pair=replace(source.authority_link.contexts.pair, change=other_change),
        access_link=replace(source.authority_link.contexts.access_link, change=other_change))
    other_authority = replace(
        source.authority_link, contexts=other_contexts,
        context_assessment=replace(source.authority_link.context_assessment,
                                   contexts=other_contexts))
    with pytest.raises(ValueError, match='authority link'):
        replace(source, authority_link=other_authority)
    with pytest.raises(ValueError, match='history'):
        replace(source, formative_case=FormativeCase(
            replace(source.formative_case.history, scope='other'),
            source.formative_case.conduct))
    with pytest.raises(ValueError, match='after observation'):
        replace(source, formative_case=FormativeCase(
            source.formative_case.history,
            replace(source.formative_case.conduct, position=2)))
    with pytest.raises(ValueError, match='after inventory'):
        replace(source, after_act_link=replace(
            source.after_act_link, inventory=source.authority_link.contexts.before.inventory))
    with pytest.raises(ValueError, match='later act'):
        replace(source, after_act_link=replace(
            source.after_act_link,
            conduct=replace(source.formative_case.conduct, key='other')))
    with pytest.raises(ValueError, match='formative case'):
        replace(source, formative_case=FormativeCase(
            source.formative_case.history, source.formative_case.conduct))
