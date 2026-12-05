# Active Project Basis

Repository memory feedback cycle, updated 2026-12-05.

The V3.14 native OpenClaw memory-slot baseline and parity-preserving Q40 phase
kernel are merged on main through PR #4 at `e798a72b34f1d62725cc31163a4e5ee144656932`.
That task and branch reconciliation are completed. Its working branch was
archived; do not recreate it or restart V3.13/PR #1 from a historical taskbook.

The shared development baseline is `main`, with the active 速记本 at `sujiben/field`.
Repository-memory experiments feed measured improvements into this baseline.
Core selects results by physical geometry. Access resolves the resulting handles
to their canonical evidence. The Lab skill may reuse these native files across
sessions and must recheck Git evidence at the requested revision.

Start subsequent development from the current main tip and the maintained 速记本.
Use a task branch when isolation is useful, compare baseline and candidate on the
same inputs when evaluating behavior, and bring validated changes back into main.
The earlier `experiment/repository-memory` branch is a historical experiment base,
not a required route for new work. Preserve unsuccessful trials so later improvements
can be compared against the original result.

Existing migration work also continues, including unfinished WIP. The user authorizes publication of all Nollm code
to `awdawmip/Nollm`, excluding secrets and personal data. Verify each batch by
source paths, exact bytes/hashes and fixed-commit remote readback; record existing
test outcomes or `NOT_RUN`. Passing all historical tests, completing real bridge
integration, receiving full Git history or all 60 historical ZIPs are not
prerequisites for accepting a verified code batch. Record remaining migration
gaps separately; batch acceptance does not establish functional readiness or full
migration. Canceled operations remain canceled. Actual access denials and platform
restrictions remain binding; this scope does not authorize bypassing them or
resuming canceled calls.

## Current priority: a notebook for every project

On 2026-12-01 the user confirmed the long-term goal: every project should carry
and maintain its own Nollm 速记本. Each project owns its field, sources and history;
Nollm provides the shared implementation and usage protocol. The
[long-term roadmap](NOLLM_LONG_TERM_ROADMAP.md) records this direction and the
[project notebook guide](NOLLM_PROJECT_NOTEBOOK_GUIDE.md) gives the runnable use.

The current stage is project-companion technical validation: make new-project
onboarding, existing-field continuation, source retrieval, rooted readback,
revision/history, restart and project isolation work in actual use. Validate the
code and instructions together, then continue trials in our own projects. The
first trials use Nollm's notebook and the existing independent global-content
field. The global knowledge scheme and canonical entry remain unchanged.

The [project companion v1](NOLLM_PROJECT_COMPANION_V1.md) adds the worktree
entry, pinned-source improvements, native self-maintenance and fresh-reader
comparisons on both a synthetic project and this project's original field.

The 2026-12-05 continuation verifies linked-worktree isolation in the installed
CLI and retains it in the focused six-test module. The fresh ordinary-prompt
Codex case is prepared, but this execution environment failed before model
startup; its status is `INCONCLUSIVE_ENVIRONMENT`. Continue from the concrete
[local-agent handoff](tasks/NOLLM_LOCAL_AGENT_HANDOFF_20261128.md) and the
[fresh-case instructions](../../lab/nollm-lab/repository_memory/NOTEBOOK_CODEX_HANDOFF_20261202.md#fresh-ordinary-prompt-case).
Historical Codex successes and failures remain separate evidence.

The [2026-12-01 validation report](NOLLM_PROJECT_NOTEBOOK_VALIDATION_20261201.md)
records this stage's actual fixes, tests and copy-only trials. Python/installed
CLI results, a real LLM's native encounter, and a named harness live run are
different evidence scopes. The user goal does not imply every project has
already been provisioned or every harness has passed.

## Current review and local execution plan

The [2026-11-28 architecture review](NOLLM_ARCHITECTURE_REVIEW_20261128.md)
examines the active paths at `d6e5e5c54a6c542bf66345b6f8f72bb9f3151e3d`.
The [test–optimization plan](tasks/NOLLM_TEST_OPTIMIZATION_PLAN_20261128.md)
and [local-agent handoff](tasks/NOLLM_LOCAL_AGENT_HANDOFF_20261128.md) define
the user's next local execution: current regressions, complete rooted readback,
shared CLI/provider encounter behavior, same-content quality comparisons, actual
growth costs and an explicit same-profile production-p8 candidate.
The repository-memory CLI and OpenClaw memory-slot currently use different
orchestration paths; their integration and new independent evaluation remain
execution work. The current notebook stage selects the relevant onboarding,
read/write/source and project-isolation work from that plan; shared provider,
large-scale performance and production-p8 work remain later independent work.
The existing global-knowledge scheme and normal entry remain unchanged while
private real-content trials use independent field copies.

## Fixed functional test snapshot

The [2026-11-23 fixed test baseline](NOLLM_TEST_BASELINE_20261123.md) and its
[configuration snapshot](NOLLM_TEST_BASELINE_20261123.json) identify
`nollm-test-20261123.1`, with runtime code and original field fixed at
`f37667bf232360d0c26d37de0639285084230ddc`. The actual implementation is
`parity_preserving_q40_residual_mask_kernel_v2`, with the existing Q40/96 public
contract. This run passed 178 focused tests and replayed actual stored-Surface,
revision and move behavior. The existing Lab quantized p12 default and explicit
p8 option retain world-unit and representation-anchor dependencies; user-selected
adjacent local-p8/96 normalization was its implementation continuation. The
[2026-11-24 local executor](NOLLM_LOCAL_P8_EXECUTOR_20261124.md) completes that
explicit Lab path while retaining the frozen input and Core Q40/96 baseline.
Its [native maintenance](../../sujiben/LOCAL_P8_MAINTENANCE_20261124.md) revises the
encountered middle precision and detailed quantization judgments to v3. The
current field retains all 79 predecessor Statements and now has 81 versions;
its 43 handles, 41 occupied cells and two bridges remain in place.
Use this fixed input for comparison; current main remains the development line.
The [native precision-state maintenance](../../sujiben/TEST_BASELINE_MAINTENANCE_20261123.md)
revises the encountered middle `precision-contracts` judgment to v2, explicitly
retaining the local-p8 implementation gap and the old Lab unit/reanchor issue.
The original 69 Statement files and all checked detail paths remain; the frozen
test branch keeps its original field while main carries this clarification.

## Current development: Nollm self-bootstrapping

The [independent deployment implementation](NOLLM_PORTABLE_DEPLOYMENT_20261125.md)
packages an explicitly selected native field with its runtime and fixed originals.
It supports portable source windows without a Git checkout, keeps Lab local-p8
separate from Core Q40/96, and corrects evidence cleanup after an unknown
conditional commit. Forty-eight focused tests passed. Real-content deployments
retain their own formation and independent-use records; exporting a field does
not replace the receiving knowledge system's normal entry.

The [native maintenance](../../sujiben/PORTABLE_MAINTENANCE_20261125.md) revises
five encountered deployment, source and recovery judgments against fixed runtime
`a30dafca126b2b533ee86868cab10d1bc7e5e51a`. All 81 predecessor expressions remain;
the field has 86 versions and the same 43 handles, 41 occupied cells and two
bridges. All 43 current judgments, including 23 details, were read back through
the existing upper entrances.

The [Surface navigation follow-up](NOLLM_SURFACE_NAVIGATION_FIX_20261125.md)
addresses two actual independent-reader failures. An encounter can select a
candidate observed on an earlier page by reopening its native page within the
current cumulative budget. CLI menu widths explicitly remain 1–8. Twenty-nine
focused tests passed; the two failed selections and oversized-width request
were replayed on the unchanged frozen field. Original blind-reader results
remain separate from this targeted follow-up.

The user's 2026-11-23 correction makes [stored Surface formation](NOLLM_STORED_SURFACE_FORMATION_20261123.md)
the current organization priority: compact, independently meaningful judgments
belong in actual upper physical cells; conditions and details unfold through
adjacent, overlapping honeycomb coverage. The first Surface reads that bounded
stored content. Query-time excerpts of all detailed L0 statements do not fulfill
this formation goal. The reviewed field at `55871fc6` had all 23 current
judgments at L0. The [stored Surface implementation](NOLLM_STORED_SURFACE_IMPLEMENTATION_20261123.md)
now supplies persisted current-content budgets, separate entrance/writable layer
scopes and adjacent `descend`/`ascend` within one root entry. The active
`sujiben/field` now has eight short upper expressions, twelve condition
expressions and all twenty-three existing detailed judgments. Its
[formation and preservation record](../../sujiben/STORED_SURFACE_IMPLEMENTATION_MAINTENANCE_20261123.md)
records actual native descent, reader feedback and all 48 original versions retained.
Surface reads batch the page's
bindings and mature encounters avoid duplicate Core initialization. The
[local reorganization and physical-storage implementation](NOLLM_LOCAL_REORGANIZATION_AND_STORAGE_20261124.md)
adds explicit Core/binding paging, local recovery, final-layout batches and actual
forward-path checks. Encounter now reads first, preparing write candidates and
pressure only when requested; singleton physical candidates need one selection.
It passed 158 focused tests and a 16-case same-input storage-layout probe, including
the remaining binding inventory cost for exact-ID lookup. Its explicit migration
keeps logical geometry and evidence unchanged. The
[active-field maintenance](../../sujiben/LOCAL_REORGANIZATION_MAINTENANCE_20261124.md)
applies that paging and revises nine affected judgments against fixed runtime
`211ed1f2bf734ffb7daf0e5c7704e9da1a9ded01`. All seventy prior versions remain,
with seventy-nine now readable; current handles, occupancy and both bridges are
preserved. The first stored Surface remains eight judgments, now 401 UTF-8 bytes.
The follow-up
[top-down maintenance and reorganization study](NOLLM_TOP_DOWN_MAINTENANCE_AND_REORGANIZATION_20261123.md)
supports forward maintenance and separate physical inventory without requiring a
persistent reverse-coverage table. Sparse changes may benefit from optional
on-demand inverse-down lookup. Rewriting upper judgments preserves existing
geometry; moving a fact requires comparing actual old/new reading paths, since
zero global orphans can conceal a lost useful entry. Preserve raw Evidence,
history, non-tree coverage and Host semantic decisions. The study includes
copy-only experiments. Multi-action Access reorganization is implemented by the
2026-11-24 change above; automatic maintenance scheduling remains separate work.
The [native maintenance record](../../sujiben/TOP_DOWN_MAINTENANCE_20261123.md)
updates the encountered middle judgment to `entry-traversal.v2` in place, with
the original 68 Statement files and all detailed placements retained.

Continue using Nollm's own structure and evidence-backed relationships to develop Nollm.
The [self-bootstrap development plan](tasks/NOLLM_SELF_BOOTSTRAP_DEVELOPMENT_PLAN_20261121.md)
and its [Codex handoff](tasks/NOLLM_SELF_BOOTSTRAP_CODEX_PROMPT_20261121.md) preserve the original
task scope and acceptance basis, grounded at `c68557881b72cc9eee832181d68717c9dad72ff8`.
[PR #7](https://github.com/awdawmip/Nollm/pull/7) records the work first developed on
`experiment/enterprise-math-memory-20261120` and its integration into main.
Use this current entry and the 速记本 for continuation; do not restart completed stages
or return to an old experiment branch solely because it appears in the original plan.

The active development memory is [速记本](../../sujiben/README.md), at
`sujiben/field` on the shared main development line. Concepts, implementation behavior,
conditions and their fixed evidence are maintained together through
`project --field sujiben/field encounter --cursor-file SESSION`. The Host forms
and places understanding; physical occupancy, Coverage, adjacency and deliberate
Stitch carry its native relationships. Continue developing from this field and
update affected judgments against actual source changes.

Reuse the [project-miniature design](../../lab/nollm-lab/repository_memory/PROJECT_MINIATURE_DESIGN.md)
and prior self-study as evidence. Form current cross-file understanding, use it in new model sessions
for actual code changes, maintain the affected memory, and test subsequent development on the updated
understanding. This is an internal theoretical experiment: remove redundant defensive code on the
actual path; keep direct persistence, source, revision and geometric behavior. Do not add hash,
attestation, authentication or audit frameworks. The executed [self-bootstrap cycle](../../lab/nollm-lab/repository_memory/self_bootstrap/README.md)
contains the reusable project entry, the predecessor field history, and Source/Flat/Native
comparison evidence. Its continuing working field is now the 速记本. C1 is `e0e0dd80039d129b7a0321e1e640ffa0c987f9eb`;
C2 is `5ceb6f36029e3ff690d53bbc1301bc77933d7227`. A fresh developer used M0 to simplify the
actual persistence path; another used M1 to implement supporting expressions and accurate
current-version behavior. Their original successes, misses and failed collection remain
in the historical record.

The [C3 architecture correction](../../lab/nollm-lab/repository_memory/self_bootstrap/ARCHITECTURE_CORRECTION_20261121.md)
is fixed at `a1c0f5a74434fd5e3a5429b794366a3d2739aadf` on the same PR branch.
Ordinary project memory now starts with `project --field FIELD encounter --cursor-file SESSION`
(`em --field FIELD encounter` for a selected research field). Queries and propositions share Surface,
one Host-selected physical entry and a bounded locality before recall, reuse, revision,
new placement, none or defer. Source/AOCI tools use explicit `aux` commands; lexical and
source/graph-routed comparison workflows use `baseline`. The Core correction removes
discarded revisits before beam selection and reports beam/result truncation.

On unchanged M2 at entry L0(0,1), two steps and limit twenty, lateral beam 16 improved
from eight to nine returned judgments and vertical beam 16 from three to four. Mixed
beam 16 still returned four: the needed binding cell ranked 38 among eligible candidates.
A fresh Host independently used the installed encounter, expanded one entry's budget,
checked fixed sources, and saved/read back new understanding in its own field copy.
The report distinguishes that use from the controlled propagation comparison and records
its explicit auxiliary support-ID lookup and two corrected source-window errors.

The accepted M3 contains fourteen current judgments, twenty-nine readable versions,
fourteen occupied L0 cells and the original directed bridge. Four affected judgments
were revised in place through the installed encounter against fixed C3 source. All
twenty-five predecessor expressions, ten unaffected bindings, positions and the bridge
were preserved; fourteen new source windows were read back. The C3 report and its
compact evidence record retain the actual maintenance and reader outcomes.

The remaining useful work is bounded discovery on the still-missed mixed-beam case
and continued use of the maintained understanding on subsequent development.
The C3 reader also exposed a Surface preview detail: a 256-character excerpt could
end mid-sentence while `truncated` only reported omitted statements.
[C4](https://github.com/awdawmip/Nollm/commit/5d27118b1011f7e8817d18c0a052e4f40719170f),
fixed at `5d27118b1011f7e8817d18c0a052e4f40719170f`, adds `text_truncated` for clipped
text and retains the original omission flag; full expression bodies remain
available in the selected locality. C4 also requires an explicit field for the
EM wrapper and stops bundling a working research field with the installed runtime.
The [速记本 maintenance record](../../sujiben/MAINTENANCE_20261122.md) records the
affected understanding and subsequent readback against that fixed source.
The fresh C3 Host did not install a second runtime, and that correction is not a
Source/Flat/Native superiority experiment.
Retain exact source versions, actual auxiliary use and current/history distinctions in
the next measured task; do not tune the field to a preselected answer.

### Active work and legacy archive

The [2026-11-22 notebook and cleanup record](NOLLM_SUJIBEN_CLEANUP_20261122.md)
records the exact archive scope, preserved working memory, C4 correction and local validation.

The main development tree retains the 速记本, current EM research field, reusable
engine/CLI/skill, native geometry probes, current tests and explicit baseline/aux
tools. The legacy archive `archive/legacy-code-20261122` points to fixed commit
`beaafabfe8dec4ba1c154ecd324954fa81417489`. The
[old reading examples and trials](https://github.com/awdawmip/Nollm/tree/beaafabfe8dec4ba1c154ecd324954fa81417489/lab/nollm-lab/repository_memory/comparison)
and [fixed AOCI self-study](https://github.com/awdawmip/Nollm/tree/beaafabfe8dec4ba1c154ecd324954fa81417489/lab/nollm-lab/repository_memory/self_study)
preserve unused implementations, input volumes and frozen results there.
The [former M3 field](https://github.com/awdawmip/Nollm/tree/beaafabfe8dec4ba1c154ecd324954fa81417489/lab/nollm-lab/repository_memory/self_bootstrap/field)
remains recoverable at that fixed source. Its 31 files were consolidated into
`sujiben/field` after verifying all 29 old expression files, 14 addresses/handles,
the directed bridge and geometry registry were inherited. This working-field
transition keeps the knowledge active and is separate from archiving the 37 old
experiment assets; one of those assets is an old README body replaced in place
with the current tool entry.
C1–C3 reports, current EM evidence, retained probes, migration dependencies and
Oracle assets keep their existing roles and gates. Archive placement follows
current use and dependencies, not whether an LLM authored the content.

## Current implementation: support pressure and geometric deformation

The user's 2026-11-22 direction adds advisory 1–100 write/exploration pressure
from insufficient adjacent finer-layer material, and expands geometric research
to relocation, twisting and anchor changes. New relationships should arise from
native coverage; graph/vector-style object bridges are not the mechanism for
this research. Existing stored bridges are unchanged by the review.

The [support-pressure and deformation review](../architecture/NOLLM_SUPPORT_PRESSURE_AND_GEOMETRIC_DEFORMATION_REVIEW_20261122.md)
records the candidate deficit score, a complete at-most-nine-cell incoming-up
candidate bound for the current kernel, motion-boundary reuse, a tractable
area-preserving twist, actual local probes and the original implementation gaps.
The [implementation and test guide](NOLLM_SUPPORT_PRESSURE_AND_DEFORMATION_IMPLEMENTATION_20261122.md)
records the runnable continuation: complete incoming-up candidates, exact advisory
pressure, explicitly selected multilayer writes, native encounter pressure
readouts, Q40 incremental motion, invertible Lab maps and before/after coverage
pressure evaluation. The default semantic write policy remains L0. Multilayer
writing is explicit; the float64 deformation contract remains a Lab experiment
and does not replace the fixed production coverage kernel. Advisory pressure
does not compel descent, and the earlier microbenchmarks are not product
performance evidence.

The [EM residual-algorithm continuation](NOLLM_EM_RESIDUAL_ALGORITHM_IMPROVEMENT_20261122.md)
adapts exact residual partition, labeled events, fixed-predicate reuse and
whole-group exclusion from verified Enterprise Math sources. The fixed Core
kernel uses exact labeled projection masks with original boundary fallback;
Lab translation and candidate-pressure comparison reduce repeated work.
An explicit float64 relative-coordinate v2 handles representable common-anchor
offsets without silently changing v1. The continuation records 90 passing
functional tests and complete old/new local timings; it adds no object bridges
and makes no new semantic recall or exact-area claim.

The [rational computation architecture](../architecture/NOLLM_RATIONAL_COMPUTATION_ARCHITECTURE_20261122.md)
continues this work with an independent exact rational Lab map and coverage
contract. Axial coordinates express rotations, compact radial twists, inverses
and reanchoring using rational arithmetic. Identical ordered outer twists cancel
exactly between layers; the relative affine map compiles to integer coefficients
with one denominator. Distinct twists use the exact Fraction reference path.
Coverage keeps all 96 sample assignments and exact hit-count shares; Q16 and
1–100 scores are terminal projections. This family does not exactly reproduce
the default irrational ideal angle/scale or the Core's prior Q40 quantization.
Its focused tests and opt-in same-contract benchmark cover integer/reference
equivalence and the concrete cost of changing twist centers. Continuous overlap
error bounds and automatic movement or forced exploration are not claimed.

The [coverage precision budget](../architecture/NOLLM_COVERAGE_PRECISION_BUDGET_20261122.md)
measures final-coordinate quantization separately from map arithmetic. Its finite
Core scan preserves target sets from 10 fractional bits and all sampled labels
from 14; a 15-bit strict margin certificate covers that inventory. A separate
integer-congruence construction supplies admitted writable-source witnesses for
every p=0..39. Together with p=40 identity, this proves 40 is the minimum globally
safe fixed fractional precision for the current Core's final-coordinate rounding
model without fallback. Rational Lab probes motivate a 16-bit local-residual
starting point with certified error boxes and exact handling of unresolved
boundaries. Explicit rational one-hit examples need 20, 40 or 60 bits; arbitrary
rational transformations have no universal finite fixed precision. The diagnostic
module and probes preserve the existing default geometry and exact parameters.

The [adaptive rational executor](../architecture/NOLLM_ADAPTIVE_RATIONAL_EXECUTION_20261122.md)
now performs the nonlinear map chain with outward-rounded integer intervals.
Opt-in `mode="adaptive"` preserves the existing rational 96-label contract and
pressure reports. It cancels equal ordered outer suffixes, keeps pure affine
work on the established integer kernel, and refines only unresolved samples
from configurable initial bits before exact fallback. The default starts at
16 fractional bits; 0 is also a correct starting point with fallback, and the
actual cost depends on the input. Independent scalar rational and direct-distance
checks accompany full-operation timings. Core's default profile is unchanged.

The user's 2026-11-23 direction also accepts finite-resolution structure changes.
The [quantized structure experiment](../architecture/NOLLM_QUANTIZED_STRUCTURE_TRADEOFF_20261123.md)
implements opt-in `mode="quantized"` with a 12-fractional-bit default, a one-pass fixed fractional-precision
nonlinear kernel that retains its sampled labels directly. Its explicit contract
reports the selected precision and uses those hit shares for support and pressure.
Main and independent holdout inventories compare missing and added relations,
share mass, positive-demand pressure, candidate ordering and full coverage cost.
The reference geometry remains an offline comparison basis for this experiment.

The user subsequently selected 8 fractional bits for adjacent-layer working
structure. The [adjacent p8 and capacity plan](NOLLM_ADJACENT_P8_CAPACITY_PLAN_20261123.md)
retains 96 samples and full integer addresses, defines p8 in local cell units,
and identifies current whole-state Core/binding I/O and late paging as capacity
bottlenecks. A fixed adjacent-pair probe demonstrates world-unit dependence and
restoration after normalization. The plan's normalized executor is now implemented
by the [local p8 continuation](NOLLM_LOCAL_P8_EXECUTOR_20261124.md), and physical
paging by the 2026-11-24 storage work above. The existing world-unit quantized
default remains 12; the new explicit local mode defaults to 8. The later stored-Surface direction makes write-time semantic
organization the first capacity priority, with local persistence serving that
organization. Existing exact-mode and production geometry contracts retain
their respective scopes.

## Enterprise Math memory: reusable implementation and evidence

The [Enterprise Math memory experiment](tasks/NOLLM_ENTERPRISE_MATH_MEMORY_EXPERIMENT_20261120.md)
defines the implementation basis for extending repository memory into a usable internal research component.
The user expanded the earlier understanding study into exploratory implementation and actual LLM use,
with no defensive code or redundant validation/hash machinery in this experiment.
Use its [Codex handoff](tasks/NOLLM_ENTERPRISE_MATH_MEMORY_CODEX_PROMPT_20261120.md)
for the original task scope and functional acceptance. Its experiment branch and PR base
describe that historical execution; continue from the current main tip and maintained 速记本.
Existing understanding and evaluation material is reference.

The main tree retains the [research CLI and populated native field](../../lab/nollm-lab/repository_memory/enterprise_math/README.md)
developed through PR #7.
The installer supplies runtime code; callers choose a field explicitly. From the
repository root, start a new TASK session with
`memory.py em --field lab/nollm-lab/repository_memory/enterprise_math/field encounter --cursor-file SESSION`;
`em --field FIELD walk` remains available for read-only navigation.
A cold reader derived a prefix-set rule, saved it,
and another reader used it on a different CRT baseline. The [development trials](../../lab/nollm-lab/repository_memory/enterprise_math/TRIAL.md)
include the direct-source and same-content lexical comparisons and the cost of forming and revising the field.

The preceding [research-value test and development task](tasks/NOLLM_RESEARCH_VALUE_TESTS_20261121.md)
and its [Codex prompt](tasks/NOLLM_RESEARCH_VALUE_CODEX_PROMPT_20261121.md) preserve the earlier evaluation task.
The [2026-11-21 evidence](../../lab/nollm-lab/repository_memory/enterprise_math/value_trial_20261121/REPORT.md)
contains same-content source/flat/native readers and actual navigation scaling diagnostics.
Use the measured failures and explicit missing tests to choose the next useful work; the public development cases are not withheld evidence.

The [independent intake audit](../../lab/nollm-lab/repository_memory/enterprise_math/intake_audit_20261121/REPORT.md) records a real new R284CO understanding saved to the live field and reused by two fresh readers. It also rechecks navigation and adds a thin native link readback for the paired backend/gateway candidate in [em-research-mcp #112](https://github.com/awdawmip/em-research-mcp/pull/112). Candidate maintenance tests and the live v23 observed during that audit are recorded separately.

## Governing and inherited sources

- Highest principle: [NOLLM_FIRST_PRINCIPLES_AND_ANTI_DRIFT_20260711.md](../architecture/NOLLM_FIRST_PRINCIPLES_AND_ANTI_DRIFT_20260711.md)
- Inherited architecture, subject to the V3.14 mainline and current amendments: [V3.13 Rev1 Direct Encounter Activation](../architecture/NOLLM_ARCHITECTURE_BOOK_V3_13_REV1_DIRECT_ENCOUNTER_ACTIVATION_DEFERRED_NEURAL_ADAPTER_20260804.md)
- Inherited route, not the current execution dispatch: [V3.13 Rev1 Direct Encounter Activation](NOLLM_ROUTE_BOOK_V3_13_REV1_DIRECT_ENCOUNTER_ACTIVATION_20260804.md)
- Historical task; Live restrictions apply to Live acceptance, not current code-preservation dispatch: [A-O-L-D Direct Encounter Activation, Provider Live and GitHub Delivery](tasks/NOLLM_A_O_L_D_DIRECT_ENCOUNTER_ACTIVATION_PROVIDER_LIVE_GITHUB_EXECUTION_TASK_20260804.md)
- Content-neutral authority: [Memory Eligibility Decision](../architecture/NOLLM_CONTENT_NEUTRALITY_AND_MEMORY_ELIGIBILITY_DECISION_20260723.md)
- Current status: [NOLLM_CURRENT_STATUS.md](NOLLM_CURRENT_STATUS.md)
- Inherited module capability ledger: [NOLLM_CURRENT_STATUS_MODULE_PROGRESS_LEDGER.md](NOLLM_CURRENT_STATUS_MODULE_PROGRESS_LEDGER.md)
- Preserved V3.13 execution evidence, not current V3.14 Live: [V3_13_REV1_DIRECT_ACTIVATION_REPORT.md](V3_13_REV1_DIRECT_ACTIVATION_REPORT.md)
- Active repository asset policy: [NOLLM_ACTIVE_REPOSITORY_ASSET_POLICY.md](NOLLM_ACTIVE_REPOSITORY_ASSET_POLICY.md)
- Lifecycle authority: [ACTIVE_ASSET_LIFECYCLE_PLAN.json](../architecture/module-ownership/ACTIVE_ASSET_LIFECYCLE_PLAN.json)
- Boundary report: [MODULE_BOUNDARY_REPORT.json](../architecture/module-ownership/MODULE_BOUNDARY_REPORT.json)
- Preserved V3.12 capability record: [AOLD_UNIFIED_FIELD_ENCOUNTER_REPORT.md](AOLD_UNIFIED_FIELD_ENCOUNTER_REPORT.md)
- Current mathematical unit, derivation, executable gates and limitations: [Ideal overlap enclosures](../architecture/CERTIFIED_OVERLAP.md)

## Retained PR #4 kernel derivation (historical)

`parity_preserving_q40_phase_kernel_v1` factors the admitted 96-sample algorithm
into two directional stencils and counted relative footprints. With S=2^40,
`cq=2*S*bq+pq`, `cr=2*S*br+pr`, retain residues in [0,2*S) and restore the even
anchor `(2*bq,2*br)` before absolute storage checks. Half-to-even rounding and cube
repair are equivariant under even translations, not arbitrary integer ones.
Direction, both residues and sample multiplicities remain in the carrier.

All sample counts, targets, Q16 weights, contract IDs, boundaries and canonical
state identity remain unchanged. All four bounded caches are disposable. The
implementation is exactly equivalent to the predecessor's bounded approximation;
it is not exact real-area Coverage and is not eight translation templates.
PR #4 records the completed 394-test and ownership/asset admission. Its original
implementation derivation remains in Git history and the PR; it is not restarted.

The current Core implementation is `parity_preserving_q40_residual_mask_kernel_v2`.
It retains the Q40/96 sampled outputs and adds labeled residual projection masks;
see the [residual implementation](NOLLM_EM_RESIDUAL_ALGORITHM_IMPROVEMENT_20261122.md)
and the fixed test snapshot above. The v1 description in this section records the
completed PR #4 derivation, rather than the current implementation label.

## Retained Lab unit and functional admission gates

Lab computes source-share enclosures using outward-rounded algebraic radicals
and exact rational inner/outer half-plane clipping. Candidate completeness comes
from geometric coordinate bounds, not production hits. Uncertain support remains
uncertain; precision/candidate exhaustion fails explicitly. The existing fixture
generator, Decimal cross-check and production phase kernel are consumed unchanged.

Required before admission: arithmetic/analytic golden tests; reciprocal and
large-coordinate checks; frozen broad cross-check and exact per-request error
bounds; current offline package/governance matrix; no production dependency on
Lab; no Core/Access/Host/state-byte changes. Generated evidence stays outside Git.
Passing these gates validates this Lab capability, not a production replacement.

Next, use measured errors and actual cost to decide which production improvement
is useful. Any changed coverage outputs require an explicit contract and migration
gate. Do not increase sample count, change normalization, drop small overlaps or
activate a real-area evaluator by stealth. A full phase-region atlas is not yet
built. The ideal eight-layer identity is not a shortcut through rounded Q40 steps.

## Unchanged boundaries

Evidence remains the fact source; Core is deterministic and semantic-blind;
Access and the real LLM/Host own semantics. Unified Field Encounter uses one
physical entry. Physical Memory Layer is not Aggregation Order. Native exclusive
memory-slot tools remain the OpenClaw integration direction. Packaging, automatic
capture/Formation migration, current-version compatibility, Windows Provider Live,
public ClawHub release and measured memory quality remain independently unclosed.
The four cold branches and existing archive tags are preserved, not reactivated.



