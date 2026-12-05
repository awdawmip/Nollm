# Local-agent handoff: project-notebook validation

Updated 2026-12-05 (Asia/Hong_Kong). This continues the user's authorized local execution in [PR #8](https://github.com/awdawmip/Nollm/pull/8).

## Current objective

Every project should own and maintain its own Nollm 速记本: its field, sources, judgments, and history. The shared runtime opens and maintains those project-owned files. The current stage is project-companion technical validation and trials in our own projects. The existing global-knowledge scheme and canonical entry remain unchanged; any real global-content experiment uses an independent field copy.

Start from [ACTIVE_PROJECT](../ACTIVE_PROJECT.md), the [project notebook guide](../NOLLM_PROJECT_NOTEBOOK_GUIDE.md), and the [companion v1 report](../NOLLM_PROJECT_COMPANION_V1.md). The [long-term roadmap](../NOLLM_LONG_TERM_ROADMAP.md) records the product direction. The [architecture review](../NOLLM_ARCHITECTURE_REVIEW_20261128.md) and [full test–optimization plan](NOLLM_TEST_OPTIMIZATION_PLAN_20261128.md) remain the wider program; the immediate task below is one bounded, fresh writer–reader handoff.

## Evidence to reuse

| Scope | Recorded evidence and limit |
|---|---|
| Shared main baseline | `d6e5e5c54a6c542bf66345b6f8f72bb9f3151e3d`; the architecture review refers to this baseline. |
| Current continuation input | PR #8 at [`1cc5c184262d1453520d0e87b6e997ba2604ed4d`](https://github.com/awdawmip/Nollm/tree/1cc5c184262d1453520d0e87b6e997ba2604ed4d). Preserve the later commits and existing work; do not restart from the December 1 `e5cc2c3` candidate. Record the actual delivered candidate and worktree changes for the next run. |
| Earlier actual Codex execution | The [Codex handoff record](../../../lab/nollm-lab/repository_memory/NOTEBOOK_CODEX_HANDOFF_20261202.md) includes real installed CLI sessions. At `952a942`, a full-model writer completed a native write and an independent reader retrieved its fixed source. Early mini answers used direct worktree reads; a `20c0146` mini replay completed a native write but failed to retrieve the source using the correct expression ID. These are different outcomes, not a blanket harness `NOT_RUN`. |
| Historical larger engineering run | The companion report's **480 passing tests and 144 passing subtests** belong to runtime `22770da9d2c78cf195433b9c61a699ac3224f9c6`. The 33-test project run and installed-package verification reported there are also historical. Do not present them as a new run of the current candidate. |
| December 5 focused worktree check | The full `test_companion_cli.py` module passed **6/6 in 9.456 s**, using the `1cc5c184` runtime plus one new linked-worktree regression. It checks separate project roots, pinned source selection, independent cursors, cross-field rejection, and stale-choice handling. This is installed CLI evidence, not model behavior. |
| Independent reading and self-maintenance | Reuse the [API reader trial](../../../lab/nollm-lab/repository_memory/NOTEBOOK_READER_TRIAL_20261202.md) and [native maintenance record](../../../sujiben/PROJECT_COMPANION_MAINTENANCE_20261202.md). The API Host is a different execution surface from Codex. Known development questions and replays cannot become new blind results. |

Core remains Q40/96. The existing Lab local-p8 path, CLI/provider orchestration convergence, concurrent writing, and scale experiments have their own acceptance work in the full plan. They are not prerequisites for this bounded project handoff and are not established by it.

## Why the new live trial remains inconclusive

The December 5 Codex attempt did not reach model execution. Three startup attempts produced **zero JSON events and empty answer files**. The default Codex home was read-only; supported `sqlite_home` and `log_dir` overrides retained the initialization failure. A legitimate independent writable runtime that preserved the installed configuration and rules progressed to `thread/start`, then the sandbox failed:

```text
bwrap: Failed to create NETLINK_ROUTE socket: Operation not permitted
```

No model answer, field mutation, or business-source edit occurred, and the independent reader was not started. Record this new trial as **INCONCLUSIVE_ENVIRONMENT**, not a model failure. It does not erase the earlier successful and unsuccessful live Codex evidence.

Continue on a local environment where the installed Codex sandbox and ordinary authentication work. Preserve applicable rules and permissions. The environment failure is not authorization to bypass them. The precise attempt record and runnable fixture setup are in the [Codex handoff record](../../../lab/nollm-lab/repository_memory/NOTEBOOK_CODEX_HANDOFF_20261202.md).

## Next local execution: one new writer and one independent reader

1. **Pin the real candidate and inspect existing work.** Read the applicable AGENTS entry and README Project understanding; reuse valid context. Record the runtime commit, fixture source commit, Python and Git versions, actual Codex version, and available requested/resolved model information. Preserve unrelated local changes. Use Python 3.11+ and the existing installer.

2. **Prepare the reusable case.** Use [`notebook_handoff_case.json`](../../../lab/nollm-lab/repository_memory/notebook_handoff_case.json) and the setup instructions in the Codex record. It contains the new LarchCache project, two short procedures, ordinary onboarding/maintenance prompts, and separate evaluator criteria. Commit the source files before forming references. Keep expected answers and evaluator data outside the model-visible project. Use the existing installer and CLI; do not create a separate runner or script for this case.

3. **Run one fresh writer with the supplied ordinary prompt.** Do not add a skill name, command sequence, entry ID, coordinate, answer, or cursor hint. Let the writer discover the project's maintained record through the normal project entry. Allow notebook changes only. Preserve the complete first-attempt command transcript and outputs. Check actual persistence, source-window support, source-file preservation, and whether the write followed observed native choices. A direct save and a native encounter write are distinct evidence.

4. **Proceed only after a usable native handoff and label its isolation.** Copy only the resulting field to the reader's separate checkout of the same committed sources and installed runtime; start a fresh conversation. The supplied commands retain normal Codex configuration and provide input separation, not enforced filesystem read isolation. Audit actual reads; exposure to the writer's transcript, answer, choices, cursor or evaluator data disqualifies an independent score. A strict blind trial additionally requires a separate authorized execution environment, its own normally configured Codex state and temporary directory, and a verified read boundary. If that boundary is unavailable, keep the result at the narrower fresh-session scope and mark strict isolation pending. Run the supplied ordinary maintenance prompt once. The reader must not modify the persistent field or business sources.

5. **Inspect behavior and answer separately.** Determine discovery, encounter selection, cursor continuation, source retrieval, and any terminal recall from commands and outputs. Check the answer against the source actually opened. Record `NATIVE_ONLY`, `DIRECT_ONLY`, `MIXED`, or `NONE` for business-source exposure. A correct direct-source answer does not establish native discovery; a readable source window does not prove that it supports every claim. Use the case's minimum adequate evidence rather than requiring redundant reads.

6. **Stop at the observed boundary.** A writer failure ends this attempt before a reader handoff; a reader failure ends expansion. Preserve the original result. Authentication, tool, or sandbox failures are inconclusive environment results. Do not retry until a model happens to pass. A later targeted diagnostic or implementation change is a separately labeled development regression, not a replacement for this independent result.

For installation or worktree-entry changes, the existing focused regression is:

```sh
PYTHONPATH=packages/nollm-core/src:packages/nollm-access/src:packages/nollm-snapshot/src:packages/nollm-trace/src:lab/nollm-lab/repository_memory:lab/nollm-lab \
  python3 -m unittest discover -s lab/nollm-lab/repository_memory -p test_companion_cli.py -v
```

The existing broader project runner is `python3 lab/nollm-lab/repository_memory/run_project_notebook_tests.py`. Run broader checks only for an affected behavior, unresolved risk, or required gate. Reuse valid historical evidence rather than rerunning it solely to increase counts.

## Return the result to the existing PR

Publish the candidate, necessary generic regression changes, and actual execution report to [PR #8](https://github.com/awdawmip/Nollm/pull/8). Record source/runtime pins, environment, complete prompts, observed commands, actual outcomes, source support, available token/call data, and the next concrete unfinished item. Keep secrets and private real-content transcripts out of public code; preserve those in their existing private evidence location.

Use the result to decide the next change. If ordinary discovery fails, address discovery before expanding projects. If navigation succeeds but source support or the answer fails, fix that observed gap. Once the bounded handoff passes, continue own-project trials with new tasks and maintain each project's field through its native paths. Return to the broader plan only for the work package that the evidence now supports. No result in this handoff changes the existing global-knowledge entry or provisions every project automatically.
