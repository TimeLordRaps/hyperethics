"""Native signs must survive extensions without pretending to fix magnitude."""

import importlib.util
from pathlib import Path

from hyperethics import consent


def experiment():
    path = Path(__file__).parents[1] / "scripts" / "measurement_countermodels.py"
    spec = importlib.util.spec_from_file_location("measurement_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_same_valid_native_structure_allows_all_three_added_balance_signs():
    result = experiment()
    assert result["base_failed_axioms"] == []
    assert consent.is_model(consent.canonical_model())
    assert len(result["expansions"]) == 9
    assert {r["illustrative_balance"] for r in result["expansions"]} == {-2, -1, 0, 1, 2}
    assert {(r["gain"], r["loss"]) for r in result["expansions"]} == {
        (gain, loss) for gain in (1, 2, 3) for loss in (1, 2, 3)}


def test_every_expansion_preserves_every_native_operation_space_direction():
    result = experiment()
    base = consent.canonical_model()
    native = dict(base.direction_of)
    for row in result["expansions"]:
        values = {(x["operation"], x["space"]): x["value"] for x in row["signed_values"]}
        assert set(values) == set(native)
        for cell, direction in native.items():
            assert (values[cell] > 0) == (direction == "provides")
        assert values[("op-authority", "wide-space")] == row["gain"]
        assert values[("op-authority", "narrowed-space")] == -row["loss"]
        assert row["illustrative_balance"] == row["gain"] - row["loss"]
    assert result["native_net_negative"] == sorted(base.net_negative)
    assert result["graduation_criterion_7_discharged"] is False


def test_operation_name_does_not_supply_its_direction_or_a_moral_verdict():
    result = experiment()
    for row in result["expansions"]:
        value = next(x["value"] for x in row["signed_values"]
                     if (x["operation"], x["space"]) == ("op-goodness", "narrowed-space"))
        assert value < 0
        assert row["ethical_net_verdict"] == "UNDETERMINED"


def test_representation_refinement_changes_raw_count_but_not_declared_alternatives():
    r = experiment()["representation_refinement"]
    quotient = r["refined_label_to_alternative"]
    assert {quotient[x] for x in r["refined_before"]} == set(r["original_before"])
    assert {quotient[x] for x in r["refined_after"]} == set(r["original_after"])
    assert r["raw_original_gain"] == 1
    assert r["raw_refined_gain"] == 3
    assert r["illustrative_mass_original_gain"] == r["illustrative_mass_refined_gain"] == "1"


def test_countermodels_do_not_select_units_weights_or_offsetting_rule():
    r = experiment()
    assert r["selected_measure"] is None
    assert r["native_model_modified"] is False
    assert r["offsetting_permission"] == "UNDETERMINED"


def test_native_direction_does_not_constrain_unbridged_transition():
    r = experiment()['transition_bridge_countermodels']
    rows = r['transitions']
    assert len(rows) == 16
    assert {(tuple(x['before']), tuple(x['after'])) for x in rows} == {
        (b, a) for b in ((), ('a',), ('b',), ('a', 'b'))
        for a in ((), ('a',), ('b',), ('a', 'b'))}
    for row in rows:
        before, after = set(row['before']), set(row['after'])
        assert row['gain'] == str(len(after - before))
        assert row['loss'] == str(len(before - after))
        assert row['native_direction'] == 'provides'
        assert row['native_bridge'] == 'UNKNOWN'
    assert {int(x['gain']) - int(x['loss']) for x in rows} == {-2, -1, 0, 1, 2}


def test_strict_expansion_can_have_zero_mass_without_positive_weights():
    r = experiment()['transition_bridge_countermodels']['zero_mass_expansion']
    assert set(r['before']) < set(r['after'])
    assert r['gain'] == r['loss'] == '0'
    assert r['unit'] == 'illustrative opportunity unit'


def test_candidate_provides_meanings_disagree_on_tradeoff_and_zero_mass():
    rows = {x['case']: x for x in experiment()['candidate_direction_meanings']}
    assert set(rows) == {'added-positive', 'tradeoff-positive', 'added-zero', 'unchanged'}
    assert rows['added-positive']['strict_set_expansion'] is True
    assert rows['added-positive']['positive_net_mass'] is True
    assert rows['tradeoff-positive']['strict_set_expansion'] is False
    assert rows['tradeoff-positive']['positive_net_mass'] is True
    assert rows['tradeoff-positive']['loss'] == '1'
    assert rows['added-zero']['strict_set_expansion'] is True
    assert rows['added-zero']['positive_net_mass'] is False
    assert rows['unchanged']['strict_set_expansion'] is False
    assert rows['unchanged']['positive_net_mass'] is False
    for row in rows.values():
        assert row['native_direction'] == 'provides'
        assert row['native_binding'] == 'UNKNOWN'


def test_valid_snapshot_pairs_leave_operation_transition_unspecified():
    from dataclasses import replace

    source = consent.canonical_model()
    subject = 'high-tom-mind'
    assert dict(source.space_of)[subject] == 'wide-space'
    changed = replace(source, space_of=tuple(
        (mind, 'narrowed-space' if mind == subject else space)
        for mind, space in source.space_of))
    assert consent.failed_axioms(source) == consent.failed_axioms(changed) == ()
    assert source.direction_of == changed.direction_of
    assert source.direction('op-authority', 'wide-space') == 'provides'

    r = experiment()['space_snapshot_pairs']
    assert r['subject'] == subject and r['source_space'] == 'wide-space'
    assert r['source_direction'] == 'provides'
    assert r['transition_supported'] == r['representation_supported'] == 'UNKNOWN'
    successors = {x['name']: x for x in r['candidate_successors']}
    assert set(successors) == {'same-space', 'changed-space'}
    assert successors['same-space']['target_space'] == 'wide-space'
    assert successors['changed-space']['target_space'] == 'narrowed-space'
    assert successors['same-space']['candidate_after_options'] == ['a']
    assert successors['changed-space']['candidate_after_options'] == []
    assert all(x['failed_axioms'] == [] for x in successors.values())
    assert all(x['same_direction_table'] is True for x in successors.values())
