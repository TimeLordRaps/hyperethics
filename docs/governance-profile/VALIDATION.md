# Local validation receipt

**Will migration note (2026-12-22):** the original six-slot role division and
electrical-reading references below describe the historical design or dated
evidence. They do not supply the current three-axis L2, a conversion to it, or
a current validation result. See the root README and migration guide.

## Certified-intellidynamics supplement (2026-10-18)

On branch `codex/certified-intellidynamics`, CPython 3.12.8 on Windows,
`python -m pytest` collected and passed **418 tests, zero skips** in 3.66 s.
The run covers the native six-will transition interface, exact state/effect
binding, environmental timescales, distinct self/social adaptation and
self-representation/social-reception fields, component/agent/human relations,
the distinct-bearer interpretation boundary, and pre-regime authorization of
an exact successor. `python -m ruff check src tests scripts` passed. The only
diagnostic was the host environment's pytest-asyncio default-loop-scope
deprecation warning.

The regenerated source manifest contains 35 files with canonical mapping digest
`16f581ba55d4aa5de2c5b34f70e6a10ba30dc535b0b0863ec96d97fb7b48d8b4`;
`python scripts/regenerate_manifest.py --check` reports it current. This is a
current-worktree supplement and does not rewrite the earlier multi-interpreter
receipt below.

Date: 2026-10-11 for L2 governance; 2026-09-20 for L0 and L1. Status: the L0 creation
ground, the L1 will layer and the L2 governance layer are validated for the bounded
claims below. The layers above L2, the Lean translation, the transport of L0 standing
into an operation space, and the named interpretive obligations remain open.

This receipt adds the L2 section below and leaves the L0 and L1 sections as they were
recorded on 2026-09-20, because their bytes are unchanged apart from the report. Where
a figure in those sections has moved, the L2 section says so: the suite grew from 96
tests to 396, `tests/test_report.py` now expects five conclusive refutations where it
expected three, and the executable report has an L2 section.

The earlier L1 note stands: the electrical reading of the will tensor left this
package on a declared placement recorded in `L1_will.hm`; what it covered is now
covered by `metamathethicology`'s own receipt.

## L2 governance (2026-10-11)

### Coordinates

- Repository `hyperethics`, branch `main`, parent commit `ab0a16e`, which holds the L2
  code and its tests; the commit carrying this receipt adds the spec, the report, the
  interchange form and the documents. The manifest below binds the bytes.
- CPython 3.11.15 on Linux for the main run, and the same suite under CPython 3.10.20
  and 3.13.14 on Linux, matching the two interpreters of the CI matrix. pytest 9.1.1,
  pytest-timeout 2.4.0, ruff 0.16.10. `pyproject.toml` supplies `-vv -s --durations=10
  --timeout=30`.
- **No runtime dependencies.** L2 imports only the standard library.
- The implementation and tests are byte-bound in
  [`validation/source-manifest.json`](../../validation/source-manifest.json). The digest of
  its canonical `files` mapping is
  `7458d0cfc4abb99af5b1012316e287203a714c33979cec677bef3b882fbaa64c`. The manifest
  identifies tested bytes; it does not sign or certify them.

### Observed checks

```console
python -m pytest tests
python -m ruff check src tests
python -m hyperethics
python -m hyperethics check examples/two_key.json
```

- **396 passed, zero skips**, once per interpreter, on 3.10, 3.11 and 3.13. 300 are
  new: 42 on structure, 45 on capture, 77 on the rule, 30 on laws, 15 on the L0 bridge,
  65 on the interchange form and its shipped examples, 15 tying the spec to the code,
  3 tying the manifest to the tree, and 8 added to the report tests. The 96 earlier
  tests pass unchanged except that the refutation count in the report test went from
  three to five, for the two L2 refutations.
- Lint passed with no findings. The executable report and `check` exit zero under 3.10, 3.11 and 3.13,
  every line of it is ASCII, and it prints nothing marked `UNEXPECTED`.
- **The seven clauses are independent.** Seven finite systems, each failing exactly one
  clause and satisfying the other six. The three causes that would have been clauses
  (`unchecked`, `hollow-check`, `irreversible-without-ex-ante-check`) are not, since each
  implies `collusion-capturable`.
- **The exact outlay is checked against its definition.** `control_outlay` is compared
  with every ordered sequence of purchases played out literally, on about 2000 cases
  (400 random systems, with and without reinvestment, each power, random free sets).
  Gate size and gate cost are compared with brute-force covers on 300 and 250 random
  systems, command closure with plain relaxation on 300, silent spread with a plain
  fixpoint on 250, and the reported purchase order is replayed and shown to run dry
  with one unit less.
- **Properties, each on seeded random systems.** Reinvestment never raises an outlay;
  a larger free set never raises one; a stakeless check never lowers any gate or
  outlay (250 systems); one more command lowers a gate by at most one root (300);
  `resilience` equals a coalition search (600, half of them one change from a system
  that obeys the rule); the no-apex dichotomy holds (600, with at least 60 on each
  side), and so does the claim that every simple loop, not only the one found, has two
  holders (300 systems, over 100 loops); the four derives hold in every one of 300
  systems built to obey the rule and each fails in more than 20 of 600 random ones, so
  none is vacuous; `declared_implies_actual` is exactly the hidden command that breaks
  an otherwise sound system; the rule reads only structure, not order or names.
- **Laws.** A law is enacted exactly when its successor obeys the rule, over 700 random
  laws on systems built to obey it (at least 100 enacted and 100 refused); a system
  that obeys the rule stays in it under runs of up to 25 laws (150 runs); the same laws
  applied without the check leave a system outside the rule in at least 90 of 100 runs.
  Ten named laws are tried, among them the disclosure law, which is refused.
- **Exhaustive on two realms.** All 32768 realm models on two realms were enumerated;
  1024 satisfy the four L0 axioms; 512 of those have universal immanence; 152 obey the
  rule when read through `governance_of`. In every model of the axioms on two realms the
  archetype's power has no exempt reach. The numbers are pinned in a test as a golden
  vector.
- **The bridge is faithful where it claims to be**, on the seven L0 models and on
  random ones: a power is exempt exactly when L0 says its bearer is not archetypal, and
  blockable exactly by the realms that return to it.
- **What each clause does to the price** is pinned from numbers worked out by hand
  before they were run: `two_key` costs an insider 3, a buyer 6, a funded attacker 6,
  and 30 to hold for ten periods; `exempt_only`, `unbounded_term` and `hidden_only` cost
  the same to take; `single_key` and `suzerain` cost less.
- **Mutation.** 38 seeded defects were applied to copies of the tree and each was
  caught by at least one test: 7 in `capture`, 12 in `corruption`, 8 in `laws`, 3 in
  the report, 6 in the interchange reader and writer, and 2 that corrupt a shipped
  example. One mutant first survived (an irreversible power's ex-post blocks counted as
  independent checks in the no-apex test); a test was added and it is now caught.
- **The spec is tied to the code.** Every `axiom`, `derive`, `non-derive` and `open`
  name in `L2_governance.hm` is named in the source or the tests, the user's two
  statements are in the spec and the README exactly as given, and the spec declares no
  evaluative primitive.
- **The Lean 4.14.0 kernel accepted the 15 primitive and opaque declarations of
  `L2_governance.hm`** when the three specs were translated together through `hmtrans`
  (receipt digest `010913264c7424994df4fc6fdd7f10ebe90360df07db067c65e03bee97be6b55`).
  That checks they are well typed and nothing about what they mean. The same run
  demoted L0's four axioms with "type expected"; that is a property of the translated
  L0, recorded in `DESIGN.md`, and was not changed here.

### What the L2 checks do not establish

Model checking **confirms nothing universally**. Every claim reported as `HOLDS_IN_MODEL`
was checked against finite systems of at most eight parties in the tests, and the two
refutations are conclusive only because a single countermodel that obeys the rule
settles a universal claim.

- **The rule is adopted, not derived.** It inherits `GC-5` unchanged: nothing here
  derives that anyone is required to adopt it. Its stated reason, that a structure
  outside it topples itself, is made precise as a conditional about a capture model.
- **The declaration's "otherwise" holds in the model clause by clause and not as a
  blanket claim.** A gate one party can pass, or a seat held from outside, lowers the
  price of taking a system; an exempt reach does so beside a gate one party can pass; an
  unbounded term lowers the price of keeping a power and not of taking it; undeclared
  command and self-funding capture lower the price of taking only where they reach a
  gate or the amendment power. `exempt_only` and `unbounded_term` cost what `two_key`
  costs to take. This is recorded as `nd-every-corrupting-power-topples`.
- **The rule does not make a system unbreakable.** Every gate has a finite price. This
  is conclusively refuted as a consequence of the rule.
- **Prices and stakes are inputs.** Nothing derives them. The capture model, with its
  assumptions of one-time prices, command that costs nothing further, and stakes
  collected once and reinvested, is not shown to describe any real institution
  (`nd-adequacy-of-the-capture-model`).
- **Shadow control is supplied as data.** The model can show that a system passes on its
  declarations and fails in fact; it cannot detect undeclared command in a real
  institution.
- **Two readings of "implicit control" are implemented and the choice between them is
  `OPEN`.**
- **The property tests are samples.** They use fixed seeds, systems of at most five
  parties (eight for those built to obey the rule), and a few hundred cases each. The
  two-realm census is exhaustive and the only exhaustive result; nothing is claimed for
  three realms.
- **Exact analysis stops at 14 parties.** Larger systems must be grouped into roles. At
  the limit, on a system that obeys the rule, the search over insider coalitions took 5.1
  s for a collusion bound of 3, 8.9 s for 4 and 12.4 s for 5 on the machine used; it is
  exponential in the party count and in the bound.
- **No L2 statement has a proof-assistant theorem.** The translator leaves the spec's
  axiom and derives untranslated, so L2's results are executable checks and nothing
  stronger.

### Exclusions

- `OS_CAPABILITY_GUARD`: Windows and macOS execution, and the CI matrix itself, were not
  run; the suite ran on Linux under three interpreters.
- `EXTERNAL_SERVICE_BOUNDARY`: no continuous integration, release publication or
  package-index installation was performed. A wheel and source distribution were not
  built.
- `PERFORMANCE_OR_DURATION_EXCLUSION`: no benchmark beyond the timings above.
- The host checker trusts Python and ordinary in-process object integrity.


## L0 and L1 (2026-09-20)

### Coordinates

- Repository `hyperethics`, branch `main`, private repository
  `TimeLordRaps/hyperethics`. The validated bytes were committed and pushed
  unchanged. Publication records where they live; it is not an additional check.
  **Superseded 2026-10-11:** the repository is now public (observed in the hosting
  platform's repository listing for the session, `visibility: public`). The sentence
  above was true on 2026-09-20 and is kept as written.
- Python 3.12.8 on Windows, pytest 9.1.1, ruff 0.16.8.
- **No runtime dependencies.** The package imports only the standard library, so
  there are no dependency pins to record and no dependency source to trust. This
  is a design commitment stated in `DESIGN.md`, not an incidental fact. As of
  this receipt the package also carries no *citation* of another field: the
  borrowing that needed one moved to `metamathethicology.will_electrophysics`,
  and the cross-checks holding it to `hyperphysics`' exact bytes moved with it.
- The implementation and tests are byte-bound in
  [`validation/source-manifest.json`](../../validation/source-manifest.json). The digest
  of its canonical `files` mapping is
  `4bc06ea5963d400e30e58705610549e30437a87e22f52b44cd8bea9ae5b64e74`.
  The manifest identifies tested bytes; it does not sign or certify them.

### Observed checks

```console
python -m pytest tests
python -m ruff check src tests
python -m hyperethics
```

- **96 passed, zero skips, one run.** The package has no optional import and no
  conditional path, so there is no second configuration to report. The earlier
  receipt reported two runs because `tests/test_citations.py` required
  `hyperphysics`; that module now lives in `metamathethicology`, and the dual-run
  disclosure lives in that repository's receipt.
- Lint passed with no findings.
- The executable report exits zero and reports its open obligations as `OPEN`,
  `NOT_ESTABLISHED`, or `NOT_IMPLEMENTED`. Tests assert that it never upgrades
  one of these, and that it never asserts a checked claim was proved or is valid.
- **Axiom independence is established conclusively.** Four finite structures,
  each satisfying exactly three axioms and failing the fourth. One countermodel
  settles the independence of one axiom, so this result does not depend on the
  number of confirming models.
- **Two universal claims are refuted conclusively**, each by a structure
  satisfying all four axioms: that every bearer inhabits what it creates
  (`separating`, witness `rival`), and that exposure reaches depth three
  (`orbit`, witness `archetype`).
- The operant `d-self-contained` holds in every model of the axioms and fails in
  both `without-immanence` and `without-archetype-self`, at exactly the predicted
  realm in the latter. This is the executable form of the claim that the operant
  needs both axioms and that neither alone suffices.
- Negative cases reject a partial `create`, a `create` leaving the carrier, an
  archetype outside the carrier, relations naming unknown realms, duplicate realm
  names, a non-positive exposure depth, and unknown bearers passed to the norms
  functions.
- `Verdict.__bool__` raises, and `refuted_by` raises `NotAModel` when handed a
  structure that breaks an axiom. Both are tested directly, because the epistemic
  contract is only real if it is enforced.
- `hyperethics.norms` is asserted to declare no `good`, `ought`, `prefer`,
  `value`, `harm`, or `choose`, and bearer summaries are asserted free of
  evaluative vocabulary.

#### L1 will

- **One universal claim is refuted conclusively.** That self-representation as
  creator entails a self-sourced invariant will, witness
  `default-functional-entity`, which represents as creator while its invariant
  will is sourced entirely from outside. One countermodel settles a universal
  claim, so the result does not depend on how many cases agreed.
- **A second refutation bearing on the same discriminator is proved elsewhere.**
  That a different invariant will entails a different resonant rate is refuted in
  `metamathethicology.will_electrophysics`, where the transported numbers live.
  It is recorded in `L1_will.hm` and published by this report as a fact this
  layer relies on and does not prove. **Nothing in this repository checks it.**
  That package's receipt is where the check is recorded.
- **The discriminator is asserted to read the source and nothing else.** Exactly
  one canonical profile is a true moral operator; self-representation spans both
  verdicts; and two profiles differing only in `InvariantSource` receive opposite
  verdicts.
- **The tensor's structure is checked.** The six components are asserted to be
  exactly the declared ones in the declared order; every component has exactly
  one role; every role is occupied; the division is three states, two
  coefficients and one driving term; and the temporal chain is asserted to be the
  state components, in derivative order.
- **The layer is asserted not to contain what left it.** Thirteen names belonging
  to the transport are asserted absent from `hyperethics.will`; no public name
  and no enum value in that module contains an electrical term; and the package
  is asserted not to import its own combination field. These are the checks that
  keep a documented split from quietly becoming a duplicated one, and the
  vocabulary check is the one that matters most, because a borrowing hides in
  names long after it has been removed from imports.
- **The report is asserted to publish the tensor, its roles, the refutation this
  layer owns, the refutation it no longer owns, and the name of the field that
  took the rest.** A report that quietly dropped one of these would fail.
- Negative cases reject a non-`Component` passed to `role_of`, a non-`Role`
  passed to `components_with_role`, and profiles carrying a non-enum source, an
  empty entity, or a non-boolean self-representation.

### What the checks do not establish

Model checking **confirms nothing universally**. Every claim reported as
`HOLDS_IN_MODEL` was checked against finite structures with at most three realms
and is not thereby valid. Only the independence result and the two refutations
are conclusive, and they are conclusive because a single countermodel settles a
universal claim, not because many models agreed.

- `GC-5`, that `norm-inhabits` carries normative rather than merely descriptive
  force, is **declared, not derived**. It is the load-bearing interpretive claim
  of the entire layer and nothing here discharges it.
- `GC-6`, the **Universal Consistency Self-Maintenance Paradox**, is **open**.
  `d-self-contained` closes the creative orbit structurally while being stated
  using `norm-inhabits`, the very relation immanence supplies. The derive neither
  resolves the paradox nor depends on its resolution.
- The three opaque predicates have no L1 semantic close. `other_is_nonidentity`
  shows a model of the axioms reading `other` reflexively, so the close is a real
  constraint that has not been imposed.
- No proof-assistant theorem, adequacy proof, empirical validation, or ethical
  soundness result exists for either layer. These are **unimplemented research
  obligations, not skipped passing tests.**
- **The six-component decomposition of will is declared, not derived.** No
  argument is offered that six is the right number, that these six are
  independent, or that an L0 bearer has a will at all. `will-of` is a new opaque
  predicate and a new seam between the layers, and L1 added it while closing none
  of the three that were already open at L0.
- **The 3/2/1 role division is declared, not derived.** It is the claim an
  electrical reading of the tensor depends on, and it is not established by one.
  A reading that succeeds does not license the structure it presupposed.
- **The obligations belonging to the transport are not discharged by having
  moved.** The warrant for the transport, the charge-constant law, and the
  absence of units are now carried by `metamathethicology.will_electrophysics`
  and appear in its receipt, not this one. Moving material relocates the
  obligation; it does not retire it. `hyperphysics` records the general form of
  the warrant problem as its own `GC-4`, and no field in this family fills it.
- **Nothing here checks the transport's citations.** The earlier receipt for this
  repository reported a run in which every borrowed law was checked against
  `hyperphysics` character for character. No run of this suite does that any
  more, because the module that did it is no longer here. Do not read the earlier
  receipt as covering these bytes.
- **The simulation claim is not adjudicated.** It is recorded as a user-declared
  framework claim, preserved exactly, and is neither verified nor contradicted.
  Nothing in L1 depends on it.
- Whether finite realm models are adequate to the intended reading of an
  archetypal creator within its universe is **not established**. The models are
  finite interpretations of four primitives. Reading a realm as a person, a
  world, an action, or an agent is an interpretation L0 does not license.

### Exclusions

- `OS_CAPABILITY_GUARD`: Linux and macOS execution and cross-platform build
  comparison were not run on this Windows host.
- `PERFORMANCE_OR_DURATION_EXCLUSION`: no exhaustive search over realm models was
  performed. The countermodels are hand-constructed and individually checked;
  no claim is made that they are minimal or that the search space was covered.
  Other Python versions were not exercised.
- `EXTERNAL_SERVICE_BOUNDARY`: no continuous integration, release publication,
  or package-index installation was performed. A wheel and source distribution
  were not built.
- The host checker trusts Python and ordinary in-process object integrity.
  Arbitrary code with permission to mutate the running interpreter is outside
  the trust model.
- **No preprint exists for this repository**, none is drafted, and no check
  here bears on one. The `Universal Consistency Self-Maintenance Paradox` is
  the principal open problem and remains `OPEN`; nothing in this receipt
  bears on it either.

### Environment note

The `C:` volume on this host was at 100% capacity during this work, which caused
the initial dependency install to fail with `ENOSPC` until the temporary
directory was redirected to `E:`. This affected tooling only. It did not affect
the checked bytes, and the recorded manifest digest reproduces against the tree.
