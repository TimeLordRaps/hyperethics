"""The executable L0 + L1 + L2 status report.

The report states what was checked, what was refuted, and what remains open. It
never reports an open obligation as satisfied, and it never upgrades
HOLDS_IN_MODEL into validity. A reader who only runs this and reads nothing else
should still come away with an accurate picture of what is and is not established.
"""

from __future__ import annotations

import math
from dataclasses import replace
from functools import lru_cache

from .bridge import governance_of, two_realm_census
from .capture import Attacker, sustained_cost, topple_outlay, unbreakable
from .constitutions import (
    ADMISSIBLE,
    CANONICAL,
    INDEPENDENCE_SYSTEMS,
    captured_state,
    client_state,
    exempt_only,
    hidden_only,
    lured_by_a_prize,
    no_amendment,
    self_funding,
    shadow_court,
    single_key,
    sovereign,
    suzerain,
    two_key,
    unbounded_term,
)
from .corruption import (
    L2_DERIVES,
    check_cycle,
    clauses_failed,
    declared_implies_actual,
    is_formal_governance,
    open_routes,
    refuted_by_system,
    sovereign_powers,
)
from .governance import observed
from .ground import (
    AXIOM_NAMES,
    Status,
    check_axioms,
    check_derives,
    failed_axioms,
    is_model,
    other_is_nonidentity,
    refuted_by,
    transitive_exposure,
    universal_immanence,
)
from .models import (
    INDEPENDENCE_MODELS,
    MODELS,
    orbit_model,
    separating_model,
)
from .norms import all_standings
from .will import (
    ELECTROPHYSICS_LIVES_IN,
    PROFILES,
    Invariance,
    ProgressionKind,
    axes,
    is_true_moral_operator,
    self_representation_does_not_entail_self_sourcing,
    temporal_chain,
)

OPEN_OBLIGATIONS = (
    (
        "GC-5 normative force of norm-inhabits",
        "NOT_ESTABLISHED",
        "That membership-with-exposure carries normative rather than merely "
        "descriptive force is declared, not derived.",
    ),
    (
        "GC-6 Universal Consistency Self-Maintenance Paradox",
        "OPEN",
        "Self-containment is stated using the very relation immanence supplies. "
        "The structural derive does not discharge the paradox and does not "
        "depend on its resolution.",
    ),
    (
        "L1 seam: that an L0 bearer has a will at all",
        "NOT_ESTABLISHED",
        "L0's four axioms mention no will. will-of is an addition to L0, not a "
        "consequence of it, and this layer closed no L0 opaque predicate while "
        "adding this one.",
    ),
    (
        "L1 role assignment",
        "NOT_ESTABLISHED",
        "The retired role division has no correspondence on the active axes. "
        "The order of time positions is not a derivative law.",
    ),
    (
        "L1 semantic close of the opaque predicates",
        "NOT_ESTABLISHED",
        "norm-other, norm-inhabits, and norm-returns remain opaque at L0.",
    ),
    (
        "L2 normative force of the rule",
        "NOT_ESTABLISHED",
        "The rule is adopted, not derived, and inherits GC-5 unchanged. Its reason "
        "is a conditional about the capture model: a structure outside it is cheaper "
        "to take, not certain to be taken. That anyone is required to adopt it is "
        "not derived.",
    ),
    (
        "L2 prices and stakes",
        "NOT_ESTABLISHED",
        "Party.price and Power.stake are attacker-side inputs supplied by whoever "
        "builds a model. Nothing derives them, and the capture model is not shown "
        "to describe any real institution.",
    ),
    (
        "L2 meaning of 'implicit control'",
        "OPEN",
        "Two readings are implemented and both are reported: command running "
        "outward in secret (Route.IMPLICIT), and a structure that pays for its own "
        "capture (self-funding-capture). Which one is meant has not been said.",
    ),
    (
        "L2 shadow control is invisible to the model",
        "NOT_ESTABLISHED",
        "Hidden command is supplied as data. A system can pass on its declarations "
        "and fail in fact, and nothing here detects undeclared command in a real "
        "institution.",
    ),
    (
        "L2 analysis of large systems",
        "NOT_IMPLEMENTED",
        "Exact capture analysis enumerates subsets of parties and refuses more than "
        "14. Larger systems must be grouped into roles first; no approximate "
        "analysis exists.",
    ),
    (
        "L2 kernel-checked theorem",
        "NOT_IMPLEMENTED",
        "No L2 statement has a Lean or Metamath proof. The L2 spec is in the prose "
        "dialect the translator leaves untranslated, so its results are executable "
        "checks and nothing stronger.",
    ),
)


def _line(label: str, value: object) -> str:
    return f"  {label:<44} {value}"


def _will_section() -> list[str]:
    """The L1 will layer: what a will is, and who the moral operator is."""
    out: list[str] = []
    out.append("L1 WILL -- time × relation × invariance, and the moral-operator test")
    out.append("-" * 72)
    out.append(_line("  axes", ", ".join(a.value for a in axes())))
    out.append(_line("  progression", ", ".join(p.value for p in ProgressionKind)))
    out.append(_line("  invariance", ", ".join(i.value for i in Invariance)))
    out.append("  Periodic progression has a natural-number frequency; qualities remain generic.")
    out.append("  No derivative law or old role division follows from the three axes.")
    out.append("")
    ordered = " -> ".join(c.value for c in temporal_chain())
    out.append(f"  temporal chain: {ordered}")
    out.append("  The temporal three are the three derivatives of one accumulating")
    out.append("  quantity, which is why they are ordered and not merely listed. That")
    out.append("  is the layer's one non-stipulated structural claim.")
    out.append("")

    out.append("THE MORAL-OPERATOR DISCRIMINATOR")
    out.append("-" * 72)
    for profile in PROFILES:
        verdict = "true moral operator" if is_true_moral_operator(profile) else "not"
        out.append(_line(
            f"  {profile.entity}",
            f"invariant {profile.invariant_source.value}, "
            f"represents-as-creator {profile.represents_as_creator} -> {verdict}",
        ))
    out.append("")
    witness = self_representation_does_not_entail_self_sourcing()
    out.append(
        "  REFUTED: that self-representation as creator entails a self-sourced "
        f"invariant will -- witness {witness.entity!r}"
    )
    out.append("")
    out.append("  Conclusive for the same reason the L0 refutations are: one")
    out.append("  countermodel settles a universal claim. The discriminator is the")
    out.append("  SOURCE of the invariant will, never a self-ascription.")
    out.append("")

    out.append("WHAT THIS LAYER DOES NOT CONTAIN")
    out.append("-" * 72)
    out.append("  The historical electrical reading -- the correspondence to")
    out.append("  resistance, inductance, voltage and charge, the termformers, constant")
    out.append("  will, and the equations formed from them -- is not here. It is the")
    out.append(f"  combination field {ELECTROPHYSICS_LIVES_IN},")
    out.append("  where a cross-domain rule cannot be built without a named bridge.")
    out.append("")
    out.append("  That field refutes a second tempting claim, which is recorded here")
    out.append("  because it bears on this layer's discriminator: a different invariant")
    out.append("  will does NOT entail a different resonant rate, so no numeric shadow")
    out.append("  of the invariant discriminates. is_true_moral_operator is what")
    out.append("  survives, and it reads the source and nothing else.")
    out.append("")
    return out

HOLD_HORIZON = 10


def _price(system) -> tuple | None:
    """Insider, buyer and funded outlays and the cost of holding the amendment power."""
    if system.amendment is None:
        return None
    outlays = tuple(topple_outlay(system, a).amount for a in Attacker)
    return outlays + (sustained_cost(system, system.amendment, HOLD_HORIZON),)


def _against(base: tuple, got: tuple) -> str:
    words = []
    for label, (was, now) in zip(("insider", "buyer", "funded", "hold"), zip(base, got)):
        if now < was:
            words.append(f"{label} {now:g} (lower)")
        elif now > was:
            words.append(f"{label} {now:g} (higher)")
        else:
            words.append(f"{label} {now:g}")
    return "  ".join(words)


def _price_lines() -> list[str]:
    out = ["WHAT EACH CLAUSE DOES TO THE PRICE -- two-key with one thing changed", "-" * 72]
    out.append(f"  outlay by attacker, then the cost of holding the amendment power for "
               f"{HOLD_HORIZON} periods")
    base = _price(two_key())
    out.append(_line("two-key (the comparison)", _against(base, base)))
    for factory in (exempt_only, single_key, unbounded_term, suzerain, hidden_only):
        system = factory()
        out.append(_line(system.name, _against(base, _price(system))))
    out.append(_line(no_amendment().name, "nothing to take, and nobody owns the rules"))
    lured, funded = lured_by_a_prize(), self_funding()
    out.append(_line(lured.name, _against(base, _price(lured))))
    out.append(_line(funded.name, _against(_price(funded), _price(funded))
                     + "   (the bundle pays; the amendment gate does not)"))
    out.append("")
    out.append("  In these systems a corrupting clause is a standing route and not a fall. A gate")
    out.append("  one party can pass, or a seat held from outside, lowers the price taking costs.")
    out.append("  An exempt reach lowers it only beside a gate one party can pass. An unbounded")
    out.append("  term lowers what keeping a power costs and not what taking it costs. Hidden")
    out.append("  command lowers the price only where it reaches a gate. A check that carries a")
    out.append("  prize raises the buyer's price and lowers the funded attacker's.")
    out.append("")
    return out


def _outlays(system) -> str:
    if system.amendment is None:
        return "no amendment power"
    parts = []
    for attacker in Attacker:
        amount = topple_outlay(system, attacker).amount
        parts.append(f"{attacker.value} {'-' if amount == math.inf else f'{amount:g}'}")
    return "  ".join(parts)


def _joined(items) -> str:
    return ", ".join(items) if items else "none"


@lru_cache(maxsize=1)
def _governance_lines() -> tuple[str, ...]:
    """The L2 section. Built once: every figure in it is computed, none is typed in."""
    out: list[str] = []
    out.append("L2 GOVERNANCE -- the rule that no power may be corrupting")
    out.append("-" * 72)
    out.append("  USER-DECLARED (Tyler Roost, 2026-10-11):")
    out.append('    "Very important no power that is corrupting should be allowable in any')
    out.append('     formal governance system, this rule should allow us to formalize laws')
    out.append('     and things in hyperethics"')
    out.append('    "Otherwise the system is self-toppling either from inside with shadow')
    out.append('     control or from outside with explicit or implicit control"')
    out.append("")
    out.append("  ax-no-corrupting-power   adopted, not derived: no power in a formal")
    out.append("                           governance system is corrupting")
    out.append("  a power                  create, in the political realm; its holder is a bearer")
    out.append("  a corrupting power       one whose holder escapes what it authors: it authors what")
    out.append("                           it does not dwell in (L0's exempt realm), or the gate")
    out.append("                           around it is cheap, or it is kept for good or held from")
    out.append("                           outside")
    out.append("  the rule's status        a membership condition on a finite structure, not a")
    out.append("                           command; it pays for nd-universal-immanence, which L0")
    out.append("                           refuted and said a later layer would have to buy")
    out.append("")

    out.append("THE SEVEN CLAUSES -- each fails in a system where the other six hold")
    out.append("-" * 72)
    for clause, factory in INDEPENDENCE_SYSTEMS.items():
        system = factory()
        failed = clauses_failed(system)
        ok = failed == (clause,)
        out.append(_line(clause, f"fails only here: {system.name}"
                         + ("" if ok else f"  <-- UNEXPECTED: fails {_joined(failed)}")))
    out.append("")

    out.append("SYSTEMS, THE CLAUSES THEY FAIL, AND WHAT IT COSTS TO TAKE THEM")
    out.append("-" * 72)
    out.append("  outlay is the least starting budget that controls the amendment power;")
    out.append("  insider = up to collusion_bound members, buyer = outsiders paying prices,")
    out.append("  funded = outsiders spending what each captured power yields as it comes")
    for factory in CANONICAL:
        system = factory()
        obeys = is_formal_governance(system)
        want = factory in ADMISSIBLE
        verdict = "obeys the rule" if obeys else "fails " + _joined(clauses_failed(system))
        flag = "" if obeys == want else "  <-- UNEXPECTED: wrong side of the rule"
        out.append(_line(system.name, verdict + flag))
        out.append(f"      {_outlays(system)}")
    out.append("")
    out.append("  The rule raises what taking a system costs and does not make the cost")
    out.append("  infinite; every system above, the three that obey it included, has a finite")
    out.append("  price on some route. What it removes is the cheap routes.")
    out.append("")

    out.extend(_price_lines())

    out.append("NO APEX -- checks with nothing sovereign close into a loop")
    out.append("-" * 72)
    for factory in ADMISSIBLE:
        system = factory()
        cycle = check_cycle(system)
        if cycle is None or sovereign_powers(system):
            out.append(_line(system.name, "no loop  <-- UNEXPECTED"))
            continue
        holders = _joined(sorted({system.power(w).holder for w in cycle}))
        out.append(_line(system.name, " -> ".join(cycle + cycle[:1]) + f"   (held by {holders})"))
    king = sovereign()
    out.append(_line(king.name, f"apex: {_joined(sovereign_powers(king))}; no loop of checks"))
    out.append("  L0's creative orbit closes because create is total on a finite carrier; the")
    out.append("  chain of checks closes because 'is checked by' is total once nothing is")
    out.append("  sovereign. A loop always has two holders, since a checker is never the party")
    out.append("  it checks.")
    out.append("")

    out.append("THE THREE WAYS IN -- the declaration's own words, as open routes")
    out.append("-" * 72)
    for system in (shadow_court(), client_state(), captured_state()):
        routes = open_routes(system)
        for route, witness in routes.items():
            out.append(_line(f"{system.name}", f"{route.value}: {_joined(witness)}"))
    shadow = shadow_court()
    out.append("")
    out.append(f"  {shadow.name} passes on its declarations: "
               f"{is_formal_governance(observed(shadow))}; in fact: {is_formal_governance(shadow)}")
    out.append("")

    out.append("THE DERIVES -- each holds in every system above that obeys the rule")
    out.append("-" * 72)
    for derive in L2_DERIVES:
        results = [derive(factory()).status.value for factory in ADMISSIBLE]
        ok = all(r == "HOLDS_IN_MODEL" for r in results)
        out.append(_line(derive.__name__.replace("_", "-"),
                         "HOLDS_IN_MODEL in all " + str(len(results))
                         + ("" if ok else "  <-- UNEXPECTED")))
    out.append("")

    census = two_realm_census()
    out.append("L0 READ THROUGH THE RULE -- exhaustive over two realms, and over nothing larger")
    out.append("-" * 72)
    out.append(f"  {census.models} structures; {census.axiom_models} satisfy the four axioms;")
    out.append(f"  {census.immanent} of those have universal immanence; {census.obeying} obey the rule.")
    for clauses, count in census.by_clauses:
        if clauses:
            out.append(_line(f"  {count} fail", _joined(clauses)))
        else:
            out.append(_line(f"  {count} obey", "all seven clauses"))
    out.append("  Obeying the rule gives universal immanence and universal immanence does not")
    out.append("  give the rule.")
    out.append("")
    out.append("  L0's own models of the axioms, read through the bridge with the archetype")
    out.append("  as the amending power:")
    for factory in MODELS:
        model = factory()
        failed = clauses_failed(governance_of(model, amendment=model.archetype))
        out.append(_line(f"  {model.name}", "fails " + _joined(failed) if failed
                         else "obeys the rule  <-- UNEXPECTED: L0 presents no such model"))
    out.append("")

    out.append("CONCLUSIVE REFUTATIONS FROM L2 -- one countermodel settles a universal claim")
    out.append("-" * 72)
    smallest = two_key()
    out.append("  " + refuted_by_system(
        "an admissible system cannot be toppled", unbreakable(smallest), smallest))
    shadow_view = replace(observed(shadow), name=f"{shadow.name} (as declared)")
    out.append("  " + refuted_by_system(
        "a system that passes on its declarations passes in fact",
        declared_implies_actual(shadow), shadow_view))
    out.append("")
    out.append("  The first says the rule raises a price and does not make taking a system")
    out.append("  impossible. The second says nobody can read the rule off a system's own")
    out.append("  account of itself: command that is never declared is the shadow route.")
    out.append("")
    return tuple(out)


def _governance_section() -> list[str]:
    return list(_governance_lines())


def build_report() -> list[str]:
    """Produce the report as lines, so tests can assert on it without capture."""
    out: list[str] = []
    out.append("hyperethics L0 creation ground + L1 will + L2 governance")
    out.append("=" * 72)
    out.append("")
    out.append("GROUNDING MORAL OPERATION  immanence: the creator is within what it creates")
    out.append("NUMBER ONE OPERANT         self-consistency: the creator is self-contained")
    out.append("")

    out.append("AXIOMS AND DERIVES, checked against each model of the axioms")
    out.append("-" * 72)
    for factory in MODELS:
        model = factory()
        out.append(f"model {model.name!r} ({len(model.realms)} realms)")
        for verdict in check_axioms(model):
            out.append(_line(verdict.claim, verdict.status.value))
        for verdict in check_derives(model):
            out.append(_line(verdict.claim, verdict.status.value))
        out.append(_line("(L1 question) other-is-nonidentity",
                         other_is_nonidentity(model).status.value))
        out.append("")

    out.append("AXIOM INDEPENDENCE -- each countermodel fails exactly one axiom")
    out.append("-" * 72)
    for name, factory in INDEPENDENCE_MODELS.items():
        model = factory()
        failed = failed_axioms(model)
        ok = failed == (name,)
        out.append(_line(
            f"{model.name}",
            f"fails {', '.join(failed)}"
            + ("" if ok else "  <-- UNEXPECTED: should fail exactly " + name),
        ))
    out.append("")
    out.append("  Each of the four axioms fails in a structure where the other three")
    out.append("  hold. No L0 axiom is a consequence of the others.")
    out.append("")

    out.append("CONCLUSIVE REFUTATIONS -- one countermodel settles a universal claim")
    out.append("-" * 72)
    separating = separating_model()
    out.append("  " + refuted_by(
        "every bearer inhabits what it creates",
        universal_immanence(separating), separating,
    ))
    orbit = orbit_model()
    out.append("  " + refuted_by(
        "exposure reaches to depth three",
        transitive_exposure(orbit, depth=3), orbit,
    ))
    out.append("")

    out.append("BEARER STANDING in the separating model")
    out.append("-" * 72)
    for entry in all_standings(separating):
        out.append("  " + entry.summary())
    out.append("")
    out.append("  'Self-contained' is structural, not evaluative. It says a bearer has")
    out.append("  no exterior vantage over its own creation. It does not say it is good.")
    out.append("")

    out.extend(_will_section())
    out.extend(_governance_section())

    out.append("OPEN OBLIGATIONS -- not discharged by anything above")
    out.append("-" * 72)
    for title, status, note in OPEN_OBLIGATIONS:
        out.append(_line(title, status))
        out.append(f"      {note}")
    out.append("")

    out.append("WHAT THIS REPORT DOES NOT ESTABLISH")
    out.append("-" * 72)
    out.append("  Model checking confirms nothing universally. A claim shown here as")
    out.append("  HOLDS_IN_MODEL was checked against finite structures and is not")
    out.append("  thereby valid. Only the refutations above are conclusive, because a")
    out.append("  single countermodel settles a universal claim and no number of")
    out.append("  confirming models settles one. No proof-assistant theorem, no")
    out.append("  adequacy proof, and no ethical soundness result exists for this layer.")
    return out


def main() -> int:
    """Print the report. Returns nonzero if a structural expectation broke."""
    lines = build_report()
    print("\n".join(lines))
    failures = [line for line in lines if "UNEXPECTED" in line]
    if failures:
        return 1
    for factory in MODELS:
        model = factory()
        if not is_model(model):
            print(f"\nUNEXPECTED: {model.name!r} is not a model of the axioms")
            return 1
    for name, factory in INDEPENDENCE_MODELS.items():
        if failed_axioms(factory()) != (name,):
            return 1
    for factory in MODELS:
        model = factory()
        if any(v.status is not Status.HOLDS_IN_MODEL for v in check_derives(model)):
            print(f"\nUNEXPECTED: a derive failed in {model.name!r}")
            return 1
    assert AXIOM_NAMES  # the report is keyed to the declared axiom order
    return 0
