# 项目伴生版本怎样用自己的速记本开发

2026-12-02，起点为 PR #8 的 `e5cc2c3`。项目场已有 86 个不可变表达版本。开发前在其副本打开原生 Surface，从八条实际预览中选择“运行时可替换，工作场与源码各自保留。”，进入 L−2(2,1)，再沿显示的覆盖下降到 L−1(3,0)。现场读到运行时、项目场和固定原文各自维护的判断。原文说明安装器复制运行时，显式部署器另外打包场和固定来源。本版据此把日常入口加在共享 CLI 上，用已有的项目场继续工作。[当时回读的便携部署依据](https://github.com/awdawmip/Nollm/blob/a30dafca126b2b533ee86868cab10d1bc7e5e51a/docs/project/NOLLM_PORTABLE_DEPLOYMENT_20261125.md#L5-L24)

原有逐层检查程序在同一份场上报 `KeyError: 'candidates'`。实际选中单成员时，原生 CLI 已直接返回局部。检查程序改为按每次返回的菜单或局部继续，单成员和多成员各有回归覆盖。修复后，在修改场之前即从原有入口读到了全部 23 条详情。[固定检查实现](https://github.com/awdawmip/Nollm/blob/952a942b338a85ea2d2da575ead0962c4974b628/lab/nollm-lab/repository_memory/check_layered_surface.py)

## 在同一场维护本版判断

项目入口、源码窗口和测试固定在实现提交 `952a942b338a85ea2d2da575ead0962c4974b628`。从已观察的局部选了四条受影响的判断，先在副本执行原位修订并回读。随后从仓库子目录使用 `notebook encounter` 打开活跃场，重新选择同一物理入口和相邻条件格，以一次 `--reorganize` 提交四条修订，返回 `committed`。[项目用法](https://github.com/awdawmip/Nollm/blob/952a942b338a85ea2d2da575ead0962c4974b628/docs/project/NOLLM_PROJECT_NOTEBOOK_GUIDE.md#L61-L89)

| 实际修订的判断 | 版本 | 改动 |
|---|---|---|
| `nollm.formed.-2.runtime` | v1 → v2 | 首屏存入“项目自带速记本，共用运行时可更换。” |
| `nollm.formed.-1.runtime-field` | v2 → v3 | 区分新场初始化、既有场接续与便携原文 |
| `nollm.notebook-boundaries` | v2 → v3 | 说明项目路径、实际文件行和按不可变版本直接回源 |
| `nollm.adapter` | v6 → v7 | 补充日常入口、终态游标的场绑定和写前核对引用窗口 |

换新进程和游标后，首屏显示完整新判断。选回原物理入口，在局部读到新的中层判断，下降后读到两项新详情及原有安装判断。四个旧版本都能用 `show` 打开，显示 `current: false`，其第一项来源仍可读取。该次写入后的四个新版本均为 current，14 条引用逐项用 `notebook source --id ... --number ...` 展开，共 10 个不同的固定窗口。

## 实测反馈后的增量维护

在 `20c0146` 上，从子目录运行首个 `notebook encounter`，直接收到八条预览及独立的绝对游标路径。续接原入口并下降后，工具给出绑定本项目与游标的 `prepare_write_argv`。从另一工作目录执行返回的参数，所得入口、焦点和游标相同，显示 16 个可写格。先在副本验证，再在原场把已遇到的 `nollm.adapter.v7` 修订为 v8。再次开新相遇从原入口实际召回 v8，旧 v7 可打开，v8 的六项固定来源可读取。[会话返回实现](https://github.com/awdawmip/Nollm/blob/20c0146542161818f59c8b3298d250e34efdb3b1/lab/nollm-lab/repository_memory/project_memory.py#L921-L946)

从“正文、绑定、几何一起恢复”进入 L−2(0,0)，沿已显示的覆盖下降至 L−1(0,1)，遇到 `nollm.core-commit.v4`。复跑单条、批量以及带 provenance 的 junction 放置故障用例，四项通过。未知提交保留原文，junction 同时保留本次来源；确认回滚时仅清理新捕获项。原判断针对条件写仍成立，这次用 `--reuse` 加上独立支持表达 `nollm.core-commit.placement-support.v1`，三个固定窗口均已回源。原 v4 继续占用原格并保持 current。[固定故障注入用例](https://github.com/awdawmip/Nollm/blob/a6ffd95820dc1cb2404ce954ccfab1650c036171/packages/nollm-access/tests/test_recall_lens_contract.py#L73-L110)

在 `2c0715d` 上，打开存在未完成重组记录的场时，普通 CLI 暂停 `show`、`encounter` 等当前视图。已知表达仍能用 `source --id` 回到固定原文。正在写入时须等写者完成，已确认写者停止、场静止时可显式 `recover`。复跑已安装 CLI 的中断后恢复用例，通过了该项测试及其九个子场景。[故障用例与恢复后回读](https://github.com/awdawmip/Nollm/blob/2c0715d7d210c1443ece6cfe768a841a0c84ba11/lab/nollm-lab/repository_memory/test_project_notebook.py#L128-L190)

先在副本验证，再分别从 L−2(0,0) 与 L−2(2,1) 修订已遇到的中层 `versions-commit.v3` 和详情 `adapter.v8`，形成 v4 与 v9。新游标从相同入口显式召回两条新判断。两项旧版的正文仍然可读，新旧四版共 24 项引用逐项回源。原有 92 份表达保留。底层 `core-commit.v4` 继续描述 AccessRuntime 自身的恢复语义。[普通 CLI 的恢复条件](https://github.com/awdawmip/Nollm/blob/2c0715d7d210c1443ece6cfe768a841a0c84ba11/docs/project/NOLLM_PROJECT_NOTEBOOK_GUIDE.md#L175-L181)

## 在多条真实路径上修订导航判断

从“同一入口逐层展开，桥由Host明示。”进入 L−2(0,−1)，经 L−1(−1,0) 读到 `nollm.navigation.v3`。其中“涉及事实或格的终态会重新展开当前局部”已不能准确描述召回。现在 `recall` 会核对游标中已见句柄的当前版本和正文。游标没有该项观察时才重开局部查找。返回上层后终结，可以分别读出作决定时的位置和最后一次见到该判断时的位置。[实现与回退分支](https://github.com/awdawmip/Nollm/blob/4a305a319bf586ab3d1c53f955d90c8e92f3a1fb/lab/nollm-lab/repository_memory/project_memory.py#L582-L611)

先在副本原位修订，再从仓库场的相同入口把这条详情更新为 v4。四个新游标分别从三个原有首屏入口出发，其中两条路线从同根经不同中间格抵达同一详情。每次显式走到详情，再返回上一层召回，四次均取得同一 v4，结果分别保留本次决定路径与原观察路径。旧 v3 的五项引用和新 v4 的八项引用均与各自固定 Git 行窗逐字节相符。原 94 份不可变表达完整保留。[固定用例](https://github.com/awdawmip/Nollm/blob/4a305a319bf586ab3d1c53f955d90c8e92f3a1fb/lab/nollm-lab/repository_memory/test_encounter_local_cost.py#L115-L129)

## 全场回放结果

| 指标 | 修订前 | 修订后 |
|---|---:|---:|
| 不可变表达版本（含支持） | 86 | 各轮依次达 90、92、94、95，前序字节保留 |
| 上层／条件／详情的当前判断 | 8／12／23 | 8／12／23 |
| 占用格／桥 | 41／2 | 41／2 |
| 首屏正文 UTF-8 字节 | 401 | 398 |
| 向下读到的详情 | 23／23 | 23／23 |

逐项比较前后实际回读路径，把旧版本 ID 对应到新版本后，23 条详情的 69 条相邻物理路径全部保留。19 条详情可由多个上层入口进入。这项回放检查已存正文与物理可达性。新读者自主选择和回答的表现由独立实验记录。

改用完整逐格遍历后，23 条详情共有 99 条实际走到终点的下降路径，形成 56 对首屏入口和详情。把旧 v3 对应到新 v4，修订前后的 99 条路径逐一相同。[完整遍历实现](https://github.com/awdawmip/Nollm/blob/4a305a319bf586ab3d1c53f955d90c8e92f3a1fb/lab/nollm-lab/repository_memory/check_layered_surface.py#L108-L142)

在仓库根目录执行以下命令即可复查当前场，详细结果写入临时文件。

```sh
python3 lab/nollm-lab/repository_memory/check_layered_surface.py \
  --field sujiben/field --full-traversal --output "$(mktemp)"
```

## 2026-12-05: worktree evidence added through the existing encounter

The continuation opened the actual stored Surface and selected the project
notebook preview at L−2(2,1). Descending through the displayed L−1(3,0) cell
encountered `nollm.notebook-boundaries.v3`. Its project-field and pinned-source
judgment remained valid; the newly executed linked-worktree test supplied
additional evidence rather than a replacement current judgment.

The report and regression were published and read back at
`053c955af85a6947714c1b30a59201bb916d47c3`. Both exact source windows were then
opened through the CLI's portable-source interface. In the same observed
locality, `--reuse nollm.notebook-boundaries.v3` stored the supporting expression
`nollm.notebook-boundaries.worktree-support.v1` and returned `effect: reuse`.
Its two pinned sources are the
[linked-worktree regression](https://github.com/awdawmip/Nollm/blob/053c955af85a6947714c1b30a59201bb916d47c3/lab/nollm-lab/repository_memory/test_companion_cli.py#L107-L175)
and the [continuation results](https://github.com/awdawmip/Nollm/blob/053c955af85a6947714c1b30a59201bb916d47c3/docs/project/NOLLM_PROJECT_COMPANION_V1.md#L53-L76).

`show` opened the support as `current: false`, and `source --id` successfully
opened both fixed references. A new cursor selected the same physical root,
descended to the same middle cell and explicitly recalled the still-current
`nollm.notebook-boundaries.v3`. The support does not replace that judgment or
introduce a new physical placement.

All **95** predecessor Statement files were byte-for-byte preserved; the field
now holds **96** immutable versions. Only one existing binding page and one new
Statement file changed. Every Core file remained byte-for-byte unchanged. This
continuation verified the affected entrance and both new source windows; it
did not rerun the earlier 99-path traversal or relabel that historical result.
The new support explicitly separates sequential CLI/worktree evidence from
unverified concurrent writes and from the environment-blocked Codex task.
