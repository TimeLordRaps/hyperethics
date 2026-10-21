"""L2 corruption: the rule that no power may be corrupting, and what follows from it.

The rule is USER-DECLARED (Tyler Roost, 2026-10-11):

    "Very important no power that is corrupting should be allowable in any formal
    governance system, this rule should allow us to formalize laws and things in
    hyperethics"

and its reason, in the same words:

    "Otherwise the system is self-toppling either from inside with shadow control
    or from outside with explicit or implicit control"

What the rule is
    L0 shows that an arbitrary creator may author a realm it does not dwell in,
    and records that universal immanence is NOT a theorem: any later layer that
    wants it must add it as an axiom and pay for it. This is that payment, made
    for one kind of creator. A power is `create` in the political realm, and a
    CORRUPTING power is one whose holder escapes what it authors. Its root is the
    L0 exempt realm, a part of the reach the holder does not dwell in; the rest
    are the ways a holder is not answerable in a governance system: a gate that
    few can pass, a power kept for good, a seat held from outside.
    `ax-no-corrupting-power` says a governance system has no such power and none
    of three defects of its own. It is a membership condition on a structure and
    not a prohibition on anyone: a structure with a corrupting power is simply
    not a formal governance system. Nothing here derives a good or an ought, which
    is `nd-good-from-admissibility`.

What corrupting means, as clauses
    A power is corrupting if any of four marks holds of it, and the system fails
    if any of three defects holds of the whole:

    exempt-reach          the holder authors a part of the reach it does not dwell in
    collusion-capturable  at most `collusion_bound` parties can pass its gate
    unbounded-term        the holder never has to hand it on
    externally-held       the holder is outside, or answers to someone who is

    unowned-amendment     nothing is declared to own the power to change the rules
    undeclared-control    some command exists that the system does not admit to
    self-funding-capture  some set of parties costs less to buy than it yields

    The clauses are independent: for each there is a system that fails it and no
    other (`constitutions.INDEPENDENCE_SYSTEMS`). Each is a way the gate around a
    power is cheaper than the rule requires. The causes of the second mark are
    named separately because they are what a person fixing a system needs: no
    check, a check the holder commands, a block that arrives too late, one party
    behind both holder and checker, or simply too few.

Why it is the rule
    Each of the three ways in that the declaration names is opened by breaking a
    clause. Shadow control, from inside, is a gate that looks closed and is held
    by one party: hollow checks, common principals, and command the system never
    admitted to. Explicit control, from outside, is a gate seat held by someone
    outside, or a declared command running outward. Implicit control, from
    outside, is command running outward in secret, and a structure that pays for
    its own capture. `capture` prices all of this; `open_routes` classifies it.

What the rule is not
    It does not make a system unbreakable (`capture.unbreakable`): every gate has
    a finite price. It does not make a system good. It does not follow that a
    system outside the rule has fallen, or even that it is cheaper to take than
    one inside: `exempt-only` and `unbounded-term` cost what `two-key` costs to
    take, and what each clause does to the price is computed in the report. A
    clause is a standing route and not a fall (`nd-every-corrupting-power-topples`).
    Whether the model's prices and stakes describe any real institution is not
    established here.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from itertools import combinations

from .capture import controlled_by, self_funding_bundle, spread_relation
from .governance import (
    Governance,
    checking_powers,
    control_closure,
    externally_controlled,
    gate_need,
    gate_size,
    observed,
    undeclared_controls,
    vetoers,
)
from .ground import Status, Verdict


class Mark(str, Enum):
    """A way one power is corrupting. The order here is the order everything reports in."""

    EXEMPT_REACH = "exempt-reach"
    COLLUSION_CAPTURABLE = "collusion-capturable"
    UNBOUNDED_TERM = "unbounded-term"
    EXTERNALLY_HELD = "externally-held"


class Defect(str, Enum):
    """A way the system as a whole breaks the rule."""

    UNOWNED_AMENDMENT = "unowned-amendment"
    UNDECLARED_CONTROL = "undeclared-control"
    SELF_FUNDING_CAPTURE = "self-funding-capture"


class Cause(str, Enum):
    """Why a gate is small enough to pass. Diagnostic: it follows from the mark, not beside it."""

    UNCHECKED = "unchecked"
    HOLLOW_CHECK = "hollow-check"
    IRREVERSIBLE_UNCHECKED = "irreversible-without-ex-ante-check"
    COMMON_PRINCIPAL = "common-principal"
    FEW_CHECKERS = "too-few-checkers"


@dataclass(frozen=True, slots=True)
class Corruption:
    """One corrupting power: which marks it carries and, for a small gate, why."""

    power: str
    marks: tuple[Mark, ...]
    causes: tuple[Cause, ...]


def _edge(pair: tuple[str, str]) -> str:
    return f"{pair[0]}>{pair[1]}"


# ---------------------------------------------------------------------------
# The marks, one power at a time.
# ---------------------------------------------------------------------------


def marks_of(system: Governance, power: str) -> tuple[Mark, ...]:
    """The marks of corruption this power carries, in `Mark` order."""
    held = system.power(power)
    marks = []
    if set(held.reach) - set(held.inhabited):
        marks.append(Mark.EXEMPT_REACH)
    if gate_size(system, power) <= system.collusion_bound:
        marks.append(Mark.COLLUSION_CAPTURABLE)
    if held.term is None or (system.max_term is not None and held.term > system.max_term):
        marks.append(Mark.UNBOUNDED_TERM)
    if externally_controlled(system, held.holder):
        marks.append(Mark.EXTERNALLY_HELD)
    return tuple(marks)


def causes_of(system: Governance, power: str) -> tuple[Cause, ...]:
    """Why the gate around this power is small, or nothing if it is not."""
    if gate_size(system, power) > system.collusion_bound:
        return ()
    held = system.power(power)
    holder = held.holder
    reached = control_closure(system, (holder,))
    need = gate_need(system, power)
    causes = []
    if not vetoers(system, power, effective=False) - {holder}:
        causes.append(Cause.UNCHECKED)
    if (vetoers(system, power) - {holder}) & reached:
        causes.append(Cause.HOLLOW_CHECK)
    if held.irreversible and not any(
        system.power(v).ex_ante and system.power(v).holder not in reached
        for v in checking_powers(system, power, effective=False)
    ):
        causes.append(Cause.IRREVERSIBLE_UNCHECKED)
    for party in system.parties:
        if party.name == holder:
            continue
        commanded = control_closure(system, (party.name,))
        if holder in commanded and (need - {holder}) & commanded:
            causes.append(Cause.COMMON_PRINCIPAL)
            break
    return tuple(causes) or (Cause.FEW_CHECKERS,)


def corrupting_powers(system: Governance) -> tuple[Corruption, ...]:
    """Every power carrying at least one mark, in declaration order."""
    found = []
    for power in system.powers:
        marks = marks_of(system, power.name)
        if marks:
            found.append(Corruption(power.name, marks, causes_of(system, power.name)))
    return tuple(found)


def system_defects(system: Governance) -> tuple[Defect, ...]:
    """The defects of the system as a whole, in `Defect` order."""
    defects = []
    if system.amendment is None:
        defects.append(Defect.UNOWNED_AMENDMENT)
    if undeclared_controls(system):
        defects.append(Defect.UNDECLARED_CONTROL)
    if self_funding_bundle(system) is not None:
        defects.append(Defect.SELF_FUNDING_CAPTURE)
    return tuple(defects)


def clauses_failed(system: Governance) -> tuple[str, ...]:
    """Every clause of the rule this system fails, marks first, each named once."""
    carried = {mark for entry in corrupting_powers(system) for mark in entry.marks}
    failed = [mark.value for mark in Mark if mark in carried]
    failed += [defect.value for defect in system_defects(system)]
    return tuple(failed)


def clause_verdict(system: Governance, clause: Mark | Defect) -> Verdict:
    """Whether one clause holds, with the powers or pairs that break it as the witness."""
    if isinstance(clause, Mark):
        witness = tuple(entry.power for entry in corrupting_powers(system)
                        if clause in entry.marks)
        note = "these powers carry the mark"
    elif clause is Defect.UNOWNED_AMENDMENT:
        witness = ("amendment:none",) if system.amendment is None else ()
        note = "no power is declared to change the rules"
    elif clause is Defect.UNDECLARED_CONTROL:
        witness = tuple(sorted(_edge(pair) for pair in undeclared_controls(system)))
        note = "these commands exist and are not declared"
    elif clause is Defect.SELF_FUNDING_CAPTURE:
        bundle = self_funding_bundle(system)
        witness = () if bundle is None else (
            tuple(f"buy:{r}" for r in bundle.roots) + tuple(f"get:{p}" for p in bundle.powers))
        note = "this set of parties yields more than it costs"
    else:
        raise TypeError("a clause is a Mark or a Defect")
    if witness:
        return Verdict(clause.value, Status.FAILS_IN_MODEL, witness, note)
    return Verdict(clause.value, Status.HOLDS_IN_MODEL)


# ---------------------------------------------------------------------------
# The rule.
# ---------------------------------------------------------------------------


def admissible(system: Governance) -> Verdict:
    """`ax-no-corrupting-power` checked against one finite system.

    HOLDS_IN_MODEL means no clause fails here. It is not validity of anything and
    it does not mean the system is good or safe; `capture.unbreakable` is what
    says how much taking it would cost. FAILS_IN_MODEL names every failure.
    """
    entries = corrupting_powers(system)
    witness = tuple(f"{entry.power}:{mark.value}" for entry in entries for mark in entry.marks)
    witness += tuple(f"system:{defect.value}" for defect in system_defects(system))
    if not witness:
        return Verdict("no-corrupting-power", Status.HOLDS_IN_MODEL)
    return Verdict(
        "no-corrupting-power", Status.FAILS_IN_MODEL, witness,
        "fails " + ", ".join(clauses_failed(system)),
    )


def is_formal_governance(system: Governance) -> bool:
    """Whether the structure satisfies the rule. A plain bool, as `ground.is_model` is.

    This is a question about one finite structure and a precondition for using it
    as a countermodel, not a claim about the theory.
    """
    return not clauses_failed(system)


class NotAdmissible(ValueError):
    """The structure breaks the rule, so it refutes nothing about the rule."""


def refuted_by_system(claim: str, verdict: Verdict, premise: Governance) -> str:
    """Report a conclusive refutation, or raise if the structure cannot refute.

    As with `ground.refuted_by`, a countermodel only counts against a claim about
    systems that satisfy the rule if it satisfies the rule itself.
    """
    if type(claim) is not str or not claim.strip():
        raise ValueError("claim must be a nonempty string")
    if not is_formal_governance(premise):
        raise NotAdmissible(
            f"{premise.name!r} fails {', '.join(clauses_failed(premise))} and so refutes nothing"
        )
    if verdict.status is not Status.FAILS_IN_MODEL:
        raise ValueError("a refutation requires a failure to point at")
    return (
        f"REFUTED: {claim} is not a consequence of the rule. "
        f"Countermodel {premise.name!r} satisfies ax-no-corrupting-power and fails at "
        f"{', '.join(verdict.witness)} ({verdict.note})."
    )


# ---------------------------------------------------------------------------
# No apex: the chain of checks closes on itself.
# ---------------------------------------------------------------------------


def independent_checkers(system: Governance, power: str) -> tuple[str, ...]:
    """The powers that can effectively block `power` and are not held under its holder."""
    reached = control_closure(system, (system.power(power).holder,))
    return tuple(c for c in checking_powers(system, power)
                 if system.power(c).holder not in reached)


def sovereign_powers(system: Governance) -> tuple[str, ...]:
    """Powers nothing independent can block: the candidates for an apex."""
    return tuple(w.name for w in system.powers if not independent_checkers(system, w.name))


def no_apex(system: Governance) -> Verdict:
    """`d-no-apex`: every power has an independent check."""
    sovereigns = sovereign_powers(system)
    if sovereigns:
        return Verdict("no-apex", Status.FAILS_IN_MODEL, sovereigns,
                       "nothing independent can block these powers")
    return Verdict("no-apex", Status.HOLDS_IN_MODEL)


def check_cycle(system: Governance) -> tuple[str, ...] | None:
    """A closed loop of independent checks, as powers in order, or None if there is none.

    The loop is the governance form of L0's `creative_orbit` closing on a finite
    carrier. `create` is total, so following it must come back; here 'is checked
    by' is total once nothing is sovereign, so following it must come back too.
    A loop always has at least two holders, because a checker is not the party it
    checks.
    """
    graph = {w.name: independent_checkers(system, w.name) for w in system.powers}
    state: dict[str, int] = {}
    for start in graph:
        if start in state:
            continue
        state[start] = 1
        path = [start]
        stack = [iter(graph[start])]
        while stack:
            for nxt in stack[-1]:
                if state.get(nxt) == 1:
                    return tuple(path[path.index(nxt):])
                if nxt not in state:
                    state[nxt] = 1
                    path.append(nxt)
                    stack.append(iter(graph[nxt]))
                    break
            else:
                state[path.pop()] = 2
                stack.pop()
    return None


# ---------------------------------------------------------------------------
# Derives: what holds of every system that obeys the rule.
# ---------------------------------------------------------------------------


def resilience(system: Governance) -> Verdict:
    """`d-resilience`: no coalition of up to `collusion_bound` parties controls any power."""
    names = [p.name for p in system.parties]
    for size in range(1, system.collusion_bound + 1):
        for coalition in combinations(names, size):
            held = controlled_by(system, coalition)
            if held:
                return Verdict("resilience", Status.FAILS_IN_MODEL, coalition,
                               "this coalition controls " + ", ".join(held))
    return Verdict("resilience", Status.HOLDS_IN_MODEL)


def no_silent_spread(system: Governance) -> Verdict:
    """`d-no-silent-spread`: no power lets its holder extend control unanswered."""
    added = spread_relation(system) - system.controls
    if added:
        return Verdict("no-silent-spread", Status.FAILS_IN_MODEL,
                       tuple(sorted(_edge(pair) for pair in added)),
                       "control that grows with nothing to stop it")
    return Verdict("no-silent-spread", Status.HOLDS_IN_MODEL)


def amendment_is_bound(system: Governance) -> Verdict:
    """`d-rule-is-self-applying`: the power that changes the rules is under the rules."""
    if system.amendment is None:
        return Verdict("amendment-is-bound", Status.FAILS_IN_MODEL, ("amendment:none",),
                       "no power is declared to change the rules")
    marks = marks_of(system, system.amendment)
    if marks:
        return Verdict("amendment-is-bound", Status.FAILS_IN_MODEL,
                       (system.amendment, *(m.value for m in marks)),
                       "the power that changes the rules carries these marks")
    return Verdict("amendment-is-bound", Status.HOLDS_IN_MODEL)


L2_DERIVES = (no_apex, resilience, no_silent_spread, amendment_is_bound)


def check_governance_derives(system: Governance) -> tuple[Verdict, ...]:
    """Check every L2 derive that is stated over a whole system."""
    return tuple(derive(system) for derive in L2_DERIVES)


# ---------------------------------------------------------------------------
# Shadow control: what a system admits to against what is so.
# ---------------------------------------------------------------------------


def declared_implies_actual(system: Governance) -> Verdict:
    """`nd-declared-implies-actual`: passing on declarations does not mean passing in fact.

    FAILS_IN_MODEL exactly when the system an auditor would reconstruct from its
    declarations obeys the rule and the system itself does not. The witness is
    every command the declarations leave out.
    """
    hidden = undeclared_controls(system)
    if is_formal_governance(observed(system)) and not is_formal_governance(system):
        return Verdict(
            "declared-admissible-implies-admissible", Status.FAILS_IN_MODEL,
            tuple(sorted(_edge(pair) for pair in hidden)),
            "the declared system obeys the rule and the system does not",
        )
    return Verdict("declared-admissible-implies-admissible", Status.HOLDS_IN_MODEL)


class Route(str, Enum):
    """The three ways in the declaration names, told apart by who and by whether it is admitted.

    What "implicit" means is open (`nd-implicit-control`). This is one reading, command
    running outward in secret; the other, a structure that pays for its own capture, is
    the `self-funding-capture` defect.
    """

    SHADOW = "shadow"      # a member commands a gate party through command not declared
    EXPLICIT = "explicit"  # an outsider holds a gate seat or commands one in the open
    IMPLICIT = "implicit"  # an outsider commands a gate party through command not declared


def open_routes(system: Governance) -> dict[Route, tuple[str, ...]]:
    """Which routes the system has open, each with the commands or seats that open it.

    A route is open when someone commands a party that sits in some power's gate:
    a holder or a blocker. A member commanding in the open is a hollow check, which
    the marks report, and is not a route. Command that touches no gate is not
    either. An outsider that is itself in a gate holds a seat, which is explicit.
    """
    gate_parties = sorted(set().union(*(gate_need(system, w.name) for w in system.powers)))
    declared = system.controls if system.declared is None else system.declared
    found: dict[Route, list[str]] = {}
    for party in system.parties:
        everything = control_closure(system, (party.name,))
        openly = control_closure(system, (party.name,), relation=declared)
        for target in gate_parties:
            if target == party.name:
                if not party.member:
                    found.setdefault(Route.EXPLICIT, []).append(party.name)
                continue
            if target not in everything:
                continue
            visible = target in openly
            if party.member:
                if not visible:
                    found.setdefault(Route.SHADOW, []).append(f"{party.name}>{target}")
            else:
                route = Route.EXPLICIT if visible else Route.IMPLICIT
                found.setdefault(route, []).append(f"{party.name}>{target}")
    return {route: tuple(items) for route, items in found.items()}
