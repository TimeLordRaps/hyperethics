"""FRAME bridge to the actual finite L4 ConsentModel.

Moral judgments, given consent, counterfactual consent and frame determination
remain distinct. This is a read-only projection of a valid native model, not
a grounding of real minds, a consent detector or an operational authorization.
"""
from __future__ import annotations

from dataclasses import dataclass

from . import consent
from .collective_agency import CollectiveFinding, CollectiveMoralAgency, compose
from .formation import Evidence, EvidenceState
from .ground import _name


@dataclass(frozen=True, slots=True)
class ProvisionLink:
    """One actor's medium, grantee and provision, with supplied correspondence.

    The moral recipient is not necessarily the grantee: a forest may receive
    protection but consent to a provision is between minds.
    """

    agent: str
    giver: str
    grantee: str
    provision: str
    correspondence: Evidence = Evidence()

    def __post_init__(self) -> None:
        for name in ("agent", "giver", "grantee", "provision"):
            _name(getattr(self, name), name)
        if type(self.correspondence) is not Evidence:
            raise TypeError("correspondence must be Evidence")


@dataclass(frozen=True, slots=True)
class CollectiveConsentLink:
    """An exact collective proposition, L4 snapshot and declared frame binding.

    An incomplete correspondence is allowed and reported; it cannot establish
    attribution. Native authority is determined by the actual L4 system map.
    The claim that this collective authors that authority is independent.
    """

    collective: CollectiveMoralAgency
    proposition_key: str
    native: consent.ConsentModel
    system: str
    links: tuple[ProvisionLink, ...]
    frame_correspondence: Evidence = Evidence()
    collective_authorship: Evidence = Evidence()

    def __post_init__(self) -> None:
        if type(self.collective) is not CollectiveMoralAgency:
            raise TypeError("exact CollectiveMoralAgency required")
        if type(self.native) is not consent.ConsentModel or not consent.is_model(self.native):
            raise ValueError("valid native L4/L3/L1 model required")
        if self.proposition_key not in {p.key for p in self.collective.propositions}:
            raise ValueError("unknown proposition")
        if self.system not in self.native.systems:
            raise ValueError("unknown native system")
        if type(self.links) is not tuple or any(type(x) is not ProvisionLink for x in self.links):
            raise TypeError("immutable ProvisionLink tuple required")
        if any(type(e) is not Evidence for e in (
            self.frame_correspondence, self.collective_authorship
        )):
            raise TypeError("frame and authorship findings must be Evidence")
        if len({x.agent for x in self.links}) != len(self.links):
            raise ValueError("duplicate agent link")
        if len({x.giver for x in self.links}) != len(self.links):
            raise ValueError("native giver alias; cannot count one mind twice")
        for x in self.links:
            if x.agent not in self.collective.scope.agents:
                raise ValueError("agent outside collective scope")
            if x.giver not in self.native.base.minds or x.grantee not in self.native.base.minds:
                raise ValueError("native consent roles require L3 minds")
            if x.provision not in self.native.provisions:
                raise ValueError("unknown provision")
            if self.native.system(x.provision) != self.system:
                raise ValueError("provision belongs to a different native system")


@dataclass(frozen=True, slots=True)
class NativeRungs:
    agent: str
    link: ProvisionLink | None
    attribution: str
    given: bool | None
    rescinds: bool | None
    present_state: str
    sufficient: bool | None
    converged: bool | None
    meta_consent: bool | None
    bridge: bool | None


@dataclass(frozen=True, slots=True)
class CollectiveConsentFinding:
    binding: CollectiveConsentLink
    collective: CollectiveFinding
    authority: str
    native_hyper_consent: bool
    native_responsible: bool
    native_standing: bool
    frame_attribution_supported: bool
    collective_authorship_supported: bool
    rungs: tuple[NativeRungs, ...]


def project(link: CollectiveConsentLink) -> CollectiveConsentFinding:
    """Read native predicates without rewriting them from a collective vote.

    Even a modeled present consent is not evidence of a real consent event.
    A simultaneous given/rescinds pair is preserved as unresolved chronology,
    because native L4 does not order events.
    """
    if type(link) is not CollectiveConsentLink:
        raise TypeError("expected CollectiveConsentLink")
    native = link.native
    collective = next(
        f for f in compose(link.collective) if f.proposition.key == link.proposition_key
    )
    authority = native.authority(link.system)
    pair = (authority, link.system)
    frame_bound = link.frame_correspondence.state is EvidenceState.SUPPORTED
    by_agent = {x.agent: x for x in link.links}
    rungs = []
    for agent in link.collective.scope.agents:
        x = by_agent.get(agent)
        if x is None or not frame_bound or x.correspondence.state is not EvidenceState.SUPPORTED:
            rungs.append(NativeRungs(
                agent, x, "UNBOUND", None, None, "UNBOUND", None, None, None, None
            ))
            continue
        gp = (x.giver, x.provision)
        triple = (x.giver, x.grantee, x.provision)
        given = triple in native.consent
        rescinds = gp in native.rescinds
        if given and rescinds:
            state = "BOTH_RECORDED_ORDER_UNRESOLVED"
        elif rescinds:
            state = "RESCISSION_RECORDED"
        elif given:
            state = "GIVEN_IN_MODEL"
        else:
            state = "NOT_GIVEN_IN_MODEL"
        rungs.append(NativeRungs(
            agent, x, "BOUND_IN_MODEL", given, rescinds, state,
            gp in native.sufficient, gp in native.converged_response,
            triple in native.meta_consent, (x.giver, x.grantee) in native.base.bridge,
        ))
    authored = pair in native.hyper_consent
    return CollectiveConsentFinding(
        link, collective, authority, authored, pair in native.responsible,
        pair in native.standing, frame_bound,
        frame_bound and authored and link.collective_authorship.state is EvidenceState.SUPPORTED,
        tuple(rungs),
    )
