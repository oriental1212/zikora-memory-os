# Project Memory System

## 1. 设计目标

将项目开发中的经历、知识、决策、当前状态和操作流程，转化为可追溯、可检索、可更新的外部记忆。

记忆系统服务于项目连续性，不替代源代码、测试、Issue 或运行时系统。

## 2. 五类记忆

### Working Memory
保存当前项目状态和当前任务上下文。主要载体：`CURRENT_STATE.md`。

### Episodic Memory
保存一次具体经历：背景、目标、尝试、观察、结果和经验。主要载体：`episodes/`。

### Semantic Memory
保存经过验证、可复用的事实、规则、技术知识和模块知识。主要载体：`knowledge/`、`modules/`。

### Decision Memory
保存重要方案选择、备选方案、权衡、理由和影响。主要载体：`decisions/`。

### Procedural Memory
保存可重复的工作方法、操作步骤、质量门槛和团队约定。主要载体：`CONVENTIONS.md`、`procedures/`。

## 3. 记忆生命周期

```text
Observe
  -> Segment event
  -> Encode Episode
  -> Link entities / modules / tasks / decisions
  -> Retrieve when needed
  -> Execute and verify
  -> Replay relevant history
  -> Consolidate reusable findings
  -> Update state / knowledge / procedures
  -> Archive stale records without erasing history
```

## 4. 事件边界

以下情况可触发新的 Episode：
- 目标或任务发生实质变化。
- 做出重要决策。
- 定位到一个非显而易见的问题原因。
- 完成一项有独立结果的实验。
- 功能、重构、迁移或发布达到明确里程碑。
- 发现影响后续开发的系统约束。
- 失败、回滚或事故产生了可复用教训。

不需要为每条消息、每次代码编辑或每个琐碎操作创建 Episode。

## 5. 记忆升级

```text
Raw observation
  -> Episode (what happened)
  -> Evidence review
  -> Knowledge (what is reliably true)
  -> Procedure (how to repeat it), if operationally reusable
```

重要架构选择单独进入 ADR，而不是仅写入 Knowledge。

升级条件：
- 结论有可定位的证据；或
- 用户明确确认；或
- 多次独立观察支持同一结论，并注明样本范围。
- 结论的适用范围和例外已说明。

一次成功或一次失败通常不足以形成全局规则。

## 6. 记忆检索

使用“线索 -> 锚点 -> 关联扩展 -> 时间 / scope 过滤 -> 证据核验”的流程：

1. 从任务提取实体、模块、错误、目标和时间线索。
2. 在 INDEX、模块文档和元数据中定位锚点。
3. 沿 related links 扩展 ADR、Episode、Knowledge 和 Procedure。
4. 按状态、时间、版本、环境和 scope 过滤。
5. 对关键结论核验当前代码、测试或用户确认。
6. 只把与当前任务相关的记忆带入上下文。

## 7. 记忆更新与再巩固

新证据可能修正旧知识。更新时：
- 不删除有历史价值的旧记录。
- 在新条目中引用旧条目。
- 标记 `superseded`、`deprecated` 或 `needs_review`。
- 写清变化原因、生效时间和影响范围。
- 更新索引及受影响模块文档。

## 8. 遗忘与归档

归档不是删除。将已失效、重复或不再活跃但有追溯价值的内容移动到 `archive/`，保留 ID、来源和替代项链接。

无复用价值的临时信息不必写入记忆。秘密、凭据和敏感个人信息不得进入仓库。
