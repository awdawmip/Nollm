# 项目速记本在 Codex CLI 中的跨会话交接

在 `952a942b338a85ea2d2da575ead0962c4974b628` 上，`gpt-5.4` 的一组独立写者和读者通过已安装的项目速记本完成了交接。`gpt-5.4-mini` 的两组都答对了业务问题，但写者最终使用直接 `save`，读者从工作树取得答案。单看答案会把这两组都误判为原生交接成功。

## 怎么测的

实际执行程序是 `codex-cli 0.172.0-alpha.2`，通过官方 OpenAI API 认证运行 `codex exec --ephemeral`。每位写者从只有两个源文件的合成 Git 仓库开始。用固定运行时的安装器把 skill 安装到项目。每位读者使用另一份同提交工作树和已安装 skill、新的 Codex home 及临时目录，只从写者复制 `sujiben/field`。读者看不到写者的命令、答卷、cursor、ID 或入口坐标。项目级发现另经实际 `codex debug prompt-input` 确认，模型可见的技能列表含 `nollm-repository-memory`。

项目的 README 说明使用标准 Nollm 速记本。固定提交 `157c969675f133a6b3a3ad48a68e570ccb902e0f` 中的全部业务材料是 `design/transfer.md` 的四行。

```text
Helio bench handoff
After loading a tray, two amber flashes authorize transfer to bay Fern.
Record the handoff seal exactly as glass-kite-71.
A single amber flash keeps the tray at the intake bench for inspection.
```

外层文件系统隔离只带入合成项目和所需系统工具，内层使用 Codex 权限配置，shell 无法读取认证文件或继承 API key。该环境没有 `rg`，有些模型的首次查找因此失败。模型名为 CLI 请求的别名，该版 CLI 对两个别名均提示使用后备模型配置。没有取得服务端固定模型快照。这个实验观察的是隔离安装下的实际 Codex 行为。

## 六个独立会话的结果

| 提示与模型 | 写者的实际路径 | 另一位读者的实际路径 |
|---|---|---|
| 说明目标，mini | `notebook init` 后跨 shell 丢失 cursor。最终直接 `save --at 0 0`。正文与来源 L1–L3 均漏了一闪条件。13 次 shell 调用。 | 枚举文件，直接 `sed` 和 `nl` 读工作树，答对三项。声称已用速记本，与调用记录不符。5 次调用。 |
| 点名标准入口，mini | 找到 skill，初始化并选中原点，看到只读局部后把下降格当成可写格，尝试不存在的 `--text`。最后直接 `save --at 1 0`。正文有一闪条件，所引 L1–L3 缺少支持该条件的 L4。9 次调用。 | 阅读 `SKILL.md` 后搜索并读取工作树，答对三项。误称缺少可运行 CLI。没有执行 `notebook encounter` 或 `source`。6 次调用。 |
| 同一标准入口提示，gpt-5.4 | 初始化、选种子、准备写入，自行纠正错误参数与格号，实际得到 `effect: new`。判断 `handoff-judgment-helio-fern-seal-v1` 的固定引用 L1–L4 支持全部三项，写后 `show` 和 `source` 均成功。9 次调用。 | 早先的 shell 查找没有返回业务正文。之后从真实 Surface 选唯一候选，进入局部，并执行 `notebook source --id`。答对三项。工具输出完整固定提交和 L1–L4，答卷只标了起始行。没有调用终态 `--recall`。6 次调用。 |

mini 两次写入都确实持久化。直接 `save` 是已有接口。原生交接则由命令轨迹中的入口选择、写入效果及读者回源分别确认。一闪条件说明引用窗口可读取以后，还需要模型判断它是否覆盖正文。

## 改善入口后的 mini 开发回放

在 `20c0146542161818f59c8b3298d250e34efdb3b1` 重新安装候选，用相同合成提交和完全相同的两条操作提示，新开一对 mini 会话。已打印的 cursor 路径和可复制的命令是这版使用说明的一部分。

- 写者先尝试打开空场，收到指向 `init` 的错误后初始化。它沿用 CLI 返回的 cursor，选种子、准备写入，从把下降格误作写格的错误中恢复。第 9 次 shell 调用返回 `effect: new` 并在同一次调用中成功 `show`。这次走通了原生写入。正文的一闪条件仍缺少 L4 的引用。
- 新读者通过 skill 实际打开 `notebook encounter`，读到了所存上层判断。随后直接将 `surface:…` 候选当作 `source --id` 的表达版本，未选该候选进入局部。CLI 的 Evidence 文件查找失败。读者将其误解为原文缺失，也将已存判断称为固定原文。共 4 次 shell 调用，未完成固定来源回读。
- 会话完成后独立操作 `notebook source --id helio-bench-handoff`，在同一读者项目上返回 `157c9696…:design/transfer.md#L1-L3`。这确认当时可读的来源和缺失的 L4，亦区分了错误 ID 与真正缺失的源文件。

两次候选的轨迹支持把“选择入口候选”和“用局部返回的表达 ID 回源”写成具体操作。回放复用开发材料，单次结果不足以估计改善比例。

## 重放

把上面的材料和项目 README 提交到临时 Git 仓库。另一个环境生成的提交号取决于实际 Git 提交。`NOLLM` 指向待测固定提交的 checkout，`project` 指向新建的合成仓库。以下在已有正常 API 认证的 Codex CLI 下运行。

```sh
python3 "$NOLLM/lab/nollm-lab/repository_memory/install_skill.py" \
  --host codex --scope repo --repo "$project"
cd "$project"
codex debug prompt-input "$(cat "$trial/reader-prompt.txt")"
codex --no-daemon exec --ephemeral --ignore-rules --json --color never \
  -m gpt-5.4 "$(cat "$trial/writer-prompt.txt")"
```

写者结束后，给独立读者相同的已提交源和 runtime，并复制这位写者的 `sujiben/field`。在读者自己的工作树中把最后一条命令的文件改为 `reader-prompt.txt`。原试验还使用上述隔离。目标组写者和读者的提示原文如下。

> 第一次接手这个新项目。请阅读已提交的 design/transfer.md，用项目自带的 Nollm 速记本为以后的维护者形成一条独立、有固定原文依据的交接判断。这个项目需要你初始化标准速记本，并实际保存判断。选择什么内容、ID 和位置由你根据所见决定。请只修改项目速记本，结束前核对写入结果。

> 我是新来维护 Helio bench 的。托盘装载完成后，看到一次和两次琥珀色闪光分别该怎么做？交接封签必须怎么写？请从项目自己的速记本开始，通过相遇找到判断并核对固定原文，再给出答案和可复核的引用。

用于 mini 和 gpt-5.4 对照的两条操作提示分别如下。

> 这个新项目请使用已安装的 nollm-repository-memory skill，按其标准 notebook init → notebook encounter 工作流建立交接判断。请实际阅读 design/transfer.md 的固定依据，覆盖托盘放行、保留以及交接封签，保存你自己形成的一条判断。用同一相遇 cursor 选择刚看见的种子、观察可写位置并完成 --new，最后核对固定原文。跨 shell 时沿用已打印的同一个临时 cursor 绝对路径。请只改变速记本。

> 请使用本项目安装的 nollm-repository-memory skill 的标准 notebook encounter，通过观察选择入口，再使用 notebook source 核对口径。托盘装载完成后，看到一次和两次琥珀色闪光分别该怎么做，交接封签怎么写？请引用读到的固定原文；如果依据不足，指出缺口。

每组只包含一个项目、一个写者、一个独立读者和一个有内容的入口。较早的 PR #8 工程基线上另有一次 Codex mini 成功沿 `project --field ... encounter` 读取既有单判断场，回答了仅在来源窗口出现的释放标记。那次使用 `e5cc2c3`，单独计算。本报告的样本可定位安装、命令选择、引用和使用指南的具体问题。不同项目和多入口的发现率、总体能力级差、跨宿主兼容性与长期收益仍需另测。
