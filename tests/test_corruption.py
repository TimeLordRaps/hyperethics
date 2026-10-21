"""L2 corruption: the rule that no power may be corrupting, and what follows from it.

Three kinds of test live here. Tables say, system by system, exactly which clauses
fail, so a change that moves one is visible. Independence tests show each clause
does work no other does. Property tests try the derives on many systems: built to
obey the rule, where they must hold, and random, where each must fail somewhere or
it would be vacuous.
"""

from __future__ import annotations

import random
from dataclasses import replace
from itertools import combinations

import pytest
from randomsys import (
    oracle_controlled,
    perturbed,
    random_admissible,
    random_governance,
)

from hyperethics import capture, constitutions, corruption, governance, laws
from hyperethics.constitutions import (
    ADMISSIBLE,
    INDEPENDENCE_SYSTEMS,
    captured_state,
    client_state,
    common_principal,
    exempt_only,
    hidden_only,
    hollow_court,
    irreversible_unchecked,
    lured_by_a_prize,
    no_amendment,
    self_funding,
    self_judging_court,
    separated_powers,
    shadow_court,
    single_key,
    sovereign,
    suzerain,
    two_key,
    unbounded_term,
)
from hyperethics.corruption import (
    L2_DERIVES,
    Cause,
    Defect,
    Mark,
    NotAdmissible,
    Route,
    admissible,
    amendment_is_bound,
    causes_of,
    check_cycle,
    check_governance_derives,
    clause_verdict,
    clauses_failed,
    corrupting_powers,
    declared_implies_actual,
    independent_checkers,
    is_formal_governance,
    marks_of,
    no_apex,
    no_silent_spread,
    open_routes,
    refuted_by_system,
    resilience,
    sovereign_powers,
    system_defects,
)
from hyperethics.governance import Governance, Party, Power, observed, undeclared_controls
from hyperethics.ground import Status

# --- the table -----------------------------------------------------------------

EXPECTED_FAILURES = {
    sovereign: ("exempt-reach", "collusion-capturable", "unbounded-term"),
    self_judging_court: ("collusion-capturable",),
    hollow_court: ("collusion-capturable",),
    shadow_court: ("collusion-capturable", "undeclared-control"),
    common_principal: ("collusion-capturable",),
    irreversible_unchecked: ("collusion-capturable",),
    single_key: ("collusion-capturable",),
    unbounded_term: ("unbounded-term",),
    suzerain: ("externally-held",),
    no_amendment: ("unowned-amendment",),
    exempt_only: ("exempt-reach",),
    hidden_only: ("undeclared-control",),
    self_funding: ("self-funding-capture",),
    client_state: ("collusion-capturable", "externally-held", "self-funding-capture"),
    captured_state: ("collusion-capturable", "externally-held", "undeclared-control",
                     "self-funding-capture"),
    lured_by_a_prize: ("collusion-capturable", "self-funding-capture"),
}


@pytest.mark.parametrize("factory", ADMISSIBLE, ids=lambda f: f.__name__)
def test_the_admissible_systems_pass_every_clause(factory):
    system = factory()
    assert clauses_failed(system) == ()
    assert corrupting_powers(system) == ()
    assert system_defects(system) == ()
    assert admissible(system).status is Status.HOLDS_IN_MODEL
    assert is_formal_governance(system) is True


@pytest.mark.parametrize("factory", EXPECTED_FAILURES, ids=lambda f: f.__name__)
def test_each_negative_control_fails_exactly_the_clauses_it_was_built_for(factory):
    system = factory()
    assert clauses_failed(system) == EXPECTED_FAILURES[factory]
    verdict = admissible(system)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness
    assert is_formal_governance(system) is False


def test_the_table_covers_every_negative_control_the_module_publishes():
    published = set(constitutions.INADMISSIBLE)
    assert published == set(EXPECTED_FAILURES)


def test_every_clause_does_work_no_other_clause_does():
    """Independence: for each clause there is a system failing that one and nothing else."""
    every_clause = [m.value for m in Mark] + [d.value for d in Defect]
    assert set(INDEPENDENCE_SYSTEMS) == set(every_clause)
    for clause, factory in INDEPENDENCE_SYSTEMS.items():
        assert clauses_failed(factory()) == (clause,), clause


# --- the marks, power by power -----------------------------------------------------


def test_a_power_with_nothing_said_about_it_reads_as_corrupting():
    """Defaults fail closed: the rule bites on omission."""
    bare = Governance("bare", (Party("A"),), (Power("p", "A"),), amendment="p")
    assert marks_of(bare, "p") == (Mark.COLLUSION_CAPTURABLE, Mark.UNBOUNDED_TERM)
    assert causes_of(bare, "p") == (Cause.UNCHECKED,)


def test_marks_are_reported_against_the_power_that_carries_them():
    (entry,) = corrupting_powers(sovereign())
    assert entry.power == "decree"
    assert entry.marks == (Mark.EXEMPT_REACH, Mark.COLLUSION_CAPTURABLE, Mark.UNBOUNDED_TERM)
    assert entry.causes == (Cause.UNCHECKED,)
    assert marks_of(two_key(), "legislate") == ()


def test_only_the_powers_at_fault_are_named():
    names = [entry.power for entry in corrupting_powers(self_judging_court())]
    assert names == ["rule"]


def test_a_check_on_paper_is_still_a_power_without_a_check():
    system = self_judging_court()
    assert causes_of(system, "rule") == (Cause.UNCHECKED,)
    assert marks_of(system, "govern") == ()


def test_a_checker_the_holder_commands_is_hollow():
    system = hollow_court()
    assert causes_of(system, "govern") == (Cause.HOLLOW_CHECK,)
    assert causes_of(system, "review") == (Cause.COMMON_PRINCIPAL,)


def test_one_party_over_both_holder_and_checker_is_a_common_principal_and_not_a_hollow_check():
    system = common_principal()
    assert causes_of(system, "legislate") == (Cause.COMMON_PRINCIPAL,)
    assert Cause.HOLLOW_CHECK not in causes_of(system, "legislate")
    # Neither name commands the other, so every per-name test passes. Only counting
    # roots sees that it is one party behind both.
    assert independent_checkers(system, "legislate") == ("judge",)
    assert governance.gate_size(system, "legislate") == 1


def test_a_block_that_arrives_after_an_irreversible_act_is_no_check():
    system = irreversible_unchecked()
    assert causes_of(system, "legislate") == (Cause.IRREVERSIBLE_UNCHECKED,)
    assert marks_of(system, "judge") == ()


def test_too_few_independent_checkers_for_the_collusion_bound_is_its_own_cause():
    system = replace(two_key(), collusion_bound=2)
    assert Mark.COLLUSION_CAPTURABLE in marks_of(system, "legislate")
    assert causes_of(system, "legislate") == (Cause.FEW_CHECKERS,)


def test_a_cause_is_only_given_where_the_mark_is():
    for factory in ADMISSIBLE:
        system = factory()
        assert all(causes_of(system, w.name) == () for w in system.powers)


def test_a_term_longer_than_the_cap_counts_as_unbounded():
    system = separated_powers()
    assert clauses_failed(system) == ()
    capped = replace(system, max_term=3)
    assert marks_of(capped, "review") == (Mark.UNBOUNDED_TERM,)
    assert clauses_failed(capped) == ("unbounded-term",)


def test_a_holder_who_answers_to_an_outsider_holds_externally():
    system = client_state()
    assert Mark.EXTERNALLY_HELD in marks_of(system, "legislate")
    assert Mark.EXTERNALLY_HELD not in marks_of(two_key(), "legislate")


def test_the_rule_binds_the_amendment_power_like_any_other():
    """There is no apex of the rule: the power that changes the rules is under it."""
    for factory in ADMISSIBLE:
        system = factory()
        assert marks_of(system, system.amendment) == ()
    broken = single_key()
    assert marks_of(broken, broken.amendment) != ()


# --- verdicts ---------------------------------------------------------------------------


def test_a_clause_verdict_names_the_powers_that_fail_it():
    verdict = clause_verdict(sovereign(), Mark.EXEMPT_REACH)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("decree",)
    assert clause_verdict(two_key(), Mark.EXEMPT_REACH).status is Status.HOLDS_IN_MODEL


def test_defect_verdicts_carry_their_own_witnesses():
    assert clause_verdict(no_amendment(), Defect.UNOWNED_AMENDMENT).witness
    assert clause_verdict(shadow_court(), Defect.UNDECLARED_CONTROL).witness == ("Exec>Court",)
    bundle = clause_verdict(self_funding(), Defect.SELF_FUNDING_CAPTURE)
    assert bundle.status is Status.FAILS_IN_MODEL
    assert {"buy:A", "buy:B", "buy:C"} <= set(bundle.witness)


def test_the_rule_names_every_failure_it_found():
    verdict = admissible(sovereign())
    assert set(verdict.witness) == {
        "decree:exempt-reach", "decree:collusion-capturable", "decree:unbounded-term",
    }
    mixed = admissible(captured_state())
    assert "system:undeclared-control" in mixed.witness
    assert "system:self-funding-capture" in mixed.witness


def test_the_verdict_has_no_truth_value():
    with pytest.raises(TypeError, match="no truth value"):
        bool(admissible(two_key()))


# --- no apex ----------------------------------------------------------------------------


def test_a_sovereign_is_a_power_nothing_independent_can_block():
    assert sovereign_powers(sovereign()) == ("decree",)
    assert sovereign_powers(self_judging_court()) == ("rule",)
    assert sovereign_powers(hollow_court()) == ("govern",)
    # A block that lands after an irreversible act is not a check, so this power has none.
    assert sovereign_powers(irreversible_unchecked()) == ("legislate",)
    for factory in ADMISSIBLE:
        assert sovereign_powers(factory()) == ()


def test_the_absence_of_a_sovereign_is_a_verdict():
    assert no_apex(two_key()).status is Status.HOLDS_IN_MODEL
    failing = no_apex(sovereign())
    assert failing.status is Status.FAILS_IN_MODEL and failing.witness == ("decree",)


def test_checks_without_a_sovereign_close_into_a_loop():
    for factory in ADMISSIBLE:
        system = factory()
        cycle = check_cycle(system)
        assert cycle is not None
        assert len({system.power(w).holder for w in cycle}) >= 2
        for here, there in zip(cycle, cycle[1:] + cycle[:1]):
            assert there in independent_checkers(system, here)


def test_a_system_with_a_sovereign_may_have_no_loop_at_all():
    assert check_cycle(sovereign()) is None
    assert check_cycle(hollow_court()) is None


def test_the_no_apex_dichotomy_holds_on_random_systems():
    """Finite and every power independently checked implies a closed loop of checks.

    This is the pigeonhole behind `creative_orbit` closing on a finite carrier,
    read onto governance: follow 'is checked by' from any power and, with nowhere
    to stop, you must come back. And whatever loop appears has at least two
    holders, because a checker is never the party it checks.
    """
    rng = random.Random(20261025)
    no_sovereign = with_sovereign = 0
    for _ in range(600):
        system = random_governance(rng, max_parties=4, max_powers=4, veto_p=0.6)
        sovereigns = sovereign_powers(system)
        cycle = check_cycle(system)
        if sovereigns:
            with_sovereign += 1
        else:
            no_sovereign += 1
            assert cycle is not None, system
        if cycle is None:
            assert sovereigns, system
        else:
            assert len({system.power(w).holder for w in cycle}) >= 2
            for here, there in zip(cycle, cycle[1:] + cycle[:1]):
                assert there in independent_checkers(system, here)
    assert no_sovereign >= 60 and with_sovereign >= 60


def test_every_loop_has_two_holders_not_only_the_one_found():
    rng = random.Random(20261026)
    seen_loops = 0
    for _ in range(300):
        system = random_governance(rng, max_parties=4, max_powers=4, veto_p=0.6)
        graph = {w.name: independent_checkers(system, w.name) for w in system.powers}
        for loop in all_simple_cycles(graph):
            seen_loops += 1
            assert len({system.power(w).holder for w in loop}) >= 2
    assert seen_loops > 100


def all_simple_cycles(graph):
    """Every directed simple cycle, once each, by plain depth-first search."""
    order = {name: i for i, name in enumerate(graph)}
    found = []

    def walk(start, node, path):
        for nxt in graph[node]:
            if nxt == start:
                found.append(tuple(path))
            elif order[nxt] > order[start] and nxt not in path:
                walk(start, nxt, path + [nxt])

    for name in graph:
        walk(name, name, [name])
    return found


# --- derives, tried on many systems ------------------------------------------------------


def test_the_derives_hold_in_every_system_built_to_obey_the_rule():
    rng = random.Random(20261027)
    obeyed = 0
    for _ in range(300):
        system = random_admissible(rng)
        if not is_formal_governance(system):
            continue
        obeyed += 1
        for verdict in check_governance_derives(system):
            assert verdict.status is Status.HOLDS_IN_MODEL, (verdict, system)
    assert obeyed >= 250, "the builder must mostly produce systems that obey the rule"


def test_the_derives_hold_in_the_published_admissible_systems():
    for factory in ADMISSIBLE:
        verdicts = check_governance_derives(factory())
        assert [v.claim for v in verdicts] == ["no-apex", "resilience", "no-silent-spread",
                                               "amendment-is-bound"]
        assert all(v.status is Status.HOLDS_IN_MODEL for v in verdicts)


def test_each_derive_can_fail_so_none_is_vacuous():
    rng = random.Random(20261028)
    failed = {derive.__name__: 0 for derive in L2_DERIVES}
    for _ in range(600):
        system = random_governance(rng, max_parties=4, max_powers=4, require_amendment=True)
        for derive in L2_DERIVES:
            failed[derive.__name__] += derive(system).status is Status.FAILS_IN_MODEL
    assert all(count > 20 for count in failed.values()), failed


def test_resilience_is_exactly_what_a_coalition_search_finds():
    rng = random.Random(20261029)
    robust = fragile = 0
    for _ in range(600):
        # Uniformly random systems are almost all fragile, so half the sample is a
        # system built to obey the rule with one small change, which sits near the edge.
        system = (random_governance(rng, max_parties=4, veto_p=0.5) if rng.random() < 0.5
                  else perturbed(rng, random_admissible(rng)))
        names = [p.name for p in system.parties]
        broken = any(
            oracle_controlled(system, coalition)
            for size in range(1, system.collusion_bound + 1)
            for coalition in combinations(names, size)
        )
        verdict = resilience(system)
        assert (verdict.status is Status.FAILS_IN_MODEL) == broken
        by_marks = any(Mark.COLLUSION_CAPTURABLE in marks_of(system, w.name)
                       for w in system.powers)
        assert by_marks == broken
        robust += not broken
        fragile += broken
    assert robust > 30 and fragile > 30


def test_resilience_names_the_coalition_that_breaks_it():
    verdict = resilience(sovereign())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("King",)


def test_an_obedient_system_grows_no_silent_control():
    for factory in ADMISSIBLE:
        assert no_silent_spread(factory()).status is Status.HOLDS_IN_MODEL
    verdict = no_silent_spread(sovereign())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("King>Subject",)


def test_the_amendment_power_is_checked_against_the_rule_itself():
    assert amendment_is_bound(two_key()).status is Status.HOLDS_IN_MODEL
    broken = amendment_is_bound(single_key())
    assert broken.status is Status.FAILS_IN_MODEL
    assert broken.witness[0] == "legislate"
    assert amendment_is_bound(no_amendment()).status is Status.FAILS_IN_MODEL


# --- shadow control: what is declared against what is so ------------------------------------


def test_a_system_can_pass_on_its_declarations_and_fail_in_fact():
    system = shadow_court()
    assert is_formal_governance(observed(system))
    assert not is_formal_governance(system)
    verdict = declared_implies_actual(system)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("Exec>Court",)


def test_declaring_the_command_exposes_the_hollow_check_but_does_not_cure_it():
    hidden, open_ = shadow_court(), hollow_court()
    assert clauses_failed(hidden) == ("collusion-capturable", "undeclared-control")
    assert clauses_failed(open_) == ("collusion-capturable",)


def test_declared_implies_actual_whenever_nothing_is_hidden():
    for factory in ADMISSIBLE + (hollow_court, sovereign):
        assert declared_implies_actual(factory()).status is Status.HOLDS_IN_MODEL


def test_the_gap_is_exactly_the_hidden_command():
    """Hide command inside a system that obeys the rule; the declared view still obeys it.

    Whether the hidden command breaks the rule depends on whether it lowers a gate
    to the collusion bound. The verdict must agree with the two admissibility
    checks it summarizes, and its witness must be every undeclared pair.
    """
    rng = random.Random(20261030)
    gaps = harmless = 0
    for _ in range(400):
        base = random_admissible(rng)
        names = [p.name for p in base.parties]
        hidden = frozenset(
            (a, b) for a in names for b in names if a != b and rng.random() < 0.08
        ) - base.controls
        system = replace(base, controls=base.controls | hidden, declared=base.controls)
        seen = is_formal_governance(observed(system))
        actual = is_formal_governance(system)
        assert seen, "the declared view is the system that was built to obey the rule"
        verdict = declared_implies_actual(system)
        assert (verdict.status is Status.FAILS_IN_MODEL) == (not actual)
        if verdict.status is Status.FAILS_IN_MODEL:
            gaps += 1
            assert set(verdict.witness) == {f"{x}>{y}" for x, y in undeclared_controls(system)}
        else:
            harmless += 1
    assert gaps >= 20 and harmless >= 20


# --- the three ways in -----------------------------------------------------------------------


def test_an_insider_who_commands_a_gate_party_in_secret_is_the_shadow_route():
    assert open_routes(shadow_court()) == {Route.SHADOW: ("Exec>Court",)}


def test_an_outsider_who_commands_openly_is_the_explicit_route():
    routes = open_routes(client_state())
    assert set(routes) == {Route.EXPLICIT}
    assert set(routes[Route.EXPLICIT]) == {"Patron>A", "Patron>B"}


def test_an_outsider_who_commands_in_secret_is_the_implicit_route():
    routes = open_routes(captured_state())
    assert set(routes) == {Route.IMPLICIT}
    assert set(routes[Route.IMPLICIT]) == {"Patron>A", "Patron>B"}


def test_an_outsider_who_simply_holds_a_gate_seat_is_an_explicit_route():
    assert open_routes(suzerain()) == {Route.EXPLICIT: ("B",)}


def test_command_that_is_open_and_between_members_is_no_route_but_still_a_hollow_check():
    assert open_routes(hollow_court()) == {}
    assert open_routes(two_key()) == {}
    assert Mark.COLLUSION_CAPTURABLE in marks_of(hollow_court(), "govern")


def test_command_that_touches_no_gate_is_not_a_route():
    assert open_routes(hidden_only()) == {}


def test_the_admissible_systems_have_no_open_route():
    for factory in ADMISSIBLE:
        assert open_routes(factory()) == {}


# --- refutations ---------------------------------------------------------------------------------


def test_a_refutation_needs_a_countermodel_that_obeys_the_rule():
    system = two_key()
    text = refuted_by_system("an admissible system cannot be toppled",
                             capture.unbreakable(system), system)
    assert text.startswith("REFUTED: an admissible system cannot be toppled")
    assert "'two-key'" in text and "ax-no-corrupting-power" in text
    with pytest.raises(NotAdmissible, match="collusion-capturable"):
        refuted_by_system("anything", capture.unbreakable(single_key()), single_key())


def test_a_refutation_needs_a_failure_to_point_at():
    system = two_key()
    holds = clause_verdict(system, Mark.EXEMPT_REACH)
    with pytest.raises(ValueError, match="failure"):
        refuted_by_system("anything", holds, system)
    with pytest.raises(ValueError, match="nonempty"):
        refuted_by_system(" ", capture.unbreakable(system), system)


def test_obeying_the_rule_does_not_make_a_system_unbreakable():
    """The rule raises the price of taking a system. It does not make the price infinite."""
    for factory in ADMISSIBLE:
        verdict = capture.unbreakable(factory())
        assert verdict.status is Status.FAILS_IN_MODEL


def test_the_rule_closes_the_zero_outlay_inside_job_and_nothing_else_is_promised():
    for factory in ADMISSIBLE:
        system = factory()
        assert capture.topple_outlay(system, capture.Attacker.INSIDER).amount > 0
        assert capture.topple_outlay(system, capture.Attacker.BUYER).amount > 0
    for factory in (sovereign, single_key):
        assert capture.topple_outlay(factory(), capture.Attacker.INSIDER).amount == 0


def test_a_check_with_a_prize_on_it_lowers_what_a_funded_attacker_needs():
    base, lured = two_key(), lured_by_a_prize()
    assert capture.topple_outlay(base, capture.Attacker.BUYER).amount == 6
    assert capture.topple_outlay(lured, capture.Attacker.BUYER).amount == 9
    assert capture.topple_outlay(base, capture.Attacker.FUNDED).amount == 6
    assert capture.topple_outlay(lured, capture.Attacker.FUNDED).amount == 3
    assert clauses_failed(lured) == ("collusion-capturable", "self-funding-capture")


# --- the vocabulary stays out of the evaluative ------------------------------------------------------


@pytest.mark.parametrize("module", [governance, capture, corruption, laws, constitutions])
def test_the_governance_modules_declare_no_evaluative_primitive(module):
    """L2 adopts a rule about power. It adopts no good, no ought, no ranking of outcomes.

    The rule is a membership condition on a structure, and its justification is
    that structures outside it do not stay what they are. Neither says what anyone
    should do, which is `nd-good-from-immanence` carried up a layer.
    """
    names = [n for n in dir(module) if not n.startswith("_")]
    for banned in ("good", "ought", "prefer", "value", "harm", "choose", "bad", "evil"):
        assert not any(n.lower() == banned for n in names), (module.__name__, banned)


def test_the_rule_is_stated_as_membership_and_not_as_permission():
    verdict = admissible(two_key())
    for text in (verdict.claim, verdict.note, *verdict.witness):
        lowered = text.lower()
        assert "must" not in lowered and "ought" not in lowered and "forbid" not in lowered


def test_defects_are_enumerated_in_declaration_order():
    system = replace(captured_state(), amendment=None)
    assert system_defects(system) == (
        Defect.UNOWNED_AMENDMENT, Defect.UNDECLARED_CONTROL, Defect.SELF_FUNDING_CAPTURE)


def test_the_rule_only_reads_the_system_it_is_given():
    """It uses nothing but structure: no names, no ordering of parties, no ordering of powers."""
    rng = random.Random(20261031)
    for _ in range(100):
        system = random_governance(rng, max_parties=4)
        shuffled_parties = list(system.parties)
        shuffled_powers = list(system.powers)
        rng.shuffle(shuffled_parties)
        rng.shuffle(shuffled_powers)
        again = replace(system, parties=tuple(shuffled_parties), powers=tuple(shuffled_powers))
        assert clauses_failed(again) == clauses_failed(system)
        assert is_formal_governance(again) == is_formal_governance(system)


# --- what each clause does to the price ------------------------------------------------------------


def test_what_each_clause_does_to_the_price_of_the_amendment_power():
    """Not every corrupting power makes a system cheaper to take, and the model says which.

    Each system below is `two_key` with one thing changed. Its one-shot outlay for
    each attacker, and the cost of holding the amendment power for ten periods,
    are compared with `two_key`'s: 3 / 6 / 6 and 30. The numbers were worked out by
    hand from the definitions: the gate is two parties at price 3, an insider
    brings one of them, a buyer pays for both, and a term of 2 means five purchases
    in ten periods.
    """
    horizon = 10
    expected = {
        # system:          (insider, buyer, funded, sustained)
        two_key:           (3, 6, 6, 30),
        exempt_only:       (3, 6, 6, 30),    # two roots guard the gate, so nothing spreads
        unbounded_term:    (3, 6, 6, 6),     # the same price once, and bought once for good
        hidden_only:       (3, 6, 6, 30),    # command that touches no gate lowers no price
        single_key:        (0, 3, 3, 15),    # the gate is one party
        suzerain:          (0, 3, 3, 15),    # one of the two seats is held from outside
    }
    for factory, (insider, buyer, funded, sustained) in expected.items():
        system = factory()
        got = tuple(capture.topple_outlay(system, a).amount for a in capture.Attacker)
        assert got == (insider, buyer, funded), factory.__name__
        amendment = system.amendment
        assert capture.sustained_cost(system, amendment, horizon) == sustained, factory.__name__


def test_a_corrupting_mark_can_be_harmless_alone_and_not_beside_a_single_gate():
    """`exempt-reach` bites through spread, and spread needs a gate one party can pass."""
    base = exempt_only()
    assert capture.spread_relation(base) == frozenset()
    single = replace(base, powers=tuple(
        replace(w, vetoes=()) if w.name == "judge" else w for w in base.powers))
    assert ("A", "B") in capture.spread_relation(single)
    assert capture.topple_outlay(single, capture.Attacker.INSIDER).amount == 0


def test_a_system_that_pays_for_its_own_capture_need_not_pay_for_its_own_toppling():
    """The profit is real and still does not reach the amendment gate here."""
    system = self_funding()
    assert capture.self_funding_bundle(system) is not None
    buyer = capture.topple_outlay(system, capture.Attacker.BUYER).amount
    funded = capture.topple_outlay(system, capture.Attacker.FUNDED).amount
    assert buyer == funded == 2
    # While the check that carries a prize does lower it: 9 against 3.
    assert capture.topple_outlay(lured_by_a_prize(), capture.Attacker.FUNDED).amount < \
        capture.topple_outlay(lured_by_a_prize(), capture.Attacker.BUYER).amount
