# 项目速记本使用指南

更新：2026-12-02（Asia/Shanghai）。适用：当前 repository-memory 原生 CLI 与其安装包，Python 3.11+。本指南支持[每项目一份速记本的长期目标](NOLLM_LONG_TERM_ROADMAP.md)，当前阶段是项目伴生记忆场技术验证。

首次把速记本接入 Git 项目，可直接使用[安装、初始化与首屏命令](../../lab/nollm-lab/repository_memory/README.md#安装和开始)。

## 1. 先确定三个位置

| 位置 | 含义 | 维护方式 |
|---|---|---|
| `cli` | 正在使用的 `scripts/memory.py` | 来自明确版本的 Nollm checkout 或已安装 skill |
| `field` | 当前项目持续使用的原生场 | 随项目维护；保留完整 Core、Access、版本和配置 |
| `repo` 或 `snapshot` | 判断所引用的原文 | Git 仓库保存固定提交；便携快照保存已固定的原文字节 |

Nollm 本项目已有 `sujiben/field`，从 [速记本入口](../../sujiben/README.md) 继续。其他项目先读自己的现有指南并沿用实际场路径。新的项目可以采用 `sujiben/field`，在 `sujiben/README.md` 说明调用方法和来源，再从已有项目指南链接它。目录名称是存放约定，入口选择仍由 LLM 观察原生场后决定。

操作示例使用 POSIX shell。把绝对路径替换为实际值；每次独立 shell 调用需重新设置变量，或直接写绝对路径。`repo` 是原文仓库，不必是 Nollm 的代码仓库。`session` 是本次相遇独有的临时文件路径，父目录必须存在。

```sh
cli='/absolute/path/to/nollm-repository-memory/scripts/memory.py'
repo='/absolute/path/to/project-repository'
cd "$repo"
```

不同项目、并行会话使用不同 cursor 文件。当前 cursor 绑定 field 的绝对路径；搬迁后重新开始相遇。安装或升级运行时后继续打开原 field。

使用 Git 来源时，在准备形成或修订判断的时点取得本次依据版本：

```sh
source_commit="$(git -C "$repo" rev-parse HEAD)"
```

记录这个实际值。已有表达仍引用它形成时保存的提交，不随此变量改变。

## 2. 安装，或直接使用 checkout

已有完整 Nollm checkout 时，可以直接调用：

```sh
python3 /absolute/path/to/Nollm/lab/nollm-lab/repository_memory/skills/nollm-repository-memory/scripts/memory.py \
  notebook --help
```

也可以将相同 runtime 安装到一个新的独立目录：

```sh
python3 /absolute/path/to/Nollm/lab/nollm-lab/repository_memory/install_skill.py \
  --dest /absolute/path/to/new-install/nollm-repository-memory
```

在 Codex 项目级目录安装的现有命令是：

```sh
python3 /absolute/path/to/Nollm/lab/nollm-lab/repository_memory/install_skill.py \
  --host codex --scope repo --repo /absolute/path/to/project-repository
```

安装器返回实际目录，`cli` 设为该目录下的 `scripts/memory.py`。`--host` 当前支持 `codex`、`opencode`、`claude`、`copilot`；省略 `--scope` 使用用户级安装。Codex 与 OpenCode 的此安装目标相同，已有一次安装时不需要重复复制。

安装器保留已有目标并报错；升级时先准备新版本目录，再让项目使用新 `cli`。field 不随安装复制。安装成功后仍须在实际 harness 中核对 skill 发现与调用；通过 Python 命令测试的结果只说明相应运行路径可用。

## 3. 新项目起步与已有项目打开

在目标 Git 项目的根目录或其子目录运行。新项目先初始化一次，已有项目直接相遇：

```sh
python3 "$cli" notebook init
```

返回的 `project` 和 `field` 给出实际位置。`created` 表示已建立空场，`existing` 表示沿用原场。第一条有来源的判断需要由读过项目原文的 LLM 形成并写入。日常入口为

```sh
python3 "$cli" notebook encounter
```

首个结果分配并回显临时游标。将当前结果的 `cursor_file` 完整值用作以下示例的 `session`，新 shell 也复用这个绝对路径。每个可继续的结果都会回显它。需自己选择路径时，首次调用也可显式传 `--cursor-file`。再次省略游标会开启新的相遇；继续观察当前页时应传原 cursor。

`notebook` 定位当前 Git 工作树根的 `sujiben/field`。普通打开遇到缺场会提示初始化。要从其他目录调用，使用 `python3 "$cli" notebook --project "$repo" encounter --cursor-file "$session"`，把 `--project` 放在操作名前。非 Git 项目也可这样指定已有目录，回源时显式给 `--repo` 或 `--snapshot`。

已有项目使用其他 field 路径时，把以下示例的 `notebook` 换成 `project --field "$field"`，回源或写入时给出实际 `--repo` 或 `--snapshot`。这个兼容入口沿用首次相遇即可创建场的约定。

读取返回的 `candidates`，由 LLM 选择本次实际显示的 ID。将它赋给 `candidate_id` 后执行：

```sh
python3 "$cli" notebook encounter "$candidate_id" --cursor-file "$session"
```

多成员候选继续观察；单物理成员候选可直接进入 `kind: locality`。新空场也先选择其显示的物理候选，再决定放置。需要下一页时，把候选参数写为 `next`。本次相遇已看到的旧页候选仍可选择，程序会重新核对并计入观察预算。

进入局部后，`entry` 是本次固定物理入口，`focus` 是当前观察位置，`items` 是返回的表达。默认读取不准备写格和压力。新场默认只涉及 L0；验证首条存取后，再由 LLM 形成有意义的上层判断、条件和详情。空场起步与完整分层速记本的形成是两项结果。

不传新选择会恢复当前页面或局部。`--restart` 重新开始观察；使用它后需要重新选择入口。更换物理入口属于新的相遇，不把旧 cursor 当作长期“问题到位置”的映射。

## 4. 读完整正文与原文

Surface 展示实际已保存判断的预览；`text_truncated` 表示正文被截短，`truncated` 表示还有表达未展示。局部读取完整判断，必要时用准确版本 ID 展开所有来源：

```sh
python3 "$cli" notebook show "$statement_id"
python3 "$cli" notebook source --id "$statement_id" --number 1
```

`--number` 选择该版本的第几个来源。`current: true` 表示当前绑定，不表示已针对最新源码重新审核。

紧凑局部中的 `sources_truncated: true` 表示当前只展示了第一处引用。`source_count` 给出总数。先用 `notebook show "$statement_id"` 看这一版本的全部文件和行窗，再按需打开相应的 `--number`。

形成首条理解时，先阅读实际来源窗口。下面的路径和行号必须换成项目中的真实窗口：

```sh
python3 "$cli" notebook source \
  --at 'docs/design.md#L10-L20' --rev "$source_commit"
```

`source_commit` 使用实际完整提交。引用 `HEAD` 时，CLI 会解析并保存该次操作对应的固定提交。工作树未提交的修改不会因为使用 `HEAD` 自动成为该提交的原文。

标准 Git 项目默认以根目录为来源。其他源码仓库显式传 `--repo`，便携原文显式传 `--snapshot "$snapshot"`。快照内 `HEAD` 指其固定提交。来源清单仅用于已知引用的回源，不替代原生入口选择。

## 5. 形成判断并写入

LLM 读完正文和证据后，在当前局部选择动作：

| 判断 | 动作 | 应检查的结果 |
|---|---|---|
| 已有当前判断足够 | `--recall FACT_ID` | 返回实际遇到的表达及来源 |
| 新表达支持同一判断 | `--reuse FACT_ID --id NEW_ID` | 原占用继续使用，支持表达及其来源保留 |
| 当前判断需更正 | `--revise FACT_ID --id NEW_ID` | 原位更换当前版本，旧版本仍可展开 |
| 是不同判断 | `--new CELL_ID --id NEW_ID` | 在本次观察到的可写位置新增 |
| 当前范围不足以回答 | `--none` | 明确结束为空结果 |
| 语义或位置尚不确定 | `--defer` | 结束而暂缓写入 |

新增前先在同一局部准备写入。只读局部回传的 `prepare_write_argv` 含运行时和游标的实际路径，可以直接按参数执行，也可使用下面的形式。

```sh
python3 "$cli" notebook encounter --cursor-file "$session" --prepare-write
```

从返回的 `cells` 中选择实际位置，记入 `cell_id`。LLM 将判断写入 UTF-8 文本文件 `judgment.txt`，正文说明事实、成立条件和作用；证据与关系判断由实际阅读支持。然后提交：

```sh
python3 "$cli" notebook encounter --cursor-file "$session" \
  --new "$cell_id" --id project-understanding.v1 \
  --rev "$source_commit" \
  --cite 'docs/design.md#L10-L20' < judgment.txt
```

多个来源重复传 `--cite`。修订或支持时，将 `--new "$cell_id"` 换为实际已观察的 `--revise "$fact_id"` 或 `--reuse "$fact_id"`，并使用新的版本 ID。这两种动作不要求先枚举空格。

写入前核对指定 Git 或快照窗口可读；正文是否准确、引用是否足以支持判断，仍由实际阅读证据的 LLM 负责。

调整预算、准备写格与终结动作分两次调用：先观察新状态，再提交决定。成功终结会删除 cursor。版本 ID 对应不可变表达；同一 ID 重试应保持原正文和来源，修改正文需要新的 ID。

## 6. 写完以后，分别核对三个结果

1. **持久写入结果。** 检查实际返回的 `effect`、版本 ID 和位置；重组还检查其提交状态。
2. **同入口回读。** 新建 cursor，从 Surface 实际选择原来的物理入口，沿需要的下降路径重走，检查预算内返回的当前表达。
3. **相关旧读法与历史。** 对此次改动需要保留的其他入口逐个回放，使用 `show OLD_ID` 打开历史表达及来源。

`show` 成功证明那个版本仍可精确读取，同入口相遇成功证明在该路径和预算内返回；两者分别记录。首个原点新场的回读也经过 Surface 选择。结果不足时记录实际路径、预算、截断和来源，再决定扩大观察、修改判断或重新组织。

## 7. 分层、预算和重组

已经形成多层场时，按 `descent_candidates` 中实际显示的位置下降：

```sh
python3 "$cli" notebook encounter --cursor-file "$session" --descend "$cell_id"
python3 "$cli" notebook encounter --cursor-file "$session" --ascend
```

`entry` 保持，`focus` 沿真实相邻 Coverage 移动。`--surface-layers` 选择物理入口层，`--layers` 选择可写层。`--via downward` 沿向下覆盖，`--via connected` 才在其传播模式中使用已有桥。参数与已持久配置共同决定实际行为；Nollm 本项目的三层设置见其速记本入口，不能当作所有新场的默认值。

返回上层后仍可 `--recall` 本次见过的当前判断。结果的 `focus_path` 给出作出选择时的位置，`item.observed_focus_path` 保留最后一次见到该判断时走过的各个焦点，`item.via` 给出从当时焦点命中该判断的传播方式。比较两条路线时，各自用新的相遇游标，核对最终表达 ID 和固定来源。

首屏有两个看起来都合理的入口时，可以分别打开，各保留一个游标。先比较两个局部已经展示的判断和成立条件，再从更相关的一处下降。这样会多读一个局部，适用于一次选择仍难区分两条路线的任务。

`--steps`、`--beam`、`--limit` 分别控制展开步数、每步候选和返回表达数；`--page-size` 的范围为 1–8。调整后先阅读新局部，再决定终结动作。`--pressure` 显式计算建议压力，`--no-pressure` 停止压力计算，`--read-only` 关闭写格准备；后者不是整个文件系统只读模式。

上层应存放完整短判断；条件和详情沿覆盖展开。内容预算按 UTF-8 字节和当前占用计算。要调整入口、增加粗层、提炼、搬移或重组时，沿本次观察编写计划，使用现有 `--reorganize PLAN_JSON`；格式、最终容量检查、显式路径和恢复见[局部重组与存放](../../lab/nollm-lab/repository_memory/skills/nollm-repository-memory/references/local-reorganization.md)。

## 8. 恢复、升级与迁移

| 情形 | 处理 |
|---|---|
| 仅会话文件丢失 | 从新 cursor 重新观察；持久 field 保留 |
| 来源路径、提交或行号不正确 | 回到原始依据修正输入，重新打开确切来源 |
| 操作失败或返回状态未知 | 先重开场核对当前表达、版本和实际提交，区分未提交与已提交；再决定后续动作 |
| 出现未完成的局部重组记录 | 正在写入时先等待。若确认写者已经停止，在静止场运行 `notebook recover`（自定义场用 `project --field FIELD recover`），再从同一入口重新观察。当前视图在这期间暂不可用，已知版本的 `source --id` 仍可打开原文 |
| 换 runtime | 保留整个 field 与来源，先在副本核对受影响的读写流程；记录新旧实现版本 |
| 移动 field | 保留整个 field；为新绝对路径创建新的 cursor；来源另行保持可读 |
| 多 agent 或多 harness 工作 | 同一场串行写入，恢复时排除其他写者。需要重叠试验时使用场副本。当前 CLI 提供的 pending 提示不承担跨进程锁的作用 |

完整 field 包括 Access 正文、绑定、版本和配置。单独 Core snapshot 不能代替它。Git 可以保存和传输这些文件，但合并两个同时修改的场仍需处理其实际状态和语义。

需要显式物理分页时：

```sh
python3 "$cli" notebook storage
python3 "$cli" notebook storage --enable-paged --partition-width 64
```

第一条查看布局；第二条是显式迁移，应在所选静止场上操作。部分成功按返回的组件状态继续处理。分页的读写成本与 exact-ID 绑定盘点范围见局部重组说明。

独立交接 runtime、已落定 field 和固定原文时，使用[便携部署](../../lab/nollm-lab/repository_memory/PORTABLE_DEPLOYMENT.md)。原项目 field 与实验副本分别保留，部署目录和正式入口的切换效果分别记录。

## 9. 本阶段怎样验收

先做真实 CLI 流程，再在实际 harness 中验证技能发现和调用。对 Nollm 本项目，沿用既有场及其证据；对全局知识内容，继续使用固定来源和独立实验场，现有规范入口保持。

在 Nollm 仓库根目录运行本阶段技术验证入口：

```sh
python3 lab/nollm-lab/repository_memory/run_project_notebook_tests.py
```

该入口需要 Python 3.11+、Git 和完整 Nollm 源码，使用标准库 `unittest` 并自行设置本仓库的导入路径，无需另设 `PYTHONPATH` 或安装 `pytest`。从仓库外也可以使用脚本的绝对路径执行。

测试覆盖临时安装、新场首写、支持与修订、历史和固定来源、运行时替换、同入口相邻下降、分页、两项目隔离及不同工作目录下续接，输出本次实际结果。它使用临时项目和场，不写活跃 `sujiben/field`。这些工程测试与真实 Codex 的技能发现、语义选择和完整任务表现分别报告。

对已形成的多页场，可以在 Nollm checkout 中检查所有 Surface 页和相邻读法：

```sh
python3 lab/nollm-lab/repository_memory/check_layered_surface.py \
  --field "$repo/sujiben/field" --full-traversal --output "$(mktemp)"
```

这项检查逐页比对上层实际保存的正文，沿当前相遇显示的下降候选一直走到详情层，包括途中为空的格。输出列出各页宽度、缺失的详情和证实过的物理入口。默认模式仍单独检验“上层完整正文能在一页显示”的约定。

每次实验记录实际 runtime 提交、field 输入、来源提交、环境、命令和输出。验证新建或重开、真实入口选择、逐层读、回源、新增或修订、同入口回读、旧版本及必要旧入口。两个项目或会话的隔离、搬迁和升级在对应操作发生时验证。

语义实验按[现有测试—优化计划](tasks/NOLLM_TEST_OPTIMIZATION_PLAN_20261128.md)区分形成、导航、预算内返回、来源和回答。固定同内容比较与从原文形成的新任务分别报告；真正的独立读者使用未见答案或坐标的上下文。已知题目用于优化后转为开发回归。

本指南说明当前调用方式，不把示例列为已完成试验。实际 PASS、FAIL、NOT_RUN 和未完成部分由相应执行报告记录。
