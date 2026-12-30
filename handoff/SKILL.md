---
name: handoff
description: "将会话交接文档写入 .context/tasks/，供下一个会话接手。"
argument-hint: "下一会话要完成什么？"
disable-model-invocation: true
---

# 会话交接

把当前会话压缩成交接文档,让全新上下文的 agent 能继续这项工作。

## 落盘位置

先按 `project-context` 检查工作区，确认可写后再选择交接位置：

- 有对应的活动任务时，写入 `.context/tasks/<task>/handoff-<NN>.md`，编号递增；
- 没有任务目录时，写入 `.context/tasks/handoff-<YYMMDD>-<slug>.md`。

交接文档是持久产物,不写系统临时目录。

## 内容

- **目标**:下一会话要完成的可验证行为,写到哪一步;
- **已完成**：引用 `.context/adr/` 中已定稿的决策编号，不复述内容；
- **进行中**:当前卡点、未决问题、下一步;
- **产物指针**:任务文档、工单、原型分支、研究笔记、相关 commit——全部以路径或 URL 引用,不复制内容。已有产物(spec、ADR、工单、commit、diff)里的一切,引用而不转述;
- **建议 skills**：下一个 Agent 应该调用的 skill 清单（如“按工单继续：调 Skill 工具执行 `project-context` 读取 `spec.md` 与工单”）；
- 用户传了参数时,参数即下一会话的用途,据此裁剪文档重点。

## 脱敏

API key、密码、个人身份信息一律脱敏,写入前逐段检查。
