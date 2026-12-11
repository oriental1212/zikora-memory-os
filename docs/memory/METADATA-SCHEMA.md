# Memory Metadata Schema

记忆条目建议使用 YAML Front Matter。字段可按类型扩展，但核心字段应保持一致。

## 通用字段

```yaml
---
id: EP-20261203-001
title: Short descriptive title
type: episode
status: resolved
created_at: 2026-12-03
updated_at: 2026-12-03
scope:
  modules:
    - authentication
  environments:
    - staging
confidence: verified
importance: medium
sources:
  - path: src/auth/token_service.py
    ref: "refresh_token()"
related:
  episodes: []
  decisions: []
  knowledge: []
  modules: []
tags:
  - auth
---
```

## 字段约定

| 字段 | 含义 | 建议值 |
|---|---|---|
| `id` | 稳定唯一标识 | `EP-YYYYMMDD-NNN`、`ADR-NNN`、`KNOW-NNN` |
| `type` | 记忆类型 | episode / decision / knowledge / module / procedure |
| `status` | 生命周期状态 | 见下方各类型约定 |
| `scope` | 适用范围 | 模块、环境、版本、租户、平台 |
| `confidence` | 证据可信度 | verified / user_confirmed / inferred / hypothesis |
| `importance` | 对未来工作的影响 | low / medium / high / critical |
| `sources` | 来源证据 | 文件路径、函数、测试、PR、Issue、用户确认 |
| `related` | 关联记忆 | 其他记忆 ID |
| `valid_from` | 开始生效时间 | 日期或版本 |
| `valid_until` | 结束生效时间 | 日期或 null |
| `supersedes` | 本条替代哪些旧条目 | ID 列表 |
| `superseded_by` | 被哪条新条目替代 | ID |

## 状态建议

- Episode：`open`、`resolved`、`blocked`、`abandoned`。
- ADR：`proposed`、`accepted`、`rejected`、`deprecated`、`superseded`。
- Knowledge：`active`、`needs_review`、`deprecated`、`superseded`。
- Module：`active`、`in_development`、`deprecated`。

## 置信度说明

- `verified`：通过代码、测试、运行结果或权威资料核验。
- `user_confirmed`：用户明确确认，但未必有自动化验证。
- `inferred`：根据多条证据推断，仍可能变化。
- `hypothesis`：待验证的假设，不得当成事实使用。

## 重要提醒

元数据用于辅助检索和审计，不是形式主义。若某字段无法确定，写 `unknown` 或省略并说明，不要猜测。
