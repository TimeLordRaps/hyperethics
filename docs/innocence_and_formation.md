# Innocence, authority, and formative asymmetry

Status: **[FRAME] proposed assessment extension**, implemented in
[`hyperethics.formation`](../src/hyperethics/formation.py). This is not a sixth
grounded layer, an empirical detector, or a measure of moral worth. The five
existing layers keep their declarations. No sibling repository is required.

## User declarations and interpretation

Tyler supplied these statements in the conversation that initiated this work:

> Map out where innocence fits into hyperethics, I feel like we can define it
> as a mind uncorrupted by disrupted chaos from authorities who misuse power.
> The more untainted one is and shielded from the reality of the world the more
> innocent they are.

> But an authority may be injecting unnecessary chaos and not have a negative
> intent, similar to https://github.com/TimeLordRaps/taxonomy-of-deception

> Also those who wrong do because their experience is shaped by said chaos is
> inherently differently impacted at net than someone who's life is not shaped
> by that chaos and instead shaped by the pleasure of order and comfort of
> belief in opportunities to expand their horizons

The first statement proposes a definition, the second removes negative intent
as a necessary condition, and the third puts unequal formative experience into
the account. They do not supply a numerical measure, a causal discovery method,
or an exchange rate between burdens and positive experiences.

**[FRAME] Adjacent analogy:** The public
[Taxonomy of Misrepresentation](https://github.com/TimeLordRaps/taxonomy-of-deception)
separates evidence of a misleading effect from the additional evidence needed
to classify intentional or strategic deception. Here the parallel caution is
to assess authority-induced chaos and the authority's intent separately.
Neither taxonomy supplies Hyperethics' causal or normative findings, and this
analogy does not identify their predicates.

**[FRAME]** The net comparison must also avoid counting one change twice.
Gaining access to a named course may itself be the specified ability to pursue
it, or access may enable a distinct later capacity. The
[cross-component cases](../tests/test_capacity_opportunity_overlap.py) show
that identical reported differences do not identify which reading holds.
Comfortable belief in expanding horizons, actual opportunity, developed
capacity, conduct, harm and responsibility remain separate propositions.
The [three finite mechanisms](../scripts/capacity_opportunity_countermodels.py)
make the capacity/opportunity distinction refutable: ordinary paired records
can agree whether a reported ability is current access in disguise, a learned
ability from earlier access, or an ability supplied by background conditions.
Separate access probes distinguish those stipulated equations, not any actual
person's causal history or net impact.
The [target-identity countermodels](../scripts/effect_identity_countermodels.py)
add a different ambiguity: identical access and ability reports can name one
outcome twice or two distinct but dependent outcomes. Even changing the ability
*report* does not establish a second target. This is why the formative comparison
keeps an effect count and actual net result open until target meaning and evidence
are assessed separately.

**[FRAME] Implemented reading:** bounded innocence is preservation, throughout a
specified formative interval, of freedom from corruption by unnecessary
authority-induced chaos. This is a proposed operational slice of the statements,
not their exhaustive formalization. The bounded partial comparisons and
snapshot restoration below extend it; a general measure of innocence,
shielding semantics, causal recovery, and net impact remain open.

"Corruption" means the distortion under assessment, not the affected person's
guilt. "Chaos" and "unnecessary" are contextual findings; neither is identified
with mathematical chaos, entropy, physical noise, or all uncertainty. An
unnecessary finding needs a stated purpose, relevant burdens, feasible
alternatives and evidence. This implementation does not decide those questions.

## Placement and additional structure

The extension consumes a valid **Layer 4 (L4) consent model**, including the
**Layer 3 (L3) consciousness model** and **Layer 1 (L1) entity model** it checks.
The history subject must be one of its minds; named authorities and systems
must belong to that same model. Membership establishes neither standing nor
causal involvement. The extension does not add predicates to the creation
ground or silently order L3's `Index`.

Episode `position` is an explicitly supplied nonnegative integer ordinal with
no physical unit. Smaller means earlier within this declared history; equal
positions do not establish an earlier/later relation. Positions are not elapsed
time, age, proof of chronology, or an ordering derived from the lower layers.
The order is an additional assumption. A causal link to later conduct must
respect it, but chronological precedence alone never supplies causation.

## Separate propositions

Each episode preserves these findings independently:

| Finding | Bounded proposition |
|---|---|
| `chaos` | The specified chaos occurred in this experience. |
| `unnecessary` | That chaos was unnecessary under the stated contextual assessment. |
| `authority_contribution` | This authority contributed to that chaos. |
| `corruption` | The specified distortion of the mind occurred. |
| `chaos_contribution` | That chaos contributed to that distortion. |
| `negative_intent` | The authority had negative intent concerning this intervention. |
| `pleasure_of_order` | The person experienced pleasure in order. |
| `comfort_of_opportunity` | The person experienced comfort in belief in expanding opportunities. |
| `available_opportunity` | The relevant opportunity was actually available. |

`authority_corruption` requires the first five. `effect_with_negative_intent`
additionally requires the sixth. A benevolent or unknown motive cannot erase
an otherwise supported effect. An intentional intervention need not have a
negative intent, which is why the second result is not named "intentional
corruption." It is also not a deception classification.

### A purpose-relative alternative for unnecessary chaos

**[FRAME] checkpoint 108:**
[`AuthorityAlternative`](../src/hyperethics/authority_alternative.py) binds one
exact episode to one named alternative and a declared purpose and burden scope.
Its conditional `alternative_avoids_declared_chaos` result needs the episode's
chaos and authority contribution plus supplied findings that the alternative
fits the affected context, preserves the named purpose, is feasible and
authorized, is available for that authority to choose, causes strictly less
chaos, makes other assessed burdens no worse, covers those relevant burdens,
and rests on a valid comparison. The candidate has no physical unit or
cardinal moral weight. None of these findings is derived from a name, a
chronology, a logged-in authority, or negative intent.

The [acceptance cases](../tests/test_authority_alternative.py) support the
conditional witness with negative intent supported, refuted, unknown or
conflicted. They also show that one unavailable, impermissible or
purpose-failing candidate does not prove the original chaos necessary. A
missing burden scope or authority choice keeps this witness unknown.
The report preserves the episode's separately supplied `unnecessary` finding;
it does not silently write the candidate result into that finding or thereby
change bounded innocence. An authority may have chosen an avoidable route
without acting maliciously, but a real determination needs authenticated
sources and a defended account of purpose, affected parties, alternatives,
risks, opportunity costs and authority. Purpose preservation does not make
the purpose legitimate; lesser chaos does not alone establish ethical net or
culpability. One candidate is not an exhaustive alternative search.

**[FORM] checkpoint 109:** The
[Lean alternative-necessity model](../lean4/Hyperethics/AlternativeNecessity.lean)
defines a witness from the declared gates. One such witness refutes
*necessity relative to that frame*. A finite Boolean counterexample has no
viable candidate in a searched subset and one outside it, so search failure
cannot establish global necessity. Another counterexample removes assessed
disruption while adding an unassessed practical-option burden; a no-worse
claim lifts from the declared scope to all burdens only when coverage is
supplied. The [kernel audit](../lean4/Audit.lean) reports no axioms for the four
theorems. These are logical implications and finite counterexamples, not
evidence that any real alternative exists. **[OPEN]** No proof connects the
Lean predicates to the Python evidence states or derives an episode's
`unnecessary` finding, ethical net or culpability.

**[FRAME] checkpoint 110:**
[`EpisodeAlternativeBridge`](../src/hyperethics/episode_alternative.py) binds
the candidate to the *exact recorded episode* and requires the same purpose
and burden-scope definitions. Three independent supplied findings ask whether
the recorded `unnecessary` claim uses this definition, whether a viable
candidate suffices under it, and whether the candidate's cited sources apply
to this episode and comparison. Only then can the candidate conditionally
support `unnecessary` *under the declared definition*. A supported path and a
recorded refutation of the same claim are surfaced as a review tension; the
recorded finding is not rewritten. An infeasible, unauthorized or
authority-unchoosable candidate fails its own path without proving chaos
necessary. A different purpose, burden scope or changed episode cannot reuse
the bridge. Source locators and these three findings remain unauthenticated;
the bridge establishes neither the right ethical criterion nor actual net or
culpability. The [opposing cases](../tests/test_episode_alternative_bridge.py)
make those distinctions refutable.

**[FORM] checkpoint 111:** The
[four-state Lean translation](../lean4/Hyperethics/AlternativeEvidence.lean)
maps each of the eleven candidate gates to the narrow proposition that its
finding is `SUPPORTED`. It proves the resulting witness holds exactly when
the aggregate candidate status is `SUPPORTED`; separate finite results keep
`REFUTED`, `UNKNOWN` and `CONFLICTED` distinguishable. The
[cross-language tests](../tests/test_alternative_evidence_translation.py)
check every Python gate in every state, the declared gate inventory and the
three-input conjunction precedence. This is a correspondence for the
*supported verdict* under a supplied status mapping, not a proof that a
finding is true, its source applies, or Python and Lean are fully refined for
every nested report. The episode bridge's separate interpretation and source
gates remain necessary.

**[FRAME] checkpoint 112:** A same-locator counterexample exposed a gap in
the checkpoint 110 bridge: every supplied gate could be `SUPPORTED` while no
structured coordinate for the recorded claim existed. The bridge now takes
separate [claim coordinates](../src/hyperethics/episode_alternative.py) for
the recorded `unnecessary` finding and the candidate comparison. Each names
purpose, burden scope, comparison interval, affected population and the
definition of unnecessary. Missing either coordinate leaves conditional
projection `UNKNOWN`; an exact difference blocks it and lists the differing
fields even when a locator is shared. If a supplied definition-alignment
finding says `SUPPORTED` despite that difference, the report exposes the
tension. Matching coordinates still do not authenticate sources or make
shared references independent corroboration. The coordinates are supplied
descriptions, and text equality does not prove semantic adequacy. The
[countercases](../tests/test_episode_alternative_bridge.py) exercise all five
dimensions, missing sides, candidate rebinding and the matched-but-
unauthenticated case.

The [Taxonomy of Misrepresentation](https://github.com/TimeLordRaps/taxonomy-of-deception/blob/main/TAXONOMY.md)
supplies the adjacent evidence discipline, not a proof of this extension.
Misrepresentation and deception remain distinct from chaos and corruption.

**[FRAME] Cross-history correspondence:**
[`HistoryCorrespondence`](../src/hyperethics/history_correspondence.py) binds
two exact declared histories and one comparison purpose. It requires written
definitions for aligned scope, comparable episode ranks, common facet meaning,
and the reasons authority and system names may be omitted for that one
facet-pattern question. Five independent supplied findings assess those
definitions. Each of the nine episode findings also needs its own left and
right operational meanings and a separately supplied alignment finding;
both histories must assert complete episode coverage.
Only with the five broad, nine facet-specific and two coverage gates supported
does the report compare the ordered,
co-occurring facet states. Different names can then have the same declared
facet pattern; identical names with missing or refuted alignment cannot
establish comparable conditions. A refuted semantic gate gives
`NOT_COMPARABLE`, a conflicted one `CONFLICTED`, and missing support `UNKNOWN`.
`PRESENT` and `NOT_DETECTED` concern only that scoped recorded pattern.
Definitions and evidence locators are supplied, not authenticated. No result
establishes equivalent lives, causal impact, innocence rank, ethical net, or
relative culpability.

For example, both histories may mark `corruption` as `SUPPORTED`, while the
first means a loss of self-direction under an intervention and the second
means ordinary exposure to difficult facts. The matching state words do not
make those claims comparable; refuted meaning alignment blocks the whole
pattern comparison. Conversely, distinct words can be aligned for a stated
purpose with supplied evidence. Alignment of `authority_contribution` or
`chaos_contribution` is only alignment of the *proposition being assessed*;
it does not supply evidence that an authority or chaos actually caused the
episode. Intent, corrupting effect and later conduct remain separate.

Every finding is `SUPPORTED`, `REFUTED`, `UNKNOWN`, or `CONFLICTED`. Non-unknown
findings require evidence locators, but the program does not authenticate,
interpret or independently verify those locators. Store redacted locators,
not sensitive source material. Hypothetical examples must say they are
hypothetical. Support in this conditional calculation is not verified reality.

For a conjunction, any refuted prerequisite refutes the conjunction; otherwise
conflict takes precedence over unknown, and all supported prerequisites support
it. Original facets remain in the report even when one refutation determines
the conjunction. Thus a conflicted corruption finding is never silently erased.

## Bounded innocence and formation

The history must explicitly establish an uncorrupted baseline. To support
preservation, it must also establish complete coverage of the relevant interval,
with every candidate corrupting episode refuted. Missing episodes are not
evidence of a complete life history. Refuted coverage means insufficient
coverage, not refuted innocence. An established episode or refuted baseline
refutes preservation even when other history is missing.

This criterion cannot report recovery: corruption earlier in an interval
remains part of that interval even if a person later recovers. Nor can failure
of preservation assign wrongdoing or culpability to the subject.

### Contact with reality and the meaning of shielding

**[FRAME] checkpoint 82:** Tyler's phrase "shielded from the reality of the
world" can concern at least two propositions that the current assessment must
not silently equate: encountering difficult facts or conditions, and exposure
to unnecessary authority-induced chaos. `Snapshot.exposure` represents the
second only. There is no general world-contact field in `History`, and its
`innocence` result assesses bounded preservation from the specified corrupting
path, not how much of the world the person knows. Whether experiential shelter
is itself a degree of innocence remains **[OPEN]** rather than being decided by
the narrower implementation.

**[FRAME] Two readings of Tyler's "more innocent":** freedom from the specified
corrupting authority path and lack of contact with a specified difficult reality
are independent dimensions. The first is the bounded preservation assessment
above. The second needs a named claim or condition and its own contact evidence;
it is not a general score for how much of the world a person knows. For a fixed
interval and claim, the following four profiles are possible in the declared
model. Each row presupposes adequate evidence for its stated findings and no
conflicting baseline or coverage finding; `UNKNOWN` and `CONFLICTED` remain
possible when evidence is absent or opposed.

| Specified authority-corruption path | Accurate, relevant claim received and understood | What follows within this scope |
|---|---|---|
| All specified paths refuted, with uncorrupted baseline and complete coverage | Supported | Bounded innocence can be preserved through accurate claim contact. |
| All specified paths refuted, with uncorrupted baseline and complete coverage | Refuted | Bounded innocence can be preserved while this specified contact fails a gate. |
| Supported | Supported | Bounded innocence is not preserved, even with accurate claim contact. |
| Supported | Refuted | Bounded innocence is not preserved and this specified contact fails a gate. |

**[FRAME]** Refuted contact with one claim does not establish that an authority
shielded the person, that the person lacked other accurate information, or that
the absence of contact helped them. Protection is an intervention with its own
intent, causal, access and withholding findings. Voluntary accurate contact can
reduce shelter from a difficult fact without adding corrupting chaos; protection
can block corrupting chaos while also withholding a needed claim. The latter
may preserve the first dimension while narrowing informed opportunity. Neither
case yields a scalar degree of innocence or an ethical net. Calling both
dimensions "innocence" would require a stated ordering rule and a reason why
less contact counts as more innocence; the present model supplies neither.

**[FRAME] checkpoint 115 counterexample:** The
[three synthetic claim-contact cases](../scripts/innocence_order_countermodels.py)
hold bounded preservation supported. One has supported accurate claim contact
with a supplied choice and meaningful refusal. The other two both fail this
specified contact and therefore have the same preservation/contact pair. Yet
one of those two has refusal and revisiting available with withholding refuted;
the other has refusal and revisiting refuted with authority withholding
supported. [The acceptance cases](../tests/test_innocence_order_countermodels.py)
check the equal pair and opposed agency findings. They do not establish that
the first person chose to defer, that either was sheltered from the world in
general, or that actual consent or ethical net differed. A two-field
*description* can still be declared; equality in that projection is not
identity of formative conditions. Promoting it to a ranking of persons or
outcomes would need further scope, causal and ethical premises.

**[OPEN] Formative asymmetry and "at net":** If two people commit a stipulated
wrong, a supported chaos-to-conduct path for one and a supported order- or
opportunity-to-conduct path for the other identify different formative
mechanisms. They do not by themselves prove different total impact, equal harm,
or relative blame. An assessment must next compare named effects, test whether
they are distinct rather than one effect counted twice, justify any preferred
direction, and establish coverage of the intended net scope. Even a supported
componentwise weak order is not a strict lifetime benefit or an excuse. The
[paired-case comparison](../src/hyperethics/formative_case.py),
[conditional net contract](net_formation_contract.md), and
[information-to-conduct comparison](../src/hyperethics/information_conduct.py)
retain these gates. The 57 focused countercase checks at checkpoint 114 cover
the independent contact, protection, opportunity and comparison behavior;
they do not establish a real person's history.

The [synthetic countermodels](../scripts/innocence_exposure_countermodels.py)
make the boundary executable. One separately stipulates contact with difficult
reality while the recorded authority-corruption path is refuted and bounded
preservation is supported; world contact is **not inferred by the program**.
Another has supported protective intent and reduced exposure to authority
chaos while bounded preservation remains supported and a practical study
option is lost. Keeping that option instead leaves the protection result
unchanged. All three leave ethical net `UNKNOWN`. These cases disprove an
automatic cast from difficult knowledge to corruption, or from successful
protection to overall benefit, inside this declared model. They do not refute
Tyler's broader proposed meaning of innocence or describe an actual person.

**[OPEN] Bridge obligation:** A fuller account must define what reality the
person encountered or was shielded from; distinguish information about a risk
from direct subjection to it; assess whether the person could seek, refuse, or
revisit the encounter; identify the authority's standing, purpose and feasible
alternatives; and test effects on self-direction, informed consent and practical
opportunity. Those are separate evidence questions. Layer 4 names a mind's
exploration `Space` and asks what sufficient information and measurable
goodness or badness mean, but supplies no magnitude or order that could trade
these effects off. No simple equation of shelter, ignorance and innocence is
justified by the current layer.

**[FRAME] checkpoint 83 bridge:**
[`WorldContactCase`](../src/hyperethics/world_contact.py) now binds one exact
history episode to a declared Layer 4 provision and information-state name.
It names a claim and a direct condition separately. Accurate information
contact requires independently supplied accuracy, receipt and understanding;
decision relevance is another gate. Direct experience, choosing an encounter,
meaningful refusal, the ability to revisit it and authority withholding remain
separate supplied findings. The report retains the native model's `informed`
and `sufficient` memberships as *model records*, with no implied chronology.
It cannot verify the claim, infer that contact was voluntary, determine what
information is enough, or turn model membership into actual consent.
The report shows `episode_chaos` and `episode_authority_contribution` as
different findings; naming an authority on an episode does not establish that
it caused the chaos.

The [acceptance cases](../tests/test_world_contact.py) show that a conditionally
accurate claim can be encountered without directly experiencing its condition
or authority chaos. A direct condition and authority withholding can be
reported while accurate information contact is refuted. Even where the finite
Layer 4 model records both informedness and sufficiency, encounter evidence
can remain unknown and actual consent stays `UNKNOWN`. These are separations
inside a supplied finite case, not evidence about a real person. They leave
open whether and how informational shelter belongs in a broader innocence
relation, and whether withholding constricts an informed opportunity.

**[FRAME] checkpoint 84 integration:**
[`InformationOpportunityLink`](../src/hyperethics/information_opportunity.py)
now binds one after-episode contact to the same-history, earlier/later
comparison of a named opportunity. It requires separate findings that the
claim means the information needed for that option, that the claim is
necessary, and that the named authority's withholding contributed to the
option's loss of informedness. The before and after option remain practically
available with meaningful refusal in the positive case, so the contrast is
not silently attributed to missing means or coercion. Accuracy, relevance,
nonreceipt, lack of understanding and the two option assessments are all
explicit gates. A supported result is a *conditional supplied withholding
path*, not independent causal identification.

The [integration cases](../tests/test_information_opportunity.py) hold
protective reduction of chaos exposure fixed while varying access to an
accurate decision-relevant claim. Withholding can conditionally accompany
loss of one free informed option; preserving the claim refutes that named
path without undoing the protection. The shielding receipt keeps its own
causal-restriction finding `UNKNOWN` when that contribution was not supplied.
Losing one option can coexist with a crossing set of alternatives, and
incomplete domain coverage leaves whole-domain contraction `UNKNOWN` even
when the named loss is supported. A supplied ability to revisit the encounter
does not erase a current loss. Native Layer 4 `sufficient` membership is never used as the
claim's necessity or causal evidence. Actual consent, innocence rank and
ethical net remain `UNKNOWN`.

**[FRAME] checkpoint 85 competing routes and actor identity:** An
[`AlternativeInformationRoute`](../src/hyperethics/information_opportunity.py)
binds its substitute finding to the exact withheld claim and records an
independently specified contact. Accuracy, receipt, understanding, relevance,
substitutability, retention and an episode no later than the option observation
are separate gates. An available substitute makes a simultaneously supported
exclusive-necessity finding `CONFLICTED`; it does not assert that the option was
fully informed. Unknown route coverage and an empty route list prove no absence.
A route first encountered after the observation cannot erase the earlier loss;
a later opportunity observation can separately show recovery. An inaccurate,
unreceived or unproven substitute does not defeat the supplied necessity claim.

The withholding authority is now named explicitly, with a separate finding
that the contact's withholding concerns that actor. When shielding is present,
the report says whether the protective and withholding authority names match.
Even `SAME` does not establish that protection caused withholding or that the
authority had negative intent. These are conditional evidence relations, not
authenticated real-world accounts. Actual consent, a degree of innocence,
culpability and ethical net stay **[OPEN]**.

**[FRAME] checkpoint 87 declared-contact consistency:** A competing route
cannot be treated as cleanly available when it names the same history,
episode, provision, information state and claim as the withheld contact but
their supplied receipt or understanding findings directly oppose each other.
The route report retains both source receipts and marks that proposed
substitute `CONFLICTED`. The same locator used across *different* declared
claims does not itself create a contradiction; different locators for the
same opposed claim do not resolve one. Reference overlap is a diagnostic,
not evidence of source dependence, independence or authenticity. Literal
coordinate equality is a declared-model condition, not proof that two
real-world utterances had identical meaning. Native information sufficiency,
actual consent and ethical net remain `UNKNOWN`.

Later conduct carries independent findings of wrongdoing and harm; those
judgments are inputs, not consequences of L0 or the person's history. Each
`FormationLink` binds its evidence to the entire immutable history, the exact
conduct and the episode. Changing the person, scope, underlying model, findings,
or act invalidates reuse. A supported link establishes a conditional causal-path
assessment, not exclusive causation, inevitability, or a degree of blame. Harm
is preserved unchanged and culpability remains `UNKNOWN`.

Positive experience remains in its own fields. It cannot numerically cancel
corruption, and belief in opportunity cannot establish actual access. The net
assessment stays `UNKNOWN`: retaining both sides of a history is progress toward
an account, not a completed measure of that account.

## Executable hypothetical

```python
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History, history_report

supported = Evidence(EvidenceState.SUPPORTED, ("synthetic:declared-example",))
no_negative_intent = Evidence(EvidenceState.REFUTED, ("synthetic:declared-example",))
experience = Episode(
    key="changing-expectations", position=1,
    authority="inherited-practice", system="open-system",
    chaos=supported, unnecessary=supported, authority_contribution=supported,
    corruption=supported, chaos_contribution=supported,
    negative_intent=no_negative_intent,
)
history = History(
    base=canonical_model(), subject="self-modeling-mind",
    scope="synthetic example, not an assessment of a real person",
    baseline_uncorrupted=supported, coverage_complete=supported,
    episodes=(experience,),
)
report = history_report(history)
assert report["episodes"][0]["authority_corruption"] == "SUPPORTED"
assert report["episodes"][0]["effect_with_negative_intent"] == "REFUTED"
assert report["innocence"] == "REFUTED"  # preservation over this scope only
assert report["net_assessment"] == "UNKNOWN"
```

`compare_histories(left, right)` retains both complete histories and highlights
facets whose recorded state multisets differ. It supplies no moral rank.
`conduct_report(history, conduct, links)` retains every candidate causal path,
including conflicted paths even when another path supports the aggregate.
Both are available from `hyperethics.formation`. Identical unknown records are
not evidence that two lives are equivalent. Caller-supplied scopes remain
visible and are not silently declared comparable.

The report includes a Secure Hash Algorithm digest with 256-bit output
(`base_sha256`) of the complete serialized lower-layer model. That identifies
the model and supplies no proof of the findings. The program checks the
model's existing axioms; no new normative axiom follows from serialization.

## Partial degrees, restoration, and will observations

**[FRAME]** `hyperethics.formation_order` supplies a proposed local meaning of
"more innocent" without a scalar score. The caller declares a nonempty finite
set of aspects, each with an identifier and explicit meaning, and findings for
every aspect. Corruption and exposure are separate axes. An omitted aspect is
an invalid record; uncertainty must be recorded explicitly.

Let `A` be the shared set of declared aspects, `x` and `y` the compared
snapshots, `C(x)` the subset currently corrupted by unnecessary authority-induced
chaos, and `E(x)` the subset exposed to that chaos. These are dimensionless sets
of criteria, not physical quantities. Define:

```text
x <=C y  exactly when C(x) is a subset of C(y)
x <=E y  exactly when E(x) is a subset of E(y)
```

`<=C` means "no more corrupted on these criteria"; `<=E` means "no more exposed
on these criteria." Strict inclusion gives `LESS_AFFECTED`; reverse strict
inclusion gives `MORE_AFFECTED`. The same set gives `EQUAL`. Crossing sets give
`INCOMPARABLE`, even when they have the same number of members. Neither axis is
a moral rank, and no weighting of aspects is presumed. One can be more exposed
yet less corrupted. A proper subset is a proposed degree in this bounded sense,
not a theorem that its bearer has greater moral worth.

Matching labels alone do not authorize comparison. `Comparison` requires the
same aspect definitions and a separate evidence finding that the exact pair is
comparable. Refuted comparability yields `NOT_COMPARABLE`; unsupported or
conflicted comparability stays `UNKNOWN` or `CONFLICTED`.

For distinct coordinates, unknown membership ranges over both present and
absent. The algorithm returns a definite relation only if every compatible
completion has that relation. It tracks at most four states: whether a
left-only member and a right-only member exist. That takes time linear in the
number of aspects, rather than enumerating whole completed sets. Unknowns are
independent in this model; unrepresented correlations can leave its answer less
specific. At the same exact history and position, a membership cannot vary
independently of itself: consistent records compare equally without resolving
their unknown values; incompatible findings remain conflicted.

**[FORM, bounded to the explicit predicates]**
`lean4/Hyperethics/FormationOrder.lean` proves inclusion reflexive, transitive
and antisymmetric, exhibits crossing profiles, separates exposure from
corruption, and demonstrates that a later uncorrupted state does not erase an
earlier corruption witness. Its nine theorems use no hyperethics axiom, as
checked by the kernel dependency audit. These are elementary structural
results, not novelty claims. They do not prove the ethical interpretation or
the Python uncertainty algorithm. The latter is checked against independent
exhaustive enumeration of every three-aspect partial-profile pair.

`trajectory_report` requires the same exact history and strictly forward local
ordinal positions. It records separately which aspects became uncorrupted,
which newly became corrupted, the current state on these criteria, and the
unchanged historical-preservation assessment. A supported claim of complete
historical preservation alongside a supported current corruption is surfaced
as `history_consistency: CONFLICTED`. Lack of that particular contradiction is
not a proof of consistency; the field otherwise remains `UNKNOWN`.

An optional **Layer 2 (L2) will profile** must name an existing entity whose
Layer 3 medium is this history's mind. The report can then identify a change
in the supplied invariant-source observations. It does not infer corruption
from an externally sourced invariant, or innocence from a self-sourced one.
No causal connection is inferred from the observation, and the lower-layer
`will-of` semantic obligation remains open.

```python
from hyperethics.consent import canonical_model
from hyperethics.formation import Evidence, EvidenceState, History
from hyperethics.formation_order import Aspect, Snapshot, Comparison, trajectory_report

yes = Evidence(EvidenceState.SUPPORTED, ("synthetic:restoration-example",))
no = Evidence(EvidenceState.REFUTED, ("synthetic:restoration-example",))
history = History(canonical_model(), "self-modeling-mind", "synthetic interval",
                  baseline_uncorrupted=no, coverage_complete=yes)
aspects = (Aspect("trust", "the declared distortion of trust"),)
before = Snapshot(history, 1, aspects, (("trust", yes),), (("trust", yes),))
after = Snapshot(history, 2, aspects, (("trust", no),), (("trust", yes),))
report = trajectory_report(Comparison(before, after, yes))
assert report["restored_aspects"] == ["trust"]
assert report["current_uncorrupted"] == "SUPPORTED"
assert report["historical_preservation"] == "REFUTED"
assert report["causal_explanation"] == "UNKNOWN"
```

## Remaining obligations

**[OPEN]** Establish the adequacy of the proposed partial degrees; distinguish
shielding from isolation; characterize unnecessary chaos and corruption;
establish causal evidence independently; explain restoration rather than merely
recording it; ground formative changes in will; develop a justified net
comparison without assuming burdens and benefits are interchangeable. The
new module represents local degrees and current restoration; it does not
discharge these stronger semantic obligations.

The current tests challenge the conditional assessment mechanism, including
all 1,024 combinations of the five prerequisite states. They do not establish
the psychological truth of the model or the truth of any supplied judgment.
See [the debt register](../TECHNICAL_DEBT.md) for promotion gates and
[the validation receipts](../VALIDATION.md) for bounded validation evidence.

## Opportunity profiles

**[FRAME]** `formation.opportunity_report(history, episode_key)` classifies the
joint supplied findings for comfort in opportunity and actual access within one
named episode. It retains the full history, evidence locators, and independent
pleasure-of-order finding. Supported/refuted pairs yield COMFORT_WITH_ACCESS,
COMFORT_WITHOUT_ACCESS, ACCESS_WITHOUT_COMFORT, or NEITHER_COMFORT_NOR_ACCESS.
These categories carry no magnitude, physical unit, or moral ranking.
Conflicting evidence remains CONFLICTED; otherwise any unknown input leaves the
profile UNKNOWN. Refuted comfort does not establish disbelief: the original
field is comfort in belief, not a separate assessment of belief alone.

Comfort without access establishes neither deception nor its cause. Access
without comfort establishes neither consent nor an obligation to take the
opportunity. No profile offsets wrongdoing or harm. Actual access remains an
externally supplied finding: checking practical alternatives, restrictions,
resources, and meaningful refusal is an OPEN causal and assessment obligation.

## Practical access and meaningful refusal

**[FRAME]** `access.AccessWitness` binds a named alternative and its definition
to an entire immutable history and one existing episode. `means` and
`constraints_satisfied` jointly assess practical access. `informed` and
`meaningful_refusal` additionally assess a free informed option. Formal
permission remains an independent finding. A person may have a usable option
without being free to refuse it; neither result establishes actual consent.
These are proposed criteria, not a graduated layer or an empirical detector.

A failed candidate does not establish that all alternatives failed. Likewise,
a successful candidate does not replace the episode's aggregate access finding:
their meanings may differ. The report keeps both findings and all locators.
Restrictions, resources, and refusal costs must be assessed for the option's
explicit bounds. The implementation does not discover them from the consent
model, and no moral score or causal explanation follows from these categories.

```python
from hyperethics.access import AccessWitness, access_report
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History

supported = Evidence(EvidenceState.SUPPORTED, ("synthetic:declared-case",))
refuted = Evidence(EvidenceState.REFUTED, ("synthetic:declared-case",))
history = History(canonical_model(), "self-modeling-mind", "specified course term",
                  episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
option = AccessWitness(history, "school", "attend-course",
                       "Attend this course within the specified term",
                       means=supported, constraints_satisfied=supported,
                       informed=supported, meaningful_refusal=refuted)
report = access_report(option)
assert report["practical_access"] == "SUPPORTED"
assert report["free_informed_option"] == "REFUTED"
assert report["consent"] == "UNKNOWN"
```

**[OPEN]** Exhaustive alternative inventories, evidence of actual constraints,
and causal contribution to particular conduct remain to be established.

## Bounded inventories of alternatives

**[FRAME]** `access.AccessInventory` binds a domain definition, one exact history,
and one episode to unique candidate alternatives. Candidate membership in that
domain is stipulated by default; explicitly supplied membership findings can
replace that assumption in the assessment. A supported candidate establishes existence even if
coverage is incomplete. Refuting existence requires supported exhaustive
coverage and refutation of every candidate; an empty list alone gives UNKNOWN.
Supported coverage of an empty domain permits bounded absence. Conflicts are
retained in candidate reports even when another supported witness establishes
existence. Practical and free informed options are assessed separately.

`episode_correspondence` is an explicit finding that practical existence in the
inventory domain means the same proposition as the episode's access finding.
Only supported correspondence permits projection; refuted correspondence means
no projection, not refuted access. The original episode finding is never replaced.
All findings remain conditional on the domain, membership, criteria and evidence.
Neither absence nor existence establishes responsibility, consent or net value.

```python
from hyperethics.access import AccessInventory, inventory_report
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History

history = History(canonical_model(), "self-modeling-mind", "specified interval",
                  episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
unknown_inventory = AccessInventory(history, "school", "Courses available this term")
assert inventory_report(unknown_inventory)["practical_option_exists"] == "UNKNOWN"
complete_empty_inventory = AccessInventory(
    history, "school", "Courses available this term", coverage_complete=Evidence(
        EvidenceState.SUPPORTED, ("synthetic:exhaustive-empty-domain",)))
assert inventory_report(complete_empty_inventory)["practical_option_exists"] == "REFUTED"
```

**[FRAME]** `episode_access_consistency` compares the projected and supplied
states only when semantic correspondence is supported. Equal determinate states
yield AGREEMENT; opposite determinate states yield DISAGREEMENT. Either conflicted
input yields CONFLICTED; otherwise an unknown input yields UNKNOWN. Refuted
correspondence yields NOT_COMPARABLE, unknown correspondence yields UNKNOWN,
and conflicted correspondence yields CONFLICTED. Both original findings remain
visible. Agreement is not truth, corroboration, or evidence independence.

**[OPEN]** Authenticating membership evidence and causal use of the resulting
alternatives remain open.

## Assessed domain membership

**[FRAME]** `DomainMembership(inventory, alternative, finding)` binds a finding
to the exact inventory, including its domain, history and candidate contents.
`inventory_report(inventory, memberships=(...))` requires exactly one finding
per candidate. Changed inventories cannot reuse those objects. The report labels
this mode ASSESSED; omitting the argument retains STIPULATED membership.
Assessed does not mean authenticated or independently verified.

In assessed mode, each existential candidate requires both membership and the
relevant feasibility finding. An available candidate of unknown membership
cannot establish existence. An excluded candidate cannot supply an opportunity
in this domain. An unavailable candidate cannot become an opportunity merely
because its membership is unknown. Absence still requires supported exhaustive
coverage of the domain. Every original finding remains visible.

```python
from hyperethics.access import AccessInventory, AccessWitness, DomainMembership, inventory_report
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History

supported = Evidence(EvidenceState.SUPPORTED, ("synthetic:means",))
history = History(canonical_model(), "self-modeling-mind", "term",
                  episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
candidate = AccessWitness(history, "school", "course", "A specified course",
                          means=supported, constraints_satisfied=supported)
options = AccessInventory(history, "school", "Courses in the specified program", (candidate,))
unknown_membership = DomainMembership(options, "course")
report = inventory_report(options, memberships=(unknown_membership,))
assert report["membership_mode"] == "ASSESSED"
assert report["practical_option_exists"] == "UNKNOWN"
```

## Opportunity absence as a candidate formative cause

**[FRAME]** `OpportunityFormationLink` binds an exact inventory, membership
assessment, conduct and supplied contribution finding. It reuses `Conduct` and
the formation evidence contract. `FormationLink` retains its original meaning:
authority-induced chaos contributing to conduct. Unavailable opportunities do
not, by themselves, establish that kind of chaos or an authority's contribution.

`opportunity_conduct_report` requires supported absence in the specified domain,
causal contribution, and wrongdoing to support this candidate path. Temporal
order is necessary for this proposed formative path but cannot supply causation.
Opposed episode evidence under supported correspondence prevents unqualified
causal support. Both original access findings remain visible. Harm remains its
own finding and culpability stays UNKNOWN. This path covers absence in the
named domain, not partial restriction across a person's whole life.

```python
from hyperethics.access import AccessInventory, OpportunityFormationLink, opportunity_conduct_report
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, History

supported = Evidence(EvidenceState.SUPPORTED, ("synthetic:declared-finding",))
history = History(canonical_model(), "self-modeling-mind", "specified term",
                  episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
options = AccessInventory(history, "school", "Specified educational options",
                          coverage_complete=supported)
conduct = Conduct("act", 2, wrongdoing=supported, harm=supported)
link = OpportunityFormationLink(options, conduct)
report = opportunity_conduct_report(options, conduct, link)
assert report["inventory"]["all_practical_options_unavailable"] == "SUPPORTED"
assert report["opportunity_absence_shaped_wrongdoing"] == "UNKNOWN"
assert report["harm"] == "SUPPORTED"
assert report["culpability"] == "UNKNOWN"
```

**[OPEN]** This evaluates supplied causal claims, not causal discovery. Comparative
histories, positive formative opportunities, partial restrictions and multiple
interacting causes still require explicit contracts and evidence.

## Integrated and paired formative cases

**[FRAME]** `formative_case.FormativeCase` binds one history and act to the
existing chaos and opportunity causal links. `case_report` retains their full
reports and each episode's comfort/access profile. No combined score or exclusive
cause is inferred. Positive experiences cannot cancel the harm finding.
`compare_cases` pairs two such cases with the existing recorded-history comparison.
Equal harm evidence states do not establish equal amounts or kinds of harm.
Relative culpability, net order and causal exhaustiveness remain UNKNOWN.

The synthetic `validation/paired-formation-example.json` illustrates concurrent
supported candidate causes and different recorded histories. It supplies no
observations about people and no causal or ethical ranking.

```python
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, History
from hyperethics.formative_case import FormativeCase, case_report, compare_cases

history = History(canonical_model(), "self-modeling-mind", "synthetic interval")
case = FormativeCase(history, Conduct("act", 1))
assert case_report(case)["causal_coverage"] == "UNKNOWN"
assert compare_cases(case, case)["relative_culpability"] == "UNKNOWN"
```

**[OPEN]** Integration makes the assessed pieces jointly inspectable; it does
not establish their empirical adequacy. Shielding versus restrictive isolation,
positive formative contributions, partial opportunity restriction, and justified
comparative magnitudes remain substantive development obligations.

## Shielding interventions

**[FRAME]** `shielding.ShieldingIntervention` binds an authority, a named
intervention and its ordinal position strictly between two snapshots of the
same history. It reuses `Comparison` and `trajectory_report`. Occurrence,
protective intent, each causal contribution, and opportunity restriction are
separate findings. Names and authority membership do not establish legitimacy.

`shielding_report` identifies strict decreases in affected exposure or corruption
aspects. A decrease is a proper subset relation, not less intensity or a net
benefit. Crossing sets may contain local restoration without overall decrease;
those restored aspects remain in the trajectory report. Each caused-effect
claim additionally requires occurrence and its own contribution evidence.
Opportunity restriction is separately supplied, not computed from the snapshots.

Protective intent cannot erase restriction. An uncorrupted endpoint cannot prove
preservation throughout the interval or prevention by the intervention; prevention
remains UNKNOWN. Historical inconsistency blocks unqualified causal support for
corruption reduction. All original findings remain in the report.

**[OPEN]** This conditional assessment does not establish the causal efficacy of
shielding in real people, its net benefit, or a quantitative change in horizons.
Partial opportunity comparison and positive formative contribution remain open.

## Partial opportunity restriction

**[FRAME]** `opportunity_order.OpportunityComparison` compares matched inventories
with identical domain definitions and alternative keys/meanings, plus a supplied
comparability finding. It reuses the exact set-completion algorithm from the
formation order; opportunities are not represented as corruption. The output
labels LEFT_STRICT_SUBSET and RIGHT_STRICT_SUBSET refer only to inclusion of
available options. EQUAL, INCOMPARABLE, UNKNOWN, CONFLICTED and NOT_COMPARABLE
retain their distinct meanings. The labels do not themselves imply chronology.

Practical options and free informed options are compared independently. Each
candidate's assessed membership gates feasibility. Unknown states at distinct
coordinates range over independent completions; shared-coordinate comparisons
preserve identity and flag incompatible findings. Missing alternatives must be
explicitly represented with findings, not omitted and treated as absent.

Listed-set relations are reported separately from domain relations. Claims about
the whole domain require supported coverage on both sides. A strict subset may
still contain available options: restriction is not the same as total deprivation.
Crossing sets cannot be ranked by their counts. No utility, net value, causal
restriction or ethical ordering follows from inclusion. Matching names and a
supplied basis remain assumptions requiring external assessment.

**[FRAME]** `shielding.ShieldingOpportunityLink` now connects a matched opportunity
comparison to a shielding intervention. Both inventories must use the exact
snapshot histories; their episode positions must equal the respective snapshot
positions. The selected axis is explicitly `practical` or `free_informed`.
A separate correspondence finding states that strict set reduction on that whole
domain means the same proposition as the supplied opportunity-restriction finding.
Coordinates or matching names alone cannot establish this correspondence.

`shielding_opportunity_report` retains the complete source reports, observed
restriction, supplied restriction and causal contribution separately. Incomplete
coverage leaves observed domain restriction UNKNOWN. Opposed determinate findings
produce DISAGREEMENT and prevent unqualified causal support. Agreement establishes
matching recorded states only. Crossing sets refute strict subset reduction but
may still lose particular alternatives. No net benefit is inferred.

**[OPEN]** The bridge checks declared structure and supplied evidence. Empirical
causation, the adequacy of the domain, and any tradeoff between protection and
lost opportunities remain unestablished.

## Positive formative contribution

**[FRAME]** `formation.PositiveFormationLink` connects one named episode source
(`pleasure_of_order`, `comfort_of_opportunity`, or `available_opportunity`) to a
specified later `Conduct`, requiring a separate contribution finding. The exact
history, source and act are retained. `positive_conduct_report` preserves source
support, causal support, wrongdoing and harm independently. Positive describes
the formative condition; it does not assign moral value to the act.

`FormativeCase.positive_links` integrates these paths alongside chaos and
opportunity-absence paths. Comfort can contribute while access is refuted;
pleasure can contribute to wrongdoing; positive and adverse causes can coexist.
None supplies causal exclusivity, net offset, a culpability score, or morally
good conduct. Duplicate episode/source paths are rejected rather than counted.
The synthetic `validation/positive-and-adverse-example.json` illustrates this
coexistence with comfort without access. All source and causal findings are
stipulated for the example, not evidence about people.

**[OPEN]** General improvement in agency and empirical causal identification
remain unestablished. Conditional net comparisons now have their own
[contract](net_formation_contract.md); that does not establish actual net impact.
These conduct-specific paths address the earlier asymmetry in causal reporting,
not all positive development.

## Alternatives at a particular act

**[FRAME] checkpoint 30:** `ConductAccessLink` binds one exact AccessInventory
and Conduct, including optional assessed domain memberships. Its three supplied
premises have distinct jobs:

- `decision_correspondence`: this inventory domain represents alternatives to
  this particular act, not merely opportunities elsewhere in the person's life.
- `conditions_applicable`: the candidate membership, resources, constraints,
  information and refusal findings apply at the act.
- `coverage_applicable`: the original exhaustive domain coverage remains adequate
  at the act, accounting for alternatives that may have appeared in the meantime.

The described observation must be at or before the act. Equal positions do not
supply any applicability premise. Positions describe conditions, not the date
when testimony was recorded. Refuted applicability does not reverse the access
finding; it leaves projection UNKNOWN. Conflicted applicability stays CONFLICTED.

`conduct_access_report(inventory, conduct, link)` preserves the source report and
exposes practical and free-informed availability at the act separately. One
applicable candidate can establish existence without exhaustive coverage. Absence
requires both original coverage and its applicability to the act. Missing
information or meaningful refusal can refute free-informed availability while
practical execution remains supported. Conflicts with an explicitly corresponding
episode finding block unqualified projection; neither source finding is overwritten.

`FormativeCase.conduct_access_links` adds these reports under `conduct_access`,
separately from formative causal paths. Changed acts/histories and duplicate
inventories are rejected. The [acceptance cases](../tests/test_conduct_access.py)
include earlier deprivation contributing to wrongdoing alongside later available
choice. Both findings and the harm remain visible; neither supplies culpability,
consent, inevitability or exculpation. A supplied applicability claim is an assessed
premise, not authentication or a proof that circumstances persisted.

**[OPEN]** This is an evidential connection, not a complete account of agency or
responsibility. Awareness of consequences, control, competing obligations,
normative responsibility rules and empirical validity still need explicit treatment.

## Responsibility evidence profile

**[FRAME] checkpoint 31:** `responsibility.ConductAgency` binds an exact history
and act to a named consequence or risk, with separately supplied `awareness` and
`behavioral_control` findings. Awareness concerns what the actor knew at the act,
not the observer's hindsight or whether the consequence occurred. Behavioral
control concerns capacity to intentionally execute or withhold the act; it does
not establish freedom from coercion. Information needed to understand an alternative
does not automatically establish awareness of every consequence.

`ResponsibilityProfile(case, agency)` rejects mismatched histories and acts.
`responsibility_report` retains the complete case, including causal paths, access
assessments and harm, alongside both agency findings and their descriptive
conjunction `aware_controlled_conduct`. A refuted conjunction is not an excuse;
a supported conjunction is not a culpability verdict. No aggregate finding says
that all morally relevant alternatives were assessed merely because one declared
inventory was exhaustive. Evidence remains conditional on supplied assessments.

The [profile tests](../tests/test_responsibility_profile.py) include authority
contribution without supported negative intent, unknown/refuted/conflicted agency,
coercion despite behavioral control, and available choice without consequence
awareness. Formation and agency coexist without cancelling harm or each other.

This vocabulary does not redefine [Layer 4](../L4_consent.hm): `norm-responsible`
is an opaque Authority-to-System relation; `op-responsibility` is an Operation.
Standing requires responsibility in the existing axiom, while the converse is
explicitly not derived. The application supplies no map identifying its profile
with either notion and confers no standing. The lower-layer open obligation stays
open. A theory of culpability, excuse, answerability or repair needs its own stated
criteria; it cannot be replaced by a profile that merely reports UNKNOWN.

Checkpoint 32 develops [proposed responsibility principles](responsibility_principles.md)
and finite counterexamples. They separate contribution-based answerability and
repair routes from culpability, with explicit capacity and permission limits.
They remain research proposals rather than adopted layer axioms or runtime verdicts.

## Authority-induced chaos, declared context and access

**[FRAME] checkpoint 71:** An authority's unnecessary chaos can be placed beside
a change in declared conditions and a contraction of a person's listed options
without treating their temporal sequence as a cause. The
[authority-context route](../src/hyperethics/authority_context.py) binds the
intervening chaos episode strictly between the exact before and after
[context and access observations](native_space_bridge_contract.md).
It separately requires evidence that the named operation corresponds to that
episode, the chaos contributed to the changed declared conditions, and those
conditions contributed to the access contraction. Chaos, unnecessary character
and the authority's contribution to the chaos remain separate episode findings.

The route assesses **strict contraction of the listed domain on one declared
axis**, practical or free-informed. It does not treat a crossing option set as
whole-domain contraction, or a raw declared set as an assessed observation.
The episode ordering rules out a reversed path but does not prove the operation
or either causal step occurred.
Changed conditions need context comparability and snapshot correspondence;
lost access needs supported before/after observations, identity and coverage.
Negative intent is reported but is not a prerequisite. A supported conditional
path thus remains possible when negative intent is refuted. It remains only a
supplied-evidence path, not proof of a real authority's causal role.

The initial [synthetic countermodels](../scripts/authority_context_countermodels.py)
hold observed chaos, changed declared context and lost access fixed. With either
causal contribution unknown, the path is `UNKNOWN`; supplying both changes it
to `SUPPORTED` *conditionally*. In a separate case, lost meaningful refusal
contracts free-informed access while practical access stays listed. Those initial cases
do not supply a person's corruption, later wrongdoing, harm, culpability or
ethical net. Those questions require the separate formation, conduct,
responsibility and net assessments; no cancellation or excuse is inferred.

**[FRAME] checkpoint 72:** The [retained-option countermodel](../tests/test_authority_conduct_boundary.py)
adds a later stipulated wrong act and tests where this route stops. The
authority-context path conditionally supports loss of `study` while `decline`
remains listed. Total practical absence is therefore `REFUTED` in this declared
two-option domain, and the specific *absence-shaped-wrongdoing* path is refuted
even with a supplied contribution finding. A distinct, supplied chaos-to-conduct
link can still be `SUPPORTED`; refuting total absence does not refute every
formative influence. The earlier inventory yields `UNKNOWN` about options at
the later act until both decision correspondence and condition applicability
are supplied. If the domain is assessed irrelevant, the act projection stays
`UNKNOWN`, not the opposite of the inventory finding. Under separately supplied
positive applicability, the surviving option projects as available at the act;
that does not establish uptake, obligation, culpability or an ethical net. Harm
remains visible. These are countermodels to invalid inferences, not observed
psychology or a finding about a real authority or actor.

**[OPEN]** Context definitions may omit determinants of access (HE-C70), and
supplied evidence locators do not authenticate necessity or causation. The
native operation's effect on `Space` and a complete context representation
remain unproved. A fuller account must test omitted conditions and possible
common causes before attributing an actual formative difference to authority.

## Exact authority-to-conduct case

**[FRAME] checkpoint 73:** [AuthorityConductCase](../src/hyperethics/authority_conduct.py)
binds the authority-context comparison, its exact after inventory, one
FormativeCase history and one later act. An optional ConductAccessLink must be
the exact after inventory and already belong to that FormativeCase. The
comparison must precede the act. Mismatched measurements, snapshot pairs,
histories, inventories and acts are rejected rather than silently juxtaposed.

The new `joint_path_to_conduct` finding concerns the proposed *whole mediated
path*: this authority-linked access change contributed to this wrongdoing.
Neither a supported authority-to-access route nor a separate supported
chaos-to-conduct route supplies it. Even supported access for a surviving option
at the act does not refute a prior formative effect; conversely, prior loss does
not prove that this option was a relevant alternative at the act. These are
different propositions requiring their own evidence. The
[synthetic acceptance cases](../tests/test_authority_conduct_case.py) retain
comfort of opportunity, positive formation, harm and chaos-shaped conduct in
the same receipt without cancelling one another. Supported, refuted, unknown
and conflicted joint findings remain distinct. A conditionally supported
mediated path establishes neither exclusive cause, culpability, excuse, repair
duty nor ethical net.

**[FRAME] checkpoint 79 audit:** If the supplied whole-path finding is
`SUPPORTED` while its authority-to-access prerequisite is `REFUTED`, the
receipt now names that dependency tension. The mediated result remains
`REFUTED`, and both source findings remain visible. A supported local
authority/access path with a refuted joint contribution is not a tension:
the access change may have occurred without shaping this act. A named tension
is a reason to re-examine the evidence, not independent proof of either side,
causation, intent, culpability or net impact.

**[OPEN]** Exact structural binding is not empirical causal identification.
The joint finding needs evidence that tests relevance and alternative pathways,
including common causes and competing interventions. Belief in opportunity,
actual access, pleasure of order and formative harm still lack a calibrated
common ethical measure. A complete comparative net or blame rule does not
follow from this receipt.

## What the same history cannot identify

**[FORM] checkpoint 75:** Three axiom-free finite results in
[CausalIdentification.lean](../lean4/Hyperethics/CausalIdentification.lean)
show underdetermination inside *specified Boolean mechanisms*. Two mechanisms
have the same visible authority action, chaos, changed context, access loss and
wrongdoing, but differ when the authority action is removed while a background
trigger is held fixed. A competing intervention can produce the same later
events independently of the authority action. In a redundant-intervention
mechanism, removing either intervention alone leaves wrongdoing, whereas
removing both changes it. These are equations over dimensionless event
occurrences, not ethical scores or a theorem about every theory of actual cause.
The Lean audit checks the three theorems without a hyperethics axiom.

**[FRAME]** The matching [executable countermodels](../scripts/authority_causal_countermodels.py)
make the observational limitation tangible. A supported sequence of episode,
context, option and conduct findings cannot authenticate
`joint_path_to_conduct` by itself. Nor does a null single-removal comparison
settle contribution under possible redundancy. The authority's negative intent,
unnecessary chaos, the subject's innocence, harm and culpability are separate
propositions; none is inferred from these Boolean mechanisms. The examples do
not authorize interventions on people.

**[OPEN]** A real attribution needs scoped evidence for mechanism, background
conditions, rival interventions, timing and the causal standard being applied.
The current Evidence locator format records a claimed finding but does not
verify those ingredients. Until they are assessed, the joint path remains a
conditional report rather than established real-world causation. Even genuine
causal contribution would leave the ethical net and culpability questions open.

## Causal evidence has to answer more than the observed sequence

**[FORM] checkpoint 76:** The fourth axiom-free result,
`allNaturalTracesAgree`, proves that the authority-chain and common-cause
mechanisms have the same complete visible trace for *both* values of their
Boolean background trigger when natural authority action tracks that trigger.
The corresponding executable experiment shows all four declared mechanisms
agree at both natural trigger values. In that synthetic family, there is no
natural authority-action contrast while holding the trigger fixed. This is a
statement about those equations, not a claim that human observational studies
can never distinguish authority effects.

**[FRAME]** The [causal evidence protocol](../src/hyperethics/causal_protocol.py)
binds a dossier to one exact `AuthorityConductCase`. It records what the
background, outcome, proposed intervention, and causal standard mean; lists
natural observations with source locators; and keeps each named rival's supplied
compatibility finding visible. Its review findings ask whether the observations
correspond, background strata are comparable and sufficient, outcome measurement
is valid, the intervention and standard apply, and the rival search has coverage.
The action and outcome flags are dimensionless event occurrences, not measures
of harm or moral worth. A recorded contrast means only that both action values
appear among the supplied rows in one declared stratum. A named rival assessed
as incompatible does not prove the list is exhaustive. Even with every supplied
review finding marked `SUPPORTED` and no compatible *named* rival, the report's
causal-identification gate, real-world attribution, culpability, and ethical
net remain `UNKNOWN`; it grants no authority to intervene.

**[OPEN]** Source locators and review states still require independent
authentication and assessment. This diagnostic does not estimate an effect,
select a universally valid actual-cause standard, or settle how innocence,
pleasure of order, constrained horizons, harm, and responsibility compare at
net. The user-stated asymmetry remains a substantive ethical claim to develop,
not a score derived from this protocol.

## Difference can be visible before net judgment

**[FRAME] checkpoint 77:** The comparative-net report now keeps a
`supplied_difference_witness_components` list separate from its preference and
whole-scope relations. If supplied comparison evidence supports different
corruption, opportunity, comfort or another declared formative component, the
receipt can name that contrast even when an ethical direction is unassessed or
evidence for another component is missing. A person shaped by unnecessary
authority-induced chaos and one shaped by order may thus have a recorded
formative difference without being assigned a higher or lower moral value.
The witness is scoped to the declared component and its supplied evidence;
it does not establish that either entire life, total impact or responsibility
differs at net. Missing evidence is not sameness.

**[OPEN]** Whether these dimensions interact, what counts as a comparable
history, how strongly each experience contributes to later conduct, and whether
any common net measure is justified still require argument and evidence. Equal
harm from two acts would not erase the different formative conditions, and
different formative conditions would not erase either act's harm.

## Marginal counts can hide a formative path

**[FRAME] checkpoint 78:** A finite [joint-pattern counterexample](../tests/test_history_joint_patterns.py)
has two declared histories with the same multiset of evidence states for every
episode facet. In one, all five findings needed for unnecessary authority-
induced corruption meet in one episode, so bounded preservation is `REFUTED`.
In the other, the supported findings are split across episodes; bounded
preservation is `UNKNOWN`. The old per-facet difference list is empty for this
pair. A new `recorded_joint_pattern_difference` in
[`compare_histories`](../src/hyperethics/formation.py) reports `PRESENT` because
it retains which findings coexist, their relative ordinal sequence, and the
declared authority and system. Renaming episode keys or stretching the
numerical gaps between ordinal positions does not itself produce a difference.

The same test gives both histories matching *current* declared corruption and
exposure findings. Their current-aspect comparison is `EQUAL`, while the
recorded joint history pattern differs. Current recovery or present similarity
therefore cannot silently erase a different path through formation. This
counterexample concerns supplied findings and bounded preservation; it does
not establish actual causes, lifetime innocence, ethical net or relative blame.
`NOT_DETECTED` likewise means this structural screen found no difference, not
that two lives are equivalent.

## Equal protection can leave an informed-choice difference

**[FRAME] checkpoint 88:** The [protective-disclosure comparison](../src/hyperethics/protective_disclosure.py)
joins two declared, feasible branches with the same subject, claim, condition,
protective authority and observation positions. Both can have supported
protection against authority-induced chaos while one retains an accurate,
received and understood claim and the other withholds it. Under independently
supplied branch alignment, equal protection, complete corresponding opportunity
inventories, contact evidence supporting each named branch role, a complete
risk comparison, a justified preference for safe
informed freedom, and a justified direction for risk, the informed branch can
be conditionally no worse on those *declared* outcome axes. This names a
possible cost of unnecessary withholding even when the authority intends to
protect and succeeds at reducing one exposure.

The [countercases](../tests/test_protective_disclosure.py) hold the opportunity
advantage while adding disclosure risk, yielding `CROSSING`; or leave the risk
direction or informed-freedom preference unestablished, yielding `UNKNOWN`.
A refuted basis for the declared risk direction makes the proposed order
`NOT_COMPARABLE`; it does not supply the opposite preference. A refuted risk
comparison basis or complete-scope premise leaves the whole declared outcome
relation `UNKNOWN`, rather than validating the supplied risk relation.
A declared informed branch whose claim receipt is refuted, or a declared
withholding branch whose authority-withholding finding is refuted, is
`NOT_COMPARABLE` even if the opportunity inventories still favor the first.
A named withholding-to-option-loss explanation is reported separately from
the paired outcome relation. Actor standing is separately recorded and never
inferred from protective success. These are synthetic supplied branches, not
observations of a person's life.

**[OPEN]** Which risks count, whether the branches were genuinely feasible,
whether protection was equally effective, whether information was reliable and
usable, and whether the compared inventories cover all material opportunities
need independent evidence. Conditional component order is neither a strict net
benefit, a cardinal difference, actual consent, a warrant for authority action,
nor native Layer 4 removal justification. A person formed under induced chaos
and a person formed under comfortable order can differ at net, but this
comparison does not decide that proposition or assign relative blame.

**[FRAME] checkpoint 89:** The [native-limit countermodels](protective_native_boundary.md)
hold the same applied protection and informed-opportunity comparison while
changing native-valid freedom provision, removal justification and standing
records. An authority's successful protection therefore does not by itself
identify a Layer 4 `Freedom`, prove that withholding is its `Removal`, or make
the authority's action justified. A freedom made safe by an attached guard is
also distinct from one safe by its own specification. The exact typed and
causal relations needed to cross this boundary remain **[OPEN]**.

**[FRAME] checkpoint 90:** A [paired responsibility regression](../tests/test_responsibility_profile.py)
holds the same supported act harm and awareness/control while contrasting an
unnecessary authority-chaos history with a supplied order-and-comfort history.
The recorded formative patterns and candidate chaos-to-wrongdoing paths differ.
Harm remains supported in both; culpability, exculpation and formative impact
at net remain `UNKNOWN`. This retains the user's asymmetry as a question about
causal and normative impact instead of treating different histories as either
equal moral conditions or an automatic excuse.

**[FRAME] checkpoint 91:** The [historical path component](../src/hyperethics/net_formation.py)
now lets that difference enter a conditional net comparison only when exact
history correspondence, a named path interpretation, causal contribution, an
effect comparison, and a preferred direction have separate support. Two people
can share current declared corruption findings and the same supported harmful
act while having different recorded formative paths. In the synthetic case,
the chaos-shaped path is assigned a greater adverse formative effect than the
order-and-comfort path. With supplied whole-scope premises, this yields only a
weak no-worse relation for the latter on those declared components. Withhold
causal support, and the recorded path difference remains while net order is
`UNKNOWN`; withhold the preferred direction, and the effect contrast remains
without an ethical orientation. Neither observation proves a real person's
net impact or diminishes the harm of the act.

**[FRAME] checkpoint 92:** An authority's unnecessary chaos may reduce access
to opportunity and alter later capacity along one causal route. Naming both
access loss and its downstream formative effect does not automatically yield
two independent harms; whether they are distinct valued outcomes is a
substantive claim. The [repeated-outcome result](net_formation_contract.md#repeated-outcomes-and-causal-overlap)
shows that a second label for the *same* outcome and preference adds no weak
ordering power. Distinct downstream outcomes can remain separate even when
causally connected. If the same outcome is assigned opposed preferred
directions, the declared profile crosses; that structural result does not
decide which ethical reading is justified. None of these order facts converts
formative disadvantage into automatic exculpation.

**[FRAME] checkpoint 105:** The [information-to-conduct case](../src/hyperethics/information_conduct.py)
binds one `InformationOpportunityLink` to the same history and a later act in
a `ResponsibilityProfile`. Its separate `joint_path_to_conduct` finding asks
whether *this exact withheld-claim, lost-informed-option path* contributed to
the named wrongdoing. A supported withholding-to-option-loss finding and a
supported chaos-to-wrongdoing finding can coexist while that joint path stays
`UNKNOWN`. If independently supplied as supported, the joined path is a
conditional candidate explanation; the act's harm remains supported and
culpability, exculpation and ethical net remain `UNKNOWN`.

The [countercases](../tests/test_information_conduct.py) retain the claim and
refute withholding, which refutes the named path despite a supplied joint
claim; a semantically unmatched claim yields `NOT_COMPARABLE`. An optional
at-act access link requires its own applicability findings, so later access
cannot erase earlier formation. The before episode's negative-intent finding
can be refuted while the withholding path is supported, but the intent of
withholding remains `UNKNOWN`. Matching or differing recorded authority names
are shown without treating those names as authenticated identity or common
cause. This join neither measures a person's life nor ranks the responsibility
of two wrongdoers.

**[FRAME] checkpoint 106:** The [paired information-to-conduct comparison](../src/hyperethics/information_conduct.py)
binds two such receipts to the exact left and right `FormativeCase` values of
an existing `NetComparison`. It rejects a swapped or foreign frame; matching
case coordinates still do not authenticate evidence or show that net components
were caused by the two withholding paths. In the [paired tests](../tests/test_information_conduct_comparison.py),
both named pathways and both act-harm findings can be supported while the
whole-scope relation and relative culpability remain `UNKNOWN`. Supplying the
net comparison's own coverage and monotonicity premises can yield a *declared*
weak no-worse relation, but actual lifetime net, strict benefit and blame
remain `UNKNOWN`. Two component keys naming one stipulated ability effect do
not become two effects or a larger benefit. This is a bound display of
conditional claims, not an innocence ranking across people.

## Observed formative path versus access mediation

**[FORM, finite countermodels] checkpoint 93:** Let `T` be a background
trigger, `A` an authority action, `L` a listed access-loss event, `Y` a later
wrongdoing event, and `R` a competing route. Each is Boolean and has no
physical unit or moral magnitude. In the [synthetic mechanisms](../scripts/authority_mediation_countermodels.py),
natural action is `A = T` and natural access loss is `L = A`. One model has
`Y = L`; another has `Y = A`; a third has `Y = L or R`, with natural `R = T`.
All three show the same visible authority action, chaos, changed context,
access loss and wrongdoing for *both* natural values of `T`. The first two
also have the same total authority-action response at fixed `T = true`:
removing `A` removes `Y` in both.

`do(L = false)` means hypothetically replacing the access-loss equation while
holding `A = true` and the background fixed. It removes `Y` in the first
model but not the direct-conduct model. In the competing-route model it leaves
`Y` present while `R = true`; removing `R` as well removes `Y`. Three
[Lean proofs](../lean4/Hyperethics/CausalIdentification.lean) check the
natural-trace equality, the equal total response with divergent controlled
mediator response, and the competing-route result without hyperethics axioms.
These are properties of the stipulated equations, not identified effects in
a person's history.

**[FRAME]** Consequently, observing authority chaos, lost access and later
wrongdoing, even alongside a credible *total* authority effect, does not by
itself establish that lost access mediated that wrongdoing. A mediator probe
would need a well-defined, feasible access intervention; stable background
and authority action; valid outcome measurement; evidence that the intervention
did not change conduct through another route; and an assessment of competing
routes and masking. The [exact-case dossier](../src/hyperethics/causal_protocol.py)
currently records natural observations and named rivals, not controlled
mediator outcomes or their validity, so its causal-identification gate stays
`UNKNOWN`. This identifies a future source-bound interface question; the
finite model is no warrant to manipulate people.

**[OPEN]** Wrongdoing is only one later event. Tyler's claim about different
impact *at net* also concerns capacities, self-direction, pleasure, comfort
and feasible horizons. A mediated effect on an act would not measure those
outcomes, erase the act's harm, assign blame, or establish that another person
formed under order is globally better off. Those comparisons require their
own causal outcomes, meanings, ethical directions and coverage.

**[FRAME] checkpoint 94 controlled-mediator receipt:** The
[assessment](../src/hyperethics/controlled_mediator.py) binds two supplied
access-loss intervention outcomes to one exact authority-conduct dossier.
Both observations name the same background, authority operation and present
authority action; the mediator is bound to the case's opportunity axis and
declared domain. One observation sets access loss false and the other true.
Separate findings assess operation meaning, mediator correspondence,
background stability, intervention feasibility and fidelity, exclusion of
direct intervention effects, outcome measurement, whether the pair's declared
outcome means the dossier's outcome, whether that dossier outcome means the
exact act's wrongdoing, and the causal standard.
A competing route has its own independent finding. Evidence locators identify
sources without authenticating them.

The report first preserves the raw pair. Only when all ten validity
findings are supplied as supported does a difference become a *conditional
controlled access response* for that fixed action and background. Unknown
fidelity leaves the response `UNKNOWN`; a refuted exclusion premise makes it
`NOT_COMPARABLE`; conflicted measurement stays `CONFLICTED`. Equal observed
outcomes become `NOT_DETECTED`, not proof of absent mediation, because a
parallel route can mask restoration. The [acceptance cases](../tests/test_controlled_mediator.py)
also show that a controlled response cannot repair a refuted authority-to-
access path. Negative intent and act harm remain visible while actual causal
attribution, natural indirect effect, relative culpability and ethical net
stay `UNKNOWN`.

**[OPEN]** This receipt is neither a validated human intervention nor an
estimate of the difference between lives formed under chaos and order. It
records premises needing independent justification for one controlled
conduct response. A later bridge to formative net needs a matching capacity
or opportunity outcome, its causal role and ethical meaning, coverage of
material effects, and a reason not to count the same loss twice.

**[FORM, finite countermodels] checkpoint 95:** Let `C` be a specified
capacity-constriction event, Boolean and without physical unit or moral
magnitude; `A`, `L` and `Y` retain the action, access-loss and wrongdoing
meanings above. In one [synthetic mechanism](../scripts/conduct_capacity_countermodels.py),
`Y = L` and `C = A`; in the other, `Y = A` and `C = L`. Natural `L = A`
leaves *all four* recorded events identical for both natural trigger values
and for every total action contrast. Yet at fixed `A = true`, hypothetical
restoration `do(L = false)` yields `Y = false, C = true` in the first model
and `Y = true, C = false` in the second. Two assumption-free
[Lean results](../lean4/Hyperethics/CausalIdentification.lean) check these
equations. Their finite truth does not measure a person's capacity.

**[FRAME]** The controlled receipt now requires a written definition of its
observed outcome and two independent supplied correspondence findings: pair
to dossier, then dossier to the exact act. Valid measurement alone cannot
justify either meaning transfer. A conduct response remains distinct from a
capacity response, even if the natural histories and total authority effect
look identical. **[OPEN]** Any transfer to a `HistoricalPathComponent` needs
its own capacity observation, outcome and interval alignment, path-specific
causal assessment, justified preference direction and coverage; no conduct
receipt currently supplies these.

**[FRAME] checkpoint 96:** A
[formative-capacity observation](../src/hyperethics/capacity_outcome.py)
now names one ability, the conditions under which it can be exercised, an
ordinal position after the recorded episodes, and a supplied presence flag.
This is a bounded application outcome, not Layer 4's capacity to rescind, total agency, an
opportunity inventory, or a measured life value. The
[capacity-path component](../src/hyperethics/net_formation.py) joins one such
observation on each side to exact comparable histories. It preserves the raw
pair and requires independent measurement, meaning, timing, transport,
effect-correspondence and capacity-specific causal findings before a declared
historical effect can receive a weak component order. The ordinary historical
path and ethical-direction premises remain separate. A missing causal finding
leaves even a visible ability difference outside the order; a supported
controlled-conduct response cannot supply it by type or by inference.

The [synthetic acceptance cases](../tests/test_capacity_path_net.py) show a
named ability absent after the chaos-shaped path and present after the
order-shaped path. With all *supplied* capacity and historical premises, only
that listed component favors the latter path. Whole-scope coverage remains
unknown. Reversing the observed ability reverses that component order;
withholding preference preserves a descriptive difference without orienting
it ethically. **[OPEN]** No real person's ability, counterfactual formative
cause, lifetime net difference or relative blame was identified.
