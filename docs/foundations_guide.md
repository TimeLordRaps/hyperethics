# A reader's map of the foundations repositories

Start with the question you have. These repositories are related, but a link
between them is a reading route, **not** a proof, an import, or permission to
transfer one field's claims into another. Each repository's own README and
validation record control its current scope and status.
The links below lead to public GitHub state. Local checkouts and unpublished
branches can contain additional work; this map names a branch explicitly when
that is the route a visitor must use.

| If your question is about... | Start here | What you will find |
|---|---|---|
| How a formal universe is generated from `□` | [Hypermath](https://github.com/TimeLordRaps/hypermath) | Four specification layers, a Lean 4 translation, finite models, and explicit unresolved proof obligations. |
| What a derivation structure can be before a full logic | [Hyperlogic](https://github.com/TimeLordRaps/hyperlogic) | A `turn`-based triangle at its first layer; it does not yet supply connectives, quantifiers, inference rules, or proof objects. |
| How creation, will, minds, and consent enter a moral foundation | [Hyperethics](../README.md) | Five declared layers; the innocence and formation work is a proposed **FRAME** extension above them. |
| How recursive form, frame, and representation are named | [Hyperstratum](https://github.com/TimeLordRaps/hyperstratum) | A vocabulary and ontology for base, meta, and whole-form structure. |
| How the `□` symbolic vocabulary is taught and explored | [Hypergrammar](https://github.com/TimeLordRaps/hypergrammar) | A docs-first learning path, interpreter, and an open-frame register. Its broad self-verification thesis is a target, not a result established by this map. |
| How the four domains are combined without equating them | [Metamathethicology](https://github.com/TimeLordRaps/metamathethicology) | An experimental operation space for metamath, metaphysics, metaethics, and metalogic; full self-derivation remains a research target. |
| How a narrative might originate from limited cognition | [Meta-morphoscripted Origination](https://github.com/TimeLordRaps/meta-morphoscripted-origination) | A publicly named inquiry, not a published theory: as checked 2026-09-27, `main` contains only `LICENSE`. Its public description asks about narrative and religious anchor points; no formal operator or result is published. |
| Exact transfinite arithmetic and bounded satisfaction | [Ordinatics](https://github.com/TimeLordRaps/ordinatics) | Computation below `omega**omega` and a companion manuscript; no arbitrary arithmetic-truth decision procedure. |
| Cyclic sets and graph-based identity | [Grounded Hyperset Theory](https://github.com/TimeLordRaps/grounded-hyperset-theory) | Accessible pointed graphs, bisimulation, and constructive membership; its manuscript is not machine-checked. |
| Six executable calculus pathways | [Grounded Hypercalculi](https://github.com/TimeLordRaps/grounded-hypercalculi) | Language, Meta, Hyper, Ordinal, Real, and Oracle calculi, each with stated capability limits. |
| Ordinal counts across evaluations of finite-state simulations | [Hyperprobability's public feature branch](https://github.com/TimeLordRaps/hyperprobability/blob/feat/hyperprobability-0.1/README.md) | The model uses Ordinatics stages; its counts are not empirical chances for physical events. As checked 2026-09-27, public `main` holds only `LICENSE`, so the implementation and README are reached through the feature branch. |
| Physical-law forms and guarded cross-field transport | [Hyperphysics](https://github.com/TimeLordRaps/hyperphysics) | Named laws, validity conditions, failure modes, and a transport interface. Current scope retains static features of operations; hypermechanics and hyperdynamics are separate field declarations. Its own ground and a general transport-soundness criterion remain open. |
| A proposed biology-like tier of operations | [Hyperbiology](https://github.com/TimeLordRaps/hyperbiology) | A declared future field, not an implemented `.hm` theory or package. As checked 2026-09-27, its public repository has no published branch or files. |

## What a link between repositories means

| Relationship | Concrete route | Boundary |
|---|---|---|
| Declared software dependency | [Hyperprobability's feature branch](https://github.com/TimeLordRaps/hyperprobability/blob/feat/hyperprobability-0.1/README.md) depends on [Ordinatics](https://github.com/TimeLordRaps/ordinatics) for exact ordinal stages. | This is an unreleased branch relationship; using Ordinatics arithmetic does not turn a simulated ordinal count into an observed physical probability. |
| Formal interface dependency | [Hypermath](https://github.com/TimeLordRaps/hypermath) imports an Ordinatics transfinite declaration in its Lean 4 Layer 3. | An imported interface does not discharge Hypermath's admitted results or prove the source-to-Lean interpretation. |
| Sibling grounds and citations | Hypermath's `□`, [Hyperlogic's](https://github.com/TimeLordRaps/hyperlogic) `turn`, and [Hyperethics'](../README.md) `create` invite comparison. | They remain different primitives; a citation transfers no theorem, moral standing, or implementation. |
| Explicit combination | [Metamathethicology](https://github.com/TimeLordRaps/metamathethicology) places a will-electrophysics proposal between [Hyperethics](../README.md) and [Hyperphysics](https://github.com/TimeLordRaps/hyperphysics). | A named bridge is required; electrical units, physical mechanism, and normative force do not follow from matching form. |
| Declared future tier | [Hyperbiology](https://github.com/TimeLordRaps/hyperbiology) names a biology-like tier after hyperphysics and a proposed hyperchemistry. | The later tier and hyperchemistry are declarations, not implemented foundations. |

These are examples of different edge types, not a complete dependency graph.
When a claim depends on another repository, check the exact source, version,
interface and evidence at that repository before carrying it across.

For the distinction between a harmful or misleading effect and evidence of
intent, the adjacent [Taxonomy of Misrepresentation](https://github.com/TimeLordRaps/taxonomy-of-deception)
provides a separate receiver-first vocabulary. Hyperethics' formation chapter
uses that distinction as an analogy when separating authority-induced chaos
from negative intent; no taxonomy classification establishes an ethical verdict.

## Follow a claim back to evidence

In [Hyperethics](../README.md), read the [layer map](../README.md#what-is-actually-established),
then the [innocence and formation chapter](innocence_and_formation.md), then
[normative narrative](normative_narrative.md) for its proposed structuring and
self-correction role, then
[validation](../VALIDATION.md) and [open obligations](../README.md#open-obligations).
The executable examples are synthetic; they do not classify a real person's
innocence, an authority's intent, a life's ethical net, or relative blame.

In another repository, use its own README's status and reading path before
following a cross-repository link. In particular, `FORM`/`FRAME` labels in a
source specification are not a substitute for checking its stated proof or
validation gate. This map is a navigation aid, not a single dependency graph or
a claim that the family has one common completed foundation.

For an interactive interaction graph and searchable public application
programming interface (API) index **in a checkout**, run
`python scripts/build_pages.py --output _site` and open
`_site/family/index.html`. That generated view records the published default
branches at generation time. A citation edge means only that a tracked source
names another repository; check the edge kind and source before inferring an
import or dependency.
