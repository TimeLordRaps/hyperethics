"""Tests that the executable report reports honestly.

These are not cosmetic. The report is the artifact most readers will run, and a
report that quietly upgraded an open obligation or called a checked claim proved
would misrepresent the whole layer.
"""

from __future__ import annotations

import re
from pathlib import Path

from hyperethics.report import OPEN_OBLIGATIONS, build_report, main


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
    """Four from L0, three from L1, one from L2, sixteen from L3, nineteen from L4.

    (THIS SAID "TWELVE FROM L3" UNTIL 2026-09-22. The assertion below already
    counted sixteen; the sentence had not kept up with it.)

    (THIS SAID "TWO FROM L0" UNTIL 2026-09-23, when L0 declared operations and
    values. The three added were the stronger readings of the fifth axiom, each
    refuted by a structure that satisfies all five. IT SAID "FIVE FROM L0"
    UNTIL LATER THAT DAY, when Tyler corrected the fifth axiom: those three
    went with the first reading, and two came with the correction -- that only
    the archetype creates, and that every realm does.)

    The count is exact on purpose. A refutation appearing or disappearing is a
    change to what the package establishes, and it should break a test rather
    than pass unremarked.

    IT WAS FOURTEEN BEFORE THE SECOND L3 DECLARATION. The four that arrived with
    it are the converse of the time axiom, that every mind thinks, that a thought
    is in a language, and that every areality is some thought's.

    L4 ADDED FOURTEEN, WHICH IS EVERY ONE ITS SOURCE MARKS CONCLUSIVE. That
    equality is the point and is checked below rather than eyeballed: the gap
    class this file already caught once -- a refutation proved, computed, listed
    in the README and never printed -- is exactly the gap a hand-copied subset
    would reopen. L4'S SECTION V ADDED FIVE MORE ON 2026-09-22, and they are
    printed for the same reason.
    """
    text = "\n".join(build_report())
    assert text.count("REFUTED:") == 43
    # L0
    assert "every bearer inhabits what it creates" in text
    assert "exposure reaches to depth three" in text
    assert "REFUTED: only the archetype creates an operation or a value" in text
    assert "REFUTED: every realm creates every operation and every value" in text
    # L1
    assert "making decisions entails being subjectifiable" in text
    assert "being subjectifiable entails making decisions" in text
    assert "every entity is reached by something language carries" in text
    # L2
    assert "self-representation as creator entails a self-sourced" in text
    # L3
    assert "being conscious entails that the will states converge" in text
    assert "converging will states entail consciousness" in text
    assert "every mind cointeracts with something" in text
    assert "a bridge holds back the way it came" in text
    assert "every bridge holds at some index of the chain" in text
    assert "any two minds have a bridge between them" in text
    assert "every entity is situated in a medium that bears a mind" in text
    # L3, the second declaration
    assert "every conscious medium bears a position of the chain" in text
    assert "every mind constructs a reality" in text
    assert "a structure carrying a thought carries a language" in text
    assert "every areality is projected by some thought" in text
    # L4
    assert "two bridged minds consent to each other" in text
    assert "bridged minds with a provision between them consent" in text
    assert "consent binds the consenting mind to a future" in text
    assert "consent runs back the way it came" in text
    assert "a mind that consents would have consented" in text
    assert "a mind that would consent consents" in text
    assert "the authority of a system is meta-consented within it" in text
    assert "the rungs form a chain, each implying the one below" in text
    assert "there are exactly seven operations" in text
    assert "every mind has some operation acting on its space" in text
    assert "every authority is a conscious medium" in text
    assert "a guarded freedom is specification-safe" in text
    assert "the end of a mind is the ultimate bad" in text
    assert "suffering is the ultimate bad" in text
    # L4, Section V
    assert "being the authority of a system gives standing over it" in text
    assert "bearing responsibility for a system gives standing over it" in text
    assert "agreement inside a system gives its authority standing" in text
    assert "at most one authority has standing over a system" in text
    assert "what has standing over a system determines it" in text


def test_the_report_prints_every_refutation_l4_calls_conclusive():
    """The L4 section's count must equal the source's, not merely be large.

    ``L4_consent.hm`` marks nineteen non-derives REFUTED CONCLUSIVELY. The
    report prints nineteen. Binding the printed count to a literal would not
    catch a source that gained a twentieth, which is the failure this package
    has already had once: the number the report produced was checked, and the
    number the source claimed was not.

    (BOTH WERE FOURTEEN UNTIL 2026-09-22, when Section V added five. The
    equality held across the change because the report was edited with the
    source, which is the only way this test lets it hold.)
    """
    source = (Path(__file__).resolve().parents[1] / "L4_consent.hm").read_text(
        encoding="utf-8")
    text = "\n".join(build_report())
    section = text[text.index("L4 CONSENT --"):]
    assert section.count("REFUTED:") == source.count("REFUTED CONCLUSIVELY") == 19


def test_the_report_publishes_the_three_rungs_as_three_predicates():
    text = "\n".join(build_report())
    section = text[text.index("L4 CONSENT --"):]
    assert "THE THREE RUNGS -- three predicates, not three grades of one" in section
    for rung in ("consent", "meta-consent", "hyper-consent"):
        assert f"    {rung} " in section
    assert "THE ONE LINK BETWEEN RUNGS, AND IT RUNS UPWARD" in section
    assert "d-meta-consent-has-an-authority" in section


def test_the_report_records_that_a_thirteenth_axiom_was_removed():
    """The correction is published, not only committed.

    An axiom deleted for being an instance of another is the kind of fact a
    later reader most needs and is least able to reconstruct: nothing in the
    file's final state shows that it was ever there.
    """
    text = "\n".join(build_report())
    assert "A thirteenth axiom saying it" in text
    assert "an instance of ax-every-system-is-authored" in text
    assert "no independence model" in text


def test_the_report_gives_goodness_no_privilege_over_the_other_operations():
    """op-goodness must print in the same shape as op-governance.

    If the good got an extra column, a wider label, or a line of its own, the
    printout would be making a claim the layer does not: that measurable
    goodness is a different KIND of operation from the other six. It is not --
    it is a constant of the same type, and the report has to look like that.
    """
    text = "\n".join(build_report())
    section = text[text.index("THE SEVEN OPERATIONS"):]
    section = section[:section.index("directions available")]
    lines = [line for line in section.splitlines() if line.startswith("    op-")]
    assert len(lines) == 7, lines
    widths = {len(line) - len(line.lstrip()) for line in lines}
    assert widths == {4}
    signs = {line.split(maxsplit=1)[1].count("space") for line in lines}
    assert signs == {2}, "every operation gets a direction on every space"


def test_the_report_supplies_a_sign_and_refuses_a_magnitude():
    """No comparative may appear in the L4 section except as a refused name.

    THE EXEMPTION IS THE WHOLE TEST. `nd-benefit-outweighs` contains the word
    the scan forbids, and it is the declaration that the layer does NOT weigh
    one thing against another -- so a scan that read declaration names would
    report the refusal as the offence, and the obvious repair (dropping the word
    from the list) would have retired the check to keep a refusal printable.
    Declaration names are stripped instead, and what is scanned is the prose.
    """
    text = "\n".join(build_report())
    section = text[text.index("L4 CONSENT --"):]
    assert "NO MAGNITUDE IS SUPPLIED" in section
    assert "location for the quantity and a sign" in section
    assert "nd-benefit-outweighs" in section, "the refusal must still be printed"

    prose = re.sub(r"\b(?:nd|ax|d)-[a-z-]+", " ", section).lower()
    for forbidden in ("greater than", "outweighs", "more good", "worse than",
                      "how much", "magnitude of", "degree of"):
        assert forbidden not in prose, forbidden


def test_the_report_states_three_limits_and_draws_no_verdict():
    text = "\n".join(build_report())
    section = text[text.index("THE THREE LIMITS"):]
    assert "none of them a verdict" in section
    assert "No verdict follows from any" in section
    assert "nd-consent-is-good and nd-benefit-outweighs" in section


def test_every_l4_obligation_appears_unresolved():
    titles = [title for title, _, _ in OPEN_OBLIGATIONS]
    for expected in (
        "L4 seam: that a mind has an exploration space at all",
        "L4 GC-2 what follows from a rescission",
        "L4 GC-6 what 'enough information' amounts to",
        "L4 GC-7 a measure for goodness and badness",
        "L4 GC-8 applicability of the third limit",
        "L4 GC-13 what confers standing",
    ):
        assert expected in titles
    for title, status, _ in OPEN_OBLIGATIONS:
        if title.startswith("L4"):
            assert status in {"OPEN", "NOT_ESTABLISHED"}, title


def test_the_report_prints_the_singularity_as_a_necessary_condition():
    """The route to standing must print as a condition and never as a licence.

    Section V's axiom says that whatever has standing over a system bears
    responsibility for it, and its converse is refuted. A report that printed
    the derive without the five refutations beside it would let a reader take
    the one route for an open door, which is the reading the layer rules out.
    """
    text = "\n".join(build_report())
    section = text.split("THE SINGULARITY --", 1)[1].split("THE THREE LIMITS", 1)[0]
    assert "one route to standing, and it is necessary only" in section
    assert "d-standing-has-one-source" in section
    assert section.count("REFUTED:") == 5
    assert "NECESSARY CONDITION AND NOT A SUFFICIENT ONE" in section
    assert '"Singularity from responsibility to authority"' in section
    assert "selected from four that were offered" in section
    assert "GC-13" in section


def test_the_report_shows_the_independence_result():
    text = "\n".join(build_report())
    assert "No L0 axiom is a consequence of the others." in text
    assert "UNEXPECTED" not in text


def test_the_report_prints_the_reading_of_the_fifth_axiom_before_checking_it():
    """The fifth axiom is read (2026-09-23, corrected later that day). A reader
    who runs only the report must see the sentence, the readings the checks
    use, that they are not settled, what the axioms force on one element, and
    what the typing leaves unstatable.

    (Until the correction this asserted the first sentence, "the archetype
    values create operations", its two parses, three refutations, and that no
    derive rested on the fifth axiom.)
    """
    text = "\n".join(build_report())
    section = text.split("L0 OPERATIONS AND VALUES", 1)[1].split("L1 ENTITY", 1)[0]
    assert '"the archetype of creation creates all operations and\n  all values"' in section
    assert section.index("TYLER'S TO CONFIRM") < section.index("HOLDS_IN_MODEL")
    assert "'all' as every, not only" in section
    assert "structures on these carriers, all five hold  1 of 32" in section
    assert "d-archetype-creates-create                   HOLDS_IN_MODEL" in section
    assert "the archetype creates create, not itself" in section
    assert "UNEXPECTED" not in section
    assert section.count("REFUTED:") == 2
    assert "3 of 3 extend both ways" in section
    assert "The realms decide neither." in section
    assert "4 of 4 satisfy all five" in section
    assert "NOT STATABLE HERE" in section
    assert "one derive rests on the fifth axiom" in section


def test_the_report_publishes_the_axes():
    """A reader who runs only this must see what a will is taken to be."""
    text = "\n".join(build_report())
    assert "L2 WILL" in text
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


# --- L1 entity --------------------------------------------------------------


def test_the_report_publishes_the_entity_class_and_its_four_objects():
    text = "\n".join(build_report())
    assert "L1 ENTITY" in text
    for obj in ("deciding-program", "opaque-decider", "inert-subject",
                "nonlinguistic-subject"):
        assert obj in text


def test_the_report_carries_both_class_separations_as_refutations():
    text = "\n".join(build_report())
    assert "REFUTED: making decisions entails being subjectifiable" in text
    assert "REFUTED: being subjectifiable entails making decisions" in text


def test_the_report_distinguishes_the_language_bound_route_from_the_class():
    """The route is bound; the class is not. Conflating them would overclaim."""
    text = "\n".join(build_report())
    assert "THE ROUTE IS LANGUAGE-BOUND; THE CLASS IS NOT" in text
    assert "REFUTED: every entity is reached by something language carries" in text
    assert "IT DOES NOT SHOW ONE EXISTS" in text


def test_the_report_publishes_the_second_declaration_as_a_coextension():
    """The modality is reported as a way INTO the class, not as a second class."""
    text = "\n".join(build_report())
    assert "THE SECOND DECLARATION -- COEXTENSION, NOT POSSESSION" in text
    assert "will-representable" in text
    assert "FAILS_IN_MODEL at inert-subject" in text
    assert "The class and the modality coincide in every model of the axioms" in text


def test_the_report_refuses_to_read_representation_as_possession():
    """The half a finite model cannot check is named rather than skipped.

    A report that listed the four new derives and said nothing further would let
    a reader conclude that L1 had produced wills for L0 bearers, which is exactly
    GC-8 and exactly what nothing here shows.
    """
    text = "\n".join(build_report())
    assert "WHAT THE MODALITY DOES NOT SAY: that an entity BEARS a will." in text
    assert "A finite model cannot" in text
    assert "hold a will" in text


def test_the_report_refuses_to_turn_entity_hood_into_standing():
    text = "\n".join(build_report())
    assert "Entity-hood is a domain, not a credential" in text
    assert "is not a true moral operator" in text


def test_every_l2_obligation_appears_unresolved():
    text = "\n".join(build_report())
    for title in ("L1 ax-tom-via-language", "L1 non-linguistic subjectification",
                  "L1 theory-of-mind as the right sufficiency condition",
                  "L1 entity-hood does not close the L2 seam",
                  "L1 GC-7 the coextension is stipulated",
                  "L1 GC-8 representation is not possession"):
        assert title in text
    assert "DISCHARGED" not in text


def test_the_report_publishes_the_mind_class_and_its_four_mediums():
    text = "\n".join(build_report())
    assert "L3 CONSCIOUSNESS" in text
    for medium in (
        "self-modeling-mind",
        "high-tom-mind",
        "unconverged-medium",
        "converged-nonconscious",
    ):
        assert medium in text
    assert "ax-mind-class" in text


def test_the_report_carries_both_mind_class_separations_as_refutations():
    """Neither conjunct implies the other, and the report shows both failures."""
    text = "\n".join(build_report())
    assert "REFUTED: being conscious entails that the will states converge" in text
    assert "REFUTED: converging will states entail consciousness" in text


def test_the_report_renders_all_three_cointeractions_and_forces_none():
    """"CAN cointeract" is published as a capacity, with a structure exhibiting none."""
    text = "\n".join(build_report())
    assert "with itself" in text
    assert "with another mind" in text
    assert "with a willful entity" in text
    assert "REFUTED: every mind cointeracts with something" in text


def test_the_report_publishes_the_time_result_without_claiming_difficulty():
    """The pair of structures is shown; "hard" and "easier" are not claimed.

    The declaration says a bridge is hard to concretize in real time and easier
    across it. Difficulty is not a predicate anywhere in the layer, so the report
    must publish the undecidedness and refuse the comparison.
    """
    text = "\n".join(build_report())
    assert "REFUTED: every bridge holds at some index of the chain" in text
    assert "DIFFICULTY IS NOT A PREDICATE HERE" in text
    section = text.split("L3 CONSCIOUSNESS", 1)[1].split("OPEN OBLIGATIONS", 1)[0]
    lowered = section.lower()
    for overclaim in ("is easier", "is harder", "easier to achieve", "harder to achieve"):
        assert overclaim not in lowered, overclaim


def test_the_report_publishes_the_time_axiom_as_an_assumption():
    """The priority of consciousness is stated, and stated as a cost.

    It became an axiom on 2026-09-21. THAT IS NOT A DISCHARGE, and a report that
    presented it as one would be reporting progress the layer did not make: the
    obligation is larger now, not smaller. Both facts have to appear.
    """
    text = "\n".join(build_report())
    section = text.split("L3 CONSCIOUSNESS", 1)[1].split("OPEN OBLIGATIONS", 1)[0]
    assert "CONSCIOUSNESS HAPPENS TO TIME" in section
    assert "bearer-of" in section
    assert "REFUTED: every conscious medium bears a position of the chain" in text
    assert "THIS WAS NOT A DISCHARGE" in section
    obligations = text.split("OPEN OBLIGATIONS", 1)[1]
    assert "DECLARED AND NOT DERIVED" in obligations
    assert "THIS OBLIGATION GOT LARGER" in obligations


def test_the_report_says_where_the_language_calculus_is_not():
    """The foundation is published here and the calculus is cited elsewhere.

    The same placement rule that sent the electrical reading of the will tensor
    to metamathethicology. A reader who runs only the report must be able to see
    that no calculus was built here.
    """
    text = "\n".join(build_report())
    assert "grounded_hypercalculi.language_calculus" in text
    assert "NO CALCULUS IS BUILT HERE" in text
    assert "A LANGUAGE EXISTS EXACTLY WHERE A BRIDGE DOES" in text


def test_the_report_separates_the_reality_kinds_without_ranking_them():
    """"I also separate" is separation, and the report must not add a scale."""
    text = "\n".join(build_report())
    section = text.split("THE REALITY TAXONOMY", 1)[1].split("LANGUAGE --", 1)[0]
    for kind in ("areality", "surreality", "preality", "base-reality"):
        assert kind in section
    lowered = section.lower()
    for overclaim in ("more real", "less real", "ranked above", "higher than"):
        assert overclaim not in lowered, overclaim
    assert "IS SEPARATION AND NOTHING ELSE" in section
    assert "not adjudicated" in lowered


def test_the_report_refuses_to_hand_an_entity_a_mind():
    """The seam yields a medium, and the report shows one that is not a mind."""
    text = "\n".join(build_report())
    assert "medium-of nonlinguistic-subject" in text
    assert "REFUTED: every entity is situated in a medium that bears a mind" in text
    assert "mind-of would have made the universal true by typing alone" in text


def test_the_report_publishes_the_bridge_as_one_way():
    text = "\n".join(build_report())
    assert "REFUTED: a bridge holds back the way it came" in text
    assert "REFUTED: any two minds have a bridge between them" in text


def test_the_report_refuses_to_turn_mindhood_into_standing():
    text = "\n".join(build_report())
    assert "Mindhood is a domain, not a credential" in text
    assert "no definition of goodness, moral weight, moral status or" in text


def test_every_l3_obligation_appears_unresolved():
    titles = [title for title, _, _ in OPEN_OBLIGATIONS]
    for expected in (
        "L3 seam: that an entity is situated in a medium at all",
        "L3 GC-6 consciousness is prior to time",
        "L3 GC-7 what 'enough' means in willfield modelling",
        "L3 GC-8 a convergence criterion for will states",
    ):
        assert expected in titles
    for title, status, _ in OPEN_OBLIGATIONS:
        if title.startswith("L3"):
            assert status in {"OPEN", "NOT_ESTABLISHED"}, title


def test_the_new_layer_did_not_shorten_the_obligation_list():
    """A layer that added a seam must not leave the ledger the same length.

    L3 closes nothing below it and adds four assumed maps -- three of them
    seams, `kind-of` being the exception -- and fourteen opaque predicates, so
    the list has to grow. This is the guard against a later edit
    quietly retiring an entry that nothing discharged.

    IT GREW AGAIN WITH THE SECOND DECLARATION, by two seams and one analysis debt.
    The time clause also moved from an unstateable gap to a declared axiom, which
    is a larger commitment and stays on the ledger rather than leaving it.

    AND AGAIN WITH L4, by five. L4 closed no opaque predicate below it, added a
    fifth seam (space-of), and made L3's GC-7 debt larger rather than carrying
    it unchanged -- so the ledger had to grow by more than the seam alone.

    AND BY ONE MORE WITH L4'S SECTION V, on 2026-09-22. The singularity names a
    route to standing and opens none, and what confers standing is GC-13.

    AND BY TWO WITH L0'S OPERATIONS AND VALUES, on 2026-09-23: which reading of
    the fifth axiom was taken, and immanence in operations and values, which the
    typing makes unstatable. Neither was discharged by being recorded.
    """
    assert len(OPEN_OBLIGATIONS) == 26
    assert sum(1 for title, _, _ in OPEN_OBLIGATIONS if title.startswith("L0")) == 2
    assert sum(1 for title, _, _ in OPEN_OBLIGATIONS if title.startswith("L3")) == 7
    assert sum(1 for title, _, _ in OPEN_OBLIGATIONS if title.startswith("L4")) == 6


def test_the_report_publishes_reflection_as_two_independent_registers():
    """The declaration's "both" must survive into the report as a disjunction.

    A reader who runs only the report has to be able to see three things: that
    each register is available, that neither entails the other, and that both can
    hold at once. All three are in the section or the section is not saying what
    the layer says.
    """
    text = "\n".join(build_report())
    section = text.split("REFLECTION -- TWO REGISTERS", 1)[1].split("LANGUAGE --", 1)[0]
    assert "CONJUNCTION AND THE REFLECTION CLASS IS A DISJUNCTION" in section
    assert "reflecting in thought entails reflecting in language" in section
    assert "reflecting in language entails reflecting in thought" in section
    assert section.count("REFUTED:") == 4
    assert "independence is not exclusivity" in section


def test_the_report_does_not_make_reflection_universal_on_minds():
    """Reflection is a capacity, and the report must not read as though it were
    a property every mind has.

    The same guard `test_the_report_publishes_thinking_as_a_capacity` applies to
    thinking. A report that listed reflectors without listing a non-reflecting
    mind would let a reader infer the universal the layer refutes.
    """
    text = "\n".join(build_report())
    section = text.split("REFLECTION -- TWO REGISTERS", 1)[1].split("LANGUAGE --", 1)[0]
    assert "does not reflect" in section
    assert "every mind reflects" in section
    lowered = section.lower()
    for overclaim in ("all minds reflect", "every mind is reflective", "minds always"):
        assert overclaim not in lowered


def test_the_report_says_where_the_will_touches_this_layer():
    """L3 names no `Will`, and the report must say where the link actually is.

    Answering "how do wills tie into minds" with the willfield NAME rather than
    with the axiom would be the report overstating a connection the layer makes
    in exactly one place.
    """
    text = "\n".join(build_report())
    section = text.split("REFLECTION -- TWO REGISTERS", 1)[1].split("LANGUAGE --", 1)[0]
    assert "ax-bridge-via-willfield" in section
    assert "L3 names no" in section and "will-of" in section
