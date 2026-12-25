# Collective moral agency and the Hyperlaw seam

**FRAME, 2026-12-25.** This is a first-class Hyperethics application, not an
additional primitive of the five native layers. It does not prescribe a unique
moral doctrine. The user-stated direction is that agents self-justify their
moral judgments; the collective of those agencies constitutes the overall
moral system. A recipient may be protected without first being a moral
patient. Rights may be established through collective commitments rather than
inferred as intrinsic properties from a consciousness label.

## Composition

Fix a context, ordinal time, explicit nonempty agent roster and recipient
roster. A proposition identifies a recipient, a particular conduct and whether
that conduct is required, forbidden or permitted. An individual judgment
binds all of these to one agent, their stated reason and their position:
support, oppose or explicit abstention. Its attribution is separately
evidenced. A commitment to support the proposition is independently recorded.

The scope is part of every judgment. Duplicate current judgments and
out-of-scope agents, recipients or propositions are rejected. Changes over time
require a new scope. There is no presumption that every possible agent is in
the declared roster; independent identity and roster-coverage findings are
required before reporting unanimity over that roster. A missing judgment is
not abstention, and an unverified judgment is not counted as an established
position. A supported dissent remains visible even when other records are
missing. Neither majority nor a large giving capacity overrides a minority
judgment. The relation preserves every stated reason, not just the counts.

In code, `compose(CollectiveMoralAgency(...))` returns one finding for each
proposition. Unanimous support requires supported identity and coverage,
and an attributed supporting judgment from each declared agent. A shared
commitment additionally needs independently supported commitment on every
row. This is one explicit agreement criterion, not a universal decision
rule. Neither a collective position nor a shared commitment constitutes an
action permission, a measure of worth, an authenticated signature, an
enforceable right or a proof of moral truth.

`Recipient.patienthood` is optional metadata (`None` means no such framework
annotation, which is not a claim of absence). Changing or omitting it leaves
the agreement and commitment calculation unchanged. Recipients need not
themselves be agents. This is a different type from the existing finite
compassion geometry's recipient assessment: the original geometry can still
consume an independent patienthood finding when that framework elects to
supply one. Its finite benefit/capacity frontier does not choose a moral
recipient or a best action.

## Connection to Will, Love, Compassion and Consent

- L2 Will supplies the conceptual source of agent dispositions and decisions;
  this FRAME does not identify an agent's reported reason with its actual
  invariant will.
- The love operator differentiates ability, utilization and receiver effect.
  Collective composition represents what agents decide to protect; the
  geometry of compassion represents separately assessed prospective effects.
  A rock may be the subject of an agent's protection judgment without being
  assigned a phenomenal welfare or a capacity to give love.
- L4 Consent and existing permission, protection-floor and effect evidence
  remain separate. Collective agreement, self-justification, or a public
  protection claim never bypasses another person's consent or establishes
  authority by itself. A law or constraint may conflict with an individual
  agent's morality; that disagreement is represented, not erased.

## Hyperlaw boundary

The candidate law interface represents confinement operations: require or
forbid a specified conduct, within a jurisdiction, with a declared consequence.
The rule binds the exact collective proposition, including its operation and
conduct, so a prohibition cannot be exchanged for an obligation. A declaration
of permission is not a confinement operation. Enactment, legal authority,
applicability and effectiveness are independent findings; group agreement
alone does not enact law. Actual law can exist without unanimous moral
approval. The schema is a candidate foundation for Hyperlaw, not legal advice,
a jurisdiction-specific legal model or authority to impose a consequence.

A case associates a rule and subject with an ordinal time and independent
findings of jurisdiction, effective rule, whether specified conduct actually
occurred, and whether a declared consequence was observed. Only supported
enactment, authority, jurisdiction, effectiveness and occurrence/nonoccurrence
settle a confinement case. A supported prohibition with supported conduct
is noncompliant; a supported requirement with supported conduct is compliant.
Refuted prerequisites are reported as not applicable; unknown or conflicted
ones with no refutation remain unsettled. All source findings are retained.
Compliance is not moral approval, and observed consequences are not proof of
noncompliance. No penalty is executed or inferred as justified by this module.

The canonical native governance amendment implementation remains
`hyperethics.laws`. A `GovernanceLink` checks a proposed governance law using
its existing `operational_enact` gate with independent authorization evidence
bound to the exact pre-state and successor. Correspondence of the confinement
rule to that amendment is separately supplied. A native model success does
not assert real-world enactment, and unanimous moral agreement is not used
to manufacture amendment consent.

## Verification and open obligations

Run `python -m pytest tests/test_collective_agency.py` and the Lean audit.
The finite theorem model proves non-vacuity, independence from patienthood,
dissent/missing/unattributed/noncommitted cases and the separation of
collective approval from law applicability. It is not a Python-to-Lean
refinement proof and does not authenticate evidence or prove moral truths.
Further work: actual identity and authority bindings, decision rules for
non-unanimous groups, conflict between scopes, temporal revisions, procedure
and appeal, independently observed enforcement, interoperability with native
L4 consent and the exact existing love/compassion operators.



## Native L4 binding (checked finite model)

The collective relation can now be projected through the existing
`hyperethics.consent.ConsentModel` using `collective_consent.project`. Every
link declares an exact collective proposition, native L4 snapshot and native
system. An actor may have a scoped `ProvisionLink` identifying a giver medium,
a grantee medium and a provision; both must be native L3 minds, the provision
must belong to the selected system, and the same giver may not be counted
under two agent identities. The moral recipient may be a forest, a rock or a
person; it is not automatically the grantee. Missing or unsubstantiated links
do not assign any native consent predicate to an agent. The projection checks
all native L1/L3/L4 axioms first and treats correspondence as supplied evidence,
not authentication.

- **Consent:** read the exact directional `consent` triple, and read the
  separate giver/provision `rescinds` pair. If both are recorded, chronology
  is unresolved: native L4 does not yet order acts. Neither a collective
  commitment nor a predicted choice supplies actual consent.
- **Meta-consent:** read the exact `meta_consent` triple, sufficiency and
  convergence predicates. These remain independent of the actual gift and
  of the agent's stated moral position. The native model enforces the
  one-way information/convergence/bridge requirements.
- **Hyper-consent:** obtain the system's native authority via its existing
  total `authority_of` map and read the `hyper_consent` pair. Attributing
  that authority to the collective requires a separate authorship finding
  and frame correspondence. Native responsibility and standing are read
  independently: even an authored frame with a responsible authority can
  lack standing. A collective vote never manufactures standing.

`law_bridge.assess_with_consent` binds a confinement case to the exact same
collective proposition, and carries the legal assessment and native consent
projection side by side. The jurisdiction-to-frame correspondence is
independent; compliance does not provide consent, and even modeled standing
never authorizes actual enforcement.

The Lean `CollectiveConsent` module imports the existing **finite**
`ConsentModels` and `CollectiveAgency` structures. It checks a concrete
valid native countermodel where a unanimously committed collective coexists
with meta-consent but no given consent, and where its independently attributed
authorship coexists with responsibility but not standing. It also verifies
a valid native model recording a gift and rescission simultaneously, without
asserting temporal precedence. These are structural proofs and countermodels,
not additional abstract L4 axioms, proof of Python refinement, or
inferences about real-world agent identity, free will or consent.
