# C10H 任务摘要

## 1. 挑战目标

安装并驾驭 Hermes Agent（Nous Research 开源自我进化 Agent 平台），跑通并用好它——理解其记忆、技能、工具、多平台网关架构，再用它加速自己的 C8/C9/C10 进度。

## 2. 必须提交的文件（命名规范 `lsa_C10H_内容描述.扩展名`）

| 文件 | 说明 |
|------|------|
| `lsa_C10H_安装记录.md` | 安装过程截图 + 遇到的问题 + 解决方法 |
| `lsa_C10H_demo.mp4`（或截图） | CLI 对话 + 平台接入 + 技能演示 |
| `lsa_C10H_配置说明.md` | LLM 选择、平台配置、SOUL.md 定制 |
| `lsa_C10H_自定义技能/` | 自定义创建的技能（如有） |
| `lsa_C10H_AI日志.md` | 安装与配置过程中的 AI 使用记录；**无此项无法评审** |
| `lsa_C10H_拿来说明.md` | 从 Hermes Agent 拿了什么、自己做了什么 |

## 3. 四级任务要求（一行版）

- **L1 Bronze 安装与首次对话**：装好 Hermes Agent，完成 `hermes setup` / `hermes model` 配置，在 CLI 里聊一段有实质内容的对话，记录过程与三个问题（记忆存哪、SOUL.md 作用、`hermes tools` 工具数量）。
- **L2 Silver 多平台接入 + 工具探索**：用 `hermes gateway setup` 接入至少一个消息平台，探索 ≥5 个内置工具，触发一次自动技能创建，设置至少一个 cron 定时任务，体验跨平台对话连续性。
- **L3 Gold 个性化定制 + 记忆深用**：定制 SOUL.md 人格，连续使用 ≥3 天积累 USER.md 记忆，手动编写 ≥1 个符合 agentskills.io 标准的自定义技能，配置并对比 ≥2 个 LLM 模型，探索 subagent 与 `/insights`。
- **L4 Platinum 深度集成 + 系统贡献**：四选一——A) C8/C9 项目集成（≥3 个项目技能 + 项目 cron）；B) MCP 集成扩展（接外部数据源 + 自定义 tool + 可复现文档）；C) 开源贡献（≥1 个 PR 或发布技能到 agentskills.io）；D) 部署架构探索（Docker/云端 + 持久化验证 + 部署指南）。
