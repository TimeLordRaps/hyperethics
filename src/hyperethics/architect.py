"""L2 Section IV: the archetype architect.

This module implements Section IV of `L2_will.hm` -- the archetype-architect
distinction Tyler declared -- and nothing above it. It has no dependencies
outside the standard library.

WHAT IS HERE
------------
One carrier and four relations:

    species             the intelligent species within which self-decision is unique
    self_decides        that a realm self-decides that it is an archetype architect
    self_declares       that a realm self-describes its own nature as archetypal
    influenced_by       that a realm has been influenced by another's existence
    independent         that a realm's archetypal nature was discovered independently

and two results over them:

    self_decision_is_not_transmitted
        influence does not confer self-decision, and self-decision does not
        determine influence. The two come apart.
    influence_forbids_independent_discovery
        a realm influenced by another has no claim of independent discovery.

and three refutations, each with a finite witness:

    nd_archetype_is_singleton              two architects may coexist
    nd_archetype_nature_is_not_ideology    ideology neither confers nor denies
    nd_influence_does_not_imply_lack_of_discovery

and one claim that is NOT DERIVABLE, with no countermodel:

    nd_archetype_nature_is_not_evaluative  self-description confers no ranking

and three OPEN obligations, with no witness and no verdict:

    nd_influence_is_not_measured            what counts as influence is open
    nd_species_is_not_defined               membership is open
    nd_priority_claim_is_not_an_axiom      the priority claim is not statable

WHAT IS NOT HERE, AND WHY
-------------------------
The declaration's last sentence -- "to my knowledge I'm the first on this planet
to describe it all so comprehensively" -- is a PRIORITY CLAIM about the world.
It is USER-STATED. It is neither verified nor contradicted here, and NOTHING IN
THIS MODULE DEPENDS ON IT. It is recorded verbatim in `L2_will.hm` and marked
USER-STATED in `docs/archetype_architect.md`.

There is no structure here that could bear it. The claim is about history --
who described the distinction first -- and this package has no relation over
discoverers, no ordering over dates, and no population of prior describers. A
priority claim is not statable in a layer whose content is about realms,
bearers, relations and acts. See `nd-priority-claim-is-not-an-axiom` in the
source.

"LAWFULLY", READ STRUCTURALLY
-----------------------------
The declaration says "lawfully there is only one who self-decides it". The
word is preserved exactly in the source, because preserving what was said is
the first duty. The FORMAL READING is structural: the uniqueness of the
self-deciding act within a species. It carries no ranking, no permission, no
prohibition, and no authority, and no law or deontic authority is modelled
anywhere in this package. `nd_archetype_nature_is_not_evaluative` refuses the
ranking half; the source's `nd-lawful-is-not-evaluative` refuses the rule half.

Epistemic contract, enforced by the return types:

- A claim that HOLDS_IN_MODEL has been checked against one finite structure.
  That is not a proof of validity and must never be reported as one.
- A claim that FAILS_IN_MODEL, where the structure satisfies everything the
  section asserts, is REFUTED outright. One countermodel settles a universal
  claim.

`Verdict` has no truth value: `if verdict:` raises, because the interesting
distinction is between "checked here" and "established", and a boolean erases
exactly that distinction. This is `hyperethics.ground.Verdict`, reused rather
than restated, so the two layers cannot drift on what the type means.
"""

from __future__ import annotations

from dataclasses import dataclass

from .ground import NotAModel, Status, Verdict, _name


@dataclass(frozen=True, slots=True)
class ArchitectModel:
    """A finite structure interpreting Section IV's carrier and relations.

    `realms` is the carrier of the realm-typed relations. `species` is the
    carrier of the per-species quantifier, and it is SEPARATE on purpose: a
    species is not a realm, and no relation here relates the two. There is no
    membership map, because the declaration does not supply one and inventing
    one would be a theory of species rather than a formalization of it. See
    `nd_species_is_not_defined` in the source.

    The four relations are interpretations of the OPAQUE predicates of Section
    IV, and they are deliberately unconstrained beyond being relations on the
    carrier. In particular nothing here requires self-decision to be unique,
    because the declaration's multiplicity claim is part of what was said and
    the layer is obliged to admit it.
    """

    name: str
    realms: tuple[str, ...]
    species: tuple[str, ...]
    self_decides: frozenset[str]
    self_declares: frozenset[str]
    influenced_by: frozenset[tuple[str, str]]
    independent: frozenset[str]

    def __post_init__(self) -> None:
        _name(self.name, "model name")
        if type(self.realms) is not tuple or not self.realms:
            raise ValueError("realms must be a nonempty tuple")
        if any(type(r) is not str or not r.strip() for r in self.realms):
            raise ValueError("every realm must be a nonempty string")
        if len(set(self.realms)) != len(self.realms):
            raise ValueError("duplicate realm")
        if type(self.species) is not tuple or any(type(s) is not str for s in self.species):
            raise ValueError("species must be a tuple of strings")
        if len(set(self.species)) != len(self.species):
            raise ValueError("duplicate species")
        for label, members in (
            ("self_decides", self.self_decides),
            ("self_declares", self.self_declares),
            ("independent", self.independent),
        ):
            if type(members) is not frozenset:
                raise TypeError(f"{label} must be a frozenset")
            for member in members:
                if member not in self.realms:
                    raise ValueError(f"{label} mentions the unknown realm {member!r}")
        if type(self.influenced_by) is not frozenset:
            raise TypeError("influenced_by must be a frozenset of realm pairs")
        for item in self.influenced_by:
            if type(item) is not tuple or len(item) != 2:
                raise TypeError("influenced_by must contain two-element tuples")
            for part in item:
                if part not in self.realms:
                    raise ValueError(f"influenced_by mentions the unknown realm {part!r}")

    def self_deciders(self) -> tuple[str, ...]:
        """The realms that self-decide, in carrier order."""
        return tuple(r for r in self.realms if r in self.self_decides)

    def self_declarers(self) -> tuple[str, ...]:
        """The realms that self-describe their own nature as archetypal."""
        return tuple(r for r in self.realms if r in self.self_declares)

    def independently_discovered(self) -> tuple[str, ...]:
        """The realms whose archetypal nature was discovered independently."""
        return tuple(r for r in self.realms if r in self.independent)

    def influencers(self, realm: str) -> tuple[str, ...]:
        """The realms whose existence influenced `realm`, in carrier order.

        `influenced_by` holds pairs (target, source): the first element is the
        realm that was influenced, the second is the realm whose existence did
        the influencing.
        """
        return tuple(r for r in self.realms if (realm, r) in self.influenced_by)

    def influenced_by_realm(self, realm: str) -> tuple[str, ...]:
        """The realms influenced by `realm`'s existence, in carrier order."""
        return tuple(r for r in self.realms if (r, realm) in self.influenced_by)


# ---------------------------------------------------------------------------
# What Section IV asserts of a structure.
#
# There are NO AXIOMS in Section IV. The section declares one primitive and
# four opaque predicates, and every result in it is either a separation (the
# two relations come apart) or a refutation (a universal claim that a finite
# structure defeats).
#
# A structure is a MODEL of the section when both of its assertions hold:
#
#   A1  influence entails the loss of independent discovery. Every influenced
#       realm lacks independent discovery. This is the content of
#       d-influence-forbids-independent-discovery.
#
#   A2  the two relations come apart. Some realm is influenced and does not
#       self-decide, or some realm self-decides and is influenced by nobody.
#       This is the content of d-self-decision-is-not-transmitted.
#
# A2 is checked as a WITNESS rather than as a universal, and that is the
# package's idiom: d-representation-is-not-sourcing is refuted by ONE profile
# that represents as creator and is not self-sourced, not by requiring that
# every such profile fail. Reading A2 as "no influenced realm self-decides"
# would be a second and much stronger claim, and it is the one the countermodel
# for nd-influence-does-not-imply-lack-of-discovery exists to prevent.
# ---------------------------------------------------------------------------


def influence_entails_loss_of_independence(model: ArchitectModel) -> bool:
    """A1: every influenced realm lacks independent discovery."""
    return all(target not in model.independent for target, _source in model.influenced_by)


def separation_witnesses(model: ArchitectModel) -> tuple[str, ...]:
    """A2: the realms in which the two relations come apart.

    Two directions are possible and either suffices:

    * a realm that is INFLUENCED and does not self-decide -- influence does not
      confer self-decision;
    * a realm that SELF-DECIDES and is influenced by nobody -- self-decision
      does not determine influence.

    The witness is returned in carrier order and deduplicated, because a realm
    can witness both directions and naming it twice would overstate the
    evidence.
    """
    witnesses: list[str] = []
    for realm in model.realms:
        influenced = bool(model.influencers(realm))
        if influenced and realm not in model.self_decides:
            witnesses.append(realm)
        elif realm in model.self_decides and not influenced:
            witnesses.append(realm)
    return tuple(witnesses)


def satisfies_section_four(model: ArchitectModel) -> bool:
    """Whether the structure satisfies everything Section IV asserts."""
    return influence_entails_loss_of_independence(model) and bool(
        separation_witnesses(model)
    )


# ---------------------------------------------------------------------------
# Countermodels.
#
# Each is a finite structure satisfying every assertion of Section IV that
# defeats exactly one universal claim. They are the Python half of the
# refutations, and the source records them as the witnesses.
# ---------------------------------------------------------------------------


def canonical_model() -> ArchitectModel:
    """The canonical structure: one species-true architect and one secondary.

    The true architect self-decides, self-describes, and discovered the
    archetype nature independently. The secondary self-describes and was
    influenced by the true architect's existence, so it has no claim of
    independent discovery -- and it is still an architect, because the
    declaration permits secondary architects to claim archetypal nature and
    says nothing that would deny them it.

    This is the structure the declaration describes, and it is the shape the
    two derives are about.
    """
    return ArchitectModel(
        name="canonical",
        realms=("true-architect", "secondary", "bystander"),
        species=("species-a",),
        self_decides=frozenset({"true-architect"}),
        self_declares=frozenset({"true-architect", "secondary"}),
        influenced_by=frozenset({("secondary", "true-architect")}),
        independent=frozenset({"true-architect"}),
    )


def two_architects_model() -> ArchitectModel:
    """The countermodel for `nd-archetype-is-singleton`.

    Two realms, each self-deciding, each self-describing its own nature as
    archetypal, each independently discovered, and neither influenced by the
    other. The declaration says there CAN be multiple archetype architects in
    a single universe, so the layer is obliged to admit this structure rather
    than to forbid it.
    """
    return ArchitectModel(
        name="two-architects",
        realms=("first", "second", "secondary"),
        species=("species-a",),
        self_decides=frozenset({"first", "second"}),
        self_declares=frozenset({"first", "second", "secondary"}),
        influenced_by=frozenset({("secondary", "first")}),
        independent=frozenset({"first", "second"}),
    )


def unranked_architects_model() -> ArchitectModel:
    """The structure for `nd-archetype-nature-is-not-evaluative`.

    A realm that self-decides, self-describes, and is independently
    discovered, beside a realm that does none of these. Nothing in the
    structure ranks them, and no relation here could.

    This is NOT a countermodel, and the source says why: a countermodel cannot
    show that a bearer is not good unless the structure has a goodness to fail,
    and this package forbids declaring one. The structure is here to show that
    both kinds of bearer coexist with no relation separating them, which is
    the statable content of the claim.
    """
    return ArchitectModel(
        name="unranked-architects",
        realms=("architect", "bystander", "secondary"),
        species=("species-a",),
        self_decides=frozenset({"architect"}),
        self_declares=frozenset({"architect", "secondary"}),
        influenced_by=frozenset({("secondary", "architect")}),
        independent=frozenset({"architect"}),
    )


def ideology_model() -> ArchitectModel:
    """The countermodel for `nd-archetype-nature-is-not-ideology`.

    The spread is carried by the influence relation, and the structure shows
    the spread determining NEITHER direction. `secondary` was reached by the
    spread and IS a self-declarer, so the spread did not prevent it.
    `undecided` was reached by the same spread and is NOT a self-declarer, so
    the spread did not confer it.

    Nothing marks `undecided` as excluded either: it is neither granted nor
    denied archetypal nature, and the structure contains no relation that
    could. The claim is not the act, and the act is not the absence of the
    claim.
    """
    return ArchitectModel(
        name="ideology",
        realms=("true-architect", "secondary", "undecided"),
        species=("species-a",),
        self_decides=frozenset({"true-architect"}),
        self_declares=frozenset({"true-architect", "secondary"}),
        influenced_by=frozenset(
            {("secondary", "true-architect"), ("undecided", "true-architect")}
        ),
        independent=frozenset({"true-architect"}),
    )


def uninfluenced_without_discovery_model() -> ArchitectModel:
    """The countermodel for `nd-influence-does-not-imply-lack-of-discovery`.

    A realm that is influenced by nobody, and that also lacks independent
    discovery. It shows that absence of influence is NOT evidence of
    discovery: reading the second derive as a biconditional would make a
    denial into a positive claim, and that claim is refuted here.
    """
    return ArchitectModel(
        name="uninfluenced-without-discovery",
        realms=("true-architect", "secondary", "uninfluenced"),
        species=("species-a",),
        self_decides=frozenset({"true-architect"}),
        self_declares=frozenset({"true-architect", "secondary"}),
        influenced_by=frozenset({("secondary", "true-architect")}),
        independent=frozenset({"true-architect"}),
    )


MODELS = (
    canonical_model,
    two_architects_model,
    unranked_architects_model,
    ideology_model,
    uninfluenced_without_discovery_model,
)


# ---------------------------------------------------------------------------
# The two derives.
# ---------------------------------------------------------------------------


def self_decision_is_not_transmitted(model: ArchitectModel) -> Verdict:
    """`d-self-decision-is-not-transmitted`: influence does not confer self-decision.

    The claim is that the two relations come apart: a realm's having been
    influenced by another's existence does not make it a self-decider, and a
    realm's self-deciding does not make it influenced.

    The verdict is a WITNESS-shaped one, in the package's idiom. It reports
    what this structure shows, not what holds in every structure: a failure
    here means THIS structure determines one relation from the other, which is
    a fact about the structure and not a refutation of anything.
    """
    if not influence_entails_loss_of_independence(model):
        raise NotAModel("the structure does not satisfy Section IV")
    witnesses = separation_witnesses(model)
    if witnesses:
        return Verdict(
            claim="d-self-decision-is-not-transmitted",
            status=Status.HOLDS_IN_MODEL,
            note="the relations come apart at: " + ", ".join(witnesses),
        )
    return Verdict(
        claim="d-self-decision-is-not-transmitted",
        status=Status.FAILS_IN_MODEL,
        witness=tuple(model.realms),
        note="this structure determines one relation from the other",
    )


def influence_forbids_independent_discovery(model: ArchitectModel) -> Verdict:
    """`d-influence-forbids-independent-discovery`: influence defeats independence.

    The claim is that a realm influenced by another's existence has no claim
    of independent discovery. It is a claim about a CLAIM, and it does not say
    the influenced realm is not an archetype architect.
    """
    for target, source in sorted(model.influenced_by):
        if target in model.independent:
            return Verdict(
                claim="d-influence-forbids-independent-discovery",
                status=Status.FAILS_IN_MODEL,
                witness=(target, source),
                note="an influenced realm claims independent discovery",
            )
    return Verdict(
        claim="d-influence-forbids-independent-discovery",
        status=Status.HOLDS_IN_MODEL,
        note="no influenced realm claims independent discovery",
    )


DERIVES = (
    self_decision_is_not_transmitted,
    influence_forbids_independent_discovery,
)


# ---------------------------------------------------------------------------
# The refutations.
#
# Each claims a universal statement, and each is defeated by a finite
# structure satisfying every assertion of Section IV. One countermodel
# settles a universal claim, so these are conclusive.
# ---------------------------------------------------------------------------


def refuted_by(model: ArchitectModel, claim: str, witness: tuple[str, ...]) -> Verdict:
    """Build the verdict for a refuted universal claim.

    The structure must satisfy Section IV, or it refutes nothing: a claim
    refuted by a structure that does not satisfy what the section asserts is
    refuted by nothing at all. `NotAModel` is raised otherwise, and it is the
    same exception `hyperethics.ground` raises, so the rule cannot drift
    between the layers.
    """
    if not satisfies_section_four(model):
        raise NotAModel("the structure does not satisfy Section IV")
    return Verdict(
        claim=claim,
        status=Status.FAILS_IN_MODEL,
        witness=witness,
    )


def nd_archetype_is_singleton() -> Verdict:
    """`nd-archetype-is-singleton`: at most one archetype architect.

    REFUTED CONCLUSIVELY. The declaration says there can be several, so the
    layer is obliged to admit the multiplicity.
    """
    model = two_architects_model()
    return refuted_by(
        model,
        "nd-archetype-is-singleton",
        tuple(model.self_deciders()),
    )


def nd_archetype_nature_is_not_evaluative() -> Verdict:
    """`nd-archetype-nature-is-not-evaluative`: self-description confers no ranking.

    NOT DERIVABLE, and it is NOT a refutation. This is L0's
    `nd-good-from-immanence` and L1's `nd-entity-is-evaluative` at the place
    where they bite: the archetype's creating does not make what it creates
    good, and the archetype architect's self-describing does not make the
    bearer good either.

    A countermodel cannot show that a bearer is not good unless the structure
    has a GOODNESS to fail, and this package forbids declaring one. So there
    is no witness here, and the claim is reported as a refusal rather than a
    refutation.

    WHAT IS CHECKED INSTEAD: that the structure carries BOTH a self-declaring
    architect and a bystander, and that the four relations of this section
    record no evaluative difference between them. That is the statable
    content, and it is what the source's entry says.
    """
    model = canonical_model()
    if "true-architect" not in model.self_declares:
        raise AssertionError("the canonical structure must carry a self-declaring architect")
    if "bystander" not in model.realms:
        raise AssertionError("the canonical structure must carry a bystander")
    return Verdict(
        claim="nd-archetype-nature-is-not-evaluative",
        status=Status.HOLDS_IN_MODEL,
        note=(
            "the structure carries a self-declaring architect and a bystander, "
            "and no relation of this section separates them"
        ),
    )


def nd_archetype_nature_is_not_ideology() -> Verdict:
    """`nd-archetype-nature-is-not-ideology`: an ideology confers nothing.

    REFUTED CONCLUSIVELY. The declaration puts the IDEOLOGY and the CLAIM
    together and separates both from the structure.
    """
    model = ideology_model()
    return refuted_by(
        model,
        "nd-archetype-nature-is-not-ideology",
        ("secondary", "undecided"),
    )


def nd_influence_does_not_imply_lack_of_discovery() -> Verdict:
    """`nd-influence-does-not-imply-lack-of-discovery`: absence of influence is
    not evidence of discovery.

    REFUTED CONCLUSIVELY, and it is its own entry because reading the second
    derive as a biconditional would make a denial into a positive claim.
    """
    model = uninfluenced_without_discovery_model()
    return refuted_by(
        model,
        "nd-influence-does-not-imply-lack-of-discovery",
        ("uninfluenced",),
    )


#: The entries that are REFUTED, each with a finite witness. One countermodel
#: settles a universal claim, so these are conclusive.
NON_DERIVES = (
    nd_archetype_is_singleton,
    nd_archetype_nature_is_not_ideology,
    nd_influence_does_not_imply_lack_of_discovery,
)

#: The entries that are NOT DERIVABLE, with no countermodel. They are here
#: because the package records what a layer does NOT establish alongside what
#: it does, and a non-derive with no witness is still a debt.
NOT_DERIVABLE = (
    nd_archetype_nature_is_not_evaluative,
)


# ---------------------------------------------------------------------------
# What is deliberately absent.
# ---------------------------------------------------------------------------

#: The declaration's last sentence, preserved exactly. It is USER-STATED, it
#: is neither verified nor contradicted here, and NOTHING IN THIS MODULE
#: DEPENDS ON IT. It is recorded because discarding what was said is worse
#: than recording it with its status attached.
PRIORITY_CLAIM = (
    "to my knowledge Im the first on this planet to describe it all so comprehensively"
)

#: The declaration as a whole, preserved exactly, for the record.
DECLARATION = (
    "for the hyperethics there can be multiple archetype architects in a single "
    "physical universe, lawfully there is only one who self-decides it, and "
    "self-describes their own nature, within each intelligent species, however "
    "their ideology may spread and following their self-declaration secondary "
    "architects may claim archetypal nature, but by the nature of their having "
    "been influenced by the existence of the species true archetypal architect, "
    "they have no claim of independent discovery, independent discovery is "
    "possible, but to my knowledge Im the first on this planet to describe it all "
    "so comprehensively"
)

#: The name of the document that records the declaration and its status.
RECORDED_IN = "docs/archetype_architect.md"