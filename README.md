# Project Memory OS

**面向 AI 辅助软件开发的可复用项目记忆模板。**

Project Memory OS 将项目中的开发经历转化为结构化、可检索、可验证、可持续更新的外部记忆。它以 Markdown 和 Git 为基础，不依赖特定 AI Coding 产品，也不要求一开始就部署向量数据库或知识图谱。

> 核心原则：记忆不是聊天记录的堆积，而是带有上下文、范围、证据和生命周期的项目知识。

## 1. 解决什么问题

- 新会话开始时，AI 不知道项目当前状态。
- AI 忘记已经做过的技术决策，反复提出相同方案。
- 一次性的经验被错误泛化为全局规则。
- Bug 排查过程和失败尝试无法复用。
- 文档与真实代码逐渐偏离。
- 项目知识散落在聊天记录、Issue、代码和个人笔记中。

Project Memory OS 用统一的文档结构和读写协议解决这些问题。

## 2. 五类记忆

| 类型 | 作用 | 主要载体 |
|---|---|---|
| Working | 当前任务、状态、阻塞和下一步 | `CURRENT_STATE.md` |
| Episodic | 一次开发经历、实验、Bug、修复及结果 | `episodes/` |
| Semantic | 经验证的稳定知识、约束和事实 | `knowledge/`、`modules/` |
| Decision | 方案选择、权衡、原因及影响 | `decisions/` |
| Procedural | 如何开发、测试、发布和协作 | `CONVENTIONS.md`、`procedures/` |

这五类是逻辑分类，不代表必须使用五个数据库。初始版本全部使用 Markdown 文件。

## 3. 快速开始

### 方式 A：将模板复制到现有项目

1. 将本仓库内容复制到你的项目根目录。
2. 根据实际技术栈填写 `docs/memory/PROJECT.md`。
3. 更新 `docs/memory/ARCHITECTURE.md` 和 `docs/memory/CURRENT_STATE.md`。
4. 检查并修改 `AGENTS.md` 中与你团队工作流不符的规则。
5. 提交初始文档：

```bash
git add AGENTS.md docs/memory
git commit -m "docs: initialize Project Memory OS"
```

### 方式 B：作为新项目起点

将模板复制到新项目目录，再初始化 Git：

```bash
git init
git add .
git commit -m "chore: initialize project with memory system"
```

## 4. AI 每次如何使用

在新会话或开始新任务时，告诉 AI：

```text
请遵循仓库根目录的 AGENTS.md。
先读取 docs/memory/INDEX.md、PROJECT.md 和 CURRENT_STATE.md，
再根据当前任务检索相关模块、知识、决策和历史事件。
不要无差别读取全部历史记忆。
```

完成一项有实质意义的任务后，要求 AI：

```text
请按 Project Memory OS 协议完成本次记忆更新：
判断是否需要新增 Episode、ADR 或 Knowledge；
更新受影响的模块文档和 CURRENT_STATE.md；
检查 INDEX.md 是否需要更新；
说明更新了哪些记忆、依据是什么，以及哪些内容仍未验证。
```

## 5. 目录结构

```text
project/
├── AGENTS.md
├── CLAUDE.md
├── .cursor/
│   └── rules/
│       └── project-memory.mdc
├── docs/
│   └── memory/
│       ├── INDEX.md
│       ├── SYSTEM.md
│       ├── PROJECT.md
│       ├── ARCHITECTURE.md
│       ├── CURRENT_STATE.md
│       ├── KNOWLEDGE.md
│       ├── CONVENTIONS.md
│       ├── GLOSSARY.md
│       ├── METADATA-SCHEMA.md
│       ├── RETRIEVAL.md
│       ├── CONSOLIDATION.md
│       ├── QUALITY-CHECKLIST.md
│       ├── decisions/
│       ├── episodes/
│       ├── knowledge/
│       ├── modules/
│       ├── procedures/
│       ├── tasks/
│       └── archive/
└── scripts/
    ├── new_memory.py
    └── validate_memory.py
```

## 6. 重要工作原则

1. **先检索，再行动**：先恢复与任务有关的上下文。
2. **事件与知识分离**：经历不自动等于事实或规则。
3. **证据优先**：记忆要标明来自代码、测试、用户确认还是推断。
4. **范围明确**：技术结论要注明适用模块、环境和版本。
5. **历史不覆盖**：重要决策变化时新增 ADR，保留旧决策。
6. **状态反映现实**：`CURRENT_STATE.md` 描述现在，不是历史愿望。
7. **最小必要记忆**：不保存无关聊天、秘密、凭据或不必要的个人信息。
8. **人类掌控重大决策**：AI 不得擅自将推测升级为已接受的架构决策。

## 7. 可选工具

无需额外依赖即可使用。可运行基础检查：

```bash
python scripts/validate_memory.py
```

创建一条事件或 ADR：

```bash
python scripts/new_memory.py episode "JWT refresh token debugging" --module auth
python scripts/new_memory.py adr "Adopt PostgreSQL for transactional data"
```

## 8. 适用边界

- 文档记忆不能替代代码、测试、数据库 schema 或运行时事实。
- `CURRENT_STATE.md` 可能过时，执行前仍需核验代码和测试。
- AI 生成的记忆必须经过证据检查，尤其是安全、数据迁移和架构决策。
- 对大型项目，可在稳定使用后再增加全文检索、Embedding 或图关系索引。

## 9. 建议的维护节奏

- **每次重要任务结束**：记录 Episode，更新当前状态。
- **做出重要技术选择时**：新增 ADR。
- **出现可复用、已验证结论时**：新增 Knowledge 或更新模块文档。
- **每周或每个里程碑**：检查过时知识、冲突、重复事件和索引。
