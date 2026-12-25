# AGENTS.md

本仓库为纯 Markdown 与少量脚本（Node 与 Python 标准库）构成的 skill 合集，不引入测试框架。所有变更须通过以下本地检查后才可提交：

- **frontmatter**：每个 skill 的 `SKILL.md` 必含 `name`（与目录名一致、kebab-case）与 `description`；仅人可调的（`disable-model-invocation: true`）用中文 `description`，模型可调的用英文；带参数分发的 skill 附 `argument-hint`；
- **脚本**：新增或改动的 JS 一律 `node --check` 通过；Python（如 `review-frontend-production/scripts/*.py`、`tests/*.py`）一律 `python3 -B -m unittest discover -s tests` 通过，且只用标准库、不引入 npm 依赖；纯 node 实现中路径用 `path.join` 拼接；
- **链接**：README 中各 skill 条目链接指向实际存在的 `./<skill>/SKILL.md`；
- **组合引用**：skill 正文中"调 Skill 工具执行 `xxx`"式引用的技能名必须与实际存在的目录名一致；
- **行为验证**：skill 行为以真实会话演练为准，新增 skill 至少演练主路径一次。

## Agent docs

- 项目记忆:开始涉及本仓库的任务时(包括讨论方案、审查和改代码),在给出判断或修改前先 `ls .agentdocs/`,调用 `agent-docs` skill 并按其规则读取、应用相关记忆;续做任务时读取 `workflow/` 中对应的规格与工单。同一任务的后续对话按需补读。
- 规格锚定:非简单任务(超出单文件、单步、低风险)先在 `.agentdocs/workflow/` 落规格与工单,再动手。
- 若 `agent-docs` 不可用,按文件名与“何时读”读取相关领域文档与 `issues/`、`research/` 笔记,检查 `adr/` 中相关决策,涉及领域术语时读取 `glossary.md`(若存在);与既有决策冲突时指出冲突。写回入口:决策 `adr/NNNN-slug.md`、术语 `glossary.md`、问题根因/测试报告/方案推演 `issues/NNNN-slug.md`、调研笔记 `research/<主题>.md`;规格与工单放 `workflow/<YYMMDD-slug>/`,任务结束先沉淀知识再删除目录,历史留给 git。
