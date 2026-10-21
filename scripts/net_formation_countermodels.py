"""Exhaust a declared three-component binary comparison model.

FORM: finite combinatorial check only. FRAME: interpreting components as
formative advantages requires separately justified directions and coverage.
Values are dimensionless binary labels, not evidence states or moral scores.
Run with Python; JSON output includes concrete countermodel valuations.
"""

import argparse
import json
from itertools import product


def run_experiment() -> dict[str, object]:
    profiles = tuple(product((0, 1), repeat=3))
    comparable = tuple((i, j) for i, left in enumerate(profiles)
                       for j, right in enumerate(profiles)
                       if all(a <= b for a, b in zip(left, right)))
    valuations = tuple(product((0, 1), repeat=len(profiles)))
    monotone = tuple(v for v in valuations if all(v[i] <= v[j] for i, j in comparable))
    mismatches = []
    for i, left in enumerate(profiles):
        for j, right in enumerate(profiles):
            # Independent set-membership implementation of component inclusion.
            expected = {k for k, x in enumerate(left) if x}.issubset(
                {k for k, x in enumerate(right) if x})
            robust = all(v[i] <= v[j] for v in monotone)
            if expected != robust:
                mismatches.append([list(left), list(right)])
    left, right = (1, 0, 0), (0, 1, 0)
    i, j = profiles.index(left), profiles.index(right)
    lower, upper = (0, 0, 0), (1, 0, 0)
    lo, hi = profiles.index(lower), profiles.index(upper)
    return {
        "classification": "FORM finite model; ethical interpretation FRAME",
        "profiles": len(profiles), "profile_order": [list(p) for p in profiles],
        "candidate_valuations": len(valuations), "monotone_valuations": len(monotone),
        "ordered_pairs_checked": len(profiles) ** 2,
        "robust_order_mismatches": mismatches,
        "crossing_example": {
            "left": list(left), "right": list(right), "equal_counts": sum(left) == sum(right),
            "left_preferred_witness": list(next(v for v in monotone if v[i] > v[j])),
            "right_preferred_witness": list(next(v for v in monotone if v[j] > v[i])),
            "universally_indifferent": all(v[i] == v[j] for v in monotone),
        },
        "strictness_counterexample": {
            "lower": list(lower), "upper": list(upper),
            "tie_witness": list(next(v for v in monotone if v[lo] == v[hi])),
        },
        "limits": [
            "Exhaustive only on three binary components and binary monotone valuations.",
            "No components, preferences, weights or cardinal moral values inferred from evidence.",
            "No claim that real formative histories inhabit this finite model.",
        ],
    }


def run_set_experiment() -> dict[str, object]:
    """Exhaust two two-member set domains, with opposite preferred directions."""
    sets = tuple(frozenset(i for i, bit in enumerate(bits) if bit)
                 for bits in product((0, 1), repeat=2))
    profiles = tuple(product(sets, repeat=2))
    def le(left, right):
        # Fewer corrupted aspects, more opportunities. Directions are stipulated.
        return right[0] <= left[0] and left[1] <= right[1]
    edges = tuple((i, j) for i, a in enumerate(profiles) for j, b in enumerate(profiles) if le(a, b))
    monotone = tuple(v for v in product((0, 1), repeat=len(profiles))
                     if all(v[i] <= v[j] for i, j in edges))
    mismatches = [[i, j] for i, a in enumerate(profiles) for j, b in enumerate(profiles)
                  if le(a, b) != all(v[i] <= v[j] for v in monotone)]
    # More opportunity together with more corruption is crossing.
    i = profiles.index((frozenset({0}), frozenset({0})))
    j = profiles.index((frozenset(), frozenset()))
    return {
        "classification": "FORM finite set model; ethical directions FRAME",
        "profiles": len(profiles),
        "profile_order": [{"corruption": sorted(c), "opportunity": sorted(o)} for c, o in profiles],
        "candidate_valuations": 2 ** len(profiles), "monotone_valuations": len(monotone),
        "ordered_pairs_checked": len(profiles) ** 2, "robust_order_mismatches": mismatches,
        "crossing_indices": [i, j],
        "left_witness": list(next(v for v in monotone if v[i] > v[j])),
        "right_witness": list(next(v for v in monotone if v[j] > v[i])),
        "tie_witness": list(next(v for v in monotone if all(x == 0 for x in v))),
        "limits": ["Exhaustive only for these two two-member set domains.",
                   "No uncertainty, causal effect, ethical direction or cardinal magnitude inferred."],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sets", action="store_true", help="exhaust mixed oriented set domains")
    args = parser.parse_args()
    print(json.dumps(run_set_experiment() if args.sets else run_experiment(), indent=2), flush=True)
