# The Geometry of Compassion: prospective agency and patienthood

**[FRAME] Research extension, 2026-12-22.** This note and the
`hyperethics.compassion` implementation supply a finite candidate, not an
alteration of the L0–L4 axiomatics or an adopted measure of moral worth. The
[existing joint-relation design](measurement_supply.md#finite-joint-relations-checkpoint-48)
and its conditional finite arithmetic distinguish joint attainability,
coverage, evidence and marginal extrema. This extension uses the same
pattern and the exact four-state `Evidence` type, but does not assert that
an exploration-space gain is identical to a welfare gain.

## Relationship to the local love operator

The [historical love-operator branch](https://github.com/TimeLordRaps/hyperethics/blob/36268f5ff3af638e95e124c4c9f8048e8a099bff/docs/love_operator.md) already distinguishes
receiver-side contribution, ability (maximum proportion one can give),
decision (what one chooses to give), a nonnegative-lift floor and consent.
It separates offered from received love and describes relational coherence
and the risk of in-groups. Its functional/subjective distinction is explicit:
what lands does not establish what is felt.

The new model records two non-fungible categories of possible receiver-side
effect: **direct welfare** and **capacity to provide care in turn**. Each has
gain and loss channels. The latter can be a candidate bridge to the love
operator's receiver-capacity contribution if a separately assessed baseline,
units, and receiver correspondence are supplied. No lift formula, resonance
model, romantic/sexual dimension, final moral-value semantics, transfinite
growth mechanism or empirical distribution is imported or asserted.

The current L2 is the three-axis WillPoint: Time × Relation(Q) × Invariance.
A proposed actor's point and a finite compassion plan are separate typed
objects. A **FRAME** bridge could assess that a stated will corresponds to a
particular possible plan, but it requires independent source evidence, and the
compassion assessor does not infer that correspondence from a will coordinate.
Future orientation does not establish feasible effects, intention, consent or
authority. The recipient shells are a partition of recipients, not the
relation axis of a will; no shell index is a moral weight. L3's representation of another mind is not proof of
experience or care. L4's separation of consent, meta-consent and standing
rules out treating an anticipated assent or a charitable purpose as a grant of
authority.

## Typed objects and independent evidence

- `CompassionScope`: one actor, context, explicit baseline, finite pair of
  time coordinates with declared unit, common exact rational resource budget and
  its unit, welfare unit, capacity unit, declared ordered disjoint shell labels,
  and immutable recipient roster. These shell labels describe the actor's
  social or relational distance; they do not determine moral status or weights.
  Each distinct key has exactly one shell. Detecting semantic aliases under
  different keys requires separately supported recipient identity.
- `Recipient.patienthood` is a supplied finding independent of the recipient's
  giving, estimated lifetime, resources, shell membership or the actor's
  behavior. It is never used to multiply, gate or discount numerical benefits.
  In particular, missing or uncertain patienthood evidence cannot be converted
  to zero worth or a license to violate the person's protections.
- `RecipientOutcome`: direct welfare gain/loss and downstream care-capacity
  gain/loss, all exact nonnegative fractions in their own channels. Each row
  has independently assessed effect, consent and protection-floor findings.
  A rejected or rescinded consent is an explicit REFUTED finding. The ordinary
  permitted-help domain does not infer consent from an inability to respond;
  any alternative justified authority route requires a separate model and is
  outside this frame. Even a declared zero amount is not proof of no contact; the ordinary frame conservatively requires a consent finding for every listed recipient. A floor finding assesses an independently declared
  non-fungible safeguard for that person; neither aggregate benefit nor
  another recipient's gain can compensate for REFUTED. This is a general
  protection concept, not an identification with the love operator's
  particular nonnegative-lift floor.
- `CompassionPlan`: one **joint** alternative, same scope, exactly one complete
  outcome per recipient, cost of the complete plan, feasibility and permission.
  An assessed authority finding is retained separately and cannot supply
  missing permission. Observed conduct is a separate supplied proposition,
  not a substitute for feasibility, realized effects, authority, consent or
  subjective experience. A plan label does not assert actual execution or
  observed benefit.
- `CompassionRelation`: finite alternatives, with independent identity,
  unit comparability, contextual correspondence and coverage findings.
  Comparing two receivers' quantities within one channel requires explicit
  calibration. Different channels never share a unit implicitly. A finite
  enumeration is not a proof of relevant alternative coverage.

The report is [FRAME], never an empirical detector or action command. It
preserves every declared row, including exclusions and uncertainty. A plan
is supported only when all required findings are SUPPORTED and cost is at
most the common budget. REFUTED gates or an exceeded budget exclude it;
otherwise conflicts stay CONFLICTED and unknowns stay UNKNOWN. A refutation
does not erase another conflicted facet. These are supplied findings, not
authentication of their cited sources.

## The finite geometry

For scope shells \(S_1,\ldots,S_k\) and one plan \(p\), let
\(V(p)=(W_j^+,W_j^-,C_j^+,C_j^-)_{j=1}^k\), where each coordinate sums the
corresponding receiver-side amount over the unique members of the shell.
The signs label separate gains and losses; no subtraction or exchange rate
between them is assumed. Distinct plans share the same unit interpretations
and horizon. For the supported plans only, \(p\) dominates \(q\) when every
gain coordinate is at least as large, every loss coordinate is at most as large,
and at least one inequality is strict. Nondominated supported rows are the
reported supported frontier. The componentwise extrema preserve only the
listed supported range; an independent joint-attainability flag exposes
whether their ideal corner occurs in one supported row. No point is selected
as best action.

The complete declared frontier is withheld unless correspondence, identity,
unit comparability and coverage are supported and all nonexcluded rows are
settled without conflicting evidence. Empty supported rows provide no
numerical bounds; a complete declared empty relation is not a zero capacity
or a universal impossibility. The finite evaluator has declared row/cell
limits and returns NOT_EVALUATED_LIMIT rather than a partial frontier.

Long-horizon potential can be a sequence of separately specified scopes; no
rank may be inferred from expected remaining life. Compare a shared fixed
horizon alongside any lifetime estimate. Access to time, health, resources,
and permission is context, not inherent worth. Actual effects and observed
conduct should be independently assessed longitudinally before interpreting
this as reliable agency. The model does not infer an individual transition
or intention from a single observed-conduct flag.

## Worked synthetic fixture

The common resource budget is 6; all five rows declare total cost 6. The direct
welfare gains are illustrative, and all other channels are set to zero with
stipulated support except where noted:

| Plan | Near | Far | Status |
|---|---:|---:|---|
| Near | 6 | 0 | SUPPORTED |
| Balanced | 3 | 3 | SUPPORTED |
| Far | 0 | 6 | SUPPORTED |
| Refusal | 6 | 6 | EXCLUDED: consent REFUTED |
| Uncertain | 4 | 4 | UNKNOWN: effect unresolved |

All three supported rows are nondominated; each marginal maximum is 6, but
their conjunction (6,6) is not among the supported rows. The tempting row
remains excluded even if its numerical effect would dominate. The unresolved
row remains in the record, so the complete frontier is withheld. Changing
only the capacity-building channel or imposing a loss demonstrates additional
incomparability without inventing cross-channel compensation.

## Reproduction and proof boundary

```console
python -m pytest tests/test_compassion.py
cd lean4
python audit.py
```

The tests verify the fixture, exact rational serialization, bounds, malformed
and duplicate identity input, cross-scope mismatch, distinct evidence states,
patienthood/authority/observed-conduct separation, protection gates, and a
512-subset exhaustive two-coordinate optimizer oracle. The Lean
`Hyperethics.Compassion` module supplies conditional coordinate dominance,
gate-exclusion, authority and observation separation, and marginal-corner
lemmas, with dependency reports in the existing audit. Its numerator/Boolean
finding model is not a theorem of refinement of Python, not an empirical
measurement and not a derivation of moral truth. None of the five native
layers is changed or discharged.

Open: a well-identified calibration of welfare and capacity channels;
empirical transition correspondence; whether particular recipients experience
benefit; causal attribution; availability and distribution of resources;
reliability under changed contexts; uncertainty in long-run prospects; fully
specified necessity/authority exceptions; ethical aggregation; and independent
evaluation against established measures such as the [Moral Expansiveness Scale
(Crimston et al., 2016)](https://doi.org/10.1037/pspp0000086). Moral circles and
care are established research topics; the candidate contribution here is the
joint, time- and resource-bound, consent- and evidence-constrained relation.
