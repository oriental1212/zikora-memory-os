# Memory Retrieval Protocol

## 目标

以最少的上下文恢复足够可靠的项目状态，避免把整个记忆库塞进模型上下文。

## 检索步骤

### 1. 解析任务线索

提取：
- 目标 / 用户意图
- 涉及模块、文件、类、函数、API
- 错误信息、实体和术语
- 环境、版本和时间范围
- 任务类型：feature / bug / refactor / research / release

### 2. 定位锚点

优先检查：
1. `INDEX.md`
2. `CURRENT_STATE.md`
3. 对应 `modules/<module>.md`
4. 相关 Accepted ADR
5. 对应 Knowledge 条目
6. 相关 Episodes 和 Procedures

### 3. 关联扩展

从锚点沿 `related`、模块名、标签和实体链接扩展。只扩展与当前任务有直接关系的记录。

### 4. 过滤

优先级考虑：
- scope 是否匹配
- status 是否有效
- 是否与当前版本 / 环境匹配
- 证据强度
- 时间新旧
- 与任务的语义相关性

不要只按 embedding 相似度排序。相似但 scope 不同的记忆可能是错误记忆。

### 5. 核验

重要结论必须核验当前代码、配置、测试或用户确认。历史文档不能证明当前实现仍然如此。

### 6. 构建 Memory Bundle

任务开始前，形成一个短上下文：
- 当前项目目标和状态
- 相关模块及接口
- 适用 ADR 和约束
- 已验证知识
- 相关历史经验（尤其失败尝试）
- 未解决问题和不确定性

## 检索反模式

- 每次读取所有 Episodes。
- 只做向量 Top-K，不检查 scope 和状态。
- 把历史 Episode 当成当前事实。
- 忽略旧 ADR 的 superseded 状态。
- 不核验记忆中的文件路径和函数是否仍存在。
