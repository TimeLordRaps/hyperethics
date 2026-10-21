"""Governance systems as data: the JSON form, the strict reader, and the `check` command.

The reader is held to failing closed. A misspelled field that was quietly ignored
would turn a power someone meant to check into one nobody can, and the rule would
then be applied to a system other than the one they wrote.
"""

from __future__ import annotations

import json
import math
import random
from fractions import Fraction
from pathlib import Path

import pytest
from randomsys import random_governance

from hyperethics import constitutions
from hyperethics.__main__ import main as cli
from hyperethics.bridge import governance_of, immanent_model
from hyperethics.constitutions import CANONICAL, sovereign, two_key
from hyperethics.governance import Governance, Party, Power
from hyperethics.interchange import assess, dumps, from_dict, loads, to_dict
from hyperethics.interchange import main as check

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"


# --- round trip ----------------------------------------------------------------------------


@pytest.mark.parametrize("factory", CANONICAL, ids=lambda f: f.__name__)
def test_every_published_system_survives_a_round_trip(factory):
    system = factory()
    assert from_dict(to_dict(system)) == system
    assert loads(dumps(system)) == system
    assert json.loads(dumps(system)) == json.loads(json.dumps(to_dict(system)))


def test_random_systems_survive_a_round_trip():
    rng = random.Random(20261120)
    for _ in range(300):
        system = random_governance(rng)
        assert loads(dumps(system)) == system


def test_the_bridge_systems_survive_a_round_trip():
    system = governance_of(immanent_model(), amendment="archetype")
    assert loads(dumps(system)) == system


def test_infinity_and_fractions_survive_a_round_trip():
    system = Governance(
        "numbers",
        (Party("A", price=math.inf), Party("B", price=Fraction(1, 3)), Party("C", price=2.5)),
        (Power("w", "A", stake=Fraction(5, 2)), Power("v", "B", stake=0)),
    )
    text = dumps(system)
    assert '"inf"' in text and '"1/3"' in text and '"5/2"' in text
    assert loads(text) == system


def test_the_text_is_stable_and_ends_with_a_newline():
    assert dumps(two_key()) == dumps(two_key())
    assert dumps(two_key()).endswith("}\n")


def test_a_system_with_no_powers_can_be_written_and_read():
    system = Governance("bare", (Party("A"),), ())
    assert loads(dumps(system)) == system


# --- the reader fails closed ----------------------------------------------------------------------

GOOD = to_dict(two_key())


def mutated(path, value):
    data = json.loads(json.dumps(GOOD))
    target = data
    for key in path[:-1]:
        target = target[key]
    if value is Ellipsis:
        del target[path[-1]]
    else:
        target[path[-1]] = value
    return data


BAD = [
    ("not an object", [], "JSON object"),
    ("unknown top-level field", mutated(["collusionbound"], 2), "unknown field"),
    ("unknown party field", mutated(["parties", 0, "cost"], 1), "unknown field"),
    ("a misspelled veto field", mutated(["powers", 0, "veto"], ["judge"]), "unknown field"),
    ("no name", mutated(["name"], Ellipsis), "no 'name'"),
    ("no parties", mutated(["parties"], Ellipsis), "no 'parties'"),
    ("parties not a list", mutated(["parties"], {}), "must be lists"),
    ("a party not an object", mutated(["parties", 0], "A"), "JSON object"),
    ("a price that is text", mutated(["parties", 0, "price"], "dear"), "not a number"),
    ("a price that is a bool", mutated(["parties", 0, "price"], True), "real number"),
    ("reach not a list", mutated(["powers", 0, "reach"], "A"), "list of names"),
    ("a bad edge", mutated(["controls"], [["A"]]), "pairs"),
    ("a dangling holder", mutated(["powers", 0, "holder"], "Z"), "holder"),
    ("a dangling veto", mutated(["powers", 0, "vetoes"], ["nowhere"]), "vetoes"),
    ("a zero bound", mutated(["collusion_bound"], 0), "collusion_bound"),
]


@pytest.mark.parametrize("label,data,message", BAD, ids=[b[0] for b in BAD])
def test_the_reader_refuses_what_the_system_would_not_accept(label, data, message):
    with pytest.raises(ValueError, match=message):
        from_dict(data)


def test_text_that_is_not_json_is_refused_with_a_reason():
    with pytest.raises(ValueError, match="not valid JSON"):
        loads("{ nope")


def test_a_field_left_out_takes_the_corrupting_default():
    """Defaults fail closed in the file as they do in code."""
    system = loads(json.dumps({
        "name": "terse",
        "parties": [{"name": "A"}],
        "powers": [{"name": "w", "holder": "A"}],
        "amendment": "w",
    }))
    assert system.power("w").term is None
    assert system.power("w").vetoes == ()
    from hyperethics.corruption import clauses_failed

    assert clauses_failed(system) == ("collusion-capturable", "unbounded-term")


# --- the assessment ----------------------------------------------------------------------------------


def test_the_assessment_of_a_system_that_obeys_the_rule_says_so_and_prices_it():
    lines = assess(two_key())
    assert lines[0] == "two-key: obeys the rule"
    text = "\n".join(lines)
    assert "checks close into a loop: legislate -> judge -> legislate" in text
    assert "insider 3  buyer 6  funded 6" in text
    assert "holding it for 10 periods: 30" in text
    assert "apex" not in text and "way in" not in text


def test_the_assessment_of_a_system_that_breaks_it_names_every_failure_and_way_in():
    text = "\n".join(assess(constitutions.shadow_court()))
    assert text.startswith("shadow-court: fails collusion-capturable, undeclared-control")
    assert "power govern: collusion-capturable (hollow-check)" in text
    assert "way in, shadow: Exec>Court" in text
    assert "obeys the rule on its declarations and does not in fact" in text
    assert "apex: govern" in text
    assert "insider 0" in text


def test_a_system_with_no_amendment_power_has_nothing_to_take():
    text = "\n".join(assess(constitutions.no_amendment()))
    assert "the rules have no owner" in text
    assert "cost of taking" not in text


# --- the command --------------------------------------------------------------------------------------


def test_check_exits_zero_for_a_system_that_obeys_the_rule(tmp_path, capsys):
    path = tmp_path / "ok.json"
    path.write_text(dumps(two_key()), encoding="utf-8")
    assert check([str(path)]) == 0
    assert "obeys the rule" in capsys.readouterr().out


def test_check_exits_one_for_a_system_that_breaks_it(tmp_path, capsys):
    path = tmp_path / "bad.json"
    path.write_text(dumps(sovereign()), encoding="utf-8")
    assert check([str(path)]) == 1
    assert "fails exempt-reach, collusion-capturable, unbounded-term" in capsys.readouterr().out


@pytest.mark.parametrize("contents", ["{ nope", '{"name": "x"}', '{"extra": 1}', "[]"])
def test_check_exits_two_for_a_file_that_is_not_a_system(tmp_path, capsys, contents):
    path = tmp_path / "broken.json"
    path.write_text(contents, encoding="utf-8")
    assert check([str(path)]) == 2
    assert "cannot read" in capsys.readouterr().err


def test_check_exits_two_for_a_missing_file_and_for_bad_usage(tmp_path, capsys):
    assert check([str(tmp_path / "absent.json")]) == 2
    assert check([]) == 2
    assert check(["a", "b"]) == 2
    assert "usage" in capsys.readouterr().out


def test_the_module_entry_point_routes_check_and_defaults_to_the_report(tmp_path, capsys):
    path = tmp_path / "ok.json"
    path.write_text(dumps(two_key()), encoding="utf-8")
    assert cli(["check", str(path)]) == 0
    assert "two-key: obeys the rule" in capsys.readouterr().out
    assert cli([]) == 0
    assert "hyperethics L0 creation + L1 entity + L2 will + L3 consciousness + L4 consent" in capsys.readouterr().out
    assert cli(["governance-report"]) == 0
    assert "hyperethics L0 creation ground + L1 will + L2 governance" in capsys.readouterr().out


# --- the examples that ship --------------------------------------------------------------------------------

SHIPPED = {
    "two_key.json": constitutions.two_key,
    "ring_of_four.json": constitutions.ring_of_four,
    "sovereign.json": constitutions.sovereign,
    "shadow_court.json": constitutions.shadow_court,
    "captured_state.json": constitutions.captured_state,
    "lured_by_a_prize.json": constitutions.lured_by_a_prize,
}


@pytest.mark.parametrize("name", sorted(SHIPPED))
def test_each_shipped_example_is_exactly_the_system_it_is_named_for(name):
    text = (EXAMPLES / name).read_text(encoding="utf-8")
    assert text == dumps(SHIPPED[name]()), f"{name} has drifted; regenerate it with dumps()"
    assert loads(text) == SHIPPED[name]()


def test_no_example_is_left_unaccounted_for():
    assert {p.name for p in EXAMPLES.glob("*.json")} == set(SHIPPED)


@pytest.mark.parametrize("name,status", [
    ("two_key.json", 0), ("ring_of_four.json", 0), ("sovereign.json", 1),
    ("shadow_court.json", 1), ("captured_state.json", 1), ("lured_by_a_prize.json", 1),
])
def test_check_gives_each_shipped_example_the_status_its_system_has(name, status, capsys):
    assert check([str(EXAMPLES / name)]) == status
    capsys.readouterr()
