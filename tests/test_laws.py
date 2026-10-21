"""L2 laws: a change is a law of a formal governance system only if the result obeys the rule.

The decisive tests are the closure ones. A system that obeys the rule stays in it
under every sequence of enacted laws, which is easy to say and would be false if
`enact` ever checked anything other than the system it produces. And the converse
fails in the instructive way: laws that read as improvements, among them
disclosure, are refused because the successor still breaks the rule.
"""

from __future__ import annotations

import random
from dataclasses import replace

import pytest
from randomsys import random_admissible

from hyperethics.constitutions import (
    appointment_law,
    audit_branch_law,
    disclosure_law,
    emergency_powers_law,
    hollow_court,
    immunity_law,
    independent_court_law,
    repeal_the_amendment_law,
    shadow_court,
    strip_the_check_law,
    term_limit_law,
    two_key,
    unbounded_term,
)
from hyperethics.corruption import clauses_failed, is_formal_governance
from hyperethics.governance import Governance, Party, Power
from hyperethics.ground import Status
from hyperethics.laws import (
    Enactment,
    Law,
    apply_law,
    authorization_evidence,
    enact,
    operational_enact,
    passes_amendment_gate,
)

# --- the law itself -----------------------------------------------------------------


def test_a_law_rejects_malformed_fields():
    with pytest.raises(ValueError, match="nonempty"):
        Law(" ")
    with pytest.raises(TypeError, match="Party"):
        Law("l", add_parties=("A",))
    with pytest.raises(TypeError, match="Power"):
        Law("l", set_powers=[Power("p", "A")])
    with pytest.raises(TypeError, match="power names"):
        Law("l", repeal_powers=("p", 3))
    with pytest.raises(TypeError, match="frozenset"):
        Law("l", add_controls={("A", "B")})
    with pytest.raises(ValueError, match="both set and clear"):
        Law("l", set_amendment="judge", clear_amendment=True)
    with pytest.raises(ValueError, match="both repeal and set"):
        Law("l", repeal_powers=("judge",), set_powers=(Power("judge", "B"),))


def test_applying_a_law_leaves_the_original_system_alone():
    before = two_key()
    apply_law(before, appointment_law())
    assert before == two_key()


# --- what applying a law does ----------------------------------------------------------


def test_a_power_with_an_existing_name_is_replaced_in_place_and_a_new_one_is_added_last():
    system = two_key()
    law = Law("l", set_powers=(
        replace(system.power("judge"), term=1),
        Power("audit", "A", term=1),
    ))
    result = apply_law(system, law)
    assert [w.name for w in result.powers] == ["legislate", "judge", "audit"]
    assert result.power("judge").term == 1


def test_repealing_a_power_withdraws_every_veto_that_named_it():
    result = apply_law(two_key(), Law("l", repeal_powers=("judge",)))
    assert [w.name for w in result.powers] == ["legislate"]
    assert result.power("legislate").vetoes == ()


def test_repealing_the_amendment_power_leaves_no_amendment_power():
    result = apply_law(two_key(), repeal_the_amendment_law())
    assert result.amendment is None


def test_the_amendment_power_can_be_moved_or_cleared():
    assert apply_law(two_key(), Law("move", set_amendment="judge")).amendment == "judge"
    assert apply_law(two_key(), Law("clear", clear_amendment=True)).amendment is None
    with pytest.raises(ValueError, match="amendment"):
        apply_law(two_key(), Law("bad", set_amendment="nowhere"))


def test_enacted_command_is_declared_and_removed_command_is_forgotten():
    hidden = replace(two_key(), controls=frozenset({("A", "B")}), declared=frozenset())
    added = apply_law(hidden, Law("add", add_controls=frozenset({("B", "A")})))
    assert added.controls == {("A", "B"), ("B", "A")}
    assert added.declared == {("B", "A")}
    removed = apply_law(added, Law("drop", remove_controls=frozenset({("B", "A")})))
    assert removed.declared == frozenset()


def test_a_law_can_bring_hidden_command_into_the_open_but_not_invent_it():
    hidden = shadow_court()
    opened = apply_law(hidden, disclosure_law())
    assert opened.declared == {("Exec", "Court")}
    with pytest.raises(ValueError, match="does not exist"):
        apply_law(two_key(), disclosure_law())


def test_a_law_may_name_parties_it_adds_itself():
    law = Law("l", add_parties=(Party("C"),), add_controls=frozenset({("A", "C")}))
    result = apply_law(two_key(), law)
    assert ("A", "C") in result.controls and result.party("C").name == "C"


def test_a_law_that_builds_nonsense_raises_instead_of_producing_it():
    with pytest.raises(ValueError, match="holder"):
        apply_law(two_key(), Law("l", set_powers=(Power("p", "nobody"),)))
    with pytest.raises(KeyError):
        apply_law(two_key(), Law("l", repeal_powers=("nowhere",)))


# --- substance: does the result obey the rule? ----------------------------------------------

CASES = [
    # system, law, enacted?, clauses the successor fails
    (two_key, emergency_powers_law, False,
     ("exempt-reach", "collusion-capturable", "unbounded-term")),
    (two_key, immunity_law, False, ("exempt-reach",)),
    (two_key, appointment_law, False, ("collusion-capturable",)),
    (two_key, strip_the_check_law, False, ("collusion-capturable",)),
    (two_key, repeal_the_amendment_law, False, ("collusion-capturable", "unowned-amendment")),
    (two_key, audit_branch_law, True, ()),
    (unbounded_term, term_limit_law, True, ()),
    (hollow_court, independent_court_law, True, ()),
    (shadow_court, independent_court_law, True, ()),
    (shadow_court, disclosure_law, False, ("collusion-capturable",)),
]


@pytest.mark.parametrize("system,law,enacted,failing", CASES,
                         ids=lambda x: getattr(x, "__name__", str(x)))
def test_a_law_is_enacted_exactly_when_its_successor_obeys_the_rule(system, law, enacted, failing):
    start = system()
    outcome = enact(start, law())
    assert isinstance(outcome, Enactment)
    assert outcome.enacted is enacted
    assert clauses_failed(outcome.proposed) == failing
    assert (outcome.result is not None) == enacted
    assert outcome.procedure is None
    assert (outcome.substance.status is Status.HOLDS_IN_MODEL) == enacted


def test_disclosure_alone_is_not_a_cure():
    """Bringing a hollow check into the open removes the secret and leaves the hollowness."""
    secret = shadow_court()
    outcome = enact(secret, disclosure_law())
    assert not outcome.enacted
    assert "undeclared-control" in clauses_failed(secret)
    assert "undeclared-control" not in clauses_failed(outcome.proposed)
    assert "collusion-capturable" in clauses_failed(outcome.proposed)


def test_the_rule_cannot_be_repealed_by_a_law():
    """Every attempt to strip the checks from the amendment power is a successor that fails."""
    system = two_key()
    attempts = [
        Law("strip", set_powers=(replace(system.power("judge"), vetoes=()),)),
        Law("repeal judge", repeal_powers=("judge",)),
        Law("capture judge", add_controls=frozenset({("A", "B")})),
        Law("hand over", set_powers=(replace(system.power("judge"), holder="A"),)),
    ]
    for law in attempts:
        outcome = enact(system, law)
        assert not outcome.enacted, law.name
        assert "collusion-capturable" in clauses_failed(outcome.proposed), law.name


# --- procedure: did the amendment gate pass? -----------------------------------------------------


def test_the_amendment_gate_asks_for_the_holder_and_every_blocker():
    system = two_key()
    assert passes_amendment_gate(system, ("A", "B")).status is Status.HOLDS_IN_MODEL
    short = passes_amendment_gate(system, ("A",))
    assert short.status is Status.FAILS_IN_MODEL and short.witness == ("B",)
    assert passes_amendment_gate(system, ()).witness == ("A", "B")


def test_a_consenting_party_stands_for_everyone_it_commands():
    commanded = replace(two_key(), controls=frozenset({("A", "B")}))
    assert passes_amendment_gate(commanded, ("A",)).status is Status.HOLDS_IN_MODEL


def test_with_no_amendment_power_nobody_can_pass_the_gate():
    verdict = passes_amendment_gate(replace(two_key(), amendment=None), ("A", "B"))
    assert verdict.status is Status.FAILS_IN_MODEL and verdict.witness == ("amendment:none",)


def test_a_good_law_without_consent_is_not_enacted_and_a_bad_law_with_consent_is_not_either():
    system = two_key()
    unconsented = enact(system, audit_branch_law(), consent=("A",))
    assert unconsented.substance.status is Status.HOLDS_IN_MODEL
    assert unconsented.procedure.status is Status.FAILS_IN_MODEL
    assert not unconsented.enacted and unconsented.result is None
    consented = enact(system, audit_branch_law(), consent=("A", "B"))
    assert consented.enacted and consented.result is not None
    bad = enact(system, strip_the_check_law(), consent=("A", "B"))
    assert bad.procedure.status is Status.HOLDS_IN_MODEL
    assert not bad.enacted


def test_procedure_is_judged_by_the_system_as_it_stood_not_as_the_law_would_leave_it():
    system = two_key()
    law = Law("add a third checker", add_parties=(Party("C", 3),), set_powers=(
        replace(system.power("judge"), vetoes=("legislate",)),
        Power("audit", "C", vetoes=("legislate",), ex_ante=True, term=2),
    ))
    assert enact(system, law, consent=("A", "B")).procedure.status is Status.HOLDS_IN_MODEL


def test_operational_enactment_requires_positive_exactly_bound_authorization():
    system = two_key()
    law = audit_branch_law()
    evidence = authorization_evidence(
        system,
        law,
        consent=("A", "B"),
        authority_id="pre-amendment-regime-v1",
        checker_id="hyperethics-l2-v1",
    )
    enacted = operational_enact(system, law, evidence)
    assert enacted.enacted and enacted.result == apply_law(system, law)
    assert enacted.binding.status is Status.HOLDS_IN_MODEL


def test_operational_enactment_rejects_reuse_for_a_different_successor():
    system = two_key()
    evidence = authorization_evidence(
        system,
        audit_branch_law(),
        consent=("A", "B"),
        authority_id="pre-amendment-regime-v1",
        checker_id="hyperethics-l2-v1",
    )
    changed = operational_enact(system, appointment_law(), evidence)
    assert not changed.enacted and changed.result is None
    assert changed.binding.status is Status.FAILS_IN_MODEL
    assert "proposed-state" in changed.binding.witness


def test_operational_enactment_rejects_reuse_under_a_different_pre_state():
    system = two_key()
    law = audit_branch_law()
    evidence = authorization_evidence(
        system,
        law,
        consent=("A", "B"),
        authority_id="pre-amendment-regime-v1",
        checker_id="hyperethics-l2-v1",
    )
    changed_system = replace(system, name="same-rules-new-ontology")
    result = operational_enact(changed_system, law, evidence)
    assert not result.enacted and "pre-state" in result.binding.witness


def test_operational_enactment_has_no_consent_none_bypass():
    with pytest.raises(TypeError, match="AuthorizationEvidence"):
        operational_enact(two_key(), audit_branch_law(), None)


# --- closure ------------------------------------------------------------------------------------------


def random_law(rng: random.Random, system: Governance) -> Law:
    """A random small change: edit a power, repeal one, add or drop command, add a check."""
    if not system.powers:
        return Law("nothing left to change")
    names = [p.name for p in system.parties]
    kind = rng.choice(["edit", "repeal", "add-control", "remove-control", "add-check",
                       "edit"])
    if kind == "repeal":
        return Law("repeal", repeal_powers=(rng.choice(system.powers).name,))
    if kind == "add-control":
        a, b = rng.sample(names, 2)
        return Law("add control", add_controls=frozenset({(a, b)}))
    if kind == "remove-control" and system.controls:
        return Law("remove control",
                   remove_controls=frozenset({rng.choice(sorted(system.controls))}))
    if kind == "add-check":
        target = rng.choice(system.powers).name
        return Law("add check", set_powers=(Power(
            f"check-{rng.randrange(10**4)}", rng.choice(names), vetoes=(target,),
            ex_ante=True, term=2, stake=0),))
    power = rng.choice(system.powers)
    change = rng.choice(["term", "inhabited", "vetoes", "holder", "irreversible"])
    if change == "term":
        edited = replace(power, term=rng.choice([None, 1, 2]))
    elif change == "inhabited":
        edited = replace(power, inhabited=tuple(n for n in power.reach if rng.random() < 0.5))
    elif change == "vetoes":
        edited = replace(power, vetoes=tuple(
            w.name for w in system.powers if w.name != power.name and rng.random() < 0.5))
    elif change == "holder":
        edited = replace(power, holder=rng.choice(names))
    else:
        edited = replace(power, irreversible=not power.irreversible)
    return Law(f"edit {change}", set_powers=(edited,))


def test_a_law_is_enacted_exactly_when_the_result_obeys_the_rule_on_random_laws():
    rng = random.Random(20261101)
    enacted = refused = 0
    for _ in range(700):
        system = random_admissible(rng)
        assert is_formal_governance(system)
        outcome = enact(system, random_law(rng, system))
        assert outcome.enacted == is_formal_governance(outcome.proposed)
        if outcome.enacted:
            enacted += 1
            assert is_formal_governance(outcome.result)
        else:
            refused += 1
            assert outcome.result is None
    assert enacted >= 100 and refused >= 100


def test_a_system_that_obeys_the_rule_stays_in_it_under_any_run_of_enacted_laws():
    rng = random.Random(20261102)
    long_runs = 0
    for _ in range(150):
        system = random_admissible(rng)
        accepted = 0
        for _step in range(25):
            outcome = enact(system, random_law(rng, system))
            if outcome.enacted:
                system = outcome.result
                accepted += 1
                assert is_formal_governance(system)
        long_runs += accepted >= 5
    assert long_runs >= 50


def test_without_the_check_on_enactment_the_same_laws_do_break_the_rule():
    """Closure is the check's doing: apply the same laws unchecked and the rule falls."""
    rng = random.Random(20261103)
    broken = 0
    for _ in range(100):
        system = random_admissible(rng)
        for _step in range(25):
            system = apply_law(system, random_law(rng, system))
        broken += not is_formal_governance(system)
    assert broken >= 90
