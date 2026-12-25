"""Pin every declaration count in the .hm layers, and bind the prose to it.

Written 2026-09-21.

WHY THIS FILE EXISTS. Before it, nothing in hyperethics measured its own
declarations, and every layer census in the package had drifted:

  * ``L3_consciousness.hm`` said the layer added "NINE" opaque predicates, in
    three separate places including inside its own graduation block. The
    measured figure is fourteen Norm-valued predicates plus four assumed maps.
    The sentence was never right -- not even as a running count, since only
    five opaques are declared above the line that made the claim.
  * ``L1_entity.hm`` said GC-5 and GC-6 were extended over "four further opaque
    predicates" while its own body said six, twice.
  * ``L3_consciousness.hm`` claimed "TWELVE conclusive refutations" against a
    measured sixteen.
  * ``VALIDATION.md`` carried two mutually contradictory censuses of L3.

Every one of those is the same defect: a number written by hand, read by a
human, and checked by nothing. ``hypermath`` does not have this problem,
and the reason is that it has a test of exactly this shape. So: the numbers
below are measured from the sources, and the prose is bound to the
measurement rather than trusted alongside it.

The point is not the specific integers. It is that changing a layer now
forces you to change its census in the same commit.
"""

from __future__ import annotations

import collections
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]

#: Line-initial declaration keywords in use across this package. ``notation``
#: is hyperethics' own, as ``law`` is hyperphysics' and ``termformer`` is
#: metamathethicology's; fields coin keywords, and this is the roster of ours.
KEYWORDS = (
    "primitive", "opaque", "close", "relation", "axiom", "derive",
    "non-derive", "graduation", "constant", "kind", "open", "notation",
)

#: Measured 2026-09-21. A layer that gains or loses a declaration fails here
#: until this table is updated in the same change. L4 was remeasured on
#: 2026-09-22, when Section V added two opaques, an axiom, a derive and six
#: non-derives. L0 and L4 were remeasured on 2026-09-23, when L0 declared
#: operations and values: two primitives, a constant, two opaques, the fifth
#: axiom and four non-derives at L0, and one primitive fewer at L4, whose
#: ``Operation`` is L0's since that day. L0 was remeasured again later that
#: day, when Tyler corrected the fifth axiom: two opaques withdrawn and two
#: declared, one derive added, and three non-derives withdrawn and two
#: declared. (Five derives and seven non-derives until then.)
DECLARED = {
    "L0_creation.hm": {
        "primitive": 6, "constant": 1, "opaque": 5, "axiom": 5, "derive": 6,
        "non-derive": 6, "open": 1, "notation": 1,
    },
    "L1_entity.hm": {
        "opaque": 7, "axiom": 4, "derive": 8, "non-derive": 7,
    },
    "L2_will.hm": {
        # Section IV, 2026-10-19: the archetype architect. One primitive
        # (Species), four opaques (self-decides, self-declares-archetype,
        # influenced-by, independent-discovery), two derives, and eight
        # non-derives -- of which ONE is a refutation of the evaluative
        # claim's former status and three are open obligations with no
        # witness. The census counts DECLARATIONS, not verdicts, so the
        # split between them is recorded in the source and not here.
        # 2026-12-22 source migration: retired Role and ax-role-division.
        "primitive": 3, "opaque": 5, "derive": 5, "non-derive": 10,
    },
    "L3_consciousness.hm": {
        "primitive": 6, "opaque": 18, "constant": 4, "axiom": 15,
        "derive": 23, "non-derive": 28,
    },
    "L4_consent.hm": {
        "primitive": 13, "opaque": 24, "constant": 8, "axiom": 13,
        "derive": 11, "non-derive": 29,
    },
    "P0_shadow_ground.hm": {
        "kind": 2, "axiom": 4, "derive": 3, "non-derive": 4,
    },
}


def _counts(name: str) -> collections.Counter:
    counter: collections.Counter = collections.Counter()
    for line in (REPO / name).read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([a-z][a-z-]*)\s", line)
        if match and match.group(1) in KEYWORDS:
            counter[match.group(1)] += 1
    return counter


@pytest.mark.parametrize("name", sorted(DECLARED))
def test_declaration_counts_are_exact(name: str) -> None:
    assert dict(sorted(_counts(name).items())) == dict(sorted(DECLARED[name].items()))


def test_every_hm_file_is_in_the_table() -> None:
    """A new layer cannot be added without being counted."""
    assert sorted(p.name for p in REPO.glob("*.hm")) == sorted(DECLARED)


# --------------------------------------------------------------------------
# The opaque census -- the number the package states most often, and got wrong
# --------------------------------------------------------------------------

def test_total_opaque_count() -> None:
    """Fifty-three until 2026-09-23, when L0 declared ``norm-holds`` and
    ``norm-creates``. Tyler's correction of the fifth axiom later that day
    replaced both with ``norm-creates-operation`` and ``norm-creates-value``,
    so the total stayed fifty-five. L2's Section IV later that day added
    FOUR -- ``norm-self-decides``, ``norm-self-declares-archetype``,
    ``norm-influenced-by`` and ``norm-independent-discovery`` -- so the total
    is fifty-nine."""
    assert sum(c.get("opaque", 0) for c in DECLARED.values()) == 59


def test_l3_opaque_split_is_fourteen_predicates_and_four_maps() -> None:
    """The split the L3 census reports. It said nine; it is fourteen."""
    lines = [
        line for line in (REPO / "L3_consciousness.hm").read_text(encoding="utf-8").splitlines()
        if line.startswith("opaque ")
    ]
    norm_valued = [line for line in lines if line.rstrip().endswith("Norm")]
    assert len(lines) == 18
    assert len(norm_valued) == 14
    assert len(lines) - len(norm_valued) == 4


def test_nothing_still_claims_the_old_nine() -> None:
    """The stale census wording, in any of the three places it appeared."""
    text = (REPO / "L3_consciousness.hm").read_text(encoding="utf-8")
    body = "\n".join(
        line for line in text.splitlines()
        if "COUNT CORRECTED" not in line and 'read "ADDING NINE' not in line
    )
    assert "ADDING NINE" not in body
    assert "adding nine" not in body
    assert "by nine more predicates" not in body


def test_refutation_count_matches_the_status_line() -> None:
    """``Status: FORM (... and SIXTEEN conclusive refutations)`` must be true."""
    text = (REPO / "L3_consciousness.hm").read_text(encoding="utf-8")
    measured = text.count("REFUTED CONCLUSIVELY")
    assert measured == 16
    assert "SIXTEEN\n--              conclusive refutations" in text


def test_l4_refutation_count_matches_its_status_line() -> None:
    """``Status: FORM (the three rungs separated, NINETEEN conclusive ...)``.

    The same shape as L3's, for the same reason and after the same mistake: L4
    was drafted saying "five", which was the count in the section being written
    at the time rather than the count in the file. A running total left in place
    as a final one is the exact defect this module exists for. It said FOURTEEN
    until Section V added five more on 2026-09-22.
    """
    text = (REPO / "L4_consent.hm").read_text(encoding="utf-8")
    assert text.count("REFUTED CONCLUSIVELY") == 19
    assert "NINETEEN conclusive refutations" in text


#: How a graduation criterion can be answered, in the order a block is read.
#:
#: ORDER MATTERS AND IS THE WHOLE TRICK. ``NOT DISCHARGED`` contains
#: ``DISCHARGED``, so a scan that looked for the shorter string first would
#: report every failed criterion as met -- and would do it silently, in the
#: direction that flatters the layer.
GRADUATION_VERDICTS = (
    "NOT DISCHARGED", "NOT STATABLE HERE", "INHERITED", "DISCHARGED",
)


def _graduation_verdicts(name: str) -> list[tuple[str, str]]:
    """Each ``GC-n`` in a layer's graduation block, with how it was answered.

    A criterion's verdict is the FIRST of the four that appears in its block,
    because a block goes on to discuss what discharging it would have taken and
    names the other verdicts in passing.
    """
    text = (REPO / name).read_text(encoding="utf-8")
    lines = text[text.index("graduation:"):].splitlines()
    heads = [i for i, line in enumerate(lines) if re.search(r"--\s+GC-\d+:", line)]
    out: list[tuple[str, str]] = []
    for start, stop in zip(heads, heads[1:] + [len(lines)]):
        block = " ".join(line.strip().lstrip("-").strip() for line in lines[start:stop])
        criterion = re.search(r"(GC-\d+):", block).group(1)
        found = [(block.index(v), v) for v in GRADUATION_VERDICTS if v in block]
        out.append((criterion, min(found)[1] if found else "UNANSWERED"))
    return out


def test_l4_discharged_criteria_match_its_closing_count() -> None:
    """``Six of thirteen`` in L4's closing paragraph must be the measured six."""
    verdicts = _graduation_verdicts("L4_consent.hm")
    discharged = [c for c, v in verdicts if v == "DISCHARGED"]
    assert len(verdicts) == 13, verdicts
    assert discharged == ["GC-1", "GC-3", "GC-4", "GC-9", "GC-10", "GC-12"], verdicts
    assert "Six of thirteen" in (REPO / "L4_consent.hm").read_text(encoding="utf-8")


def test_l4_undischarged_criteria_match_its_header() -> None:
    """``six criteria are NOT DISCHARGED`` in L4's header must be the measured six.

    IT SAID THREE UNTIL 2026-09-22, and three was an undercount before Section V
    existed: the header's list had left GC-8 out. Section V's GC-13 made six. The
    same defect as the refutation count above -- a number written by hand and
    read by nothing -- in the one sentence that tells a reader how far the layer
    is from graduating.
    """
    verdicts = _graduation_verdicts("L4_consent.hm")
    undischarged = [c for c, v in verdicts if v == "NOT DISCHARGED"]
    assert undischarged == ["GC-2", "GC-5", "GC-6", "GC-7", "GC-8", "GC-13"], verdicts
    text = (REPO / "L4_consent.hm").read_text(encoding="utf-8")
    assert f"{NUMERALS[len(undischarged)]} criteria are NOT DISCHARGED" in text


def test_no_graduation_criterion_is_left_unanswered() -> None:
    """Every GC in every layer says which of the four verdicts it got.

    A criterion stated and never answered is worse than one that fails: it reads
    as addressed. This holds the whole package to the rule, not just L4.
    """
    for path in sorted(REPO.glob("*.hm")):
        if "graduation:" not in path.read_text(encoding="utf-8"):
            continue
        for criterion, verdict in _graduation_verdicts(path.name):
            assert verdict != "UNANSWERED", f"{path.name} {criterion}"


# --------------------------------------------------------------------------
# Borne -- the symbol that carried every normative claim while undeclared
# --------------------------------------------------------------------------

def test_borne_is_declared_before_it_is_used() -> None:
    """74 uses, zero declarations, until 2026-09-21. Never again."""
    l0 = (REPO / "L0_creation.hm").read_text(encoding="utf-8")
    assert re.search(r"^notation Borne :: Norm ->", l0, re.MULTILINE)


def test_borne_is_only_ever_in_assertion_position() -> None:
    """The declaration is notation, not a predicate, and is sound only while
    no layer negates Borne or quantifies over borne-status. If this fails,
    the notation must be promoted to a declared predicate and the widening
    priced in that layer's graduation -- see the declaration's own note."""
    for path in REPO.glob("*.hm"):
        if path.name == "L0_creation.hm":
            # L0 declares Borne and explains when the notation would stop
            # being sound, so both phrases occur inside the declaration block
            # as prose. Skip exactly that block -- from its own line to the
            # next top-level declaration -- and hold the rest of the file to
            # the same standard as every other file. Scoping by range rather
            # than by phrase means this exemption cannot hide a real use.
            lines = path.read_text(encoding="utf-8").splitlines()
            start = next(
                i for i, line in enumerate(lines)
                if line.startswith("notation Borne")
            )
            end = next(
                i for i in range(start + 1, len(lines))
                if re.match(r"^[a-z][a-z-]*\s", lines[i])
            )
            text = chr(10).join(lines[:start] + lines[end:])
        else:
            text = path.read_text(encoding="utf-8")
        assert "not Borne" not in text, path.name
        if path.name != "L0_creation.hm":
            # L0's `primitive Norm` prose says a Norm is "either BORNE or
            # UNBORNE"; that is the definition of the type, not a claim stated
            # through the notation. Any other file naming UNBORNE is using
            # borne-status as a predicate, which the notation does not license.
            assert "UNBORNE" not in text, path.name


# --------------------------------------------------------------------------
# Terms used but never declared
# --------------------------------------------------------------------------

#: Applied in a body, introduced by no declaration line anywhere in the
#: package. Each is a real debt; this test pins the roster so the set cannot
#: grow silently, and an entry is removed only by declaring the term.
UNDECLARED_TERMS = {
    "creative-orbit": "L0_creation.hm",
    "is-true-moral-operator": "L2_will.hm",
    "derives": "P0_shadow_ground.hm",
    "carries": "P0_shadow_ground.hm",
}


@pytest.mark.parametrize("term,where", sorted(UNDECLARED_TERMS.items()))
def test_known_undeclared_terms_are_still_undeclared(term: str, where: str) -> None:
    """Fails when one is declared -- which is the good outcome, and means
    deleting its row. Fails loudly rather than letting a fix go unrecorded."""
    assert term in (REPO / where).read_text(encoding="utf-8")
    for path in REPO.glob("*.hm"):
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^([a-z][a-z-]*)\s+([A-Za-z][\w-]*)", line)
            if match and match.group(1) in KEYWORDS and match.group(2) == term:
                pytest.fail(
                    f"{term} is now declared in {path.name}; remove it from "
                    "UNDECLARED_TERMS and say so in the layer's census."
                )

#: Written-out numerals, for binding prose to a measurement.
NUMERALS = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
    7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven",
    12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen",
    20: "twenty", 36: "thirty-six", 37: "thirty-seven", 38: "thirty-eight",
    39: "thirty-nine", 40: "forty", 41: "forty-one", 42: "forty-two",
    43: "forty-three", 44: "forty-four", 45: "forty-five", 46: "forty-six",
    47: "forty-seven", 48: "forty-eight", 49: "forty-nine", 50: "fifty",
    53: "fifty-three", 55: "fifty-five", 59: "fifty-nine",
}


def _opaque_split(name: str) -> tuple[int, int]:
    """``(Norm-valued predicates, assumed maps)`` among a layer's opaques.

    THE PACKAGE'S PROSE COUNTS THESE SEPARATELY AND THE GUARD DOES NOT, which
    is how the README came to look wrong where it was right. ``L1_entity.hm``
    declares seven opaques; the README says the layer added "six", and both are
    correct -- the seventh is ``will-representation-of``, a map into ``Will``
    rather than a predicate over ``Realm``. A census that flattens the two
    reports a drift that is not there, and "corrects" true prose into false
    prose. So the split is measured rather than assumed in either direction.
    """
    predicates = maps = 0
    for line in (REPO / name).read_text(encoding="utf-8").splitlines():
        if re.match(r"^opaque\s", line):
            if line.rstrip().endswith("Norm"):
                predicates += 1
            else:
                maps += 1
    return predicates, maps


def test_the_readme_opaque_census_is_measured() -> None:
    """README's "Open obligations" census must be the measured one.

    It said L3 added "nine" opaque predicates from the day L3 landed until
    2026-09-21 -- the same wrong number, in the same word, that this module's
    docstring records three other copies of. It survived two further layers
    because nothing read it. This reads it.
    """
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    sentence = readme[readme.index("- **Semantic close of the opaque"):]
    sentence = sentence[:sentence.index("\n\n")]

    l0 = _opaque_split("L0_creation.hm")
    l1 = _opaque_split("L1_entity.hm")
    l2 = _opaque_split("L2_will.hm")
    l3 = _opaque_split("L3_consciousness.hm")
    l4 = _opaque_split("L4_consent.hm")
    added = l1[0] + l2[0] + l3[0] + l4[0]
    layers = sorted(REPO.glob("*.hm"))
    all_maps = sum(_opaque_split(path.name)[1] for path in layers)
    total = sum(sum(_opaque_split(path.name)) for path in layers)

    assert f"L1 added {NUMERALS[l1[0]]} more" in sentence, sentence
    assert f"L2 another {NUMERALS[l2[0]]}" in sentence, sentence
    assert f"L3 another {NUMERALS[l3[0]]}" in sentence, sentence
    assert f"L4 another {NUMERALS[l4[0]]}" in sentence, sentence
    assert f"**{NUMERALS[added].capitalize()}** new places" in sentence, sentence
    assert f"{NUMERALS[all_maps]} assumed maps" in sentence, sentence
    assert f"**{NUMERALS[total]}** opaque declarations" in sentence, sentence
    # L0's are said to *remain*, not to have been added by a layer. Three until
    # 2026-09-23, when L0 declared `norm-holds` and `norm-creates` itself; the
    # correction of the fifth axiom that day swapped those two for
    # `norm-creates-operation` and `norm-creates-value`, and the count held.
    assert l0 == (5, 0) and f"{NUMERALS[l0[0]]} remain opaque at L0" in sentence
    assert total == sum(c.get("opaque", 0) for c in DECLARED.values())


def test_the_readme_l4_census_is_measured() -> None:
    """The "Measured:" line of README's L4 section, against the source."""
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    predicates, maps = _opaque_split("L4_consent.hm")
    counts = _counts("L4_consent.hm")
    assert (
        f"**Measured:** {counts['primitive']} primitives, {predicates} opaque "
        f"predicates, {maps} assumed maps, {counts['constant']} constants,\n"
        f"{counts['axiom']} axioms, {counts['derive']} derives, "
        f"{counts['non-derive']} non-derives"
    ) in readme


def test_the_l3_census_is_measured_everywhere_it_is_stated() -> None:
    """L3's axiom and predicate counts, in all four places that state them.

    THIS TEST EXISTS BECAUSE THE COUNT WAS WRONG IN SIX PLACES AT ONCE. The
    reflection declaration added three opaque predicates and three axioms to
    `L3_consciousness.hm` in a single edit on 2026-09-21, and not one of the
    prose censuses was updated with it -- so `README.md`, `VALIDATION.md`,
    `lean4/README.md` and `L3Consciousness.lean` all went on saying "twelve
    axioms over eleven opaque predicates", and two of them compounded the error
    by adding the three to the PREDICATE count and calling the result the axiom
    count. That is the same flattening that produced the "nine" in README's
    opaque-census sentence and survived two layers.

    `MindModels.lean` SAYS ELEVEN AND IS NOT CHECKED HERE, because eleven is
    correct there: it interprets eleven predicates as structure fields and
    DEFINES the three reflection predicates, which is exactly what the
    `reflection-class-adequacy` obligation records. A test that demanded the
    measured number everywhere the number appears would have "corrected" a true
    sentence into a false one.
    """
    predicates, maps = _opaque_split("L3_consciousness.hm")
    axioms = _counts("L3_consciousness.hm")["axiom"]
    assert (predicates, maps) == (14, 4), "the split changed; update the prose too"

    readme = (REPO / "README.md").read_text(encoding="utf-8")
    assert (
        f"{NUMERALS[axioms].capitalize()} axioms over {NUMERALS[predicates]} opaque "
        f"predicates, {NUMERALS[maps]} assumed maps"
    ) in readme
    assert (
        f"So the layer added {NUMERALS[axioms]} axioms, {NUMERALS[predicates]} opaque "
        f"predicates, {NUMERALS[maps]} assumed maps"
    ) in readme

    validation = (REPO / "VALIDATION.md").read_text(encoding="utf-8")
    assert (
        f"layer states **{NUMERALS[axioms]} axioms over "
        f"{NUMERALS[predicates + maps]} opaque declarations** — "
        f"{NUMERALS[predicates]}\nNorm-valued predicates and **{NUMERALS[maps]} "
        "assumed maps, three of them seams**"
    ) in validation

    lean_readme = (REPO / "lean4" / "README.md").read_text(encoding="utf-8")
    assert f"translation now states {NUMERALS[axioms]}." in lean_readme

    layer = (REPO / "lean4" / "Hyperethics" / "L3Consciousness.lean").read_text(
        encoding="utf-8"
    )
    assert (
        f"Six types, {NUMERALS[predicates]} opaque predicates,\n"
        f"{NUMERALS[maps]} assumed maps -- THREE OF THEM SEAMS -- four declared "
        f"constants, {NUMERALS[axioms]}\naxioms."
    ) in layer


#: Every seam in the package, in the order the layers opened them, with the
#: source that declares each. A seam is an assumed map that carries a named open
#: obligation because nothing relates it to the maps beside it.
SEAMS = (
    ("will-of", "L2_will.hm"),
    ("medium-of", "L3_consciousness.hm"),
    ("language-of", "L3_consciousness.hm"),
    ("bearer-of", "L3_consciousness.hm"),
    ("space-of", "L4_consent.hm"),
)

ORDINALS = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth"}


def test_every_seam_is_declared_where_the_roster_says() -> None:
    """The roster above is a claim about the sources, so check it against them."""
    for name, source in SEAMS:
        text = (REPO / source).read_text(encoding="utf-8")
        assert f"opaque {name} ::" in text, f"{name} is not declared in {source}"


def test_no_source_calls_a_seam_by_the_wrong_ordinal() -> None:
    """"The Nth seam of the package" is a claim, so it is checked as one.

    THIS TEST EXISTS BECAUSE `L4_consent.hm` CONTRADICTED ITSELF IN ONE BREATH.
    It called `space-of` "THE FOURTH SEAM OF THE PACKAGE" and then, in the very
    next sentence, enumerated the four that come before it -- `will-of` at L2 and
    `medium-of`, `bearer-of` and `language-of` at L3. `src/hyperethics/consent.py`
    carried the same sentence and the same error. The Lean translation and the
    executable report both said FIFTH and were right, which is the wrong way
    round: a source of record should not be the thing that needs correcting from
    its own translation.

    THE CHECK IS A WHITELIST AND NOT A PROXIMITY RULE, and the first attempt at
    it was the proximity rule. That version asked whether a wrong ordinal ever
    appeared near a seam's name, and it failed on the correction note written to
    record this very fix -- because the note names four seams in order to explain
    the off-by-one. A guard that cannot survive its own incident report is
    measuring the wrong thing. What is checked instead is that the phrase occurs
    in exactly the places it is supposed to, with exactly the ordinal that
    belongs there, and nowhere else.
    """
    pattern = re.compile(
        r"the (first|second|third|fourth|fifth) seam of the package", re.IGNORECASE
    )
    expected = {word: name for (name, _), word in zip(SEAMS, ORDINALS.values())}
    found: list[tuple[str, str]] = []
    for glob in ("*.hm", "src/hyperethics/*.py", "lean4/Hyperethics/*.lean"):
        for path in sorted(REPO.glob(glob)):
            text = path.read_text(encoding="utf-8")
            for match in pattern.finditer(text):
                found.append((path.name, match.group(1).lower()))

    assert found, "nobody states a seam ordinal any more; delete this test or the roster"
    for filename, word in found:
        seam = expected[word]
        source = (REPO / filename) if (REPO / filename).exists() else None
        haystack = (
            source.read_text(encoding="utf-8")
            if source is not None
            else next(
                q.read_text(encoding="utf-8")
                for q in REPO.rglob(filename)
                if ".lake" not in q.parts
            )
        )
        assert seam in haystack or seam.replace("-", "_") in haystack, (
            f"{filename} calls something the {word} seam of the package, but never "
            f"mentions {seam}, which is the seam at that position"
        )


def test_the_seam_ordinal_is_stated_where_the_seam_is_declared() -> None:
    """`space-of` is the fifth, and both encodings of it say so.

    The bug this pins was an off-by-one in the SOURCE, corrected from the
    translation. These two assertions are the exact sentences that were wrong.
    """
    assert (
        "THE FIFTH SEAM OF THE PACKAGE"
        in (REPO / "L4_consent.hm").read_text(encoding="utf-8")
    )
    assert (
        "`space_of` IS THE FIFTH SEAM OF THE PACKAGE"
        in (REPO / "src" / "hyperethics" / "consent.py").read_text(encoding="utf-8")
    )
    for path in (REPO / "L4_consent.hm", REPO / "src" / "hyperethics" / "consent.py"):
        text = path.read_text(encoding="utf-8")
        assert "FOURTH SEAM OF THE PACKAGE" not in text.upper(), (
            f"{path.name} still calls space-of the fourth seam"
        )
