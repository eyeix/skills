# 项目上下文统一使用 .context/，旧项目显式迁移

开发者和 Agent 共用长期知识与进行中的任务，因此用 `.context/` 表示项目上下文。领域文档平铺在根目录，保留 `glossary.md`、`adr/`、`issues/` 和 `research/`。任务规格与工单放在 `tasks/YYMMDD-slug/` 下的 `spec.md` 和 `tickets/`，任务结束时先沉淀知识再清理该任务。

本决策修订 ADR-0001 至 ADR-0008 中涉及工作区、暂存区和相关 skill 的旧命名，不改变按需创建、无索引、知识分类与任务分工。`project-context` 统一规定读写，`/setup-context` 负责初始化与迁移。

更新全局 skill 不代表用户同意修改每个仓库。发现 `.agentdocs/` 时提示用户显式迁移；两个目录并存时报告冲突并停止写入。自动回退或双写会让审查、交接和任务执行使用不同版本的规格。
