# 5 分钟接入指南

1. 将本模板复制到项目根目录。
2. 阅读 `AGENTS.md`，确认 AI Coding 工具会加载它。
3. 填写 `docs/memory/PROJECT.md`：项目目标、技术栈、范围和关键约束。
4. 填写 `docs/memory/ARCHITECTURE.md`：真实模块、依赖和数据流。
5. 填写 `docs/memory/CURRENT_STATE.md`：当前阶段、完成项、阻塞和下一步。
6. 在 `docs/memory/modules/` 为正在开发的核心模块复制 `MODULE-TEMPLATE.md`。
7. 运行 `python scripts/validate_memory.py`。
8. 提交文档，并在下一次 AI Coding 会话中要求遵循 `AGENTS.md`。

## 首次会话提示词

请先读取并遵循仓库根目录的 AGENTS.md。初始化 Project Memory OS：
检查当前代码结构、配置和测试，帮助我填写 PROJECT.md、ARCHITECTURE.md、CURRENT_STATE.md；
只记录能从代码或我提供的信息中确认的事实；
不确定的内容标记为 unknown 或 hypothesis；
不要臆造技术栈、功能状态或测试结果；
完成后列出需要我确认的事项。
