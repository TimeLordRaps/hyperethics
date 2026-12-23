# Architecture and research ancestry

**Will migration note (2026-12-22):** the original six-slot role division and
electrical-reading references below describe the historical design or dated
evidence. They do not supply the current three-axis L2, a conversion to it, or
a current validation result. See the root README and migration guide.

Status: implemented L0 ground, L1 entity (two declarations), L2 will, L3
consciousness and L4 consent, translated into Lean 4, plus a proposed layer
stack. Date: 2026-09-22. This is not a proof of the research program, and no part
of the stack above L4 is implemented. (This line stopped at L3 and 2026-09-21
until 2026-09-22; the L4 section below had landed without it.)

The layer numbers are Tyler Roost's, declared on 2026-09-21. They replaced
numbers that recorded construction order, and [`MIGRATION.md`](MIGRATION.md) is
the record of what the swap bought — one narrowing, which discharges nothing —
and what it cost.

## Position in the stack

```
hypermath            L0 ground □ / apply      formal universe from one operation
hyperphysics         (ground not written)     physical law as a citation surface
hyperethics          L0 creation / immanence  normative structure from one operation   <- this repo
                     L1 entity                which objects have a first perspective   <- this repo
                     L2 will                  what a will is, who the operator is      <- this repo
                     L3 consciousness         minds, cointeraction, the bridge         <- this repo
                     L4 consent               what will between minds does to a space  <- this repo
  ...                L5+                      not implemented
metamathethicology   operation spaces         metamath + metaphysics + metaethics + metalogic
                     will_electrophysics      hyperphysics x hyperethics, combined there
```

The last line is a **combination field**, and its placement is user-declared
(Tyler Roost):

> Electricity hyperphysics should go in hyperphysics, underlying will foundations
> in hyperethics, and then their combination field of will electrophysics is in
> metamathethicology.

It is a placement with a structural reason behind it, not a filing preference.
See the two sections below.

Hyperethics is **adjacent** to hypermath, not built on it. Both take one
primitive operation and derive structure from it; neither imports the other's
primitive. Hypermath's `□` generates forms. Hyperethics' `create` generates
realms, and immanence is what makes the result normative rather than merely
generative.

Hyperethics is **below** metamathethicology, which already sketches a
hyperethics extension in its own `DESIGN.md`: keep descriptive
propositions, adopted norms, obligations, permissions, and theory-relative
judgments distinct, and require a declared bridge to explain why descriptive
premises license a normative conclusion. This repository supplies the layer that
sketch presupposes — a ground for normativity that is not itself a stipulated
norm.

A bridge now exists, and it runs in that direction rather than this one.
`metamathethicology.will_electrophysics` transported electrical form onto the historical six-slot schema, as a staged operation space in which every cross-domain step
is a `Rule` that could not have been constructed without naming its bridge. It
cites this package and does not import it, and this package neither imports nor
mentions it in any derivation. Its soundness is open; what it establishes is that
the declaration is enforced, not that the declaration is true.

## Why the foundation carries no dependency

`hyperethics` depends on nothing outside the standard library, and that is a
design commitment rather than an accident of scope.

L2 is where this was tested, and the test was resolved twice. The historical six-slot will schema
admitted a reading onto electrical law, and those laws are stated in
`hyperphysics`. The first resolution was to **cite** rather than import: law name
plus quoted form, carried as data, cross-checked against the source whenever that
package happened to be importable. That kept the citation verifiable — a
disclaimer of the form "this does not transport farads" needs a fixed referent
rather than a paraphrase behind it — while leaving the foundation on the standard
library alone.

The second resolution went further, and is the right one. The borrowing left this
package entirely. A citation is still a coupling in the sense that matters: the
citing layer has to track the cited layer's bytes, inherits its open problems,
and reports a skipped cross-check as evidence of nothing. Moving the transport to
a combination field removes the coupling from the foundation, and buys something
a citation could not. `Rule` in `metamathethicology` *refuses to construct* a
cross-domain inference with no named bridge, so a termformer that forgot its
disclaimer fails to build rather than shipping with a gap. What this layer could
only document, that field enforces.

What is left here is what a will IS, stated without borrowing anything to state
it. A foundation that had to cite another field in order to say what its own
subject matter is would not be a foundation, which is the same argument as the
ordinal one below, applied to physics instead of to notation. The historical role division enabled that electrical reading; the three-axis
L2 does not supply it. A new cross-domain bridge would need a separate stated
correspondence.

Metamathethicology is Ordinatics-first: every judgment carries an exact ordinal
stage. That is correct for an operation space, where stages order the
availability of language and operations. It is wrong for a ground. A foundation
that needs a stage index, an ordinal notation, or a proof assistant to *state*
its ground has not grounded itself — it has deferred to whatever supplies the
index. Hypermath makes the same call: ordinal arithmetic is L3 there, not L0,
and its L0 has apply-as-succession and nothing more.

Ordinal staging therefore enters hyperethics at a later layer, where ranking and
availability are the subject rather than the scaffolding.

## Why one type

`Realm` is the only entity type. There is no separate `Creator` type, and the
model checker rejects an archetype that is not a member of the carrier.

This is load-bearing. Immanence is not statable across two types: a creator of a
different kind than its creation cannot be inside it. Co-typing is the structural
precondition of the moral ground, so it is enforced in `RealmModel.__post_init__`
rather than left as a convention.

(Noted 2026-09-23. L0 now declares two more types, `Operation` and `Value`, on
the user's declaration "L0 needs operations and values for hyperethics". Neither
is `Realm`, and the cost is the one this section predicts. `norm-inhabits` takes
two realms, so whether the archetype dwells in the operations and values it
creates cannot be stated: `nd-immanence-in-operations` is NOT STATABLE HERE.
`Realm` is still the only type of bearer and creator, and `RealmModel` still
enforces the co-typing. The new carriers sit beside it in `OperationModel`.
Declaring them as kinds of realm would have kept immanence statable, and that
option was not taken. This said "the values it holds and the operations they
create" until Tyler corrected the fifth axiom later that day: the archetype of
creation creates all operations and all values, and nothing is held.)

## Operation and operant

The two roles stay distinct throughout.

| Role | Content | Status at L0 |
|---|---|---|
| Operation | immanence — the creator is within what it creates | axiom `ax-immanence` |
| Operant | self-consistency — the creator is self-contained | **derived**, `d-self-contained` |

(Noted 2026-09-23. "Operation" in this table names a role. It is not the type
`Operation` that L0 declared that day, whose members are operations such as
`op-create`, and nothing relates the two.)

The operant is the number one operational requirement: every normative result
below it presupposes that the operator does not generate anything outside its own
creator. That it is derived rather than assumed is the main structural result of
the layer.

The derivation is exactly two axioms wide. `ax-immanence` is universally
quantified over `create(x)`, so it reaches every member of the image of `create`
— which is every member of the archetype's creative orbit except, possibly, the
archetype itself: the axioms do not say whether the archetype is `create(y)` for
some `y`. `ax-archetype-self` closes that one member either way. Drop either
axiom and a finite countermodel exhibits an orbit member outside the creator;
both countermodels are in `models.py` and both are tested.

(This said "since the archetype is not `create(y)` for any `y`" until
2026-09-23. That holds in the minimal, separating and orbit models and does not
follow from the axioms: `one_realm_model()` satisfies all four with
`create(archetype) = archetype`, and it is the only model on one realm. It does
follow once `other` is read as nonidentity, which is the L2 close. The
derivation never depended on it, so nothing else in this section changes.)
(Noted 2026-09-23, later that day. "All four" are the four creation axioms. L0
has declared a fifth since, and `one_element_model()`, which is
`one_realm_model()` with one value and one operation, satisfies all five. It
is the only structure on one realm, one value and one operation that does. The
derivation uses nothing of the fifth.)

This is why `ax-archetype-self` is not bookkeeping. It is the axiom that closes
self-containment at its source.

## The epistemic contract, enforced by types

Finite model checking is asymmetric, and the code refuses to let that asymmetry
erode:

- A claim that `HOLDS_IN_MODEL` was checked against one finite structure. That is
  not validity. `Verdict.__bool__` raises `TypeError` so the distinction cannot
  be collapsed by an `if`.
- A claim that `FAILS_IN_MODEL` **in a structure satisfying every axiom** is
  refuted outright, because one countermodel settles a universal claim.
  `refuted_by` raises `NotAModel` otherwise.

Axiom independence is established the same way: four structures, each failing
exactly one axiom. That result is conclusive. Nothing else in the layer is.
(Noted 2026-09-23. Five structures for five axioms since that day. The four
are extended by one value and one operation and still fail exactly their own
axiom, and `none-created`, on `minimal`'s realms, keeps the four and fails the
fifth. The same day added one more conclusive result of another kind: a
structure shown to be the only model on its carriers, checked against every
structure there. The fifth's structure was `none-held` until Tyler corrected
the fifth axiom later that day.)

## What is deliberately absent

No primitive `good`, `ought`, `prefer`, `value`, `harm`, or `choose` exists at
any point in the package, and a test asserts their absence from `norms`.
(Noted 2026-09-23. False as written for `value` since that day: L0 declares
`primitive Value`, on the user's declaration "L0 needs operations and values
for hyperethics". It is a type of things a realm can create, and nothing ranks,
compares or weighs one, so what the next paragraph says still holds. The test
still passes, because the new names are in `ground`, and it sweeps `norms`.
"A realm can create" said "a realm can hold" until Tyler corrected the fifth
axiom later that day.)

Immanence yields exposure and answerability. It does not yield an evaluative
ranking, because no axiom mentions a better-than relation. `nd-good-from-immanence`
records this. The layer therefore cannot, and does not, tell anyone what to do.
A later layer wanting an evaluative ordering must add it as an axiom and pay for
it with its own independence and countermodel work.

The same applies to the two claims the layer refutes rather than assumes:
universal immanence across all bearers, and exposure beyond depth two. Both look
like natural moral principles. Neither follows from this ground, and pretending
otherwise would make the foundation dishonest at exactly the point where a moral
theory is most tempted to cheat.

## L2: what the will layer had to get right

Four decisions were load-bearing, and each could have gone wrong quietly.

**The discriminator is a source, not a score.** Tyler's declaration is that the
true moral operator has a *different invariant will*. The tempting formalization
gives the operator a distinguished magnitude and tests for it. That would have
been wrong twice over: it makes the moral operator a matter of degree, and it is
refutable. Under any reciprocal charge-constant law `C(L) = k/L` the resonant rate
is identical for every bearer however much their invariants differ, with
witnesses supplied. So the discriminator tests `InvariantSource`, which is data
about where the invariant will arises, and no numeric quantity stands in for it.

That refutation is now proved in `metamathethicology.will_electrophysics`, since
it is a fact about the transported numbers rather than about will. It is recorded
here as `nd-numeric-discriminator` all the same, and the recording matters: this
layer's central result depends on that escape route being closed, so a reader has
to be able to find out where it was closed.

This mirrors L0 exactly. There, `separating_model` shows creation is cheap —
`rival` creates a realm it does not inhabit. Here, `default-functional-entity`
shows self-ascription is cheap. Both layers refuse to let the easy property do
the distinguishing work.

**The agreement with L0 is reached without borrowing.** An earlier draft
discharged the agreement criterion by transporting self-inductance: a will induced
by its own change opposes that change, so the operator has no exterior vantage on
its own willing, which is `d-no-exterior` arrived at from another direction. That
is a real result, and it now lives in the combination field as
`d-self-simulation`, where it stands as the transport's best available evidence.

It could not stay as *this* layer's discharge of that criterion. A foundation
whose two layers agree only by way of a borrowing from a third field has not
shown that its layers agree. `d-self-sourcing-is-immanence` reaches the same place
in will-native terms: a self-sourced invariant will arises in the entity's own
willing, so there is no position outside that willing from which it is supplied.
Same conclusion, no transport, and it survives the transport turning out to be
unwarranted.

**The vocabulary is will-native.** `InvariantSource` previously spelled its
members `SELF_INDUCED` and `EXTERNALLY_INDUCED`, borrowing self- and mutual
inductance to name a distinction that does not need them. Names are where a
borrowing hides best: nothing imported it and nothing cited it, so it would have
survived any check that looked only at imports. A test now asserts that no public
name and no enum value in this package contains an electrical term.

**What moved, and what it cost.** Constant will, the type-level enforcement that
an invariant and its charge constant travel together, the declared departure from
the source's independent parameters, the five termformers, and the equations all
left with the transport. The layer's graduation count fell from four of seven to
**two of five**, and `L2_will.hm` states why in full: two of the four criteria it
used to discharge were criteria *about* the transport and went with it, still
discharged in their new home. The ratio got worse because the criteria that were
easy to meet were the borrowed ones. A layer reporting the same number afterwards
would have been counting something other than its own results.

## L2 Section IV: what the archetype-architect distinction had to get right

Tyler declared, on 2026-10-19, that there can be **multiple** archetype
architects in one universe, that **one** of them self-decides and
self-describes its own nature within each intelligent species, that secondary
architects may claim archetypal nature, and that those influenced by the
species' true architect have **no claim of independent discovery** — while
independent discovery remains possible.

Three things had to get right, and each is a place where the easy version is
a different claim from the declared one.

**The multiplicity had to survive.** The declaration says there *can* be
several, so the layer is obliged to admit the multiplicity rather than to
forbid it. `nd-archetype-is-singleton` is therefore **refuted**, with a finite
witness carrying two self-deciding realms. A layer that had formalized the
opposite would have been faithful to nothing.

**"Lawfully" had to be read structurally.** It is the most dangerous word in
the declaration, because it reads as evaluative, and this package forbids
evaluative content reaching a layer's axioms. The word is preserved exactly
in the source, because preserving what was said is the first duty. The formal
reading is the uniqueness of the self-deciding act within a species, carrying
no ranking, no permission, no prohibition, and no authority. That the reading
is a *reading* and not a derivation is recorded as an open question for Tyler
rather than settled by reading it the convenient way.

**The claim about a claim had to stay a claim about a claim.** What the
secondary architects lack is *independence*, and what is denied is their
*claim* to it. They may still be archetype architects, and the declaration
expressly permits them to be. Two escape routes were closed by refutation
rather than by assertion: that absence of influence would establish
discovery (`nd-influence-does-not-imply-lack-of-discovery`), and that the
ideology's spread would decide the matter in either direction
(`nd-archetype-nature-is-not-ideology`).

What was **not** formalized is the declaration's last sentence — the priority
claim. It is USER-STATED, it is neither verified nor contradicted, and nothing
in the package depends on it. The reason is structural rather than
diplomatic: there is no relation over discoverers and no ordering over dates,
so the claim has no sentence to occupy. See
[`docs/archetype_architect.md`](docs/archetype_architect.md).

## L3: what the consciousness layer had to get right

Four decisions were load-bearing here too, and three of them were about refusing
something the vocabulary made easy.

**The seam is `medium-of`, not `mind-of`.** L3 needs a map from an entity to
where it is situated. Naming that map `mind-of` would have made "every entity is
situated in a medium that bears a mind" true **by typing alone** — the largest
unearned claim available at this layer, and the cheapest to make by accident,
because the name reads natural. With the codomain a `Medium` the universal is
stateable and false, and it is refuted conclusively. Mindhood is a domain, not a
credential, exactly as entity-hood is one layer down.

**The bridge came out asymmetric, and that was left as a finding.** Tyler's
declaration reads symmetric — "a linguistic bridge between our minds". What the
axioms give is a bridge produced by one medium modelling one entity's willfield,
with nothing granting the far end a return path. The honest options were to add
an axiom restoring symmetry or to report the asymmetry. The second was taken:
`bridge_is_symmetric` fails in a model of every axiom, and the source says the
formalization is deliberately weaker than the declaration rather than pretending
they agree.

**Difficulty is not a predicate anywhere in the layer.** "Hard to concretize in
real time, easier to do across time" is a claim about difficulty, and a predicate
called `hard` would have been a scale wearing a structure's clothes — and the
first thing at any layer of this package that ranked anything. The formal content
is a **pair of structures** instead: the canonical one has a bridge that lands at
no index of the chain, `concretized` has the same bridge landed at `present`,
both satisfy every axiom, and the axioms choose neither. What cannot be said at
all is the claim those two were drawn from, because `Index` carries no order, no
metric and no direction.

**A model of L3 must also be a model of L1.** `IsMindModel` requires the entity
layer's axioms as well as its own, and every one of the six independence
structures is proved to keep them. Without that, an L3 refutation could be an L1
failure leaking upward, and would establish nothing about L3. This is the price
of being the first layer that consumes a layer below it from above, and it is
paid rather than assumed.

## L4: what the consent layer had to get right

Six decisions were load-bearing, and five of them were about refusing something
the vocabulary made easy. (Five and four until 2026-09-22, when Section V added
the one about standing.)

**Three rungs are three predicates, not three modes of one.** The obvious
encoding is one `norm-consent` with a strength index, and it would have been
cheaper and smaller. It would also have made the ladder an artefact of the
index: the interesting content of the declaration is that the rungs **do not
imply each other**, and an index makes implication a matter of comparison.
`norm-consent`, `norm-meta-consent` and `norm-hyper-consent` are separately
declared and separately refuted of each other in both directions, so
**correctly predicting what someone would agree to is not having their
agreement** is a theorem about structures rather than a remark.

**The one arrow between rungs runs upward, and an axiom asserting it was
removed.** `d-meta-consent-has-an-authority` says a meta-consent's system has an
author; it costs `ax-every-system-is-authored` and nothing else, and its
hypothesis is never used. **There is no unauthored convergence.** A thirteenth
axiom stating the same thing directly was written first, and measurement showed
its statement was letter-for-letter this theorem's — so it was deleted rather
than kept as a second name for one fact. That is the same failure hypermath's
`Countermodels.lean` hit when it proved one fact twice, and a name collision was
the only thing that caught it there.

**Rescission is held outside every provision, and what follows from it is not
stated.** `ax-rescission-is-never-covered` is what makes the right unwaivable.
The operational half — that after a rescission the only licensed acts are those
licensed without the provision — is **not statable here**, because "after" is an
ordering and `Index` carries none. Adding an order to state it would have
invented the structure L3 deliberately withheld, so `GC-2` records a gap that is
larger than it looks: the layer has the strongest form of the right it can state
and the weakest form of the obligation it can discharge.

**Goodness and badness are constants of an operation type, and that is the whole
of it.** This is the decision most likely to be misread. The layer NAMES a good
and a bad and still confers no standing (evaluative standing, which is not the
standing over a frame that Section V is about): `op-goodness` and `op-badness` sit among
authority, responsibility, obligation, commitment and governance with nothing
added; `direction-of` is indexed by **space**, so a sign is not a property of an
operation alone; and no axiom anywhere connects a sign to a consent predicate, to
an act, or to a reason to act. `d-good-and-bad-are-operations` depends on **no
logical axiom at all**, which is the exact size of what "measurable" has been
answered by — a location and a sign, with no magnitude and no comparison.
The evaluative-name guard in `lean4/audit.py` had to gain its first exception for
this, and the sentence it used to carry — "no evaluative primitive, anywhere, at
any layer" — was **deleted rather than widened**, because it had become false.
What the refusal actually protects is narrower and still holds: no evaluative
name is reached from an L0 axiom.

**Standing has one route, and the route is only a necessary condition.** Tyler
declared "Singularity from responsibility to authority" on 2026-09-22 and
selected one of four readings offered: whatever has standing over a system bears
responsibility for it. The reading's wording is Claude's and the selection is
Tyler's. The easy encodings were the biconditional and the sufficient direction
— bear responsibility and have standing — because either reads more like an
answer. Either would have been a licence: if responsibility can be taken up
unilaterally, sufficiency lets whatever takes it up confer standing on itself,
and whether it can be taken up that way is exactly what nothing here settles. So
the axiom is one-way, its converse is refuted, and **no axiom has
`norm-standing` in its conclusion**. The route is named and not opened, and that
is `GC-13`. The other easy move was to reuse the word already on the table:
`op-responsibility` is one of the seven operations, and identifying
`norm-responsible` with it would need a map from `System` to `Space` that
nothing relates to the maps beside it — a sixth seam. The collision is recorded
instead of turned into a link, and so are the collisions of `norm-standing` with
L0's `Standing`, L1's evaluative standing and legal standing.

**The third limit costs no L0 axiom, and it decides nothing.**
`d-ultimate-bad-is-ground-failure` follows from `ax-ultimate-bad-is-cessation`
alone. A reader who wants L0's creation ground to **entail** that the cessation
of recreation is the ultimate bad will not find that here, and the equation is
what does the work instead. `continuation-of` is opaque and total, so the limit
is fully stated and entirely unapplied — `GC-8` — and nothing in the package
bears on whether any actual realm has ceased.

## The principal open problem

**Universal Consistency Self-Maintenance Paradox** (phrase preserved exactly): a
realm's self-maintenance of consistency appears to presuppose the very
consistency relation being maintained.

Immanence sharpens this rather than resolving it. The archetype maintaining its
realm's consistency is itself inside that realm, and so is subject to the
consistency it maintains. There is no exterior position from which maintenance
could be performed — `d-no-exterior` says so — which is precisely why the paradox
is not avoidable by construction here.

Structurally, `d-self-contained` closes the orbit. Interpretively it does not
discharge the paradox, because self-containment is stated *using* `norm-inhabits`,
the very relation immanence supplies. The structural derive neither resolves the
paradox nor depends on its resolution, and both facts are recorded rather than
elided.

## Next obligations, in order

1. **Semantic close of the opaque predicates.** Interpret `norm-other`,
   `norm-inhabits`, and `norm-returns` as grounding acts, as hypermath's L2
   closes its three opaque structural predicates. `other_is_nonidentity` already
   asks one of these questions and shows a model of the axioms answering it
   negatively, so the close is a real constraint rather than a formality.
   L2 did not do this: the will layer adds `will-of`, which is a new opaque
   predicate and a new seam, rather than closing the three that were already
   there. L1 did not do it either, and added six more; L3 added another
   fourteen and L4 another sixteen, and neither closed any. (This read "L3
   added another nine" until 2026-09-22, and did not mention L4. The measured
   figures are held by `tests/test_declared_counts.py`, which does not read
   this file.)
2. **The normative-force obligation, GC-5.** Either derive that
   membership-with-exposure carries normative force, or state precisely what
   further structure a derivation would need. It is currently declared.
3. **Lean 4 translation and an audit that publishes its own open obligations.**
   DONE, in `lean4/`, following hypermath's pattern: Mathlib-free, no `sorry`,
   and every derive's `#print axioms` report checked against what its `.hm`
   source claims it rests on. It counts assumptions rather than hiding them,
   and it discharged none: the audit prints forty open obligations on
   every successful run (thirty until 2026-09-22, which L4 had already made
   stale, and thirty-eight until 2026-09-23, when L0's operations and values
   added two). What it added is a price list, not a warrant.
4. **Staged bridge for L0 standing.** `metamathethicology.will_electrophysics`
   already transports the L2 tensor into domain-tagged, ordinal-staged judgments
   under declared bridges, so the pattern exists and satisfies that package's
   requirement rather than bypassing it. L0 standing has not been transported.
   A bridge justification stating why a structural fact about inhabitation
   licenses a `METAETHICS` judgment still has to be written, and it will not be
   supplied by the will transport, which begins above that seam rather than
   crossing it.
5. **Arbitrary-depth exposure, if wanted.** Currently refuted at depth three. Any
   axiom restoring it must be shown independent of the existing four and must not
   break the operant. (Noted 2026-09-23. L0 has five axioms since that day. The
   fifth concerns values and operations and says nothing about exposure, so an
   axiom restoring exposure must be independent of all five.)
6. **Historical role assignment, L2 `GC-4` (retired).** The former six-component 3/2/1 claim was
   declared structure and is no longer active. This historical obligation asked what
   a derivation would need. It is the claim an electrical reading depends on, and
   it is not established by one.
7. **Obligations that left with the transport, listed so the move is not
   mistaken for a discharge.** The warrant for the transport, the charge-constant
   law, and units are now carried by `metamathethicology.will_electrophysics` as
   its `GC-3`, `GC-4` and `GC-5`. `hyperphysics` records the general form of the
   warrant problem as its own `GC-4`: no soundness criterion for a transport
   exists, so there is currently nothing to derive such a licence from. Neither
   field fills that hole and neither claims to.

8. **Non-linguistic subjectification, L1 `GC-4`.** Whether a first perspective
   can be taken on anything without language. Tyler names it as a separate
   problem and it is left as one. `nonlinguistic-subject` shows the axioms
   admit such an object, which is not evidence that one exists, and no finite
   model could be. `ax-tom-via-language` itself is stated rather than assumed
   -- that much L1 `GC-2` discharges -- but it is argued for nowhere, and what
   the translation supplies is its price, not its warrant.
9. **The sufficiency condition, L1 `GC-5`.** That a deciding, theory-of-mind
   representable object must be subjectifiable rather than merely describable
   as if it were. `ax-subjectify-via-tom` is declared, and the as-if reading is
   exactly what a sceptic would press.
10. **The coextension is stipulated, L1 `GC-7`.** That an object is an entity
    exactly when it can be represented as having a will is a second declaration,
    stated beside the class definition rather than derived from it. It is stated
    on the class; the narrower reading — coextension with subjectifiability
    alone — is a one-axiom change, is not ruled out, and comes apart from the
    one taken at `inert-subject`.
11. **Representation is not possession, L1 `GC-8`.** `will-representation-of`
    yields the will that REPRESENTS an object, never the will that object BEARS.
    Nothing connects them, so this is `GC-5` reached through the will instead of
    through the first perspective. The two obligations unify and neither
    shrinks. It is also why L2's seam is still open: `will-of` is used by
    nothing, and the reordering that put entity below will moved the layer where
    saying so costs anything — L3 is where the seam is now held in scope and not
    used.
12. **The second seam, L3 `GC-5`.** That an entity is situated in a medium at
    all is an addition to L0, L1 and L2, not a consequence of any of them.
    `medium-of` and `will-of` share a domain, have different codomains, and no
    axiom relates them, so this is a second assumption beside the first rather
    than progress on it.
13. **Consciousness prior to time, L3 `GC-6`.** Declared and not derived, and
    **larger than it was**. This entry previously read "not stateable at this
    layer: `Index` carries no order". That reasoning was wrong in one specific
    way — **priority is not order**. The claim is a dependency between `Medium`
    and `Index`, not a relation inside `Index`, and the total map
    `bearer-of :: Index -> Medium` states it without giving `Index` any
    structure. `Index` still carries no order, no metric and no direction. The
    layer now *assumes* what it had merely failed to state, which is a larger
    commitment and not a smaller one. Either derive it from something below —
    and nothing below L3 mentions consciousness — or leave it declared.
13a. **The third and fourth seams, L3 `GC-13a` and `GC-13b`.** That a bridge is
    carried in a language at all (`language-of`), and that every position of the
    chain has a bearer (`bearer-of`). Both are assumed exactly as `medium-of` is,
    and none of the four assumed maps is related to any other by an axiom. A
    third and a fourth assumed map are not progress on the first two.
13b. **What a projection is, and what an objectification is, L3 `GC-13c`.**
    "an amorphous objectification of a projection of a reality" names two steps
    and this layer supplies neither operator. One opaque predicate records the
    relation the two steps end in, and `Thought` carries no structure at all —
    nothing decomposes a thought, compares two, or counts them.
14. **What "enough" means in willfield modelling, L3 `GC-7`.** The declaration
    folds a threshold into an opaque predicate. Whether it is a degree, and
    whether it is the same for every pair, is not asked anywhere.
15. **A convergence criterion, L3 `GC-8`.** `norm-converges` is opaque, and L2's
    temporal chain supplies an order rather than a limit, so "derivational
    convergence" is doing work no structure in this package does.
16. **The fifth seam, L4 `GC-5`.** `space-of` is assumed. L0, L1, L2 and L3
    mention no space, so nothing below derives it, and the operations all act on
    a space handed over with nothing under it. **Five seams across three layers,
    none discharged by the layer that added it or by any layer since.**
17. **What "enough information" amounts to, L4 `GC-6`.** `norm-sufficient`
    absorbs the same unanalysed word L3's `norm-willfield-modeled` absorbs, so
    the package now owes that account **twice**, related by nothing. This is
    item 14 reached a second time from a different direction, and recognising
    two obligations as one is not progress on either.
18. **A measure, L4 `GC-7`.** The declaration says *measurable* goodness and
    *measurable* badness; the layer supplies a location and a sign and no
    magnitude, no order on `Space` and no comparison of any two things. With no
    arithmetic, neither the offsetting claim nor its denial is stateable.
19. **Applicability of the third limit, L4 `GC-8`.** `continuation-of` is opaque
    and total, so the ultimate bad is fully stated and decides nothing for any
    actual realm.
20. **Finite structures for L4 in Lean.** There is no `ConsentModels.lean`. Every
    finite claim about this layer — nineteen conclusive refutations, and the
    independence of twelve of thirteen axioms — rests on the Python structures
    alone, which is a weaker guarantee than any other layer in this package
    carries. (Fourteen, and eleven of twelve, until 2026-09-22.)
21. **What confers standing, L4 `GC-13`.** Section V names one route to
    standing over a system — bearing responsibility for it — and opens none: no
    axiom has `norm-standing` in its conclusion, so which authorities have
    standing is said nowhere. Two supplies are missing. `norm-responsible` is
    opaque, so the route is only as determinate as the word "responsibility",
    and assuming an analysis of it would add a sixth seam. And there is no
    sufficient condition for standing: being a system's authority, bearing
    responsibility for it, and the agreement reached inside it are each refuted
    as one. Whether responsibility can be taken up unilaterally is part of this
    obligation, and the answer decides whether any sufficient condition built
    on responsibility would be a licence. **The number is shared with L3's
    `GC-13a`, `GC-13b` and `GC-13c`, and the criteria are unrelated.**

These are additive research obligations. None of them is permission to assume an
unproved principle or to weaken an existing countermodel.
