# C10H — 安装并驾驭 Hermes Agent

> 原仓库标题：`-_C10H-Hermes-Agent`。本仓库是 C10H 挑战的交付物与证据归档，**不是 Hermes Agent 源码仓库**，也不分发 Hermes 本体。

本仓库记录在 Windows 上安装、配置、启动和验证 Hermes Agent 的过程，包含安装记录、真实模型会话证据、cron 与 Gateway 验证、两个自定义技能、AI 使用日志、AAR 和演示图。目标不是做一个“能跑就行”的安装脚本，而是留下可复核的失败记录、决策依据和剩余问题。

![C10H demo](lsa_C10H_demo.png)

## 项目简介

C10H 要求安装并驾驭 Hermes Agent，按 Level 1–4 逐步完成安装、平台接入、技能与记忆、个性化定制。本仓库提交的是这条路径的实际交付物：

- 在 Windows + Python 3.13 环境中安装 Hermes Agent `v0.19.0`；
- 使用 DeepSeek `deepseek-flash` 完成一次真实 CLI 任务；
- 创建并触发 cron 任务，启动无消息平台的 Gateway 作为 cron 执行器；
- 手动编写 `c10h-evidence-audit`，并用 `/learn` 自动生成 `c10h-deliverable-audit`；
- 保留安装失败、网络绕过、配置修复和验证结果的证据。

当前**未完成**的部分也写在仓库里，没有用本地测试桩或渲染图冒充真实模型/平台结果。

## 核心功能

| 能力 | 当前实现 |
|---|---|
| Hermes 安装 | 官方 PyPI wheel `hermes-agent==0.19.0`，独立 venv，Python 3.13.14 |
| 真实模型调用 | DeepSeek `deepseek-flash`，custom OpenAI 兼容端点 `https://api.deepseek.com/v1` |
| CLI 验证 | `hermes --version`、`hermes doctor`、`hermes chat`、`hermes sessions list` |
| 自定义技能 | `c10h-evidence-audit`（手动编写）、`c10h-deliverable-audit`（`/learn` 自动生成） |
| cron | `c10h-evidence-cron` 手动触发成功；一次性任务由 Gateway ticker 自动触发 |
| Gateway | `hermes gateway run --replace -v` 启动；无消息平台，仅作为 cron 执行器 |
| 人格定制 | `SOUL.md` 已安装到 `HERMES_HOME`，`hermes doctor` 显示 persona configured |
| 证据归档 | 安装记录、配置说明、AI 日志、AAR、DeepSeek 会话、cron 输出、Gateway 日志 |

## 适用场景

- 复核 C10H 交付物是否齐全、命名是否合规、证据是否能对上。
- 在 Windows 上复现 Hermes Agent 的安装与 DeepSeek 接入。
- 参考 Hermes `v0.19.0` 对 `deepseek-flash` 的模型名归一化问题，以及 custom 端点的绕过方式。
- 作为 `c10h-deliverable-audit` 技能的使用样例：对交付目录做只读审计。
- 参考“失败也保留证据”的排错记录，而不是只看成功截图。

**不适用**：把本仓库当作 Hermes 官方发行版、生产部署模板，或完整的 Telegram/多平台接入示例。

## 环境要求

- Windows 10/11；Git Bash 或 PowerShell。
- Python `>=3.11,<3.14`；本仓库实测 `3.13.14`。
- Node.js（Hermes 的部分工具需要）；本仓库实测 `v22.23.4`。
- Git。
- 一个可用的 DeepSeek API Key（仅本地 `.env` 使用，不提交）。
- 可选：Telegram Bot token（当前未配置，因此没有平台对话）。

## 安装与运行

### 1. 安装 Hermes Agent

本仓库实测使用 PyPI wheel；没有使用当前官方 installer，因为本机 GitHub 克隆持续失败（`schannel` / `502`）。完整失败记录见 [`lsa_C10H_安装记录.md`](lsa_C10H_安装记录.md)。

```powershell
$HermesHome = "$env:LOCALAPPDATA\hermes"
python -m venv "$HermesHome\venv"
& "$HermesHome\venv\Scripts\python.exe" -m pip install --upgrade pip
& "$HermesHome\venv\Scripts\python.exe" -m pip install `
  "hermes-agent==0.19.0" `
  -i https://mirrors.aliyun.com/pypi/simple/
```

将 `Scripts` 加入当前会话 PATH：

```powershell
$env:Path = "$HermesHome\venv\Scripts;" + $env:Path
hermes --version
```

预期输出包含：

```text
Hermes Agent v0.19.0
Install method: pip
Python: 3.13.14
```

### 2. 配置 DeepSeek

Hermes `v0.19.0` 的原生 `deepseek` provider 会把 `deepseek-flash` 归一化为 `deepseek-chat`；本仓库改用 custom 端点，保留模型原名。

```powershell
hermes config set model.provider custom
hermes config set model.base_url https://api.deepseek.com/v1
hermes config set model.default deepseek-flash
hermes config set security.allow_lazy_installs false
```

在 `%LOCALAPPDATA%\hermes\.env` 中配置（不要把真实值提交到仓库）：

```text
DEEPSEEK_API_KEY=<your-key>
OPENAI_API_KEY=<same-key-for-custom-endpoint>
```

custom 端点通过 OpenAI 兼容客户端调用，因此需要 `OPENAI_API_KEY` 同值；`DEEPSEEK_API_KEY` 保留给 Hermes 的 DeepSeek 识别与状态展示。

### 3. 安装 SOUL.md 与技能

```powershell
$HermesHome = "$env:LOCALAPPDATA\hermes"
New-Item -ItemType Directory -Force "$HermesHome\skills\productivity"
Copy-Item -Recurse ".\lsa_C10H_自定义技能\c10h-evidence-audit" "$HermesHome\skills\productivity\"
Copy-Item -Recurse ".\lsa_C10H_自定义技能\c10h-deliverable-audit" "$HermesHome\skills\productivity\"
Copy-Item ".\lsa_C10H_自定义技能\SOUL.md" "$HermesHome\SOUL.md"
hermes skills list
```

预期看到两个技能均为 `enabled`。

### 4. 启动与检查

```powershell
hermes doctor
hermes sessions list
hermes cron list
```

`hermes doctor` 在本仓库实测输出 `All checks passed!`。如需 cron 自动触发，再启动 Gateway：

```powershell
hermes gateway run --replace -v
```

本机 Gateway 日志明确写有 `No messaging platforms enabled` 和 `Gateway will continue running for cron job execution`；它当前只作为 cron 执行器，不连接 Telegram。

## 基本用法示例

### 审计当前交付目录

```powershell
python ".\lsa_C10H_自定义技能\c10h-deliverable-audit\scripts\check_c10h.py" .
```

实测输出：

```text
PASS 6/6 + naming + AI log
```

该脚本只读，不会重命名或创建文件；它检查六类必交文件、`lsa_C10H_*` 命名和 AI 日志日期标记。

### 让 Hermes 做一件真实小事

```powershell
hermes chat -q "Read README.md and summarize the project structure." `
  --cli -Q -t file
```

本仓库保留的真实任务 session 为 `20261201_121805_a95801`：Hermes 读取 `CHALLENGE.md` 并生成 [`hermes_real_task.md`](hermes_real_task.md)。

### 查看技能与会话

```powershell
hermes skills list
hermes sessions list
```

### 查看 cron 状态

```powershell
hermes cron list
hermes cron status
```

`c10h-evidence-cron` 是每日 job；`258bdd5be23b` 是一次性 Gateway smoke job，已在 `2026-12-01 13:21:11` 自动执行，输出见 [`evidence/cron_gateway_auto_2026-12-01_13-21-11.md`](evidence/cron_gateway_auto_2026-12-01_13-21-11.md)。

## 配置说明

`%LOCALAPPDATA%\hermes\config.yaml` 的实际关键配置：

```yaml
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
```

配置要点：

- `security.allow_lazy_installs: false`：避免启动时因 boto3/edge-tts 的懒安装卡住；代价是相关可选工具需要手动安装。
- `SOUL.md` 只从 `HERMES_HOME` 读取，不读取当前工作目录；本仓库的副本在 `lsa_C10H_自定义技能/SOUL.md`。
- 密钥只放在 `.env` 或系统凭据中；仓库内不包含任何 API Key。
- Telegram 需要 `TELEGRAM_BOT_TOKEN` 与 `TELEGRAM_ALLOWED_USERS`；当前未配置，因此没有平台对话或平台截图。

## 项目结构

```text
.
├── README.md
├── AAR.md
├── hermes_real_task.md
├── lsa_C10H_安装记录.md
├── lsa_C10H_demo.png
├── lsa_C10H_配置说明.md
├── lsa_C10H_AI日志.md
├── lsa_C10H_拿来说明.md
├── evidence/
│   ├── cron_gateway_auto_2026-12-01_13-21-11.md
│   ├── cron_jobs.json
│   ├── cron_output_2026-12-01_12-20-08.md
│   ├── deepseek_session_20261201_121805_a95801.md
│   ├── gateway_cron_evidence.md
│   └── learn_auto_skill_evidence.md
└── lsa_C10H_自定义技能/
    ├── README.md
    ├── SOUL.md
    ├── c10h-evidence-audit/
    │   ├── SKILL.md
    │   ├── references/evidence_checklist.md
    │   ├── scripts/check_hermes.sh
    │   └── templates/evidence_manifest.md
    └── c10h-deliverable-audit/
        ├── SKILL.md
        └── scripts/check_c10h.py
```

| 路径 | 用途 |
|---|---|
| `AAR.md` | After Action Review：预期/实际、关键决策、问题、改进 |
| `lsa_C10H_安装记录.md` | 安装全过程、真实报错、Level 1 三问、完成级别 |
| `lsa_C10H_配置说明.md` | LLM、DeepSeek、Telegram、SOUL、工具、cron、模型对比方案 |
| `lsa_C10H_AI日志.md` | 逐轮 AI 使用、prompt 迭代、错误诊断记录 |
| `lsa_C10H_拿来说明.md` | 从 Hermes 拿来什么、自己做了什么、架构理解 |
| `lsa_C10H_demo.png` | 真实命令输出的终端转录渲染图，非实时 GUI 录屏 |
| `hermes_real_task.md` | Hermes 真实 DeepSeek 任务生成的文件 |
| `evidence/` | cron、Gateway、DeepSeek 会话、自动技能的可复核证据 |
| `lsa_C10H_自定义技能/` | SOUL.md 与两个可安装的 Hermes 技能 |

## 当前状态与已知限制

| 项目 | 状态 |
|---|---|
| Hermes 安装 | ✅ v0.19.0，独立 venv |
| 真实模型 | ✅ DeepSeek `deepseek-flash`，session `20261201_121805_a95801` |
| `hermes doctor` | ✅ All checks passed |
| 技能 | ✅ 两个 local 技能均 enabled |
| cron | ✅ 手动触发 + Gateway 自动触发均有输出 |
| Gateway | ✅ 本次实测运行中（PID 12648，可能随重启变化）；无消息平台 |
| Telegram | ❌ 缺 `TELEGRAM_BOT_TOKEN`，未接入 |
| 3 天记忆 / 双模型 | ❌ 未执行 |
| Level 4 | ❌ 未开始 |
| demo | ⚠️ 终端转录渲染图，不是实时截图 |

**重要说明**：本仓库的 demo 图来自真实命令输出，但不是实时 GUI 录屏；实时可见控制台启动被当前执行策略拦截，未冒充 live 截图。Telegram 未接入，也没有伪造平台对话。

## 贡献方式

1. 提交 Issue 说明要修正的文档、命令或证据不一致之处。
2. PR 只改必要内容；不要提交 `.env`、API Key、token 或任何凭据。
3. 修改命令或配置后，同步更新对应文档与 `evidence/`，并运行：
   ```powershell
   python ".\lsa_C10H_自定义技能\c10h-deliverable-audit\scripts\check_c10h.py" .
   ```
4. 保持 `README.md`、安装记录、AAR 的“已完成/未完成”口径一致；不要把未执行项写成已验证。

## 许可证

本仓库当前**未包含 LICENSE 文件**，因此没有单独声明本仓库交付物的许可证。Hermes Agent 上游为 MIT 协议；如需对外分发本仓库内容，请由仓库所有者补充明确的 LICENSE，并同时保留上游项目的版权与许可声明。
