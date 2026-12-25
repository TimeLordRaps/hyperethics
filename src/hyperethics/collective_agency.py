"""FRAME: composition of self-justifying moral agencies, not moral axioms.

A recipient is not required to be a moral patient. The collective reports
agent-attributed positions and commitments, never grants action authority.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .formation import Evidence, EvidenceState
from .ground import _name


class Position(str, Enum):
    SUPPORT = "SUPPORT"
    OPPOSE = "OPPOSE"
    ABSTAIN = "ABSTAIN"


class NormOperation(str, Enum):
    REQUIRE = "REQUIRE"
    FORBID = "FORBID"
    PERMIT = "PERMIT"


def _evidence(value: object) -> None:
    if type(value) is not Evidence:
        raise TypeError("expected exact Evidence")


def _supported(value: Evidence) -> bool:
    return value.state is EvidenceState.SUPPORTED


@dataclass(frozen=True, slots=True)
class Recipient:
    """Any identified object of protection; patienthood is optional metadata."""

    key: str
    patienthood: Evidence | None = None

    def __post_init__(self) -> None:
        _name(self.key, "recipient")
        if self.patienthood is not None:
            _evidence(self.patienthood)


@dataclass(frozen=True, slots=True)
class MoralScope:
    """Explicit electorate and recipients, not inferred from capacity or power."""

    key: str
    context: str
    time: int
    agents: tuple[str, ...]
    recipients: tuple[Recipient, ...]
    agent_identity: Evidence = Evidence()
    roster_coverage: Evidence = Evidence()
    recipient_identity: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, "scope")
        _name(self.context, "context")
        if type(self.time) is not int or self.time < 0:
            raise ValueError("time must be a nonnegative ordinal")
        if type(self.agents) is not tuple or not self.agents:
            raise ValueError("nonempty immutable declared agent roster required")
        for agent in self.agents:
            _name(agent, "agent")
        if len(set(self.agents)) != len(self.agents):
            raise ValueError("duplicate agent")
        if type(self.recipients) is not tuple or not self.recipients:
            raise ValueError("nonempty immutable recipient roster required")
        if any(type(r) is not Recipient for r in self.recipients):
            raise TypeError("expected Recipient")
        if len({r.key for r in self.recipients}) != len(self.recipients):
            raise ValueError("duplicate recipient")
        for field in (self.agent_identity, self.roster_coverage, self.recipient_identity):
            _evidence(field)


@dataclass(frozen=True, slots=True)
class Proposition:
    """One precise agent-evaluated norm, not a finding of universal moral truth."""

    key: str
    recipient: str
    conduct: str
    context: str
    operation: NormOperation

    def __post_init__(self) -> None:
        if type(self.operation) is not NormOperation:
            raise TypeError("expected NormOperation")
        for name in ("key", "recipient", "conduct", "context"):
            _name(getattr(self, name), name)


@dataclass(frozen=True, slots=True)
class Judgment:
    """A stated position and self-justification, distinct from proof or law."""

    scope: MoralScope
    proposition: Proposition
    agent: str
    position: Position
    reason: str
    attribution: Evidence = Evidence()
    commitment: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.scope) is not MoralScope or type(self.proposition) is not Proposition:
            raise TypeError("exact scope and proposition required")
        if self.agent not in self.scope.agents:
            raise ValueError("agent outside scope")
        if self.proposition.context != self.scope.context:
            raise ValueError("proposition context mismatch")
        if self.proposition.recipient not in {r.key for r in self.scope.recipients}:
            raise ValueError("recipient outside scope")
        if type(self.position) is not Position:
            raise TypeError("expected Position")
        _name(self.reason, "agent justification")
        _evidence(self.attribution)
        _evidence(self.commitment)
        if self.position is not Position.SUPPORT and _supported(self.commitment):
            raise ValueError("support commitment cannot accompany opposition or abstention")


@dataclass(frozen=True, slots=True)
class CollectiveMoralAgency:
    """A finite relation of individual judgments with no extra deciding agent."""

    scope: MoralScope
    propositions: tuple[Proposition, ...]
    judgments: tuple[Judgment, ...]

    def __post_init__(self) -> None:
        if type(self.scope) is not MoralScope:
            raise TypeError("expected MoralScope")
        if type(self.propositions) is not tuple or not self.propositions:
            raise ValueError("nonempty proposition domain required")
        if any(type(p) is not Proposition for p in self.propositions):
            raise TypeError("expected proposition")
        if len({p.key for p in self.propositions}) != len(self.propositions):
            raise ValueError("duplicate proposition key")
        for p in self.propositions:
            if p.context != self.scope.context or p.recipient not in {
                r.key for r in self.scope.recipients
            }:
                raise ValueError("proposition outside scope")
        if type(self.judgments) is not tuple:
            raise TypeError("immutable judgment tuple required")
        seen = set()
        for j in self.judgments:
            if type(j) is not Judgment or j.scope != self.scope:
                raise ValueError("judgment bound to a different scope")
            if j.proposition not in self.propositions:
                raise ValueError("judgment bound to a different proposition")
            index = (j.proposition.key, j.agent)
            if index in seen:
                raise ValueError("duplicate current judgment; use a new time scope to revise")
            seen.add(index)


@dataclass(frozen=True, slots=True)
class CollectiveFinding:
    """An agreement report and a narrow declared commitment seam for Hyperlaw."""

    scope: MoralScope
    proposition: Proposition
    support: tuple[str, ...]
    oppose: tuple[str, ...]
    abstain: tuple[str, ...]
    missing: tuple[str, ...]
    unverified: tuple[str, ...]
    judgments: tuple[Judgment, ...]
    roster_qualified: bool
    position: str
    shared_commitment: bool


def compose(model: CollectiveMoralAgency) -> tuple[CollectiveFinding, ...]:
    """Retain every agent's judgment and disagreement; no majority imputation."""
    if type(model) is not CollectiveMoralAgency:
        raise TypeError("expected CollectiveMoralAgency")
    scope = model.scope
    qualified = all(_supported(x) for x in (
        scope.agent_identity, scope.roster_coverage, scope.recipient_identity
    ))
    indexed = {(j.proposition.key, j.agent): j for j in model.judgments}
    results = []
    for p in model.propositions:
        rows = tuple(indexed[p.key, a] for a in scope.agents if (p.key, a) in indexed)
        present = {j.agent for j in rows}
        missing = tuple(a for a in scope.agents if a not in present)
        unverified = tuple(j.agent for j in rows if not _supported(j.attribution))
        verified = tuple(j for j in rows if _supported(j.attribution))
        support = tuple(j.agent for j in verified if j.position is Position.SUPPORT)
        oppose = tuple(j.agent for j in verified if j.position is Position.OPPOSE)
        abstain = tuple(j.agent for j in verified if j.position is Position.ABSTAIN)
        if support and oppose:
            position = "DISAGREEMENT"
        elif not qualified or missing or unverified:
            position = "UNSETTLED"
        elif len(support) == len(scope.agents):
            position = "UNANIMOUS_SUPPORT"
        elif len(oppose) == len(scope.agents):
            position = "UNANIMOUS_OPPOSITION"
        elif len(abstain) == len(scope.agents):
            position = "UNANIMOUS_ABSTENTION"
        else:
            position = "PARTIAL_AGREEMENT"
        shared = position == "UNANIMOUS_SUPPORT" and all(
            _supported(j.commitment) for j in rows
        )
        results.append(CollectiveFinding(
            scope, p, support, oppose, abstain, missing, unverified,
            rows, qualified, position, shared,
        ))
    return tuple(results)
