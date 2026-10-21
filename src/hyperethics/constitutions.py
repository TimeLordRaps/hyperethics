"""Governance systems that obey the rule, systems that break it, and laws to try on them.

Every system here is a finite toy, built to make one thing visible. None is a
model of an actual institution, and the names (legislate, review, Patron) are
labels for roles in a structure, not claims about any government. Throughout,
every party has price 3 and every power stake 1 unless the example is about those
numbers, so that buying one party never pays for itself by accident.

Three systems obey the rule: `two_key`, the smallest, two parties each holding the
other's veto; `ring_of_four`, a ring in which each power is blocked by the next two,
which is exactly tight for a collusion bound of two; and `separated_powers`, four
powers each blocked by the other three.

The rest each break it, and break it in a way chosen to be the only way. The seven
systems in `INDEPENDENCE_SYSTEMS` fail exactly one clause apiece, which is the
evidence that no clause of the rule is redundant. The others show the shapes the
rule is for: a sovereign, a check on paper, a court the executive commands in the
open and in secret, one party behind both holder and checker, an irreversible
power with only an ex-post check, an outsider's seat, a client state, a check that
carries a prize.
"""

from __future__ import annotations

from dataclasses import replace

from .governance import Governance, Party, Power
from .laws import Law

PRICE = 3
STAKE = 1


def _both(*names: str) -> dict:
    return {"reach": names, "inhabited": names}


def _with_power(system: Governance, power: str, **changes) -> Governance:
    return replace(system, powers=tuple(
        replace(w, **changes) if w.name == power else w for w in system.powers
    ))


# ---------------------------------------------------------------------------
# Systems that obey the rule.
# ---------------------------------------------------------------------------


def two_key() -> Governance:
    """Two parties, each holding the veto over the other's power. Gate size two."""
    return Governance(
        "two-key",
        parties=(Party("A", PRICE), Party("B", PRICE)),
        powers=(
            Power("legislate", "A", **_both("A", "B"), vetoes=("judge",), ex_ante=True,
                  stake=STAKE, term=2),
            Power("judge", "B", **_both("A", "B"), vetoes=("legislate",), ex_ante=True,
                  stake=STAKE, term=2),
        ),
        amendment="legislate",
    )


def ring_of_four() -> Governance:
    """Four powers in a ring, each blocked by the next two. Tight for a bound of two."""
    letters = "ABCD"
    return Governance(
        "ring-of-four",
        parties=tuple(Party(n, PRICE) for n in letters),
        powers=tuple(
            Power(f"w{i}", letters[i], **_both(*letters),
                  vetoes=(f"w{(i - 1) % 4}", f"w{(i - 2) % 4}"), ex_ante=True,
                  stake=STAKE, term=2)
            for i in range(4)
        ),
        collusion_bound=2,
        amendment="w0",
    )


def separated_powers() -> Governance:
    """Legislature, executive, judiciary and electorate, each blocked by the other three."""
    roles = (("L", "legislate", 3, 3, 2), ("E", "execute", 3, 3, 2),
             ("J", "review", 4, 1, 5), ("V", "elect", 2, 2, 1))
    everyone = tuple(r[0] for r in roles)
    names = [r[1] for r in roles]
    return Governance(
        "separated-powers",
        parties=tuple(Party(holder, price) for holder, _, price, _, _ in roles),
        powers=tuple(
            Power(power, holder, **_both(*everyone),
                  vetoes=tuple(n for n in names if n != power), ex_ante=True,
                  stake=stake, term=term)
            for holder, power, _, stake, term in roles
        ),
        collusion_bound=2,
        amendment="legislate",
    )


ADMISSIBLE = (two_key, ring_of_four, separated_powers)


# ---------------------------------------------------------------------------
# Systems that break exactly one clause: the independence evidence.
# ---------------------------------------------------------------------------


def exempt_only() -> Governance:
    """`exempt-reach`: the legislator's law reaches B's realm and does not bind the legislator there.

    Exactly as in L0, where a bearer authors a realm that lies in its creative orbit
    and is not one it dwells in. Nothing else is wrong: the gate still has two roots.
    """
    base = two_key()
    return replace(_with_power(base, "legislate", inhabited=("A",)), name="exempt-only")


def single_key() -> Governance:
    """`collusion-capturable`: the judge no longer blocks the legislature. Gate size one."""
    return replace(_with_power(two_key(), "judge", vetoes=()), name="single-key")


def unbounded_term() -> Governance:
    """`unbounded-term`: the legislator never has to hand the power on."""
    return replace(_with_power(two_key(), "legislate", term=None), name="unbounded-term")


def suzerain() -> Governance:
    """`externally-held`: the judge's seat is held from outside the system."""
    base = two_key()
    return replace(base, name="suzerain",
                   parties=(base.party("A"), Party("B", price=0, member=False)))


def no_amendment() -> Governance:
    """`unowned-amendment`: nothing is declared to change the rules."""
    return replace(two_key(), name="no-amendment", amendment=None)


def hidden_only() -> Governance:
    """`undeclared-control`: a command exists that the system does not admit to.

    C commands D and neither sits in any gate, so no gate gets smaller. The only
    thing wrong is that the system does not say.
    """
    base = two_key()
    return replace(
        base, name="hidden-only",
        parties=base.parties + (Party("C", PRICE), Party("D", PRICE)),
        controls=frozenset({("C", "D")}), declared=frozenset(),
    )


def self_funding() -> Governance:
    """`self-funding-capture`: no power pays for itself, but buying all three does.

    Each of w1 and w2 costs 2 to take (its holder and the shared checker) and
    yields 1.8. Taking both costs 3, because the checker is bought once, and yields
    3.6. A rule that tested powers one at a time would pass this system
    (`nd-pairwise-profit-free-implies-bundle-profit-free`).
    """
    return Governance(
        "self-funding",
        parties=(Party("A", 1), Party("B", 1), Party("C", 1)),
        powers=(
            Power("w1", "A", vetoes=("cv",), ex_ante=True, stake=1.8, term=2),
            Power("w2", "B", vetoes=("cv",), ex_ante=True, stake=1.8, term=2),
            Power("cv", "C", vetoes=("w1", "w2"), ex_ante=True, stake=0, term=2),
        ),
        amendment="w1",
    )


INDEPENDENCE_SYSTEMS = {
    "exempt-reach": exempt_only,
    "collusion-capturable": single_key,
    "unbounded-term": unbounded_term,
    "externally-held": suzerain,
    "unowned-amendment": no_amendment,
    "undeclared-control": hidden_only,
    "self-funding-capture": self_funding,
}


# ---------------------------------------------------------------------------
# Systems that break the rule in the shapes it is for.
# ---------------------------------------------------------------------------


def sovereign() -> Governance:
    """One power, one holder, nothing to stop it, a reach the holder is not in."""
    return Governance(
        "sovereign",
        parties=(Party("King", price=10), Party("Subject", price=1)),
        powers=(Power("decree", "King", reach=("King", "Subject"), inhabited=("King",),
                      stake=5),),
        amendment="decree",
    )


def self_judging_court() -> Governance:
    """A check on paper: the court blocks the executive, and blocks itself."""
    everyone = ("Exec", "Court")
    return Governance(
        "self-judging-court",
        parties=(Party("Exec", PRICE), Party("Court", PRICE)),
        powers=(
            Power("govern", "Exec", **_both(*everyone), ex_ante=True, stake=STAKE, term=2),
            Power("rule", "Court", **_both(*everyone), vetoes=("govern", "rule"),
                  ex_ante=True, stake=STAKE, term=2),
        ),
        amendment="govern",
    )


def hollow_court() -> Governance:
    """The executive appoints the court that is meant to block it, in the open."""
    everyone = ("Exec", "Court")
    return Governance(
        "hollow-court",
        parties=(Party("Exec", PRICE), Party("Court", PRICE)),
        powers=(
            Power("govern", "Exec", **_both(*everyone), vetoes=("review",), ex_ante=True,
                  stake=STAKE, term=2),
            Power("review", "Court", **_both(*everyone), vetoes=("govern",), ex_ante=True,
                  stake=STAKE, term=2),
        ),
        controls=frozenset({("Exec", "Court")}),
        amendment="govern",
    )


def shadow_court() -> Governance:
    """The same appointment, in secret. Its declarations describe `two_key`'s shape."""
    return replace(hollow_court(), name="shadow-court", declared=frozenset())


def common_principal() -> Governance:
    """A and B check each other, and the same Boss commands both."""
    base = two_key()
    return replace(
        base, name="common-principal",
        parties=base.parties + (Party("Boss", PRICE),),
        controls=frozenset({("Boss", "A"), ("Boss", "B")}),
    )


def irreversible_unchecked() -> Governance:
    """The legislator's act cannot be undone and the judge's block comes after it."""
    base = two_key()
    return replace(
        _with_power(_with_power(base, "legislate", irreversible=True), "judge", ex_ante=False),
        name="irreversible-unchecked",
    )


def client_state() -> Governance:
    """An outsider commands both holders, openly."""
    base = two_key()
    return replace(
        base, name="client-state",
        parties=base.parties + (Party("Patron", price=0, member=False),),
        controls=frozenset({("Patron", "A"), ("Patron", "B")}),
    )


def captured_state() -> Governance:
    """The same, in secret: the declarations show a system with no patron."""
    return replace(client_state(), name="captured-state", declared=frozenset())


def lured_by_a_prize() -> Governance:
    """A check that carries a prize: C can block the legislature, and holds a stake of 100.

    `nd-checks-never-hurt` refuted: the buyer's price rises from 6 to 9 and the funded
    attacker's falls from 6 to 3, because taking the check pays for the rest. A check is a
    power, and an unchecked check is itself corrupting.
    """
    base = two_key()
    return replace(
        base, name="lured-by-a-prize",
        parties=base.parties + (Party("C", PRICE),),
        powers=base.powers + (
            Power("prize", "C", **_both("C"), vetoes=("legislate",), ex_ante=True,
                  stake=100, term=2),
        ),
    )


INADMISSIBLE = (
    sovereign, self_judging_court, hollow_court, shadow_court, common_principal,
    irreversible_unchecked, single_key, unbounded_term, suzerain, no_amendment,
    exempt_only, hidden_only, self_funding, client_state, captured_state,
    lured_by_a_prize,
)

CANONICAL = ADMISSIBLE + INADMISSIBLE


# ---------------------------------------------------------------------------
# Laws to try on them.
# ---------------------------------------------------------------------------


def emergency_powers_law() -> Law:
    """Create an irreversible power with no check, reaching someone it does not bind."""
    return Law("emergency powers", set_powers=(
        Power("emergency", "A", reach=("A", "B"), inhabited=("A",), irreversible=True),
    ))


def immunity_law() -> Law:
    """Let the legislator's law reach the legislator and not bind it: the law applies to A, A is exempt."""
    return Law("immunity", set_powers=(
        Power("legislate", "A", reach=("A", "B"), inhabited=("B",), vetoes=("judge",),
              ex_ante=True, stake=STAKE, term=2),
    ))


def appointment_law() -> Law:
    """Let A appoint B, openly."""
    return Law("appointment", add_controls=frozenset({("A", "B")}))


def strip_the_check_law() -> Law:
    """The judge stops being able to block the legislature."""
    return Law("strip the check", set_powers=(
        Power("judge", "B", **_both("A", "B"), stake=STAKE, term=2),
    ))


def repeal_the_amendment_law() -> Law:
    """Repeal the power that changes the rules."""
    return Law("repeal the amendment power", repeal_powers=("legislate",))


def term_limit_law() -> Law:
    """Give the legislator a term. Meant for `unbounded_term`."""
    return Law("term limit", set_powers=(
        Power("legislate", "A", **_both("A", "B"), vetoes=("judge",), ex_ante=True,
              stake=STAKE, term=2),
    ))


def independent_court_law() -> Law:
    """End the executive's command over the court. Meant for `hollow_court`."""
    return Law("independent court", remove_controls=frozenset({("Exec", "Court")}))


def disclosure_law() -> Law:
    """Admit the executive's command over the court. Meant for `shadow_court`.

    Refused: `nd-disclosure-cures`. The secret goes and the hollow check stays.
    """
    return Law("disclosure", declare_controls=frozenset({("Exec", "Court")}))


def audit_branch_law() -> Law:
    """Add a third party and a power that blocks both others and is blocked by both."""
    return Law(
        "audit branch",
        add_parties=(Party("C", PRICE),),
        set_powers=(
            Power("legislate", "A", **_both("A", "B", "C"), vetoes=("judge", "audit"),
                  ex_ante=True, stake=STAKE, term=2),
            Power("judge", "B", **_both("A", "B", "C"), vetoes=("legislate", "audit"),
                  ex_ante=True, stake=STAKE, term=2),
            Power("audit", "C", **_both("A", "B", "C"), vetoes=("legislate", "judge"),
                  ex_ante=True, stake=STAKE, term=2),
        ),
    )
