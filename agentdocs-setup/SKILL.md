---
name: agentdocs-setup
description: "初始化仓库的 .agentdocs/ 记忆工作区(布局约定与 AGENTS.md 指针块)。每仓库首次使用前运行一次。"
disable-model-invocation: true
---

# 初始化工程记忆工作区

为本仓库生成 `agent-docs` skill 假设的 `.agentdocs/` 布局与入口指针。

本 skill 是提示驱动,非确定性脚本:先探索,呈现发现,与用户确认后写入。

## 流程

### 1. 探索

读已存在的,不假设:

- `git remote -v`:远程与项目性质
- 根目录 `AGENTS.md` 与 `CLAUDE.md`:是否存在,是否已有 Agent docs 指针块
- `.agentdocs/`:是否已初始化(glossary.md、adr/、issues/、research/、领域文档、workflow/)
- 根目录 `GLOSSARY.md` 与 `docs/adr/`:是否已有其他约定的文档体系
- 技术栈信号(`package.json`、`pyproject.toml`、`go.mod` 等):推断领域文档将涉及哪些领域

### 2. 确认

向用户呈现两份草稿,确认后再写入:

- **指针块**(载体按第 3 步规则选择);
- **计划创建的领域文档清单**:按技术栈推断(如 `frontend.md`、`backend.md`),每份附一句首行"何时读"。用户也可全部推迟:空目录起步,文档懒创建,首次有内容可写时由 `agent-docs` skill 创建。

### 3. 写入

**选择指针块的载体**:已有 Agent docs 指针块的文件原地更新(探索时已知);都没有时写入 `AGENTS.md`(跨工具的通用约定,本 skills 体系面向所有 agent 环境),文件不存在则创建。指针块只写一份,不在多个文件中双写。

仓库存在 `CLAUDE.md` 时,在其中追加一行 `@AGENTS.md` import(已有则跳过):Claude Code 默认在项目存在 `CLAUDE.md` 时不读 `AGENTS.md`,该 import 保证指针块在 Claude Code 下同样可见。

指针块:

```markdown
## Agent docs

- 项目记忆:开始涉及本仓库的任务时(包括讨论方案、审查和改代码),在给出判断或修改前先 `ls .agentdocs/`,调用 `agent-docs` skill 并按其规则读取、应用相关记忆;续做任务时读取 `workflow/` 中对应的规格与工单。同一任务的后续对话按需补读。
- 规格锚定:非简单任务(超出单文件、单步、低风险)先在 `.agentdocs/workflow/` 落规格与工单,再动手。
- 若 `agent-docs` 不可用,按文件名与“何时读”读取相关领域文档与 `issues/`、`research/` 笔记,检查 `adr/` 中相关决策,涉及领域术语时读取 `glossary.md`(若存在);与既有决策冲突时指出冲突。写回入口:决策 `adr/NNNN-slug.md`、术语 `glossary.md`、问题根因/测试报告/方案推演 `issues/NNNN-slug.md`、调研笔记 `research/<主题>.md`;规格与工单放 `workflow/<YYMMDD-slug>/`,任务结束先沉淀知识再删除目录,历史留给 git。
```

然后创建 `.agentdocs/` 与已确认的领域文档(首行"何时读"),`glossary.md`、`adr/`、`issues/`、`research/`、`workflow/` 均不预先创建,首次有内容可写时由 `agent-docs` skill 创建。

### 4. 完成

告知用户体系已就绪,哪些 skills 会读取这些文件;后续可直接编辑 `.agentdocs/` 内的文件,只在需要更换布局时重新运行本 skill。
