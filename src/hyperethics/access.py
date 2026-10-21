"""FRAME: conditional practical access to a named formative alternative.

This application consumes an existing history and its valid consent model.
It adds no lower-layer axiom. A witness records assessed prerequisites with
locators; it is not proof that those prerequisites hold in the world.
"""

from dataclasses import dataclass

from .formation import Conduct, Evidence, EvidenceState, History, _all, _findings, _json_value
from .ground import _name


@dataclass(frozen=True, slots=True)
class AccessWitness:
    """A fully scoped candidate, not an exhaustive list of opportunities.

    means: the person has the resources and capacities needed for this option.
    constraints_satisfied: contextual constraints permit practical execution.
    informed: the person has the information needed to understand this option.
    meaningful_refusal: declining is a practically available choice without
    coercive consequences, assessed under the declared contextual definition.
    formal_permission: a separate permission finding; not practical feasibility.

    All criteria are supplied FRAME assessments, with no physical unit or
    cardinal utility. definition must specify the option and relevant bounds.
    """

    history: History
    episode_key: str
    alternative: str
    definition: str
    means: Evidence = Evidence()
    constraints_satisfied: Evidence = Evidence()
    informed: Evidence = Evidence()
    meaningful_refusal: Evidence = Evidence()
    formal_permission: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("history must be a History")
        for name in ("episode_key", "alternative", "definition"):
            _name(getattr(self, name), name)
        if self.episode_key not in {e.key for e in self.history.episodes}:
            raise ValueError(f"unknown episode {self.episode_key!r}")
        _findings(self, ("means", "constraints_satisfied", "informed",
                         "meaningful_refusal", "formal_permission"))


def access_report(witness: AccessWitness) -> dict[str, object]:
    """Expose candidate feasibility and freedom without supplying agreement.

    Refutation of one candidate never refutes every alternative. Nor does a
    candidate's feasibility overwrite the episode's aggregate opportunity
    finding: the episode may concern a differently defined horizon.
    """
    if type(witness) is not AccessWitness:
        raise TypeError("witness must be an AccessWitness")
    practical = _all((witness.means.state, witness.constraints_satisfied.state))
    free_informed = _all((practical, witness.informed.state, witness.meaningful_refusal.state))
    episode = next(e for e in witness.history.episodes if e.key == witness.episode_key)
    return {
        "classification": "FRAME", "witness": _json_value(witness),
        "practical_access": practical.value, "free_informed_option": free_informed.value,
        "formal_permission": _json_value(witness.formal_permission),
        "episode_opportunity": _json_value(episode.available_opportunity),
        "all_alternatives_unavailable": "UNKNOWN", "consent": "UNKNOWN",
        "culpability": "UNKNOWN", "net_order": "UNKNOWN",
        "limitations": [
            "Conditional on supplied criteria; locators do not authenticate findings.",
            "One named alternative, not an exhaustive opportunity inventory.",
            "Practical access does not establish informed or voluntary uptake.",
            "A free informed option does not establish actual consent or moral obligation.",
            "No causal bridge from unavailable options to particular conduct is supplied.",
        ],
    }


@dataclass(frozen=True, slots=True)
class AccessInventory:
    """FRAME: declared alternatives within an explicit opportunity domain.

    Candidates are stipulated to belong to definition. coverage_complete is
    evidence that every relevant alternative in that domain is represented.
    episode_correspondence asserts that existence of a practical candidate in
    this domain means precisely the episode's available_opportunity proposition.
    These declarations are additional assumptions, not inferred from names.
    """

    history: History
    episode_key: str
    definition: str
    candidates: tuple[AccessWitness, ...] = ()
    coverage_complete: Evidence = Evidence()
    episode_correspondence: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("history must be a History")
        _name(self.episode_key, "episode key")
        _name(self.definition, "inventory definition")
        if self.episode_key not in {e.key for e in self.history.episodes}:
            raise ValueError(f"unknown episode {self.episode_key!r}")
        _findings(self, ("coverage_complete", "episode_correspondence"))
        if type(self.candidates) is not tuple or any(
            type(c) is not AccessWitness for c in self.candidates
        ):
            raise TypeError("candidates must be a tuple of AccessWitness values")
        if len({c.alternative for c in self.candidates}) != len(self.candidates):
            raise ValueError("duplicate alternative keys")
        for candidate in self.candidates:
            if candidate.history != self.history or candidate.episode_key != self.episode_key:
                raise ValueError("candidate binds a different history or episode")


@dataclass(frozen=True, slots=True)
class DomainMembership:
    """Supplied membership evidence bound to the exact inventory and candidate.

    Changed definitions, candidate findings, coverage, or history invalidate
    reuse. Binding prevents accidental transfer; it does not verify evidence.
    """

    inventory: AccessInventory
    alternative: str
    finding: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.inventory) is not AccessInventory:
            raise TypeError("inventory must be an AccessInventory")
        _name(self.alternative, "alternative")
        _findings(self, ("finding",))
        if self.alternative not in {c.alternative for c in self.inventory.candidates}:
            raise ValueError(f"unknown alternative {self.alternative!r}")


def _exists(states: tuple[EvidenceState, ...], coverage: EvidenceState) -> EvidenceState:
    # One supported witness suffices. Absence needs every alternative refuted
    # AND supported coverage. Conflicts remain visible in individual reports.
    if EvidenceState.SUPPORTED in states:
        return EvidenceState.SUPPORTED
    if EvidenceState.CONFLICTED in states or coverage is EvidenceState.CONFLICTED:
        return EvidenceState.CONFLICTED
    if EvidenceState.UNKNOWN in states or coverage is not EvidenceState.SUPPORTED:
        return EvidenceState.UNKNOWN
    return EvidenceState.REFUTED


def inventory_report(
    inventory: AccessInventory, *, memberships: tuple[DomainMembership, ...] | None = None,
) -> dict[str, object]:
    """Bounded existence and absence; never overwrite the episode finding.

    None retains explicitly stipulated membership. An explicit tuple requires
    one bound finding per candidate and combines membership with feasibility.
    Coverage continues to concern all relevant domain alternatives, even when
    the candidate list contains assessed nonmembers.
    """
    if type(inventory) is not AccessInventory:
        raise TypeError("inventory must be an AccessInventory")
    membership_by_key = {}
    if memberships is not None:
        if type(memberships) is not tuple or any(type(m) is not DomainMembership for m in memberships):
            raise TypeError("memberships must be a tuple of DomainMembership values")
        for membership in memberships:
            if membership.inventory != inventory:
                raise ValueError("membership binds a different inventory")
            if membership.alternative in membership_by_key:
                raise ValueError("duplicate membership")
            membership_by_key[membership.alternative] = membership.finding
        if set(membership_by_key) != {c.alternative for c in inventory.candidates}:
            raise ValueError("membership evidence must explicitly cover every candidate")
    candidates = sorted(inventory.candidates, key=lambda c: c.alternative)
    reports = [access_report(c) for c in candidates]
    member_states = [membership_by_key[c.alternative].state if memberships is not None
                     else EvidenceState.SUPPORTED for c in candidates]
    coverage = inventory.coverage_complete.state
    practical = _exists(tuple(_all((m, EvidenceState(r["practical_access"])))
                              for m, r in zip(member_states, reports)), coverage)
    free = _exists(tuple(_all((m, EvidenceState(r["free_informed_option"])))
                         for m, r in zip(member_states, reports)), coverage)
    bridge = inventory.episode_correspondence.state
    projected = practical if bridge is EvidenceState.SUPPORTED else (
        EvidenceState.CONFLICTED if bridge is EvidenceState.CONFLICTED else EvidenceState.UNKNOWN
    )
    complement = {EvidenceState.SUPPORTED: EvidenceState.REFUTED,
                  EvidenceState.REFUTED: EvidenceState.SUPPORTED,
                  EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
                  EvidenceState.CONFLICTED: EvidenceState.CONFLICTED}
    episode = next(e for e in inventory.history.episodes if e.key == inventory.episode_key)
    supplied = episode.available_opportunity.state
    if bridge is EvidenceState.REFUTED:
        consistency = "NOT_COMPARABLE"
    elif bridge is EvidenceState.UNKNOWN:
        consistency = "UNKNOWN"
    elif EvidenceState.CONFLICTED in (bridge, practical, supplied):
        consistency = "CONFLICTED"
    elif EvidenceState.UNKNOWN in (practical, supplied):
        consistency = "UNKNOWN"
    else:
        consistency = "AGREEMENT" if practical is supplied else "DISAGREEMENT"
    return {
        "classification": "FRAME", "definition": inventory.definition,
        "history": _json_value(inventory.history), "episode_key": inventory.episode_key,
        "coverage_complete": _json_value(inventory.coverage_complete),
        "episode_correspondence": _json_value(inventory.episode_correspondence),
        "membership_mode": "STIPULATED" if memberships is None else "ASSESSED",
        "memberships": [{"alternative": key, "finding": _json_value(value)}
                        for key, value in sorted(membership_by_key.items())],
        "candidates": reports, "practical_option_exists": practical.value,
        "free_informed_option_exists": free.value,
        "all_practical_options_unavailable": complement[practical].value,
        "episode_access_from_inventory": projected.value,
        "episode_access_supplied": _json_value(episode.available_opportunity),
        "episode_access_consistency": consistency,
        "consent": "UNKNOWN", "culpability": "UNKNOWN", "net_order": "UNKNOWN",
        "limitations": [
            "Domain definition is declared; membership mode states whether findings were supplied.",
            "Membership findings and coverage are not authenticated by their structural binding.",
            "Absence requires supported exhaustive coverage within this domain only.",
            "Projection requires explicit semantic correspondence to the episode proposition.",
            "Agreement compares supplied evidence states, not their truth or independence.",
            "Neither existence nor absence supplies causal attribution or responsibility.",
        ],
    }


@dataclass(frozen=True, slots=True)
class ConductAccessLink:
    """FRAME: applicability of an observed inventory to alternatives at one act.

    decision_correspondence: the domain concerns alternatives to this exact act.
    conditions_applicable: candidate membership, means, constraints, information
    and refusal findings describe conditions at the act, not only the episode.
    coverage_applicable: the source's exhaustive coverage still covers that act.
    Position orders the described conditions, not when testimony was collected.
    No time proximity, causal contribution or moral judgment supplies these gates.
    """

    inventory: AccessInventory
    conduct: Conduct
    decision_correspondence: Evidence = Evidence()
    conditions_applicable: Evidence = Evidence()
    coverage_applicable: Evidence = Evidence()
    memberships: tuple[DomainMembership, ...] | None = None

    def __post_init__(self) -> None:
        if type(self.inventory) is not AccessInventory or type(self.conduct) is not Conduct:
            raise TypeError("link must bind an AccessInventory and Conduct")
        _findings(self, ("decision_correspondence", "conditions_applicable", "coverage_applicable"))
        inventory_report(self.inventory, memberships=self.memberships)
        episode = next(e for e in self.inventory.history.episodes if e.key == self.inventory.episode_key)
        if episode.position > self.conduct.position:
            raise ValueError("inventory observation must not be after the conduct")


def conduct_access_report(
    inventory: AccessInventory, conduct: Conduct, link: ConductAccessLink,
) -> dict[str, object]:
    """Project a bounded option finding only through explicit act applicability."""
    if type(link) is not ConductAccessLink:
        raise TypeError("link must be a ConductAccessLink")
    if link.inventory != inventory or link.conduct != conduct:
        raise ValueError("applicability evidence binds a different inventory or conduct")
    source = inventory_report(inventory, memberships=link.memberships)
    def project(field):
        gates = (link.decision_correspondence.state, link.conditions_applicable.state)
        if EvidenceState.CONFLICTED in gates:
            return EvidenceState.CONFLICTED
        if any(s is not EvidenceState.SUPPORTED for s in gates):
            return EvidenceState.UNKNOWN
        state = EvidenceState(source[field])
        if source["episode_access_consistency"] in ("DISAGREEMENT", "CONFLICTED"):
            return EvidenceState.CONFLICTED
        if state is EvidenceState.REFUTED:
            coverage = link.coverage_applicable.state
            if coverage is EvidenceState.CONFLICTED:
                return EvidenceState.CONFLICTED
            if coverage is not EvidenceState.SUPPORTED:
                return EvidenceState.UNKNOWN
        return state
    practical = project("practical_option_exists")
    free = project("free_informed_option_exists")
    absence = {EvidenceState.SUPPORTED: EvidenceState.REFUTED,
               EvidenceState.REFUTED: EvidenceState.SUPPORTED,
               EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
               EvidenceState.CONFLICTED: EvidenceState.CONFLICTED}[practical]
    return {
        "classification": "FRAME", "inventory": source, "conduct": _json_value(conduct),
        "applicability": _json_value(link),
        "practical_option_at_act": practical.value, "free_informed_option_at_act": free.value,
        "all_practical_options_unavailable_at_act": absence.value,
        "harm": conduct.harm.state.value, "culpability": "UNKNOWN", "consent": "UNKNOWN",
        "causal_contribution": "UNKNOWN",
        "limitations": [
            "Applicability and coverage are supplied assessments, not temporal persistence proofs.",
            "Refuted applicability does not establish the opposite access finding at the act.",
            "Absence concerns the declared domain only and needs both coverage findings.",
            "Available choice does not establish its uptake, obligation, culpability or causal role.",
            "Earlier deprivation may shape conduct even when alternatives later become available.",
        ],
    }


@dataclass(frozen=True, slots=True)
class OpportunityFormationLink:
    """Evidence that absence within this exact domain contributed to this act.

    Reuses formation.Conduct and its evidence semantics. FormationLink itself
    concerns authority-induced chaos, a different cause which this link does
    not establish. Membership findings are part of this bound causal context.
    """

    inventory: AccessInventory
    conduct: Conduct
    contribution: Evidence = Evidence()
    memberships: tuple[DomainMembership, ...] | None = None

    def __post_init__(self) -> None:
        if type(self.inventory) is not AccessInventory or type(self.conduct) is not Conduct:
            raise TypeError("link must bind an AccessInventory and Conduct")
        _findings(self, ("contribution",))
        inventory_report(self.inventory, memberships=self.memberships)
        episode = next(e for e in self.inventory.history.episodes
                       if e.key == self.inventory.episode_key)
        if episode.position >= self.conduct.position:
            raise ValueError("a formative episode must be earlier than the conduct")


def opportunity_conduct_report(
    inventory: AccessInventory, conduct: Conduct, link: OpportunityFormationLink,
) -> dict[str, object]:
    """Conditional candidate cause, never exclusive causation or exculpation.

    Sequence rules out reversed formation; it supplies no causal evidence.
    Disagreement with a semantically corresponding episode finding prevents
    unqualified support, without rewriting either source of access evidence.
    """
    if type(link) is not OpportunityFormationLink:
        raise TypeError("link must be an OpportunityFormationLink")
    if link.inventory != inventory or link.conduct != conduct:
        raise ValueError("causal evidence is bound to a different inventory or conduct")
    report = inventory_report(inventory, memberships=link.memberships)
    absence = EvidenceState(report["all_practical_options_unavailable"])
    if report["episode_access_consistency"] in ("DISAGREEMENT", "CONFLICTED"):
        absence = EvidenceState.CONFLICTED
    result = _all((absence, link.contribution.state, conduct.wrongdoing.state))
    return {
        "classification": "FRAME", "inventory": report, "conduct": _json_value(conduct),
        "contribution": _json_value(link.contribution),
        "absence_for_causal_assessment": absence.value,
        "opportunity_absence_shaped_wrongdoing": result.value,
        "harm": conduct.harm.state.value, "culpability": "UNKNOWN",
        "authority_contribution": "UNKNOWN", "negative_intent": "UNKNOWN",
        "limitations": [
            "One proposed causal path within this domain, not the person's entire formation.",
            "Contribution is supplied evidence, not inferred from absence or temporal order.",
            "No exclusive cause, inevitable wrongdoing, diminished culpability, or harm offset.",
            "Authority-induced chaos requires the separate FormationLink prerequisites.",
        ],
    }
