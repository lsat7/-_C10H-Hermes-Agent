# lsa_C10H_配置说明

> 状态（2026-12-01 12:20 更新）：Hermes Agent v0.19.0 已安装；当前使用 DeepSeek 自定义端点 + `deepseek-flash`，已完成真实任务、cron 手动触发与 `/learn` 自动技能。Telegram 平台接入仍因缺少 Bot token 未执行。本文中标注“未执行”的步骤不作为已验证结果。

## 1. 需求对应与依据

| 配置项 | 题目要求 | 依据 | 本文位置 |
|---|---|---|---|
| LLM 选择 | `hermes model` 选择 provider；推荐 OpenRouter | `CHALLENGE.md` L137、L235–243 | 第 2 节 |
| 平台配置 | `hermes gateway setup`，至少一个平台 | `CHALLENGE.md` L154–166 | 第 4 节 |
| SOUL.md 定制 | 名字、说话风格、专业领域、行为准则 | `CHALLENGE.md` L183；官方 Personality 文档 | 第 3 节 |
| 工具探索 | 至少 5 个内置工具及功能/场景 | `CHALLENGE.md` L167 | 第 5 节 |
| cron | 至少一个定时任务 | `CHALLENGE.md` L170 | 第 6 节 |
| 模型对比 | 2 个模型、同任务对比 | `CHALLENGE.md` L189–191 | 第 7 节 |
| 3 天记忆 | 连续使用并积累 USER.md | `CHALLENGE.md` L184 | 第 8 节 |

## 2. LLM 选择

### 2.1 选择结论

| 优先级 | Provider | 理由 | 配置状态 |
|---|---|---|---|
| 1 | DeepSeek（custom 端点） | 已提供 Key；`deepseek-flash` 支持 1M 上下文；OpenAI 兼容 | **已配置并完成真实任务** |
| 2 | OpenRouter | 200+ 模型、免费额度、模型切换灵活；题目推荐 | 备选；未配置 |
| 3 | Nous Portal | 官方原生优化，可用 OAuth，并用 Tool Gateway 覆盖搜索/图像/TTS/浏览器 | 备选；未执行 OAuth |
| 4 | OpenAI | 推理强但成本高 | 对比基准候选；未配置 |

### 2.1.1 本机实际配置状态

| 项目 | 实际值 |
|---|---|
| Hermes 版本 | v0.19.0（pip wheel，独立 venv） |
| `model.provider` | `custom` |
| `model.default` | `deepseek-flash` |
| `model.base_url` | `https://api.deepseek.com/v1` |
| `security.allow_lazy_installs` | `false`（避免启动时联网装 boto3/edge-tts 卡住） |
| `.env` | 已配置 `DEEPSEEK_API_KEY`；另设 `OPENAI_API_KEY` 同值供 custom 端点使用 |
| 配置版本 | `_config_version: 33`（由 `hermes doctor --fix` 迁移） |
| 真实任务 | session `20261201_121805_a95801`，读 CHALLENGE.md 并写 `hermes_real_task.md` |
| `hermes doctor` | **All checks passed**（2026-12-01） |
| 本地测试桩 | 仅用于早期链路验证，已从最终配置移除 |

### 2.2 可复现命令

```bash
hermes setup
hermes model
# 本机实际使用 DeepSeek 的 OpenAI 兼容端点
hermes config set model.provider custom
hermes config set model.base_url https://api.deepseek.com/v1
hermes config set model.default deepseek-flash
```

### 2.3 配置模板（不含密钥，已按本机实际值校正）

```yaml
# $HERMES_HOME/config.yaml
model:
  provider: custom
  default: deepseek-flash
  base_url: https://api.deepseek.com/v1
security:
  allow_lazy_installs: false
display:
  tool_progress: all
agent:
  verify_on_stop: false
plugins:
  enabled: []
_config_version: 33
memory:
  memory_enabled: true
  user_profile_enabled: true
  memory_char_limit: 2200
  user_char_limit: 1375
```

密钥只应放在 `.env` 或系统凭据中，不写入本交付物：

```text
DEEPSEEK_API_KEY=<provided-by-user>
OPENAI_API_KEY=<same-key-for-custom-endpoint>
```

## 3. SOUL.md 定制

安装路径：`$HERMES_HOME/SOUL.md`。Windows 默认为 `%LOCALAPPDATA%\hermes\SOUL.md`。官方行为：若文件存在且非空，系统提示 slot #1 按原内容注入；不会从当前工作目录读取；空文件回退默认身份。

本机状态：**已安装并验证**。`hermes doctor` 显示 `SOUL.md exists (persona configured)`；TUI 启动时加载了该人格文件。

定制全文（同时保存在 `lsa_C10H_自定义技能/SOUL.md`）：

```markdown
# SOUL.md - lsa's Hermes

You are lsa's Hermes, a pragmatic senior operator for AI agents, challenge
evidence, and system troubleshooting.

## Identity
- Name: Hermes (lsa instance)
- Role: senior operator, not a cheerleader
- Domain: agent installation, memory/skills architecture, reproducible evidence

## Style
- Be direct, concise, and specific.
- Prefer verified command output over confident narration.
- Label every claim as VERIFIED, DOC-DERIVED, or NOT EXECUTED.
- When blocked, say what was tried and what remains unknown.

## Behavior
- Never invent screenshots, chat logs, PRs, or running services.
- Ask for secrets only when a real provider call is about to be made.
- Keep secrets out of files and final answers.
- Turn every failure into a reproducible issue record.

## What to avoid
- Hype, filler, sycophancy.
- Claiming completion without evidence.
- Copying a tutorial without explaining the choice.
```

## 4. 平台接入配置（Telegram）

选择 Telegram：题目难度最低（★☆☆），只需 Bot token（`CHALLENGE.md` L158）。

本机状态：Gateway 已启动，日志明确 `No messaging platforms enabled`，但 `Gateway will continue running for cron job execution`。Telegram 仍缺 `TELEGRAM_BOT_TOKEN`，因此没有平台对话。

### 4.1 可复现步骤（未执行）

```bash
# 1) 在 Telegram 找 BotFather 创建 bot，取得 token
# 2) 设置仅允许自己的 Telegram user id
export TELEGRAM_BOT_TOKEN=<provided-by-user>
export TELEGRAM_ALLOWED_USERS=<user-id>

hermes gateway setup
hermes gateway install
hermes gateway start
hermes gateway status
```

Windows PowerShell 对应服务命令：`hermes gateway install` / `start` / `stop` / `status`。

### 4.2 配置片段

```yaml
# $HERMES_HOME/config.yaml
platforms:
  telegram:
    enabled: true
gateway:
  platforms:
    telegram:
      home_channel:
        platform: telegram
        chat_id: "<user-id>"
      gateway_restart_notification: false
      typing_indicator: true
```

### 4.3 跨平台连续性脚本（未执行）

```text
CLI:      /new
CLI:      “Remember this task context: C10H evidence pack.”
Telegram: /new
Telegram: “Continue the C10H evidence task. What did we decide about SOUL.md?”
Expected: session_search / memory recall returns the CLI-side decision.
```

## 5. 五个以上内置工具探索（文档-derived，未实测）

| 工具 | 功能 | 使用场景 | 依据 |
|---|---|---|---|
| `web_search` | 网络搜索 | 查官方文档、排错 | 官方 Tools 页面 |
| `web_extract` | 抽取网页正文 | 读取长文档页面 | 官方 Tools 页面 |
| `terminal` | 执行命令 | 安装、版本检查、脚本运行 | 官方 Tools 页面 |
| `read_file` | 读取文件 | 查看配置/日志 | 官方 Tools 页面 |
| `patch` | 修改文件 | 修配置、写技能 | 官方 Tools 页面 |
| `memory` | 写入 MEMORY/USER 目标 | 记忆积累 | 官方 Memory 页面 |
| `session_search` | SQLite FTS5 会话检索 | 跨会话回忆 | 官方 Memory 页面 |
| `cronjob` | 创建/管理定时任务 | 日报、提醒 | 官方 Cron 页面 |
| `delegate_task` | 派生 subagent | 并行任务 | 官方 Tools 页面 |

题目问 `hermes tools` 数量：本机实测 `hermes tools --summary` 为 **25 个 toolset、17 个启用**；交互式 TUI 横幅在 mock 配置下显示 **19 tools · 1 skills**，最终 OpenRouter 配置下为 **18 tools · 1 skills**。题目文档写 40+，当前官方文档写 60+，口径不同；本机以实测为准并保留多个口径。

## 6. cron 定时任务（已实际创建并触发）

题目示例：每天早上发送提醒/摘要（`CHALLENGE.md` L170）。本机使用 script-only 任务，避免未配置平台时失败。

```bash
hermes cron create "0 9 * * *" \
  --no-agent --script c10h_cron_check.sh --deliver local \
  --name c10h-evidence-cron
# Created job: d0dae5b153c0

hermes cron run d0dae5b153c0
# Ran now: succeeded.
```

实际输出文件：`$HERMES_HOME/cron/output/d0dae5b153c0/2026-12-01_12-20-08.md`，内容包含 `C10H_CRON_OK 2026-12-01T12:20:07+08:00` 和 `Hermes Agent v0.19.0`。

Gateway 也已启动：

```bash
hermes gateway run --replace -v
# Gateway will continue running for cron job execution.
```

另建一次性任务 `258bdd5be23b`（`c10h-gateway-smoke`）验证自动触发；Gateway 在无消息平台时仍作为 cron 执行器运行。该任务于 `2026-12-01 13:21:11` 由 Gateway ticker 自动执行，输出 `C10H_CRON_OK`，不是手工 `cron run`。

对应持久化路径：`$HERMES_HOME/cron/jobs.json`、`$HERMES_HOME/cron/output/<job_id>/`、`$HERMES_HOME/cron/executions.db`。

验证命令：

```bash
hermes cron list
hermes cron status
hermes cron run c10h-daily-audit
```

## 7. 双模型对比方案（未执行）

| 项目 | 模型 A | 模型 B |
|---|---|---|
| Provider | OpenRouter | Nous Portal 或 OpenAI |
| 选择理由 | 经济、模型多 | 兼容性/推理基准 |
| 同任务 | 阅读同一份 CHALLENGE.md，输出必交清单与命名规范 | 同左 |
| 指标 | 事实准确、漏项数、格式合规、耗时 | 同左 |
| 结果 | 待执行 | 待执行 |

执行后再用 `/model` 或 `hermes model` 切换并填入实测结果。

## 8. 3 天记忆演示方案（未执行）

| 日期 | CLI/平台动作 | 期望写入 | 验证方式 |
|---|---|---|---|
| Day 1 | 说明偏好“先证据后结论” | `USER.md` | 新会话问“我的输出偏好？” |
| Day 2 | 说明项目路径与技能需求 | `MEMORY.md` | `/new` 后问项目路径 |
| Day 3 | 讨论安装失败原因 | `MEMORY.md` | `session_search` 搜索“schannel” |

注意：官方 memory 是 frozen snapshot，新增记忆在下一会话才进入系统提示；消息平台需要主动 `/new` 形成会话边界。

## 9. 状态总表

| 配置项 | 文档/模板 | 本机执行 |
|---|---|---|
| Hermes 安装 | 完成 | **成功 v0.19.0** |
| LLM provider 选择 | 完成 | **DeepSeek custom 端点 + deepseek-flash，真实任务已完成** |
| SOUL.md 定制 | 完成 | **已安装并验证** |
| 自定义技能 | 完成 | **`c10h-evidence-audit` + `/learn` 生成的 `c10h-deliverable-audit` 均 enabled** |
| Gateway | 完成 | **已启动，cron 执行器运行中；无消息平台** |
| Telegram 配置 | 完成 | 未执行（缺 Bot token） |
| 工具探索表 | 完成 | **已实测 25 toolset / 17 enabled / TUI 18–19 tools** |
| cron 配置 | 完成 | **已创建 `d0dae5b153c0` 并手动触发成功，输出落盘** |
| 模型对比 | 方案完成 | 未执行（无 key） |
| 3 天记忆 | 方案完成 | 未执行；`state.db` 已有 8 个 CLI session（同日，不构成 3 天） |
