# 项目伴生速记本 v1

2026-12-02。首个交付对象是一个持续开发的项目和下一次接手它的模型。项目保有自己的原生场、判断版本和固定来源；共享运行时负责打开和维护。产品入口在工作树内是 `memory.py notebook`。Nollm 自己使用同一入口和已有的三层场。[使用指南](NOLLM_PROJECT_NOTEBOOK_GUIDE.md) · [自举记录](../../sujiben/PROJECT_COMPANION_MAINTENANCE_20261202.md)

## 为什么先做项目伴生版

| 历史依据 | 对本版的影响 |
|---|---|
| [PR #1](https://github.com/awdawmip/Nollm/pull/1) 和 [#2](https://github.com/awdawmip/Nollm/pull/2) 验证原生相遇、探索 OpenClaw memory slot。Host 生命周期与直接调用有不同的验收条件。 | 从可独立运行、可检查的 CLI 交付。同一场跨会话接力可以单独验证。 |
| [PR #3](https://github.com/awdawmip/Nollm/pull/3) 接入账户知识入口。[#4](https://github.com/awdawmip/Nollm/pull/4) 将保持等价的 Q40 几何核带入 Core，[#5](https://github.com/awdawmip/Nollm/pull/5) 在 Lab 评估理想重叠误差。[#6](https://github.com/awdawmip/Nollm/pull/6) 讨论本地报告的 manifest 去重。 | 沿用 Core Q40/96 和项目来源边界。当前瓶颈可以在已存字段、回源和 Host 使用方式上直接观察。 |
| [PR #7](https://github.com/awdawmip/Nollm/pull/7) 将已有项目场、自举代码及维护流程纳入 main。 | 在这个实际场读旧判断，再据代码变化原位修订，验证原有读法能否保留。 |
| [PR #8 的候选](https://github.com/awdawmip/Nollm/tree/e5cc2c306bdb0ab64f1f01cd6612a771f6440177) 从 main 的 `d6e5e5c` 继续，补上写前 Git 行窗及终态 cursor 的 field 校验。旧质量试验 23 题中 8 题完整、13 题部分完成、2 题保持未知，部分读者组内复用上下文。 | 延用有效的存取基础，分别测入口选择、预算内读到什么、是否打开原文，以及最终答案有没有用对证据。[历史质量试验](NOLLM_ARCHITECTURE_REVIEW_20261128.md) |

## 已交付的行为

- 新项目显式 `notebook init` 创建空场；已有项目直接从 Git 工作树的任何子目录打开。不同工作树可以使用同一个运行时。自定义位置保留 `project --field`，便携原文可显式指定快照。已有速记本的格式可原样沿用。
- 模型从实际 Surface 选择入口，经相邻覆盖、局部正文回到原文。新建、支持、修订与旧版本维护复用原生 Access。并发初始化用完整目录发布；普通内容写入沿用每个场单写者。
- Git 来源要求固定提交、实际文件与有效行窗。原 CLI 会接受目录并把 Git 生成的目录清单当作“原文”；本版在写入前拒绝该输入。有效的历史版本直接从自己的 Statement 读取引用。
- 对 PR #8 同一场、同一来源执行 `source --id`，当前 `nollm.installation.v5` 的场文件读取从 13 个文件、14,553 字节降为 1 个文件、1,416 字节；历史 `v4` 从 17 个文件、30,044 字节降为 1 个文件、1,648 字节。两份输出逐字节相同。度量仅计 Python 在 field 中读取的文件，Git 子进程和模型费用另算。
- 自举前的一次原生相遇确认了安装器、项目场和固定来源的分工。首轮修订四条已有判断，保留原 86 个版本。随后用真实 Host 反馈再修订一条，并用故障恢复测试为另一条判断补充支持。最终有 92 个不可变表达版本，23 条详情原有的 69 条物理读法全部保留。检查工具也修正了单成员选择直接到达局部时的报错。[自举与回放](../../sujiben/PROJECT_COMPANION_MAINTENANCE_20261202.md)
- 早期 Host 的 AccessMemoryLoop 在提交回执和回滚同时失败时，可能删除仍被 Core 引用的新原文。本版保留提交状态不明时的输入，并通过单写、批量、带来源信息的 junction 和重开恢复验证。这个修复覆盖共用 Access 路径。[实现与回归](https://github.com/awdawmip/Nollm/commit/a6ffd95820dc1cb2404ce954ccfab1650c036171)

## 一个写者、一个全新读者

在已安装的 Codex CLI 中，每位读者获得相同的已提交项目、运行时和写者留下的场。换用独立工作树、Codex home 和临时目录，隐藏写者对话、选择、ID 和答案。完整版完成一次原生首写和独立回源。mini 的两次早期读者都答对业务问题，但命令记录显示它们直接读了工作树。开发回放中，mini 写者成功沿同一个游标完成原生写入，读者也打开了 Surface，随后把候选 ID 提交给了 `source --id`，没有拿到固定原文。写者的引用还漏掉了支持其中一个条件的最后一行。各会话的提示、失败和证据见 [Codex 交接记录](../../lab/nollm-lab/repository_memory/NOTEBOOK_CODEX_HANDOFF_20261202.md)。

本版据此让初次相遇分配、回显独立游标，并在只读局部给出准备写格的完整命令。最后一项修复区分了“没有这个判断版本”和“找到了判断、无法读它的固定原文”，Surface 同时提示如何使用当前游标选择候选。最后这项诊断在安装包中重放了实际误用，尚未再用模型验收。

## 从模型行为判断投入顺序

固定快照的 nano、mini、完整模型冷启动各答两道合成题。六次无资料回答都弃答；用原生菜单找到固定原文及直接提供同一原文的两个条件都得到 6/6 个精确答案与引用。对 PR #8 的真实三层场另问一道迁机问题，三次无资料回答也都弃答。原生场中，mini 与完整模型选对入口并答出安装和部署的区别。mini 引用了实际读到的子区间，完整模型复用了整个固定窗口。nano 先选错入口，开发回放中选对并读到了正确原文，仍没有提交完整答案。原始回答、工具步数和提示条件见[冷启动实测](../../lab/nollm-lab/repository_memory/NOTEBOOK_READER_TRIAL_20261202.md)。

据此，**先在自有项目中测一位模型形成判断、另一位模型接手后能否用它完成新任务。** 用不同项目、未用于调参的题目比较三项成本：需要几次相遇、读多少原文、花多少 token 才得到可核对的答案。入口选择易错时应检查已存上层判断和真实可选动作；已打开正确证据仍答不全时应检查 Host 如何交付题目、引用和终态答卷。无需为这两类失败引入语义路由或替换现有几何内核。

薄 harness 适配的下一项验收是普通项目提示下自发发现并实际调用 skill，随后回放其原生命令。继续按实际项目串行维护。并发内容写入、跨 harness 的稳定行为、规模成本和生产 p8 分别需要相应的故障、负载或同输入精度证据。[长期路线](NOLLM_LONG_TERM_ROADMAP.md)

## 验证与已知范围

The `22770da9d2c78cf195433b9c61a699ac3224f9c6` checkpoint recorded 33 engineering tests and the installation-package trial below. Run `python3 lab/nollm-lab/repository_memory/run_project_notebook_tests.py` from the repository root for the current selected suite; report its actual count and tested revision. Historical totals are not a new execution on a later commit. The package at that checkpoint was unpacked in another directory and verified with a fresh Git project: initialization, entry selection, misuse diagnostics, write preparation, first write, reopening in another process, and pinned-source retrieval.

在上述运行时提交上，Core、Access 和 repository_memory 合跑 **480 项通过、144 个子测试通过**，9 条警告来自已有弃用 API。完整命令如下，pytest 与项目依赖由测试环境提供。已存 Surface 的 47 项专用回归与大套测试有重合，单独列示。

```sh
PYTHONPATH=packages/nollm-core/src:packages/nollm-access/src:packages/nollm-snapshot/src:packages/nollm-trace/src:lab/nollm-lab/repository_memory:lab/nollm-lab \
  python3 -m pytest -q packages/nollm-core/tests packages/nollm-access/tests lab/nollm-lab/repository_memory/test_*.py
python3 lab/nollm-lab/repository_memory/run_stored_surface_tests.py
```

PR #8 基线上，Core/Access 的 337 项中有五项失败。四项仍在观察旧的解码或逐条提交方法，一项把基准测试导入计作生产导入。本版在实际绑定文件和批量持久化边界观测及注入故障，继续验证旧原文、物理占用、当前绑定及重开状态。

全仓资产检查在 PR #8 基线和最终交付树列出相同的 28 项旧结果目录和历史链接问题，已提交的模块所有权清单也落后于文件树。按当前受控路径在内存重新生成归属后，边界检查报告 0 个生产依赖违规、0 个生产环、10 个迁移依赖问题。

## 2026-12-05 continuation: worktrees and ordinary project prompts

This continuation starts from PR #8 runtime `1cc5c184262d1453520d0e87b6e997ba2604ed4d`. The earlier Codex and API reader trials above remain valid within their recorded scopes. The next acceptance asks whether a fresh session discovers and actually uses the installed notebook workflow from an ordinary project task.

### Installed CLI: linked worktree isolation passed

The new `CompanionCliTest.test_linked_worktree_keeps_project_source_and_independent_sessions` uses a main worktree and a linked worktree with different committed source text. It verifies separate project fields; discovery from the linked subdirectory; the returned `prepare_write_argv` executed from outside both worktrees; default citations pinned to the linked HEAD; stable original-source retrieval after an uncommitted edit; independent cursor lifetime; and rejection of a cursor used with the other field. The main project's field stays empty. The focused installed-CLI module passed **6/6 tests in 9.456 seconds**. Production geometry and notebook code were unchanged.

An initial scratch prediction that an empty-field candidate would remain selectable after another session occupied it was disproved. Existing behavior rechecks the current physical candidate. Reopening without a choice returns the current candidate; selecting it reaches the newly stored judgment. The regression preserves this recovery and does not require stale candidate IDs to remain valid. This is sequential writing with independent reader cursors, not evidence of safe concurrent content writes.

```sh
cd lab/nollm-lab/repository_memory
python3 -m unittest -v test_companion_cli
```

### Fresh Codex task: environment inconclusive

The reusable [LarchCache case](../../lab/nollm-lab/repository_memory/notebook_handoff_case.json) supplies a small synthetic engineering project, ordinary writer/reader prompts, and a separate evidence rubric. The reader question combines a superseded rule with an unknown worker report; a correct answer must preserve the conditions, rather than simply repeat an audit code. Neither prompt names Nollm, a skill, a CLI command, a cursor, or coordinates. The project's normal notebook entry and installed skill remain available.

`codex-cli 0.172.0-alpha.2` was invoked with its normal configuration and `exec --ephemeral --json --color never --sandbox workspace-write`. It failed before starting a model session. The default state root was read-only; redirecting only SQLite and logs did not resolve initialization. A separate writable runtime root retaining the original configuration and instruction/rule references progressed to `thread/start`, then the sandbox helper failed with `bwrap: loopback: Failed to create NETLINK_ROUTE socket: Operation not permitted`. No sandbox or network restriction was disabled. All three startup attempts returned exit 1, zero JSON-event bytes and empty answers; no field was created and the reader was not launched.

The result is **INCONCLUSIVE_ENVIRONMENT**, with **no observed model token usage**. It is neither a new model failure nor a new native handoff pass. The fixed source checkout was `9d8e1e9e99aa727bbe9c289a67878f8191071016` in a local synthetic Git repository. Recreating the fixture produces its own actual commit; that commit must be recorded. Source files stayed unchanged.

Use the [fresh-case setup and scoring instructions](../../lab/nollm-lab/repository_memory/NOTEBOOK_CODEX_HANDOFF_20261202.md#fresh-ordinary-prompt-case) in an authorized local Codex environment. Run one writer, assess its saved judgments and citations, then copy only its resulting field to a fresh reader's separate checkout of the same committed project and runtime. The supplied commands separate inputs and conversations; they do not enforce filesystem read isolation or create separate Codex state. Audit actual reads and disqualify scores exposed to writer-only or evaluator material. A strict blind trial requires an independently verified environment boundary and remains pending here. Preserve direct-source success, native encounter success and complete citation support as separate outcomes. This bounded executor check precedes a broader trial matrix. The existing global-knowledge entry, Core Q40/96 contract and later production-p8 work retain their current scopes.

### Native notebook maintenance

After publishing these results at `053c955af85a6947714c1b30a59201bb916d47c3`, the Host returned to the project's actual field through L−2(2,1) and L−1(3,0). It added `nollm.notebook-boundaries.worktree-support.v1` with `--reuse` against the encountered current boundary judgment. Both fixed sources opened, the original current judgment was recalled from the same root with a fresh cursor, all 95 prior Statement files were preserved, and the field now has 96 immutable versions. Only a binding page and the new support file changed; Core bytes remained unchanged. The [maintenance record](../../sujiben/PROJECT_COMPANION_MAINTENANCE_20261202.md#2026-12-05-worktree-evidence-added-through-the-existing-encounter) distinguishes this affected-path check from the earlier full traversal.
