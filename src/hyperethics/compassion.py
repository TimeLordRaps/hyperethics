"""FRAME: bounded compassion prospects, not moral rankings or action authority.

This extends the finite-joint-relation pattern; it does not derive a welfare
measure from native Space or equate care with subjective experience.
"""

from dataclasses import dataclass
from fractions import Fraction

from .formation import Evidence, EvidenceState, _findings, _json_value
from .ground import _name


def _json_exact(value: object) -> object:
    """Serialize the existing evidence format with exact rational strings."""
    raw = _json_value(value)
    if type(raw) is Fraction:
        return str(raw)
    if type(raw) is dict:
        return {key: _json_exact(item) for key, item in raw.items()}
    if type(raw) is list:
        return [_json_exact(item) for item in raw]
    return raw


def _amount(value: Fraction, label: str) -> None:
    if type(value) is not Fraction:
        raise TypeError(f"{label} must be an exact Fraction")
    if value < 0:
        raise ValueError(f"{label} must be nonnegative")


@dataclass(frozen=True, slots=True)
class Recipient:
    """An identified recipient, assigned to exactly one declared disjoint shell.

    Patienthood is supplied separately; giving ability, shell and access to
    resources do not establish, remove or rank it.
    """

    key: str
    shell: str
    patienthood: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.key, "recipient key")
        _name(self.shell, "recipient shell")
        _findings(self, ("patienthood",))


@dataclass(frozen=True, slots=True)
class CompassionScope:
    """One actor/context/baseline and common finite time and resource budget.

    Time ticks are local to the declared unit, not native L3 Index. A lifetime
    estimate is a separately assumed finite horizon, not an intrinsic rank.
    """

    actor: str
    context: str
    baseline: str
    start: int
    end: int
    time_unit: str
    budget: Fraction
    resource_unit: str
    welfare_unit: str
    capacity_unit: str
    shells: tuple[str, ...]
    recipients: tuple[Recipient, ...]

    def __post_init__(self) -> None:
        for field in ("actor", "context", "baseline", "time_unit", "resource_unit",
                      "welfare_unit", "capacity_unit"):
            _name(getattr(self, field), field)
        if type(self.start) is not int or type(self.end) is not int:
            raise TypeError("time coordinates must be integers")
        if not 0 <= self.start < self.end:
            raise ValueError("scope requires a finite positive horizon")
        _amount(self.budget, "budget")
        if type(self.shells) is not tuple or not self.shells:
            raise ValueError("shells must be a nonempty tuple")
        for shell in self.shells:
            _name(shell, "shell")
        if len(set(self.shells)) != len(self.shells):
            raise ValueError("duplicate shell")
        if type(self.recipients) is not tuple or not self.recipients:
            raise ValueError("recipients must be a nonempty tuple")
        if any(type(r) is not Recipient for r in self.recipients):
            raise TypeError("recipients must be Recipient records")
        if len({r.key for r in self.recipients}) != len(self.recipients):
            raise ValueError("duplicate recipient identity")
        if any(r.shell not in self.shells for r in self.recipients):
            raise ValueError("recipient belongs to an undeclared shell")


@dataclass(frozen=True, slots=True)
class RecipientOutcome:
    """Declared receiver-side effects, with no netting or monetization.

    These are nonnegative amounts of direct welfare gain/loss and capacity
    gain/loss (opportunity to subsequently provide care). Evidence concerns
    these exact quantities; consent and the protection floor are distinct.
    A supported floor is a case-specific premise, not arithmetic cancellation.
    """

    recipient: str
    welfare_gain: Fraction
    welfare_loss: Fraction
    capacity_gain: Fraction
    capacity_loss: Fraction
    effects_supported: Evidence = Evidence()
    consent_supported: Evidence = Evidence()
    floor_respected: Evidence = Evidence()

    def __post_init__(self) -> None:
        _name(self.recipient, "recipient key")
        for field in ("welfare_gain", "welfare_loss", "capacity_gain", "capacity_loss"):
            _amount(getattr(self, field), field)
        _findings(self, ("effects_supported", "consent_supported", "floor_respected"))


@dataclass(frozen=True, slots=True)
class CompassionPlan:
    """A complete proposed joint alternative, not an executed intervention.

    Cost is for the entire plan, not a separately maximized per-shell budget.
    An observed-conduct finding does not establish effects, subjective
    compassion, permission or the counterfactual set of available plans.
    """

    scope: CompassionScope
    key: str
    definition: str
    cost: Fraction
    outcomes: tuple[RecipientOutcome, ...]
    feasible: Evidence = Evidence()
    permission: Evidence = Evidence()
    entrusted_authority: Evidence = Evidence()
    observed_conduct: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.scope) is not CompassionScope:
            raise TypeError("plan requires an exact CompassionScope")
        _name(self.key, "plan key")
        _name(self.definition, "plan definition")
        _amount(self.cost, "plan cost")
        if type(self.outcomes) is not tuple or any(
            type(row) is not RecipientOutcome for row in self.outcomes
        ):
            raise TypeError("outcomes must be a tuple of RecipientOutcome")
        if tuple(row.recipient for row in self.outcomes) != tuple(
            r.key for r in self.scope.recipients
        ):
            raise ValueError("outcomes must cover each declared recipient once, in scope order")
        _findings(self, ("feasible", "permission", "entrusted_authority", "observed_conduct"))


@dataclass(frozen=True, slots=True)
class CompassionRelation:
    """Finite list of joint plans bound to the exact scope.

    Identity, comparability of each channel across receivers, contextual
    correspondence and completeness are supplied findings. Coverage alone
    neither authenticates the list nor settles unresolved plan assessments.
    """

    scope: CompassionScope
    plans: tuple[CompassionPlan, ...]
    recipient_identity: Evidence = Evidence()
    units_comparable: Evidence = Evidence()
    correspondence: Evidence = Evidence()
    coverage_complete: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.scope) is not CompassionScope:
            raise TypeError("relation requires an exact CompassionScope")
        if type(self.plans) is not tuple or any(type(p) is not CompassionPlan for p in self.plans):
            raise TypeError("plans must be a tuple of CompassionPlan")
        if any(p.scope != self.scope for p in self.plans):
            raise ValueError("plan binds a different scope")
        if len({p.key for p in self.plans}) != len(self.plans):
            raise ValueError("duplicate plan key")
        _findings(self, ("recipient_identity", "units_comparable", "correspondence",
                         "coverage_complete"))


_CHANNELS = ("welfare_gain", "welfare_loss", "capacity_gain", "capacity_loss")


def _vector(plan: CompassionPlan) -> tuple[Fraction, ...]:
    # Exactly one recipient record contributes to exactly one shell. No direct
    # welfare/capacity conversion, and no addition of losses to gains.
    return tuple(
        sum((getattr(o, channel)
             for r, o in zip(plan.scope.recipients, plan.outcomes, strict=True)
             if r.shell == shell), Fraction())
        for shell in plan.scope.shells
        for channel in _CHANNELS
    )


def _dominates(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> bool:
    # Compare independent coordinates of the exact same scope, only.
    transformed = tuple((x, y) if i % 4 in (0, 2) else (y, x)
                        for i, (x, y) in enumerate(zip(a, b, strict=True)))
    return all(x >= y for x, y in transformed) and any(x > y for x, y in transformed)


def _coordinates(scope: CompassionScope, vector: tuple[Fraction, ...]) -> list[dict]:
    return [
        {"shell": shell, **{channel: str(vector[4 * i + j])
                            for j, channel in enumerate(_CHANNELS)}}
        for i, shell in enumerate(scope.shells)
    ]


def _plan_row(plan: CompassionPlan, scope_findings: dict[str, Evidence]) -> dict:
    findings = {
        **scope_findings,
        "feasible": plan.feasible,
        "permission": plan.permission,
    }
    for outcome in plan.outcomes:
        for field in ("effects_supported", "consent_supported", "floor_respected"):
            findings[f"recipient:{outcome.recipient}:{field}"] = getattr(outcome, field)
    over_budget = plan.cost > plan.scope.budget
    excluded = [name for name, evidence in findings.items()
                if evidence.state is EvidenceState.REFUTED]
    if over_budget:
        excluded.append("resource_budget")
    conflicts = [name for name, evidence in findings.items()
                 if evidence.state is EvidenceState.CONFLICTED]
    unknown = [name for name, evidence in findings.items()
               if evidence.state is EvidenceState.UNKNOWN]
    status = ("EXCLUDED" if excluded else "CONFLICTED" if conflicts else
              "UNKNOWN" if unknown else "SUPPORTED")
    return {
        "key": plan.key,
        "definition": plan.definition,
        "cost": str(plan.cost),
        "outcomes": _json_exact(plan.outcomes),
        "findings": {name: _json_value(e) for name, e in findings.items()},
        "entrusted_authority": _json_value(plan.entrusted_authority),
        "observed_conduct": _json_value(plan.observed_conduct),
        "status": status,
        "excluded_by": excluded,
        "conflicted_by": conflicts,
        "unknown_by": unknown,
        "listed_coordinates": _coordinates(plan.scope, _vector(plan)),
    }


def compassion_report(relation: CompassionRelation, *, max_plans: int = 256,
                      max_cells: int = 16384) -> dict:
    """Report a known finite Pareto frontier, never authorize or rank patients.

    The limits bound row/cell counts, not construction, rational bit lengths,
    or wall-clock time. Frontier enumeration is quadratic in supported rows.
    The optional complete frontier additionally needs supported coverage and
    no unresolved rows. Empty supported set has no numeric marginal bounds.
    """
    if type(relation) is not CompassionRelation:
        raise TypeError("report requires CompassionRelation")
    if any(type(n) is not int or n < 0 for n in (max_plans, max_cells)):
        raise ValueError("limits must be nonnegative integers")
    scope = relation.scope
    counts = {"plans": len(relation.plans),
              "cells": len(relation.plans) * max(len(scope.recipients), len(scope.shells)) * 4}
    result = {
        "classification": "FRAME",
        "counts": counts,
        "limits": {"plans": max_plans, "cells": max_cells},
        "computation_status": "NOT_EVALUATED_LIMIT",
        "scope": None,
        "scope_findings": None,
        "coverage": None,
        "rows": None,
        "supported_frontier": None,
        "complete_frontier": None,
        "marginal_extrema": None,
        "marginal_extrema_jointly_attainable": None,
        "assessment_status": "UNKNOWN",
        "authorizes_external_action": False,
        "ethical_net_value": "UNKNOWN",
        "phenomenal_experience": "UNKNOWN",
    }
    if counts["plans"] > max_plans or counts["cells"] > max_cells:
        return result
    scope_findings = {name: getattr(relation, name) for name in
                      ("recipient_identity", "units_comparable", "correspondence")}
    rows = [_plan_row(p, scope_findings) for p in relation.plans]
    supported = [(p.key, _vector(p)) for p, r in zip(relation.plans, rows, strict=True)
                 if r["status"] == "SUPPORTED"]
    frontier = [
        {"plan": key, "coordinates": _coordinates(scope, vector)}
        for key, vector in supported
        if not any(_dominates(other, vector) for _, other in supported)
    ]
    unresolved = any(r["unknown_by"] or r["conflicted_by"]
                     for r in rows if r["status"] != "EXCLUDED")
    global_support = all(e.state is EvidenceState.SUPPORTED
                         for e in scope_findings.values())
    has_conflict = (any(e.state is EvidenceState.CONFLICTED for e in scope_findings.values())
                    or relation.coverage_complete.state is EvidenceState.CONFLICTED
                    or any(r["conflicted_by"] for r in rows))
    completeness = (global_support and not unresolved and not has_conflict
                    and relation.coverage_complete.state is EvidenceState.SUPPORTED)
    extrema = None
    joint = None
    if supported:
        vector = tuple((max if i % 4 in (0, 2) else min)(v[i] for _, v in supported)
                       for i in range(4 * len(scope.shells)))
        extrema = _coordinates(scope, vector)
        joint = any(v == vector for _, v in supported)
    result.update(
        computation_status="EVALUATED",
        scope=_json_exact(scope),
        scope_findings={name: _json_exact(e) for name, e in scope_findings.items()},
        coverage=_json_value(relation.coverage_complete),
        rows=rows,
        supported_frontier=frontier,
        complete_frontier=frontier if completeness else None,
        marginal_extrema=extrema,
        marginal_extrema_jointly_attainable=joint,
        assessment_status=("CONFLICTED" if has_conflict else "SUPPORTED" if completeness
                           else "UNKNOWN"),
        frontier_scope="COMPLETE_DECLARED_RELATION" if completeness else "SUPPORTED_LISTED_ONLY",
        marginal_scope="SUPPORTED_LISTED_ONLY",
    )
    return result
