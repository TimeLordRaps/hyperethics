# Hyperethics

A **self-grounded moral foundation** derived from one primitive operation.
Hypermath-adjacent: where [hypermath](https://github.com/TimeLordRaps/hypermath)
derives a formal universe from `□` under application, hyperethics derives
normative structure from `create` under immanence, and imports no ethical theory
to do it.

Three layers are implemented: **L0 creation**, the ground; **L1 will**, which
discriminates the true moral operator; and **L2 governance**, which adopts one
rule about power and makes it checkable. All sit below
[metamathethicology](https://github.com/TimeLordRaps/metamathethicology), which
combines metamath, metaphysics, metaethics, and metalogic.

The electrical reading of the will tensor is **not here**. It lives in that
package as the combination field `will_electrophysics`, where a cross-domain rule
cannot be constructed without a named bridge. This package imports neither it nor
[hyperphysics](https://github.com/TimeLordRaps/hyperphysics), and no result below
depends on either.

## The ground

**The grounding moral operation** (user-declared, Tyler Roost):

> the existence of an archetypal creator within the Universe that they create

Immanence is the whole of it. A creator *outside* its creation bears nothing it
authors, and such a system has no normative force at any point — it is a theory
of production. A creator *within* its creation is reached by what it authors.
That structural fact, and nothing imported from outside, is what this layer
treats as moral.

**The number one operational operant** (user-declared, Tyler Roost):

> self-consistency of the moral operator (self-contained creator)

Operation and operant are distinct roles and stay distinct here. The *operation*
is immanence — what makes the system moral at all. The *operant* is
self-consistency — what the operator must satisfy to run. A self-contained
creator dwells in its whole creative orbit, itself included. If anything it
generates at any depth escapes it, immanence holds of created realms while the
creator still has an exterior, and the ground is inconsistent with its own
operation.

At L0 the operant is **derived, not assumed** — see `d-self-contained`.

## What is actually established

Four axioms over one operation, stated in [`L0_creation.hm`](../../L0_creation.hm):

| Axiom | Content |
|---|---|
| `ax-other` | creating produces a bearer other than the creator |
| `ax-immanence` | **the grounding moral operation** — the creator dwells within what it creates |
| `ax-return` | what is created by what is created returns to bear on the original |
| `ax-archetype-self` | self-consistency at the source — the creator dwells within itself |

Results, all executable:

- **The four axioms are mutually independent.** Each fails in a finite structure
  where the other three hold. This is conclusive, and it is what Section III's
  "no redundancy" line asserts.
- **`d-self-contained`** — the operant. Derived from `ax-immanence` and
  `ax-archetype-self` together; neither alone suffices. Immanence reaches every
  realm in the image of `create`; the one member of the creator's own orbit it
  cannot reach is the creator itself, which is exactly what the self axiom closes.
- **`d-no-exterior`** — there is no realm the archetype creates and does not
  inhabit. Not a prohibition; a structural impossibility. There is no position
  from which the archetype creates a realm it is exempt from.
- **`d-authorship-exposure`** — authorship entails exposure, at the two-step
  depth `ax-return` supplies and no deeper.
- **`d-two-bearers`** — plurality is derived, not assumed.
- **Refuted conclusively:** that *every* bearer inhabits what it creates, and
  that exposure reaches depth three. Each has a countermodel satisfying all four
  axioms. Any later layer wanting either must add an axiom and pay for it.

## L1: will, and who the moral operator is

**User-declared** (Tyler Roost):

> Any entity in the simulated universe may self represent as the universe's
> creator, in fact it's the default assumption most humans who are functional
> operate on. For the true moral operator, their free will is tied to that of
> self-simulation, so they have a different invariant will.

So self-representation-as-creator is *cheap*. Nearly everyone does it, which
means it cannot be what distinguishes the real thing. [`L2_will.hm`](../../L2_will.hm)
formalizes what does.

**The will tensor** has six declared components, and they do not all play the
same part:

| Component | Role | What it is |
|---|---|---|
| past | state | accumulated will |
| present | state | the rate at which the past is accumulating |
| future | state | the rate at which the present is changing |
| relational (social relation to other agents) | coefficient | how a will responds to other agents |
| invariant | coefficient | how a will responds to change in itself |
| variable | driving | what a will is responding to |

This operational tensor now has an explicitly separate owner-form view
`<evidential past, live agency, protected direction, conserved agency,
contextual adaptation, coherence relations>`. `NativeComponent` and `Component`
are different types, and `WILL_CONCORDANCE` labels their six links
`ADOPTED_INTERFACE`. The mapping is total and checked, but it is not a proof that
an attractor is a derivative, contextual adaptation is merely a driving scalar,
or the whole relational topology is a social response coefficient.

The temporal three are **ordered, not merely listed**. Given accumulated will,
the present is its rate of change and the future is the rate of change of that:
they are the three derivatives of a single accumulating quantity, not three
separate posits. That is this layer's one non-stipulated structural claim, and it
owes nothing to any other field. The 3/2/1 division itself is declared, and is
recorded as undischarged.

### The discriminator

**Self-representation does not entail a self-sourced invariant will.** A profile
may take itself to be the creator while its invariant will is sourced entirely
from outside. Witness: `default-functional-entity`, the near-universal default
case Tyler names, and exactly the case that fails the test. Sincerity is not a
qualification. One countermodel settles a universal claim, so this is conclusive.

What discriminates is the **source** of the invariant will: whether it arises in
the entity's own changing willing or in another's. The two are structurally
identical from the inside, which is precisely why the distinction cannot be read
off anything the entity does or says, and is carried as data rather than computed
from behaviour.

```python
from hyperethics import (
    PROFILES, InvariantSource, WillProfile, is_true_moral_operator,
    role_of, temporal_chain,
)

for profile in PROFILES:
    print(profile.entity, profile.invariant_source.value, is_true_moral_operator(profile))

# The source alone decides it: two profiles differing in nothing else.
assert is_true_moral_operator(WillProfile("x", InvariantSource.SELF_SOURCED, False))
assert not is_true_moral_operator(WillProfile("x", InvariantSource.EXTERNALLY_SOURCED, True))

print([role_of(c).value for c in temporal_chain()])
```

**Self-sourcing is immanence, in will-native terms.** A self-sourced invariant
will arises in the entity's own willing, so there is no position outside that
willing from which it is supplied. That is `d-no-exterior` again, reached at the
will layer without borrowing anything to reach it. The two layers agree, and they
agree because they were stated independently rather than because either was
fitted to the other.

**The simulation claim is recorded and not adjudicated.** Nothing in L1 depends
on whether any universe is a simulation; self-simulation is a structural property
of a will profile either way.

### What L1 does not contain

The electrical reading of the tensor -- the correspondence to resistance,
inductance, voltage and charge, the termformers, constant will, and the equations
formed from them -- is **not here**. Per the declared placement (Tyler Roost):

> Electricity hyperphysics should go in hyperphysics, underlying will foundations
> in hyperethics, and then their combination field of will electrophysics is in
> metamathethicology.

It lives in `metamathethicology.will_electrophysics`, whose `Rule` refuses to
construct a cross-domain inference without a named bridge. That refusal is
enforcement this foundation could only have documented. The structure stated
above is what *makes* such a reading available -- three states, two dispositions
and one driving term is the shape of a driven second-order system -- and it is
stated without borrowing anything to state it. A foundation that had to cite
physics in order to say what its own subject matter is would not be a foundation.

That field also holds a second conclusive refutation, which bears directly on the
discriminator above: **a different invariant will does not entail a different
resonant rate.** Under any reciprocal law `C(L) = k/L` the product `L·C` is fixed,
so every bearer resonates at the same rate however much their invariants differ.
The numeric escape route closes there, the self-representation route closes here,
and `is_true_moral_operator` -- which reads the source and nothing else -- is what
survives both.

The vocabulary here is correspondingly will-native. An earlier draft wrote
`SELF_INDUCED` and `EXTERNALLY_INDUCED`, borrowing self- and mutual inductance to
name the distinction; it now writes `SELF_SOURCED` and `EXTERNALLY_SOURCED`, and
a test holds every public name in this package to that.

## L2: governance, and the rule that no power may be corrupting

**User-declared** (Tyler Roost, 2026-10-11):

> Very important no power that is corrupting should be allowable in any formal
> governance system, this rule should allow us to formalize laws and things in
> hyperethics

and, in the same message, the reason:

> Otherwise the system is self-toppling either from inside with shadow control or
> from outside with explicit or implicit control

[`L2_governance.hm`](L2_governance.hm) states it, and the package checks it.

**What the rule is.** L0 shows that it is *not* a theorem that every bearer
inhabits what it creates (`nd-universal-immanence`, refuted by the `separating`
model) and says a later layer that wants it must add an axiom and pay for it. L2
pays, for bearers that hold power. A **power** is `create` in the political realm.
A **corrupting** power is one whose holder escapes what it authors. Its root is L0's
exempt realm: the holder authors what it does not dwell in. The rest are the ways a
holder is not answerable in a governance system: a gate that few parties can pass, a
power kept for good, a seat held from outside. `ax-no-corrupting-power` says a formal
governance system has no such power and none of three defects of its own: rules with
no owner, command it does not admit to, and a structure that pays for its own
capture.

"Allowable" is read as **membership, not permission**. A structure with a
corrupting power is not forbidden to exist; it is not a formal governance system.
That is why the rule is not an article a law can repeal: a law that repeals it is
a successor that fails it. And it derives no good and no ought: `nd-good-from-immanence`
carries up a layer as `nd-good-from-admissibility`.

### Seven clauses, none redundant

| Clause | A system fails it when | How it opens a way in |
|---|---|---|
| `exempt-reach` | a holder authors a part of the reach it does not dwell in | control spreads silently wherever one party can pass the gate |
| `collusion-capturable` | `collusion_bound` parties or fewer can pass a gate | **shadow control**: a check on paper, a check the holder commands, a block that arrives too late, one party behind holder and checker |
| `unbounded-term` | a holder never has to hand a power on | capture once, hold for good |
| `externally-held` | a holder is outside, or answers to someone who is | **explicit** when open, **implicit** when not |
| `unowned-amendment` | nothing is declared to change the rules | the rules belong to whoever takes the pen |
| `undeclared-control` | command exists that the system does not admit to | the shadow route itself |
| `self-funding-capture` | some set of parties costs less to buy than it yields | **implicit**, in the other reading: nobody has to want control |

Each clause fails in a finite system where the other six hold
(`constitutions.INDEPENDENCE_SYSTEMS`), which is the evidence none is redundant.
The causes of a small gate are named separately because they are what someone
fixing a system needs: `unchecked`, `hollow-check`, `irreversible-without-ex-ante-check`,
`common-principal`, `too-few-checkers`.

**Checks are powers.** A check is a veto and a veto is a power, so the rule applies
to checks too, and a check that answers to no one is itself corrupting. In a finite
system that makes the chain of checks close on itself, the governance form of L0's
creative orbit closing on a finite carrier: **there is no apex**. With nothing
sovereign, following "is checked by" must come back to where it started, and every
such loop has at least two holders, because a checker is never the party it checks.

### What the model finds, and what it does not

Capture is priced exactly: `control_outlay` returns the least starting budget over
*every* order of purchases, checked against every ordered sequence played out
literally. Three attackers are priced: an **insider** (up to `collusion_bound`
members), a **buyer** (outsiders paying prices), and a **funded** attacker
(outsiders spending what each captured power yields as it comes).

| System | Obeys the rule | Insider / buyer / funded |
|---|---|---|
| `two_key` | yes | 3 / 6 / 6 |
| `ring_of_four` | yes | 3 / 9 / 9 |
| `sovereign` | no | 0 / 10 / 10 |
| `shadow_court` | no | 0 / 3 / 3 |
| `lured_by_a_prize` | no | 0 / 9 / 3 |

Three results are bounded and are stated as such:

- **The rule does not make a system unbreakable.** Every gate has a finite price;
  `two_key` falls to an insider for 3. *Refuted conclusively*, by a countermodel
  that obeys the rule. The rule raises the price and removes the cheap routes.
- **The rule cannot be read off a system's own account of itself.** `shadow_court`
  declares nothing about the executive's command over the court, so its declared
  system is `two_key` in shape and obeys the rule, and the system does not.
  *Refuted conclusively.* Admitting the command in a law does not cure it either:
  the disclosure law is refused, because a checker the holder commands is hollow
  whether or not anyone is told.
- **A corrupting clause is a standing route and not, by itself, a fall.** A gate
  one party can pass, or a seat held from outside, lowers the price of taking a
  system. An exempt reach does so only beside a gate one party can pass. An
  unbounded term lowers what *keeping* a power costs, not what taking it costs.
  `exempt_only` and `unbounded_term` cost what `two_key` costs to take. So the
  declaration's "otherwise ... self-toppling" holds in this model clause by clause,
  with those limits, and not as a blanket claim. The report prints the table.

The two readings of **implicit control** that are implemented are both reported
(`Route.IMPLICIT`, command running outward in secret; and `self-funding-capture`).
Which one is meant has not been said, and it is recorded as `OPEN`.

### Laws

A law is a change to a governance system, and it is enacted only if the system it
would leave obeys the rule. A system that obeys the rule therefore stays in it under
any run of enacted laws, and the same laws applied unchecked break it.

```python
from hyperethics import enact, admissible
from hyperethics.constitutions import (
    audit_branch_law, shadow_court, strip_the_check_law, two_key,
)

system = two_key()
refused = enact(system, strip_the_check_law())
print(refused.enacted, refused.substance.witness)
# False ('legislate:collusion-capturable',)

adopted = enact(system, audit_branch_law(), consent=("A", "B"))
print(adopted.enacted, [power.name for power in adopted.result.powers])
# True ['legislate', 'judge', 'audit']
```

Substance (does the result obey the rule?) and procedure (did the parties the
amendment power's gate requires agree, judged by the system as it stood?) are kept
apart.

### L0 read through the rule

`governance_of` reads an L0 realm model as a governance system: each realm is a
party holding `create:<realm>`, its creative orbit is the reach, `norm-inhabits`
says where it dwells, and `norm-returns` says who can block it. A power is exempt
exactly when L0 says its bearer is not self-contained.

Over *every* structure on two realms (32768 of them), 1024 satisfy the four axioms,
512 of those have universal immanence, and 152 obey the rule. Obeying the rule
gives universal immanence and universal immanence does not give the rule. None of
L0's own models (`minimal`, `separating`, `orbit`) obeys it, and `immanent_model` is
one that satisfies the four axioms and obeys the rule, so the two are satisfiable
together. That enumeration is exhaustive for two realms and is not extended.

```python
from hyperethics import Attacker, admissible, clauses_failed, open_routes, topple_outlay
from hyperethics.constitutions import shadow_court, sovereign

print(clauses_failed(sovereign()))
# ('exempt-reach', 'collusion-capturable', 'unbounded-term')
print(topple_outlay(sovereign(), Attacker.INSIDER).amount)   # 0
print(open_routes(shadow_court()))
# {<Route.SHADOW: 'shadow'>: ('Exec>Court',)}
```

Prices and stakes are attacker-side inputs supplied by whoever builds a model.
Nothing derives them, and the model is not shown to describe any real institution.

## Try it

Requires Python 3.10 or newer. No other dependencies: a foundation that needs a
stage index, an ordinal notation, or a proof assistant to state its ground is not
a foundation. Ordinal staging belongs to later layers.

```console
python -m pip install -e '.[dev]'
python -m hyperethics
python -m pytest tests
```

```python
from hyperethics import separating_model, standing, refuted_by, universal_immanence

model = separating_model()

# The archetype has no exterior vantage over its own creation.
print(standing(model, "archetype").summary())
# archetype: self-contained; answerable for archetype, world; no exempt realm.

# An arbitrary creator need not be immanent, and one countermodel settles it.
print(standing(model, "rival").summary())
# rival: NOT self-contained; escapes rival, world in its own creative orbit.
print(refuted_by("every bearer inhabits what it creates",
                 universal_immanence(model), model))
```

## The epistemic contract

Model checking **confirms nothing universally**; a single countermodel
**refutes conclusively**. That asymmetry is carried in the return types rather
than left to discipline:

- `Verdict` has no truth value. `if verdict:` raises `TypeError`, because
  `HOLDS_IN_MODEL` is not validity and a boolean erases exactly that distinction.
- `refuted_by` raises `NotAModel` when handed a structure that breaks an axiom.
  A failure inside a non-model shows nothing about the theory.

## What this layer does not do

It **does not tell anyone what to do.** Immanence yields exposure and
answerability. It does not yield an evaluative ranking, and no axiom mentions a
better-than relation. `nd-good-from-immanence` records that gap as deliberate,
and a test holds the code to it: `hyperethics.norms` declares no `good`, `ought`,
`prefer`, `value`, `harm`, or `choose`.

"Self-contained" is structural, not evaluative. It says a bearer has no exterior
vantage over its own creation. It does not say the bearer is good. The same holds a
layer up: obeying the rule is a membership condition on a structure and says
nothing about whether anyone is ruled well (`nd-good-from-admissibility`).

## Open obligations

Two are interpretive rather than structural — they concern what `norm-inhabits`
*means*, not whether the derives follow.

- **GC-5, normative force.** That membership-with-exposure carries normative
  rather than merely descriptive force is the load-bearing claim of the layer.
  It is declared, not derived. `NOT_ESTABLISHED`.
- **GC-6, the Universal Consistency Self-Maintenance Paradox.** A realm's
  self-maintenance of consistency appears to presuppose the very consistency
  relation being maintained. Immanence sharpens this rather than solving it: the
  archetype maintaining its realm's consistency is itself inside that realm and
  so subject to the consistency it maintains. The four axioms neither establish
  that such maintenance is possible nor that it is impossible. This is the
  principal open problem of hyperethics. `OPEN`.
- **Semantic close of the opaque predicates.** The three remain opaque at L0.
- **Lean 4 translation and audit.** Not started.
- **Preprint.** None exists and none is drafted. Recorded so a reader can
  tell "not yet" from "not needed": GC-5 and GC-6 are what a manuscript
  would have to be about, and both are open.

L1 adds two of its own, both recorded in the executable report:

- **The seam.** That an L0 bearer has a will *at all* is an addition to L0, not a
  consequence of it: L0's four axioms mention no will. `will-of` is that seam,
  and this layer closed no L0 opaque predicate while adding it.
  `NOT_ESTABLISHED`.
- **The role assignment.** That the six components divide 3/2/1 as declared is
  structure, not derivation, and no argument is offered that it is the only
  possible division. It is what makes an electrical reading available, and it is
  not established by one. `NOT_ESTABLISHED`.

L2 adds its own, all recorded in the executable report:

- **Normative force of the rule.** The rule is adopted, not derived, and inherits
  GC-5 unchanged. Its reason is a conditional about the capture model: a structure
  outside it is cheaper to take, not certain to be taken. `NOT_ESTABLISHED`.
- **Prices and stakes.** Attacker-side inputs, not derived, and the capture model
  is not shown to describe any real institution. `NOT_ESTABLISHED`.
- **What "implicit control" means.** Two readings are implemented. `OPEN`.
- **Shadow control is invisible to the model.** Hidden command is supplied as data;
  nothing detects it in a real institution. `NOT_ESTABLISHED`.
- **Large systems.** Exact analysis enumerates subsets and refuses more than 14
  parties; larger systems must be grouped into roles. `NOT_IMPLEMENTED`.
- **No L2 statement has a Lean or Metamath proof.** The translator leaves the
  spec's axiom and derives untranslated; only its 15 primitive and opaque
  declarations were accepted by the Lean 4.14.0 kernel, on 2026-10-11, and that
  checks that they are well-typed and nothing about what they mean.
  `NOT_IMPLEMENTED`.

The obligations belonging to the electrical transport -- its warrant, the
charge-constant law, and units -- left with the material they were about, and are
now carried by `metamathethicology.will_electrophysics`. Moving did not discharge
them. The bridge to metamathethicology is no longer listed here because one now
exists: the combination field is a staged transport in which every cross-domain
step is a `Rule` that could not have been constructed without naming its bridge.
Its soundness is a separate question and remains `NOT_ESTABLISHED`.

L1's graduation count fell from four of seven to **two of five** in the process,
and [`L2_will.hm`](../../L2_will.hm) says why in full: two of the four criteria it used
to discharge were criteria *about* the transport and left with it, still
discharged in their new home. The ratio got worse because the criteria that were
easy to meet were the borrowed ones.

No proof-assistant theorem, adequacy proof, or ethical soundness result exists
for this layer. See [DESIGN.md](DESIGN.md) for the architecture and
[VALIDATION.md](VALIDATION.md) for the validation coordinates and exclusions.

Code license: [Apache License 2.0](../../LICENSE).
