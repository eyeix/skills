# AGENTS.md

本仓库为纯 Markdown 与少量脚本（Node 与 Python 标准库）构成的 skill 合集，不引入测试框架。所有变更须通过以下本地检查后才可提交：

- **frontmatter**：每个 skill 的 `SKILL.md` 必含 `name`（与目录名一致、kebab-case）与 `description`；仅人可调的（`disable-model-invocation: true`）用中文 `description`，模型可调的用英文；带参数分发的 skill 附 `argument-hint`；
- **脚本**：新增或改动的 JS 一律 `node --check` 通过；Python（如 `review-frontend-production/scripts/*.py`、`tests/*.py`）一律 `python3 -B -m unittest discover -s tests` 通过，且只用标准库、不引入 npm 依赖；纯 node 实现中路径用 `path.join` 拼接；
- **链接**：README 中各 skill 条目链接指向实际存在的 `./<skill>/SKILL.md`；
- **组合引用**：skill 正文中"调 Skill 工具执行 `xxx`"式引用的技能名必须与实际存在的目录名一致；
- **行为验证**：skill 行为以真实会话演练为准，新增 skill 至少演练主路径一次。

## Project Context

- 开始仓库任务（包括讨论、审查和改代码）时，先调用 `project-context` 检查工作区，再用 `ls .context/` 查看并按需读取相关上下文，之后再判断或修改。续做任务时读取对应的规格与工单。
- 非简单任务（超出单文件、单步、低风险）先在 `.context/tasks/YYMMDD-slug/` 写 `spec.md`，跨会话或分派时拆为 `tickets/NN-slug.md`。任务结束先沉淀知识，再清理该任务目录，历史由 git 保留。
- 若 `project-context` 不可用，先检查新旧目录。存在 `.agentdocs/` 时暂停使用上下文，提示运行 `/setup-context` 迁移；两者并存则报告冲突，不写入。两者都不存在且需要上下文时提示初始化。
- 不创建、维护或依赖全局索引。发现遗留索引时提示运行 `/setup-context`，不自行删除。
- 手动读取 `.context/` 时，按文件名与“何时读”选择根目录领域文档、`issues/` 与 `research/`，核对 `adr/` 中的决策，冲突时说明理由。涉及领域术语时读 `glossary.md`。决策写入 `adr/NNNN-slug.md`，术语写入 `glossary.md`，根因、测试报告和方案推演写入 `issues/NNNN-slug.md`，调研写入 `research/<主题>.md`，均按需创建。
