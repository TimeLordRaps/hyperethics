"""FRAME: candidate magnitude extensions; FORM: finite arithmetic consequences.

Run in an environment with hyperethics installed (editable installation works):
    python scripts/measurement_countermodels.py

The native consent model is unchanged. Integers are illustrative common-scale
labels, not measured welfare, resource units or an adopted ethical measure.
"""

import json
from dataclasses import asdict, replace
from fractions import Fraction
from itertools import product

from hyperethics import consent
from hyperethics.finite_measure import AlternativeMass, FiniteMeasure


def transition_bridge_countermodels(native_direction):
    """Independent transition decorations, not sign-compatible native bridges."""
    measure = FiniteMeasure('illustrative opportunity unit', (
        AlternativeMass('a', 'First stipulated alternative', Fraction(1)),
        AlternativeMass('b', 'Second stipulated alternative', Fraction(1)),
    ))
    subsets = tuple(frozenset(key for key, present in zip(('a', 'b'), bits) if present)
                    for bits in product((False, True), repeat=2))
    rows = []
    for before, after in product(subsets, repeat=2):
        rows.append({'before': sorted(before), 'after': sorted(after),
                     'gain': str(measure.mass(after - before)),
                     'loss': str(measure.mass(before - after)),
                     'native_direction': native_direction, 'native_bridge': 'UNKNOWN'})
    zero = FiniteMeasure(measure.unit, (
        AlternativeMass('a', 'First stipulated alternative', Fraction(0)),))
    return {'transitions': rows, 'unit': measure.unit,
            'zero_mass_expansion': {'before': [], 'after': ['a'], 'unit': zero.unit,
                                    'gain': str(zero.mass(frozenset({'a'}))),
                                    'loss': str(zero.mass(frozenset()))},
            'limits': [
                'No map binds native Space to these subsets or binds the operation to this transition.',
                'Rows decorate the same native model; they do not satisfy an asserted sign bridge.',
                'Strict inclusion implies strict mass increase only with additional positivity conditions.',
            ]}


def candidate_direction_meanings(native_direction):
    """Competing supplied readings of provides on the same illustrative change."""
    measure = FiniteMeasure('illustrative opportunity unit', (
        AlternativeMass('a', 'Previously reachable alternative', Fraction(1)),
        AlternativeMass('b', 'Alternative with two units', Fraction(2)),
        AlternativeMass('c', 'Zero-weight alternative', Fraction(0)),
    ))
    cases = (
        ('added-positive', frozenset({'a'}), frozenset({'a', 'b'})),
        ('tradeoff-positive', frozenset({'a'}), frozenset({'b'})),
        ('added-zero', frozenset(), frozenset({'c'})),
        ('unchanged', frozenset({'a'}), frozenset({'a'})),
    )
    rows = []
    for name, before, after in cases:
        rows.append({
            'case': name, 'before': sorted(before), 'after': sorted(after),
            'unit': measure.unit, 'gain': str(measure.mass(after - before)),
            'loss': str(measure.mass(before - after)),
            'strict_set_expansion': before < after,
            'positive_net_mass': measure.mass(before) < measure.mass(after),
            'native_direction': native_direction, 'native_binding': 'UNKNOWN',
            'ethical_verdict': 'UNKNOWN',
        })
    return rows


def space_snapshot_pairs(source):
    """Valid snapshots paired hypothetically; no operation transition is asserted."""
    subject = 'high-tom-mind'
    operation = 'op-authority'
    source_space = dict(source.space_of)[subject]
    if source_space != 'wide-space' or source.direction(operation, source_space) != 'provides':
        raise ValueError('the selected source-space witness changed')
    changed = replace(source, space_of=tuple(
        (mind, 'narrowed-space' if mind == subject else space)
        for mind, space in source.space_of))
    represented = {'wide-space': frozenset({'a'}), 'narrowed-space': frozenset()}
    candidates = []
    for name, snapshot in (('same-space', source), ('changed-space', changed)):
        target_space = dict(snapshot.space_of)[subject]
        candidates.append({
            'name': name, 'target_space': target_space,
            'failed_axioms': list(consent.failed_axioms(snapshot)),
            'same_direction_table': snapshot.direction_of == source.direction_of,
            'candidate_after_options': sorted(represented[target_space]),
        })
    return {
        'subject': subject, 'operation': operation, 'source_space': source_space,
        'source_direction': source.direction(operation, source_space),
        'candidate_representation': {key: sorted(value) for key, value in represented.items()},
        'candidate_before_options': sorted(represented[source_space]),
        'candidate_successors': candidates,
        'transition_supported': 'UNKNOWN', 'representation_supported': 'UNKNOWN',
        'limits': [
            'Both snapshots satisfy the native finite-model axioms; pairing them is hypothetical.',
            'No operation-indexed successor relation follows from space_of or direction_of.',
            'The space-to-option map is illustrative and has no native authorization.',
        ],
    }


def run_experiment():
    model = consent.canonical_model()
    before = asdict(model)
    failures = consent.failed_axioms(model)
    if failures:
        raise ValueError(f"native model fails axioms: {failures}")
    native = dict(model.direction_of)
    positive = ("op-authority", "wide-space")
    negative = ("op-authority", "narrowed-space")
    if native.get(positive) != "provides" or native.get(negative) != "reduces":
        raise ValueError("the named native counterexample no longer has the required directions")
    expansions = []
    for gain, loss in product((1, 2, 3), repeat=2):
        values = {cell: 1 if direction == "provides" else -1
                  for cell, direction in native.items()}
        values[positive], values[negative] = gain, -loss
        expansions.append({
            "gain": gain, "loss": loss,
            "signed_values": [{"operation": o, "space": s, "value": value}
                              for (o, s), value in sorted(values.items())],
            "illustrative_balance": values[positive] + values[negative],
            "ethical_net_verdict": "UNDETERMINED",
        })
    original_before, original_after = {"stay"}, {"stay", "explore"}
    quotient = {"stay": "stay", "explore-1": "explore", "explore-2": "explore",
                "explore-3": "explore"}
    refined_before, refined_after = {"stay"}, set(quotient)
    original_mass = {key: Fraction(1) for key in original_after}
    refined_mass = {key: Fraction(1) if key == "stay" else Fraction(1, 3) for key in quotient}
    return {
        "classification": "FRAME candidate extensions; FORM finite arithmetic only",
        "base_model": model.name, "base_failed_axioms": list(failures),
        "native_model_modified": asdict(model) != before,
        "native_net_negative": sorted(model.net_negative),
        "extra_assumptions": [
            "Each provides direction receives a strictly positive number; reduces a negative one.",
            "The two selected spaces share an illustrative unit for the displayed arithmetic sum.",
            "Arithmetic addition is displayed for comparison, not authorized compensation.",
        ],
        "expansions": expansions,
        "transition_bridge_countermodels": transition_bridge_countermodels(native[positive]),
        "candidate_direction_meanings": candidate_direction_meanings(native[positive]),
        "space_snapshot_pairs": space_snapshot_pairs(model),
        "representation_refinement": {
            "original_before": sorted(original_before), "original_after": sorted(original_after),
            "refined_before": sorted(refined_before), "refined_after": sorted(refined_after),
            "refined_label_to_alternative": quotient,
            "raw_original_gain": len(original_after) - len(original_before),
            "raw_refined_gain": len(refined_after) - len(refined_before),
            "illustrative_mass_original_gain": str(sum(original_mass[x] for x in original_after-original_before)),
            "illustrative_mass_refined_gain": str(sum(refined_mass[x] for x in refined_after-refined_before)),
            "mass_assignment_status": "ILLUSTRATIVE, NOT ETHICALLY CALIBRATED",
        },
        "selected_measure": None, "offsetting_permission": "UNDETERMINED",
        "graduation_criterion_7_discharged": False,
        "limits": [
            "These extensions share one native model; no native magnitude or transition is supplied.",
            "Opposite balances demonstrate underdetermination under the added sign convention.",
            "Native net-negative removal predicates are not identified with these arithmetic sums.",
            "Splitting a label is not creating a new reachable alternative under the stipulated quotient.",
            "Mass-preserving refinement does not choose or validate an ethical weighting.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2), flush=True)
