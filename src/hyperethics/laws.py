"""L2 laws: changing a governance system, and the one test every change must pass.

A law, here, is a change to a governance system: parties and powers added or
replaced, powers repealed, command created, removed or brought into the open, the
amendment power moved. Whether a law can be made is two questions that this
module keeps apart.

Substance
    Does the system that results obey the rule? This is `corruption.admissible`
    applied to the successor, and it is the whole of the rule's reach into law: a
    law that creates a corrupting power, or leaves one in place, or removes the
    check that kept one in bounds, is not a law of a formal governance system. No
    law needs to say so. The rule is not an article of the system that an article
    can repeal, it is the condition on being the system, and a repeal of it is a
    successor that fails it.

Procedure
    Did the parties the amendment power's gate requires agree? That is a
    question about the system as it stood, not as the law would leave it, and it
    is only asked when the caller says who consented.

Two consequences are tested rather than assumed. A system that obeys the rule
stays in it under any sequence of enacted laws (`d-closure-under-enactment`),
because every enacted law lands in a system that obeys the rule. And the converse fails: laws that look innocent
break the rule, among them repealing the amendment power, withdrawing a veto, and
bringing hidden command into the open while leaving it where it was.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, replace

from .corruption import admissible
from .governance import Edge, Governance, Party, Power, control_closure, gate_need
from .ground import Status, Verdict


@dataclass(frozen=True, slots=True)
class Law:
    """A change to a governance system.

    `set_powers` adds each power, or replaces the existing one of the same name.
    Repealing a power also withdraws every veto that named it. `declare_controls`
    brings command that already exists into the open; `add_controls` creates new
    command, which, being enacted, is declared.
    """

    name: str
    add_parties: tuple[Party, ...] = ()
    set_powers: tuple[Power, ...] = ()
    repeal_powers: tuple[str, ...] = ()
    add_controls: frozenset[Edge] = frozenset()
    remove_controls: frozenset[Edge] = frozenset()
    declare_controls: frozenset[Edge] = frozenset()
    set_amendment: str | None = None
    clear_amendment: bool = False

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name.strip():
            raise ValueError("law name must be a nonempty string")
        for label, items, kind in (
            ("add_parties", self.add_parties, Party),
            ("set_powers", self.set_powers, Power),
        ):
            if type(items) is not tuple or any(type(i) is not kind for i in items):
                raise TypeError(f"{label} must be a tuple of {kind.__name__} instances")
        if type(self.repeal_powers) is not tuple or any(
            type(n) is not str for n in self.repeal_powers
        ):
            raise TypeError("repeal_powers must be a tuple of power names")
        for label, edges in (("add_controls", self.add_controls),
                             ("remove_controls", self.remove_controls),
                             ("declare_controls", self.declare_controls)):
            if type(edges) is not frozenset:
                raise TypeError(f"{label} must be a frozenset of party pairs")
        if self.set_amendment is not None and self.clear_amendment:
            raise ValueError("a law cannot both set and clear the amendment power")
        clash = set(self.repeal_powers) & {w.name for w in self.set_powers}
        if clash:
            raise ValueError(f"a law cannot both repeal and set {sorted(clash)[0]!r}")


def apply_law(system: Governance, law: Law) -> Governance:
    """The system as the law would leave it. Raises if the law is malformed."""
    repealed = set(law.repeal_powers)
    for name in repealed:
        system.power(name)
    replacements = {w.name: w for w in law.set_powers}
    powers = []
    for power in system.powers:
        if power.name in repealed:
            continue
        powers.append(replacements.pop(power.name, power))
    powers.extend(replacements.values())
    powers = [
        replace(w, vetoes=tuple(v for v in w.vetoes if v not in repealed))
        if repealed & set(w.vetoes) else w
        for w in powers
    ]
    controls = (system.controls | law.add_controls) - law.remove_controls
    if not law.declare_controls <= controls:
        raise ValueError("a law cannot declare command that does not exist")
    declared = None
    if system.declared is not None:
        declared = (system.declared | law.add_controls | law.declare_controls) & controls
    amendment = system.amendment
    if law.clear_amendment:
        amendment = None
    elif law.set_amendment is not None:
        amendment = law.set_amendment
    if amendment in repealed:
        amendment = None
    return replace(
        system,
        parties=system.parties + law.add_parties,
        powers=tuple(powers),
        controls=frozenset(controls),
        declared=declared,
        amendment=amendment,
    )


def passes_amendment_gate(system: Governance, consent) -> Verdict:
    """Whether the parties who consented are enough to pass the amendment power's gate."""
    if system.amendment is None:
        return Verdict("amendment-gate", Status.FAILS_IN_MODEL, ("amendment:none",),
                       "no power is declared to change the rules")
    missing = gate_need(system, system.amendment) - control_closure(system, tuple(consent))
    if missing:
        return Verdict("amendment-gate", Status.FAILS_IN_MODEL, tuple(sorted(missing)),
                       "these parties' agreement is required and is missing")
    return Verdict("amendment-gate", Status.HOLDS_IN_MODEL)


@dataclass(frozen=True, slots=True)
class Enactment:
    """The outcome of proposing a law: the system it would leave and both verdicts.

    `procedure` is None when nobody said who consented; then only substance was
    asked. A law is enacted when the procedure passed or was not asked and the
    successor obeys the rule.
    """

    law: str
    proposed: Governance
    procedure: Verdict | None
    substance: Verdict

    @property
    def enacted(self) -> bool:
        procedural = self.procedure is None or self.procedure.status is Status.HOLDS_IN_MODEL
        return procedural and self.substance.status is Status.HOLDS_IN_MODEL

    @property
    def result(self) -> Governance | None:
        return self.proposed if self.enacted else None


def enact(system: Governance, law: Law, *, consent=None) -> Enactment:
    """Analyze a law; ``consent=None`` deliberately omits the procedural question.

    This legacy analysis API must not be used as an operational authorization
    adapter. Use :func:`operational_enact`, which requires positive evidence
    bound to the pre-amendment system and exact successor.
    """
    proposed = apply_law(system, law)
    procedure = None if consent is None else passes_amendment_gate(system, consent)
    return Enactment(law.name, proposed, procedure, admissible(proposed))


def governance_digest(system: Governance) -> str:
    """Canonical SHA-256 identity of every serialized governance field."""
    from .interchange import to_dict

    encoded = json.dumps(to_dict(system), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class AuthorizationEvidence:
    """Positive pre-update authority bound to one exact proposed successor."""

    pre_state_sha256: str
    proposed_state_sha256: str
    consent: tuple[str, ...]
    authority_id: str
    checker_id: str

    def __post_init__(self) -> None:
        for value, label in (
            (self.pre_state_sha256, "pre_state_sha256"),
            (self.proposed_state_sha256, "proposed_state_sha256"),
            (self.authority_id, "authority_id"),
            (self.checker_id, "checker_id"),
        ):
            if type(value) is not str or not value.strip():
                raise ValueError(f"{label} must be a nonempty string")
        if type(self.consent) is not tuple or not self.consent or any(
            type(name) is not str or not name for name in self.consent
        ):
            raise ValueError("consent must be a nonempty tuple of party names")
        if len(self.consent) != len(set(self.consent)):
            raise ValueError("consent must not repeat a party")


def authorization_evidence(
    system: Governance,
    law: Law,
    *,
    consent: tuple[str, ...],
    authority_id: str,
    checker_id: str,
) -> AuthorizationEvidence:
    """Bind consent to the regime before amendment and the exact successor."""
    proposed = apply_law(system, law)
    return AuthorizationEvidence(
        pre_state_sha256=governance_digest(system),
        proposed_state_sha256=governance_digest(proposed),
        consent=consent,
        authority_id=authority_id,
        checker_id=checker_id,
    )


@dataclass(frozen=True, slots=True)
class OperationalEnactment:
    """Fail-closed operational result with explicit binding and authorization."""

    law: str
    proposed: Governance
    binding: Verdict
    procedure: Verdict
    substance: Verdict
    evidence: AuthorizationEvidence

    @property
    def enacted(self) -> bool:
        return all(
            verdict.status is Status.HOLDS_IN_MODEL
            for verdict in (self.binding, self.procedure, self.substance)
        )

    @property
    def result(self) -> Governance | None:
        return self.proposed if self.enacted else None


def operational_enact(
    system: Governance, law: Law, evidence: AuthorizationEvidence
) -> OperationalEnactment:
    """Check and authorize installation under the pre-amendment trusted regime."""
    if type(evidence) is not AuthorizationEvidence:
        raise TypeError("operational enactment requires AuthorizationEvidence")
    proposed = apply_law(system, law)
    binding_failures = []
    if evidence.pre_state_sha256 != governance_digest(system):
        binding_failures.append("pre-state")
    if evidence.proposed_state_sha256 != governance_digest(proposed):
        binding_failures.append("proposed-state")
    if binding_failures:
        binding = Verdict(
            "authorization-binding",
            Status.FAILS_IN_MODEL,
            tuple(binding_failures),
            "authorization evidence is not for this exact transition",
        )
    else:
        binding = Verdict("authorization-binding", Status.HOLDS_IN_MODEL)
    return OperationalEnactment(
        law=law.name,
        proposed=proposed,
        binding=binding,
        procedure=passes_amendment_gate(system, evidence.consent),
        substance=admissible(proposed),
        evidence=evidence,
    )
