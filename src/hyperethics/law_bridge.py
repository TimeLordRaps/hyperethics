"""FRAME seam for Hyperlaw: collective norms, confinement, consequences.

Even a unanimously supported commitment is not an enacted law. Scoped legal
findings are inputs, not inferred from a vote or used to authorize enforcement.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .collective_agency import CollectiveMoralAgency, compose
from .formation import Evidence, EvidenceState
from .governance import Governance
from .ground import _name
from .laws import AuthorizationEvidence, Law, OperationalEnactment, operational_enact


class Confinement(str, Enum):
    REQUIRE = "REQUIRE"
    FORBID = "FORBID"


@dataclass(frozen=True, slots=True)
class Rule:
    """A proposed or enacted constraint, not an action or legal instruction."""

    collective: CollectiveMoralAgency
    proposition_key: str
    jurisdiction: str
    subject: str
    operation: Confinement
    conduct: str
    consequence: str
    enactment: Evidence = Evidence()
    authority: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.collective) is not CollectiveMoralAgency:
            raise TypeError("expected collective model")
        for field in ("proposition_key", "jurisdiction", "subject", "conduct", "consequence"):
            _name(getattr(self, field), field)
        if type(self.operation) is not Confinement:
            raise TypeError("expected Confinement")
        p = next((p for p in self.collective.propositions if p.key == self.proposition_key), None)
        if p is None:
            raise ValueError("unknown collective proposition")
        if p.operation.value != self.operation.value:
            raise ValueError("rule operation differs from collective proposition")
        if p.conduct != self.conduct:
            raise ValueError("rule conduct differs from collective proposition")
        if any(type(e) is not Evidence for e in (self.enactment, self.authority)):
            raise TypeError("expected Evidence")


@dataclass(frozen=True, slots=True)
class Case:
    """Evidence about one exact rule, subject and time, supplied independently."""

    rule: Rule
    case_key: str
    time: int
    jurisdiction_applies: Evidence = Evidence()
    rule_effective: Evidence = Evidence()
    conduct_occurred: Evidence = Evidence()
    consequence_observed: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.rule) is not Rule:
            raise TypeError("expected Rule")
        _name(self.case_key, "case key")
        if type(self.time) is not int or self.time < 0:
            raise ValueError("time must be a nonnegative ordinal")
        if any(type(e) is not Evidence for e in (
            self.jurisdiction_applies, self.rule_effective,
            self.conduct_occurred, self.consequence_observed
        )):
            raise TypeError("expected Evidence")


@dataclass(frozen=True, slots=True)
class LawFinding:
    case: Case
    collective_position: str
    shared_commitment: bool
    status: str
    consequence: str
    consequence_observed: Evidence


def assess(case: Case) -> LawFinding:
    """Check represented confinement; no execution, liability or moral ranking."""
    if type(case) is not Case:
        raise TypeError("expected Case")
    rule = case.rule
    moral = next(f for f in compose(rule.collective) if f.proposition.key == rule.proposition_key)
    gates = (
        rule.enactment.state, rule.authority.state,
        case.jurisdiction_applies.state, case.rule_effective.state
    )
    if EvidenceState.REFUTED in gates:
        status = "NOT_APPLICABLE"
    elif any(s is not EvidenceState.SUPPORTED for s in gates):
        status = "UNSETTLED"
    elif case.conduct_occurred.state not in (EvidenceState.SUPPORTED, EvidenceState.REFUTED):
        status = "UNSETTLED"
    else:
        occurred = case.conduct_occurred.state is EvidenceState.SUPPORTED
        compliant = occurred == (rule.operation is Confinement.REQUIRE)
        status = "COMPLIANT" if compliant else "NONCOMPLIANT"
    return LawFinding(case, moral.position, moral.shared_commitment, status,
                      rule.consequence, case.consequence_observed)




@dataclass(frozen=True, slots=True)
class GovernanceLink:
    """A model-only candidate bridge; correspondence to the rule is supplied."""

    rule: Rule
    system: Governance
    amendment: Law
    authorization: AuthorizationEvidence
    correspondence: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.rule) is not Rule or type(self.system) is not Governance:
            raise TypeError("exact Rule and Governance required")
        if type(self.amendment) is not Law or type(self.authorization) is not AuthorizationEvidence:
            raise TypeError("exact Law and independent AuthorizationEvidence required")
        if type(self.correspondence) is not Evidence:
            raise TypeError("expected Evidence")


@dataclass(frozen=True, slots=True)
class GovernanceLinkFinding:
    link: GovernanceLink
    native: OperationalEnactment

    @property
    def supported_in_model(self) -> bool:
        return self.native.enacted and self.link.correspondence.state is EvidenceState.SUPPORTED


def check_governance_link(link: GovernanceLink) -> GovernanceLinkFinding:
    """Use the existing governance gate, never manufacture consent from consensus."""
    if type(link) is not GovernanceLink:
        raise TypeError("expected GovernanceLink")
    return GovernanceLinkFinding(
        link, operational_enact(link.system, link.amendment, link.authorization)
    )
