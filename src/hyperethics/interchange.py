"""Governance systems as data, and `python -m hyperethics check FILE.json`.

The rule is only useful to someone formalizing a law or an institution if they can
hand it the thing they formalized. This is a JSON form for a `Governance`, a strict
reader for it, and a checker that prints what the rule says about the system and
what taking it would cost.

The form is exactly the dataclasses, field for field:

    {"name": "two-key",
     "parties": [{"name": "A", "price": 3, "member": true}, ...],
     "powers": [{"name": "legislate", "holder": "A",
                 "reach": ["A", "B"], "inhabited": ["A", "B"],
                 "vetoes": ["judge"], "ex_ante": true,
                 "stake": 1, "irreversible": false, "term": 2}, ...],
     "controls": [["A", "B"]], "declared": null,
     "collusion_bound": 1, "max_term": null, "amendment": "legislate"}

A number is an integer or a float, the string "inf" for a party that cannot be
bought, or a fraction written as a string such as "1/3". The reader is strict and
fails closed. An unknown field is an error, not an ignored one, because a misspelled
`vetoes` would otherwise read as a power nobody can check. A field left out takes the
dataclass default, and the defaults are the corrupting ones: a power with no `term`
is unbounded and one with no `vetoes` is unchecked.

Exit status of `check`: 0 if the system obeys the rule, 1 if it does not, 2 if the
file cannot be read as a system.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from .capture import Attacker, shadow_margin, sustained_cost, topple_outlay
from .corruption import (
    check_cycle,
    check_governance_derives,
    clauses_failed,
    corrupting_powers,
    declared_implies_actual,
    open_routes,
    sovereign_powers,
    system_defects,
)
from .governance import Governance, Party, Power

_SYSTEM_KEYS = {"name", "parties", "powers", "controls", "declared", "collusion_bound",
                "max_term", "amendment"}
_PARTY_KEYS = {"name", "price", "member"}
_POWER_KEYS = {"name", "holder", "reach", "inhabited", "vetoes", "ex_ante", "stake",
               "irreversible", "term"}


# ---------------------------------------------------------------------------
# Writing.
# ---------------------------------------------------------------------------


def _number_out(value):
    if isinstance(value, Fraction) and value.denominator != 1:
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, Fraction):
        return int(value)
    if isinstance(value, float) and math.isinf(value):
        return "inf"
    return value


def _edges_out(edges):
    return None if edges is None else [list(pair) for pair in sorted(edges)]


def to_dict(system: Governance) -> dict:
    """The system as plain data. `from_dict(to_dict(s)) == s` for every system."""
    return {
        "name": system.name,
        "parties": [
            {"name": p.name, "price": _number_out(p.price), "member": p.member}
            for p in system.parties
        ],
        "powers": [
            {"name": w.name, "holder": w.holder, "reach": list(w.reach),
             "inhabited": list(w.inhabited), "vetoes": list(w.vetoes),
             "ex_ante": w.ex_ante, "stake": _number_out(w.stake),
             "irreversible": w.irreversible, "term": w.term}
            for w in system.powers
        ],
        "controls": _edges_out(system.controls),
        "declared": _edges_out(system.declared),
        "collusion_bound": system.collusion_bound,
        "max_term": system.max_term,
        "amendment": system.amendment,
    }


def _inline(value) -> str:
    return json.dumps(value, separators=(", ", ": "))


def dumps(system: Governance) -> str:
    """The system as JSON a person can read and edit: one party per line, one power per block."""
    data = to_dict(system)
    keys = list(data)
    lines = ["{"]
    for index, key in enumerate(keys):
        comma = "," if index < len(keys) - 1 else ""
        value = data[key]
        if key == "parties":
            body = ",\n".join("    " + _inline(p) for p in value)
            lines.append(f'  "parties": [\n{body}\n  ]{comma}')
        elif key == "powers" and value:
            blocks = []
            for power in value:
                inner = ",\n".join(f"      {json.dumps(k)}: {_inline(v)}" for k, v in power.items())
                blocks.append("    {\n" + inner + "\n    }")
            lines.append('  "powers": [\n' + ",\n".join(blocks) + "\n  ]" + comma)
        else:
            lines.append(f"  {json.dumps(key)}: {_inline(value)}{comma}")
    lines.append("}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Reading, strictly.
# ---------------------------------------------------------------------------


def _only(data: object, allowed: set[str], label: str) -> dict:
    if type(data) is not dict:
        raise ValueError(f"{label} must be a JSON object")
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(f"{label} has unknown field(s) {unknown}; known fields are "
                         f"{sorted(allowed)}")
    return data


def _number_in(value, label):
    if value == "inf":
        return math.inf
    if type(value) is str:
        try:
            return Fraction(value)
        except ValueError:
            raise ValueError(f"{label}: {value!r} is not a number") from None
    return value


def _edges_in(value, label):
    if value is None:
        return None
    if type(value) is not list or any(type(p) is not list or len(p) != 2 for p in value):
        raise ValueError(f"{label} must be a list of [from, to] pairs")
    return frozenset((p[0], p[1]) for p in value)


def _names_in(value, label) -> tuple:
    if type(value) is not list:
        raise ValueError(f"{label} must be a list of names")
    return tuple(value)


def from_dict(data: object) -> Governance:
    """Read a system, refusing anything the dataclasses would not accept.

    Every refusal is a ValueError, including the ones the dataclasses raise as
    TypeError, since to a person holding a file a wrong type is a wrong value.
    """
    try:
        return _read(data)
    except TypeError as error:
        raise ValueError(str(error)) from None


def _read(data: object) -> Governance:
    top = _only(data, _SYSTEM_KEYS, "the system")
    for required in ("name", "parties", "powers"):
        if required not in top:
            raise ValueError(f"the system has no {required!r}")
    if type(top["parties"]) is not list or type(top["powers"]) is not list:
        raise ValueError("parties and powers must be lists")
    parties = []
    for entry in top["parties"]:
        entry = _only(entry, _PARTY_KEYS, "a party")
        kw = dict(entry)
        if "price" in kw:
            kw["price"] = _number_in(kw["price"], "price")
        parties.append(Party(**kw))
    powers = []
    for entry in top["powers"]:
        entry = _only(entry, _POWER_KEYS, "a power")
        kw = dict(entry)
        for field in ("reach", "inhabited", "vetoes"):
            if field in kw:
                kw[field] = _names_in(kw[field], field)
        if "stake" in kw:
            kw["stake"] = _number_in(kw["stake"], "stake")
        powers.append(Power(**kw))
    kw = {k: top[k] for k in ("collusion_bound", "max_term", "amendment") if k in top}
    controls = _edges_in(top.get("controls", []), "controls")
    return Governance(
        top["name"], tuple(parties), tuple(powers),
        controls=frozenset() if controls is None else controls,
        declared=_edges_in(top.get("declared"), "declared"),
        **kw,
    )


def loads(text: str) -> Governance:
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise ValueError(f"not valid JSON: {error}") from None
    return from_dict(data)


# ---------------------------------------------------------------------------
# Checking.
# ---------------------------------------------------------------------------

HOLD_HORIZON = 10


def _amount(value) -> str:
    return "-" if value == math.inf else f"{value:g}"


def assess(system: Governance) -> list[str]:
    """What the rule says about one system, as lines."""
    out = []
    failed = clauses_failed(system)
    out.append(f"{system.name}: " + ("obeys the rule" if not failed
                                     else "fails " + ", ".join(failed)))
    for entry in corrupting_powers(system):
        why = f" ({', '.join(c.value for c in entry.causes)})" if entry.causes else ""
        out.append(f"  power {entry.power}: {', '.join(m.value for m in entry.marks)}{why}")
    for defect in system_defects(system):
        out.append(f"  system: {defect.value}")
    routes = open_routes(system)
    for route, witness in routes.items():
        out.append(f"  way in, {route.value}: {', '.join(witness)}")
    gap = declared_implies_actual(system)
    if gap.status.value == "FAILS_IN_MODEL":
        out.append("  the system obeys the rule on its declarations and does not in fact; "
                   "undeclared: " + ", ".join(gap.witness))
    sovereigns = sovereign_powers(system)
    if sovereigns:
        out.append(f"  apex: {', '.join(sovereigns)} (nothing independent can block)")
    else:
        loop = check_cycle(system)
        if loop is not None:
            out.append("  checks close into a loop: " + " -> ".join(loop + loop[:1]))
    if system.powers:
        out.append(f"  shadow margin, the hidden commands the gates could absorb before one "
                   f"falls to the bound (negative: one already has): {shadow_margin(system)}")
    if system.amendment is None:
        out.append("  the rules have no owner, so there is nothing to take")
    else:
        prices = "  ".join(
            f"{a.value} {_amount(topple_outlay(system, a).amount)}" for a in Attacker)
        held = _amount(sustained_cost(system, system.amendment, HOLD_HORIZON))
        out.append(f"  cost of taking the amendment power: {prices}")
        out.append(f"  cost of holding it for {HOLD_HORIZON} periods: {held}")
    for verdict in check_governance_derives(system):
        if verdict.status.value == "FAILS_IN_MODEL":
            out.append(f"  {verdict.claim}: fails at {', '.join(verdict.witness)}")
    return out


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print("usage: python -m hyperethics check FILE.json\n"
              "exit status: 0 obeys the rule, 1 does not, 2 unreadable")
        return 2
    try:
        system = loads(Path(args[0]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"cannot read {args[0]} as a governance system: {error}", file=sys.stderr)
        return 2
    lines = assess(system)
    print("\n".join(lines))
    return 0 if not clauses_failed(system) else 1
