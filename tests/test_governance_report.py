"""Tests that the executable report reports honestly.

These are not cosmetic. The report is the artifact most readers will run, and a
report that quietly upgraded an open obligation or called a checked claim proved
would misrepresent the whole layer.
"""

from __future__ import annotations

from hyperethics.governance_report import OPEN_OBLIGATIONS, build_report, main


def test_the_report_runs_clean():
    assert main() == 0


def test_the_report_never_claims_universal_validity_for_a_checked_claim():
    """Catch affirmative overclaims only.

    A bare keyword scan is wrong here: the report legitimately contains the word
    "theorem" inside "no proof-assistant theorem", which is a disclaimer. What
    must never appear is an assertion that something was proved or is valid.
    """
    text = "\n".join(build_report()).lower()
    overclaims = (
        "is proved", "is proven", "we prove", "proves that", "is a theorem",
        "is valid", "hereby established", "has been established",
        "establishes that", "demonstrates that this is true",
    )
    for overclaim in overclaims:
        assert overclaim not in text, overclaim
    assert "no proof-assistant theorem" in text


def test_the_report_states_the_confirm_refute_asymmetry():
    text = "\n".join(build_report()).lower()
    assert "confirms nothing universally" in text
    assert "single countermodel settles" in text


def test_every_open_obligation_appears_unresolved():
    lines = build_report()
    text = "\n".join(lines)
    for title, status, _ in OPEN_OBLIGATIONS:
        assert title in text
        assert status in ("OPEN", "NOT_ESTABLISHED", "NOT_IMPLEMENTED")
    assert "OPEN OBLIGATIONS" in text


def test_the_paradox_is_named_exactly_and_left_open():
    text = "\n".join(build_report())
    assert "Universal Consistency Self-Maintenance Paradox" in text
    assert "OPEN" in text


def test_the_report_names_both_the_operation_and_the_operant():
    text = "\n".join(build_report())
    assert "GROUNDING MORAL OPERATION" in text
    assert "NUMBER ONE OPERANT" in text
    assert "self-contained" in text


def test_the_report_carries_every_conclusive_refutation():
    """Two from L0's realm models, one from L1's will layer, two from L2's governance layer."""
    text = "\n".join(build_report())
    assert text.count("REFUTED:") == 5
    assert "every bearer inhabits what it creates" in text
    assert "exposure reaches to depth three" in text
    assert "self-representation as creator entails a self-sourced" in text
    assert "an admissible system cannot be toppled" in text
    assert "a system that passes on its declarations passes in fact" in text


def test_the_report_shows_the_independence_result():
    text = "\n".join(build_report())
    assert "No L0 axiom is a consequence of the others." in text
    assert "UNEXPECTED" not in text


def test_the_report_publishes_the_axes():
    """A reader who runs only this must see what a will is taken to be."""
    text = "\n".join(build_report())
    assert "L1 WILL" in text
    assert "temporal chain: past -> present -> future" in text
    assert "time × relation × invariance" in text
    assert "ephemeral, indefinite, periodic" in text
    assert "invariant, variable" in text


def test_the_report_says_where_the_electrical_reading_went():
    """The split must be legible to a reader who runs only the report."""
    text = "\n".join(build_report())
    assert "WHAT THIS LAYER DOES NOT CONTAIN" in text
    assert "metamathethicology.will_electrophysics" in text
    assert "named bridge" in text


def test_the_report_records_the_numeric_refutation_it_no_longer_owns():
    """The result bears on this layer's discriminator, so the report keeps it."""
    text = "\n".join(build_report())
    assert "does NOT entail a different resonant rate" in text
    assert "is_true_moral_operator is what" in text


def test_the_report_no_longer_carries_the_borrowed_material():
    """A leftover copy here would drift from the field that declares the bridges."""
    text = "\n".join(build_report())
    for gone in ("TERMFORMERS", "BORROWED_FORM", "SUPERSEDED", "hyperphysics:ohm",
                 "DEPARTURE FROM THE SOURCE DOMAIN"):
        assert gone not in text


# --- L2 -----------------------------------------------------------------------------------


def flat(lines):
    """The report with line breaks and runs of spaces collapsed, for matching wrapped quotes."""
    return " ".join("\n".join(lines).split())


def test_the_report_names_the_rule_and_quotes_the_declaration_exactly():
    text = flat(build_report())
    assert "ax-no-corrupting-power" in text
    assert ("Very important no power that is corrupting should be allowable in any formal "
            "governance system, this rule should allow us to formalize laws and things in "
            "hyperethics") in text
    assert ("Otherwise the system is self-toppling either from inside with shadow control "
            "or from outside with explicit or implicit control") in text


def test_the_report_says_the_rule_is_adopted_and_not_derived():
    text = flat(build_report())
    assert "adopted, not derived" in text
    assert "pays for nd-universal-immanence" in text
    assert "not a command" in text


def test_the_report_does_not_let_the_rule_pass_for_a_guarantee():
    text = flat(build_report())
    assert "does not make the cost infinite" in text
    assert "What it removes is the cheap routes" in text


def test_the_report_names_all_three_ways_in():
    text = "\n".join(build_report())
    for route in ("shadow:", "explicit:", "implicit:"):
        assert route in text


def test_the_report_shows_each_clause_failing_alone():
    from hyperethics.constitutions import INDEPENDENCE_SYSTEMS

    text = "\n".join(build_report())
    assert "THE SEVEN CLAUSES" in text
    for clause in INDEPENDENCE_SYSTEMS:
        assert clause in text
    assert "UNEXPECTED" not in text


def test_the_l2_figures_in_the_report_are_the_ones_computed():
    from hyperethics.bridge import two_realm_census

    census = two_realm_census()
    text = flat(build_report())
    assert (f"{census.models} structures; {census.axiom_models} satisfy the four axioms; "
            f"{census.immanent} of those have universal immanence; {census.obeying} obey "
            "the rule.") in text


def test_the_report_lists_the_l2_open_obligations_as_unresolved():
    titles = [title for title, _, _ in OPEN_OBLIGATIONS]
    for expected in ("L2 normative force of the rule", "L2 prices and stakes",
                     "L2 meaning of 'implicit control'",
                     "L2 shadow control is invisible to the model",
                     "L2 analysis of large systems", "L2 kernel-checked theorem"):
        assert expected in titles
    assert dict((t, s) for t, s, _ in OPEN_OBLIGATIONS)["L2 meaning of 'implicit control'"] == "OPEN"


def test_the_l2_section_is_deterministic():
    assert build_report() == build_report()
