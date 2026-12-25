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
