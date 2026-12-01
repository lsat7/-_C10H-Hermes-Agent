# lsa_C10H_拿来说明

## 1. 拿了什么（从 Hermes Agent 整体拿来）

| 拿来的模块 | 官方能力 | 我如何配置/准备使用 | 依据 |
|---|---|---|---|
| Agent Core | 模型无关：OpenRouter / Nous Portal / OpenAI / Kimi / MiniMax | 首选 OpenRouter，备选 Nous Portal | `CHALLENGE.md` L21、L235–243 |
| Memory | `MEMORY.md` + `USER.md` + SQLite/FTS5 `state.db` | 采用默认 limits 2200/1375；3 天观察方案见配置说明 | 官方 Memory 文档 |
| SOUL.md | 系统提示 slot #1 的人格文件 | 编写 `lsa's Hermes` 人格，放在 `%LOCALAPPDATA%\hermes\SOUL.md` | 官方 Personality 文档 |
| Skills | agentskills.io 兼容，`SKILL.md` + frontmatter | 手写一个 `c10h-evidence-audit` 技能 | 官方 Skills 文档 |
| Tools | web / terminal / file / memory / cronjob / delegate_task 等 | 记录 9 个工具的功能与使用场景 | 官方 Tools 文档 |
| Gateway | CLI + Telegram + Discord + Slack + … | 选 Telegram（★☆☆）作为目标平台 | `CHALLENGE.md` L154–166 |
| Cron | 自然语言定时任务，输出到文件/平台 | 设计 `c10h-daily-audit` 每日 09:00 | 官方 Cron 文档 |
| Subagent | `delegate_task` 并行派生 | 列入后续验证，不冒充已执行 | 官方 Tools 文档 |

## 2. 自己做了什么

| 自建内容 | 解决的问题 | 文件 |
|---|---|---|
| 需求矩阵 | 把开放式“完整完成”转成可核对清单与行号依据 | `lsa_C10H_安装记录.md` 第 1 节 |
| 定制人格 | 让 Agent 优先输出 VERIFIED / DOC-DERIVED / NOT EXECUTED | `lsa_C10H_自定义技能/SOUL.md` |
| 自定义技能 | 自动收集 Hermes 安装证据，避免排错后证据缺失 | `lsa_C10H_自定义技能/c10h-evidence-audit/` |
| 配置模板 | LLM、Telegram、cron、工具、模型对比、3 天记忆的可复现方案 | `lsa_C10H_配置说明.md` |
| 排错决策树 | 处理 Windows 支持差异、安全策略、git 代理、下载失败 | `lsa_C10H_安装记录.md` 第 4 节 |
| DeepSeek 接入 | 用 custom 端点绕过 0.19 对 `deepseek-flash` 的旧模型名归一化 | `lsa_C10H_安装记录.md` 第 3.5 节 |
| cron 实测 | 创建 script-only job 并手动触发，保留输出 | `lsa_C10H_安装记录.md` 第 3.6 节 |
| 自动技能 | 用 `/learn` 生成 `c10h-deliverable-audit`，验证自动创建链路 | `lsa_C10H_安装记录.md` 第 3.7 节 |
| 演示板 | 把真实命令与未执行脚本分区呈现 | `lsa_C10H_demo.png` |
| AAR | 复盘关键决策与后续改进 | `AAR.md` |

## 3. 在哪里做了个性化修改

1. **人格层**：SOUL.md 从默认身份改为“pragmatic senior operator”，强制证据标签与不伪造原则。
2. **技能层**：新增 `c10h-evidence-audit`，包含 `SKILL.md`、`references/`、`templates/`、`scripts/`，符合官方目录与 frontmatter 规范。
3. **流程层**：把题目分散在 L1–L4 的交付要求合并为安装记录、配置说明、demo、AI 日志、拿来说明五类证据。
4. **命名层**：所有身份字段统一为 `lsa`，文件名统一 `lsa_C10H_*`。
5. **验证层**：所有未执行项标记为 `NOT EXECUTED`，不以官方文档内容冒充本机实测。

## 4. 对架构的理解

```text
用户入口(CLI/Gateway)
        ↓
Hermes Core
  ├─ LLM Provider：可切换模型
  ├─ SOUL.md：人格/身份（slot #1）
  ├─ Memory：MEMORY.md + USER.md + state.db(FTS5)
  ├─ Skills：SKILL.md，agentskills.io 兼容
  ├─ Tools：web/terminal/file/memory/cronjob/delegate_task
  └─ Cron + Subagent：定时与并行
```

拿来主义的关键不是复制命令，而是理解每层可替换点：模型可换、平台可换、人格可换、技能可加、记忆可外部扩展。这也正是 C10H 的“系统驾驭能力”目标（`CHALLENGE.md` L395）。

## 5. 边界与未达标项

- 已成功安装 Hermes Agent v0.19.0，并完成 CLI 启动、会话持久化、工具枚举、cron 触发与技能加载验证。
- 已用 DeepSeek `deepseek-flash` 完成一次真实任务：读取 CHALLENGE.md 并写出摘要文件；session `20261201_121805_a95801`。
- 已用 `/learn` 自动生成 `c10h-deliverable-audit`，并创建 cron job `d0dae5b153c0` 后手动触发成功。
- Telegram 平台接入未完成：缺少 `TELEGRAM_BOT_TOKEN`，因此没有平台对话截图。
- 没有向 agentskills.io 发布技能，也没有提交 PR，Bonus 不申报。
- 当前交付物体现的是“安装、真实模型任务、cron、自动技能已验证；平台与 3 天记忆未完成”，不是“完整生产可用”。

## 6. 与评分维度的对应

| 维度 | 拿来说明中的对应 |
|---|---|
| 驾驭程度 | 能定位安装失败点，理解模块边界 |
| 集成质量 | 提供 Windows/WSL2 双路径与配置模板 |
| 产物完整性 | 六类必交 + AAR 齐全 |
| AI 使用质量 | AI 日志逐轮记录 |
| 复盘质量 | AAR 含失败、改进与下一步 |
