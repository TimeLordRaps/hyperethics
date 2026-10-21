# Proposed formative responsibility principles

**[FRAME] Research proposal, checkpoint 32.** The user's declarations make the
conditions that form a person ethically relevant, while recognizing that an
authority can inject unnecessary chaos without negative intent. This proposal
adds explicit normative premises to explore what should follow. They are neither
user-adopted axioms nor deductions from the existing layers.

## Four questions with different subjects

| Question | Meaning here | What it does not establish |
|---|---|---|
| Causal attribution | This actor or practice contributed to the specified outcome | Intent, blame, exclusive cause or a quantified share |
| Answerability | A reason to seek an account and engage in review through a safe, proportionate process | Punishment, compelled confession or authority standing |
| Repair | A reason to pursue a specific authorized and proportionate corrective possibility | Guilt, permission to contact affected people, or an unlimited debt |
| Culpability | A normative judgment about blameworthiness under declared criteria | A value supplied by harm, causation or agency alone |

The same actor may be both shaped by prior harm and a contributor to later harm.
An authority and the person it affected require separately bounded assessments;
their responsibilities need not form a fixed quantity that one party takes from
the other. This proposal supplies no percentage allocation.

## Proposed principles and their ancestry

1. **Keep consequences visible.** Formative explanation does not subtract the
   harm experienced by another person. This preserves the existing case reports.
2. **Make genesis relevant.** Supported formative contribution requires examining
   its effect on knowledge, control and meaningful alternatives. Exposure or
   adversity alone does not prove any particular impairment. Later available
   choice does not erase earlier formation. This develops the user's asymmetry.
3. **Answerability need not await malice.** Supported contribution to harm supplies
   a presumptive reason for an account when a safe, proportionate process is within
   the contributor's capacity. This is an additional normative premise motivated
   by the nonmalicious-authority case, not a consequence of causation alone.
4. **Repair has its own gates.** Contribution to harm supplies a presumptive reason
   to pursue a feasible, authorized and proportionate corrective route. These
   conditions concern a specific proposal and its affected parties. They do not
   license unilateral intervention. A supported repair route can involve permitted
   assistance even when the contributor cannot personally participate in an account.
5. **Do not turn formation into automatic verdicts.** Adversity does not by itself
   erase answerability; comfort does not by itself create blame. Neither assertion
   denies differences in formative benefit or burden, or settles relative culpability.
6. **Repair does not purchase standing.** Accepting responsibility or offering a
   remedy does not confer authority over the affected person or system. This
   preserves Layer 4's explicit non-derivation from responsibility to standing.

These are defeasible proposed reasons, not mandatory action commands. A demand
for an account can itself create unnecessary chaos: incapacity, coercion, privacy
and disproportional burden can block the proposed route. Refutation of one route
does not prove that every form of answerability, repair or assistance is absent.

## Finite comparison of candidate rules

The [experiment](../scripts/responsibility_countermodels.py) uses nine hypothetical,
fully specified Boolean propositions. They have no physical units or cardinal
moral magnitudes. They are not EvidenceState values and do not convert UNKNOWN
or CONFLICTED to false.

| Input | Bounded interpretation |
|---|---|
| harm | The named harm occurred |
| contribution | This assessed party contributed to that harm |
| negative_intent | Negative intent concerning that harm was present |
| adverse_formation_contribution | Adverse formation contributed to the assessed conduct |
| comfortable_formation | Comfortable formative conditions were present; no virtue or fault implied |
| participation_capacity | A specified safe and proportionate accounting process is within the party's capacity |
| repair_feasible | The specified corrective route is practically feasible, including permitted assistance |
| repair_authorized | Necessary permissions for that hypothetical route are present; this flag grants no real authorization |
| repair_proportionate | Its expected corrective benefit and burdens justify this route under an explicitly assumed assessment |

The proposed answerability route requires harm, contribution and participation
capacity. The proposed contribution-based repair route requires harm, contribution,
feasibility, authorization and proportionality. These are sufficient screening
routes inside the proposal, not necessary conditions for all responsibility.
Malice and comfort do not determine either route. Adverse formative contribution
flags a required formation review without automatically settling its result.

Contrasting candidate rules expose what each sacrifices:

- Harm-only answerability reaches an uninvolved observer.
- Malice-only answerability excludes a capable nonmalicious contributor.
- Automatic erasure by adversity removes answerability even where participation
  is supported and meaningful agency may remain.
- Comfort-implies-answerability reaches a comfortable noncontributor.

These examples show incompatibility with the proposed principles. They do not
mathematically prove those principles morally correct. The
[recorded experiment](../validation/responsibility-countermodels.json) checks all
512 assignments for intent-invariance of the two proposed routes and preservation
of repair gates. [Tests](../tests/test_responsibility_principles.py) inspect the
named counterexamples and independently check the claimed distinctions.

Reproduce with `python scripts/responsibility_countermodels.py`.

## Shared harms and competing responses

**[FRAME] checkpoint 35 proposal:** distinguish an individually supported reason
from a jointly admissible response plan. The existing route report evaluates one
proposal in its declared context. Repeating that result for several proposals
does not establish that their combination retains feasibility, permission or
proportionality. This is a composition obligation, not a reason to erase the
individual findings.

Three independent counterexamples constrain the next implementation:

1. **Shared capacity:** three simultaneous responses each require one capacity
   token from a common pool of two. Each response and every pair fits; the triple
   does not. A token is an indivisible hypothetical resource unit, not a measure
   of guilt, suffering or worth. The example excludes replenishment, sharing and
   sequencing. A changed schedule requires a new assessment.
2. **Overlapping targets:** two proposals address the same stipulated loss.
   Counting proposal-target occurrences twice does not create a second loss.
   Conversely, shared targets alone do not make the remedies redundant: they may
   perform complementary work. Proposed coverage establishes no completed repair.
3. **Context-dependent permission:** permission for either of two alternative
   interventions need not permit both together. Separate permission findings do
   not settle permission for the combined plan. A Boolean resource screen cannot
   supply that missing finding.

The [experiment](../scripts/responsibility_countermodels.py), run with
`python scripts/responsibility_countermodels.py --composition`, enumerates all
64 support/selection assignments for three routes. The
[acceptance tests](../tests/test_response_composition.py) compare the output to an
independent set oracle and inspect the pairwise/triple and overlapping-target
counterexamples. **[FORM]** These are finite consequences of the stipulated
model only. Permission remains UNASSESSED; no plan is automatically selected.

For all three supported routes, each two-route subset is maximal by inclusion:
adding a remaining route violates the capacity constraint. Maximal does not mean
best, fair or obligatory. The empty selection passes the resource screen but
does not establish that any responsibility has been discharged.

**[FRAME] checkpoint 36:** [response_plan.py](../src/hyperethics/response_plan.py)
implements exact-plan conditional assessment. `HarmTarget` declares a key and
meaning; each `PlanEntry` binds an existing `RouteAssessment` to a target.
`ResponsePlan` binds nonempty target and entry tuples, a key and execution context.
Proposal and target keys must be unique in the plan; every target must be used
and every entry must name a declared target. Shared targets are allowed. Their
mapping is reported without summing harm or claiming completed repair.

Tuple order is a conservative identity convention, not a priority ranking or
inferred chronology. Reordering entries or targets, changing membership, context,
an individual finding, party, harm or response invalidates reuse of the old
`ResponsePlanAssessment`. A newly constructed assessment is a new claim;
copying evidence references does not authenticate it.

Five independent supplied findings gate the whole plan: `context_applicability`
(individual assessments remain applicable together), `harm_correspondence`
(declared target mappings correctly represent the named harms),
`joint_feasibility`, `joint_permission`, and `joint_proportionality`.
None is inferred from individual or pairwise findings. The four evidence states
remain SUPPORTED, REFUTED, UNKNOWN and CONFLICTED. The existing conjunction policy
applies: a refuted prerequisite determines a refuted screen while raw conflicts
remain visible. Individual NOT_APPLICABLE routes refute only the requirement
that every chosen route has support; their original status is retained.

`response_plan_report(plan, assessment)` preserves all individual route reports
and raw joint findings. A SUPPORTED `combined_route_screen` is conditional on
the proposed principles and supplied evidence; it establishes no best plan,
culpability, duty discharge or permission to act. No plan is selected.
[Acceptance cases](../tests/test_response_plan.py) cover exact binding, shared
targets, the independent joint gates, all 64 joint feasibility/permission/
proportionality state combinations, and the pair-to-triple reuse counterexample.

**[FRAME] checkpoint 37:** [response_resources.py](../src/hyperethics/response_resources.py)
adds a computed simultaneous resource witness. `ResourcePool` names a capacity
and unit; `ResourceDemand` binds each proposal's allocation to that pool.
Quantities are nonnegative integer counts of the pool's declared quantum, not
rates, scores or harm magnitudes. Fractional physical quantities require a suitable
declared quantum before input; the implementation performs no unit conversion.
Every proposal/pool cell is explicit, including zeros. Missing, duplicate or foreign
cells reject construction. Resource totals are calculated separately for each pool;
surplus in one resource cannot offset a shortage in another.

`SimultaneousResourceWitness` binds the entire exact plan, pools, matrix and three
findings: model applicability, support for exact quantities, and resource-domain
coverage. Applicability includes simultaneous additive exclusive allocations,
correct units and correspondence, with no sharing or replenishment. Quantities
must be exact under those assumptions; uncertain bounds are not silently treated
as exact values. Integer arithmetic preserves a one-unit overload even at large
scales. The arithmetic result remains visible separately from its interpretation.

`resource_report(plan, witness)` reports capacities, demands and signed residuals
in each pool's unit. Refuted or unknown model/quantity premises yield UNKNOWN
resource constraints; they do not establish impossibility. Conflicted findings
yield CONFLICTED and remain visible. Under supported premises, any known overload
refutes resource constraints even with unknown coverage. A positive result requires
supported coverage; an incomplete non-overloaded list yields UNKNOWN. Overall
feasibility remains UNKNOWN because non-resource conditions are outside this model.

`resource_plan_report(plan, assessment, witness)` preserves both existing plan and
resource reports. Supported whole-plan feasibility alongside an established
resource overload yields an explicit CONFLICTED combined screen. Adequate resources
do not contradict refuted whole-plan feasibility: other constraints may fail.
Resource support supplies no missing permissions, proportionality or moral priority.
The [resource acceptance tests](../tests/test_response_resources.py) exercise all
135 small three-route demand/capacity combinations, pairwise-versus-whole overload,
coverage, exact binding, resource separation and dimension-preserving scaling.
These tests establish exercised computational behavior, not empirical applicability.

**[OPEN]** Context is declared text, not a computed schedule. Sequential allocation,
overlapping effects and changing capacities still require assessed semantics.
Renamed semantic aliases are not detected, and harm identity is supplied rather
than independently established. Allocation among contributors requires additional
normative premises; no equal split or fixed pool of responsibility follows from
common causal involvement.

This matters for formative chaos: a person and an authority that shaped their
conduct can both be relevant to a harm without one person's contribution erasing
the other's, and without their two assessments doubling the affected person's
loss. Repair should not itself impose a new unassessed collective burden.

## What remains open

**[FRAME] checkpoint 33:** `ResponsibilityProposal` now binds an exact
ResponsibilityProfile, key, kind (`answerability` or `repair`), named party,
harm definition and response description. `RouteAssessment` binds all findings
to that entire proposal. `responsibility_route_report(proposal, assessment)`
rejects changed parties, harms, responses or profiles. Constructing a new assessment
is a new claim, not authentication of copied evidence references.

The report preserves the complete profile and each four-state finding. Named-harm
occurrence and the named party's contribution are supplied separately; neither
the profile's aggregate harm nor an authority's formative contribution supplies
them automatically. The causal targets differ. Party is an explicitly declared
referent, not automatically the profile's subject or its authority.

Answerability uses occurrence, contribution and participation capacity; repair
uses occurrence, contribution, feasibility, authorization and proportionality.
The normative-applicability finding then gates the factual conjunction. Supported
applicability exposes that result; UNKNOWN and CONFLICTED remain so, and REFUTED
applicability yields NOT_APPLICABLE rather than a contrary moral verdict. Factual
conjunction uses the existing EvidenceState policy: any refuted required premise
refutes this sufficient route, while raw conflicts remain explicit in
`conflicted_findings`. All responsibility is not thereby refuted.

Every report labels the principle PROPOSED and states that it authorizes no external
action. Authorization evidence describes the specific hypothetical response and
does not grant this assistant permission to contact, intervene or transact.
The [route tests](../tests/test_responsibility_routes.py) cover all 64 complete
assignments to the six factual gates for both routes, individual unknown/conflicted
premises, exact binding and nonmalicious authority without inferred harm contribution.

**[OPEN]** This implements conditional evaluation of the proposal; it does not
validate its normative truth, authenticate evidence, or resolve the following gaps.

Proportionality, competing obligations, reasonable ignorance, impaired control,
shared institutions, alternative bases for assistance, and the conditions for
excuse or culpability require further normative work. There is no cardinal penalty
or duty allocation and no legal rule. Actual authority, affected-party permission,
and evidence must remain separately established.

The application does not identify these notions with `norm-responsible` or
`op-responsibility` in [Layer 4](../L4_consent.hm). That layer's responsibility
content and standing obligations remain open. Producing this proposal does not
close the larger hyperethics objective.

## Paired formative conditions and the same act — checkpoint 90

**[FRAME]** A [cross-history regression](../tests/test_responsibility_profile.py)
holds the act, supported harm, consequence awareness and behavioral control
fixed while changing one synthetic formative episode. One history has supplied
unnecessary authority-induced chaos and a supported candidate path to the
wrongdoing. The other has refuted chaos findings and supported pleasure of
order and comfort of opportunity. The recorded joint history pattern differs;
neither report cancels the harm, and neither infers culpability or exculpation.

**[OPEN]** This establishes a distinction among supplied formative records,
not the user's stronger claim of an actual difference in total life impact.
That requires causal validation, temporal and interaction scope, and a
justified rule connecting formative history to relative responsibility or net
effect. Equal evidence states for one act do not prove equal harm magnitudes,
and different formative paths do not by themselves choose a different repair
or accountability route.
