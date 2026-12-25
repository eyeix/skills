---
name: agent-docs
description: Project memory discipline for repos with an .agentdocs/ workspace. Use before making judgments or changes in repository tasks, including discussion, review and coding; when writing a task spec or splitting it into tickets; when a term or decision crystallizes during discussion; when deciding what to persist after finishing a task; or when .agentdocs/ is missing but the task needs it.
---

# 工程记忆纪律

`.agentdocs/` 是项目的记忆,不是文档库,更不是流程引擎:知识库里只放可跨任务检索的记忆(术语、决策、领域知识、Issue 记录、调研笔记),过程产物(规格、工单)只进暂存区,任务结束即清空。

本 skill 是唯一持有 `.agentdocs/` 读写规则的 skill,其他 skill 不自带写规则;规格与工单的写法、拆法也只在这里规定,派发与协调由 agent 所在环境承担。

本 skill 假设所在仓库已由 `/agentdocs-setup` 初始化。若 `.agentdocs/` 不存在而任务需要它,告诉用户运行 `/agentdocs-setup`,不自行创建目录结构。

## 布局:约定即索引

```
.agentdocs/
  glossary.md          # 术语表,懒创建
  adr/NNNN-slug.md     # 决策记录,懒创建
  issues/NNNN-slug.md  # Issue 记录,懒创建
  research/<主题>.md   # 调研笔记,懒创建
  <领域>.md            # 领域知识(架构、约束、复用规则),懒创建
  workflow/            # 暂存区:仅进行中任务,任务结束清空,空则不存在
```

没有索引文件。导航由三层静态机制承担,均不需要运行时维护:目录位置语义、文件名自述、文档首行的"何时读"(如 `frontend.md` 首行:改任何前端代码前读;Issue 记录标题下第一段写"何时读:…")。开工 `ls .agentdocs/` 得到的视图永远不过期。

## 读:任务开始前

在涉及仓库的任务中,包括讨论方案、审查与编码,给出判断或修改之前执行以下步骤;同一任务的后续对话按需补读。

1. `ls .agentdocs/`;领域文档与 `issues/` 按文件名与"何时读"判断与当前任务的相关性,`research/` 按文件名判断,逐一阅读相关者;
2. 检查 `adr/` 中的文件名,阅读与当前任务相关的决策记录;产出与既有决策冲突时,显式指出冲突与理由,不静默覆盖;
3. 涉及领域术语时读 `glossary.md`(若存在)。输出中的命名使用术语表规定的词,不使用其标记为避免的同义词;
4. 续做任务时,检查 `workflow/` 并阅读对应的规格与工单;
5. 目录或文件不存在时静默继续,不标记缺失,不建议预先创建。

## 写:知识沉淀

判断只有一个问题:**不写这条,下次开工前会少知道什么?** 有答案则按路由写入,没有则什么都不写。写下的内容只描述当前仍然生效的约束、根因与结论,不复述任务过程;历史由 git 保留。

| 内容 | 位置 | 判断标准 |
|------|------|---------|
| 术语 | `glossary.md` | 代码、配置或 UI 中存在的词,且同义词会写错代码 |
| 决策 | `adr/NNNN-slug.md` | 难逆转、无约束会误改、真实权衡,三条全满足 |
| 跨文件约束 | 对应领域 `.md` | 多个任务里都要求同样写法 |
| Issue 记录(Bug 根因闭环、测试计划/报告、Idea/方案推演) | `issues/NNNN-slug.md` | 下次排查同一问题、改动相关行为或做相关验证前会先读它 |
| 调研笔记 | `research/<主题>.md` | 调研结论会被后续同主题任务读取 |
| 局部实现、一次性任务过程 | 不写 | 无长期价值 |

- 讨论中产生时当场写,不攒批;创建领域文档前先问读取场景:没有明确"谁在什么任务里会读它"的文档不创建,工作汇报与任务总结性质的文档属于此类;
- 已有相关文档时更新它,不新建平行文档;更新按原格式重新组织全文,不在末尾追加;
- `glossary.md` 不收流程术语,ADR 与领域文档不写决策过程或某次任务的发现;
- 新建领域文档时首行写"何时读"。

## 讨论中的主动纪律

术语与知识在对话中产生时,不等人问,主动做:

- **挑战术语冲突**:用户使用的词与 `glossary.md` 已有定义冲突时,当场指出("术语表定义 X 为 A,你现在似乎指 B,是哪个?");
- **精确化模糊词**:一词多义时要求区分("你说的'账户'指 Customer 还是 User,这是两个概念");
- **边界场景压测**:讨论领域概念间关系时,构造边界场景探明概念的分界;
- **与代码交叉验证**:用户的说法与代码矛盾时指出,不默认用户正确。

## 暂存区:workflow/

任务的规格与工单是过程产物,生命周期止于任务结束:

- 进行中任务的规格与工单放 `workflow/YYMMDD-slug/`(`YYMMDD` 为当日日期,`slug` 为短横线连接的英文任务简述);
- **规格** `task.md`:非简单任务(超出单文件、单步、低风险)开工前必须有 `task.md`;规格来自 `/interview` 对齐或用户直接下达的需求整理;简单任务除外。只写行为、位置与验证方式,对话里没有的决策填"待定";
- **工单** `tickets/NN-slug.md`:任务要分给多个上下文执行(换会话、派子代理)时,把规格拆成工单;工单是任务的唯一来源,变更先改工单,口头补充不构成任务;
- 任务结束时:先完成上面的知识沉淀,然后删除该任务目录;`workflow/` 清空后目录本身不保留;
- 历史归档依赖 git,不设 `done/`;跨会话恢复长任务靠暂存区里的规格与工单。

拆工单按**贯通切片**:

- 每张切片窄而完整地贯穿所有层(schema、API、UI、测试):纵向,不是单层的横向切片;
- 完成的切片可独立演示或验证;
- 每张切片的量级适配一个全新 context window;
- 每张工单声明**阻塞边**:必须先完成的其他工单。无阻塞边的工单可立即开始;`NN` 从 `01` 起按依赖顺序,被阻塞者在前;
- 寻找 prefactor 机会:先让变更容易,再做容易的变更;prefactor 工单排在最前;
- 工单不写具体文件路径与代码片段(易过期);例外:原型产出的关键形状可内联。

**宽改造是贯通切片的例外**:一次机械变更(重命名列、改共享符号类型)的影响面覆盖全库时,单次编辑同时破坏大量调用点,没有切片能独立保持测试通过。按 expand-contract 排序:先 expand(新旧并存,无破坏),再分批迁移调用点(每批一张工单,阻塞于 expand),最后 contract(删除旧形式,阻塞于全部迁移批)。

拆分结果以编号列表呈现(每张:标题、阻塞于、交付的端到端行为),与用户确认粒度、阻塞边、是否需要合并或再拆,迭代到用户认可后写入。工单存在拆分缺陷(粒度不对、遗漏依赖)时,先修订工单再继续。

## 格式

- 术语表:读 [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md) 后再写 `glossary.md`
- 决策记录:读 [ADR-FORMAT.md](ADR-FORMAT.md) 后再写 `adr/`
- Issue 记录:读 [ISSUE-FORMAT.md](ISSUE-FORMAT.md) 后再写 `issues/`
- 规格:读 [task-doc-template.md](task-doc-template.md) 后再写 `task.md`
- 工单:读 [ticket-template.md](ticket-template.md) 后再写 `tickets/`

## 边界

- 跨项目记忆(用户偏好、机器差异)不写入 `.agentdocs/`。
