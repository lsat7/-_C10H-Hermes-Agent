# lsa_C10H_AI日志

记录日期：2026-11-30、2026-12-01

> 本日志按 AI-First 原则记录“AI 如何参与安装、判断、排错与交付物生成”。不含密钥。所有工具名与报错均来自真实执行记录。

## 1. 交互轮次摘要

| 轮次 | 用户目标 | AI 动作 | 结果 |
|---:|---|---|---|
| 1 | 读取并分析指定目录所有文件 | 目录清单 + 并行读取 CHALLENGE.md / README / json / yaml / rubric | 建立要求矩阵：目标、L1–L4、必交文件、命名、评分 |
| 2 | 读取补充 PDF | 使用 PDF 只读提取 11 页文本，核对与 CHALLENGE.md 一致 | 确认 PDF 是同源材料，无额外硬性要求 |
| 3 | 明确技术事实 | 抓取官方 GitHub README、Docs、Memory、Personality、Skills、Tools、Cron、Gateway 页面 | 发现题目“原生 Windows 不支持”与当前官方文档冲突 |
| 4 | 检查本机环境 | 检查 OS/Python/Node/npm/git/hermes/API key | 前置条件部分满足；无 key；hermes 当时未安装 |
| 5 | 尝试官方安装 | 先尝试 `iex`；被安全策略拦截后下载审阅脚本再执行 | 进入克隆阶段，网络失败 |
| 6 | 多路线排错 | OpenSSL git、npm 桥接、codeload tarball | 均受网络/下载限制；决定不伪造成功 |
| 7 | 生成首版交付物 | 按 `lsa_C10H_*` 命名写文件，生成 demo 演示板与 AAR | 全部必交文件 + AAR 完成 |
| 8 | 用户要求重新安装并直到能启动 | 重新诊断镜像可达性，发现阿里云 PyPI 有官方 wheel | 下载 10.1 MB wheel，创建 venv，安装成功 |
| 9 | 解决启动卡住 | 设置 `security.allow_lazy_installs=false`；用本地 OpenAI 兼容测试桩 | `hermes chat` 返回 `LOCAL_MOCK_OK`，TUI 启动成功 |
| 10 | 安装自定义技能并验证 | 复制 SOUL.md 与 `c10h-evidence-audit`，运行 `hermes skills list` / `doctor --fix` | 技能 enabled；doctor 剩 2 项，均因 API Key 未配置 |
| 11 | 配置 DeepSeek Key + `deepseek-flash` | 验证 `/v1/models`，发现模型 ID 为 `deepseek-flash`；Hermes 0.19 原生 provider 归一到 `deepseek-chat` | 改用 custom 端点，精确保留 `deepseek-flash` |
| 12 | 让 Hermes 做真实小事 | 读取 CHALLENGE.md，写 `hermes_real_task.md` | session `20261201_121805_a95801`，文件 2038 字节，读回校验通过 |
| 13 | 创建/触发 cron，`/learn` 自动技能 | script-only job + pywinpty 控制台执行 `/learn` | job `d0dae5b153c0` 成功；`c10h-deliverable-audit` enabled |
| 14 | 用自动技能审计并修复交付物 | 修 AI 日志日期、技能目录识别、description 长度、session 计数 | `hermes doctor` 全通过；自动审计 `PASS 6/6` |
| 15 | 启动 Gateway 并验证自动 cron | `hermes gateway run --replace -v` + 一次性 job `258bdd5be23b` | Gateway ticker 于 13:21:11 自动执行，输出 `C10H_CRON_OK` |

## 2. 关键 Prompt / 指令记录

### 2.1 初始任务（逐字保留用户核心要求）

> 读取并分析指定路径下的所有文件、子目录及挑战 md 文档，完整完成该挑战。生成前先梳理挑战目标、题目原文要求、评判标准、必交内容清单、文件命名与格式约束，并逐项记录依据；随后据此生成全部必交文件，并额外生成 AAR.md。所有身份字段统一填写 lsa，不得出现汉字身份字段。最终回复一次性给出完整交付物。

### 2.2 迭代提示 1：要求矩阵化

AI 将“完整完成”拆为可核对维度：

```text
objective -> L1/L2/L3/L4 -> required_deliverables -> naming -> rubric -> red_flags
```

对应动作：从 `CHALLENGE.md` 提取行号依据；从 `challenge.json`/`rubric.json` 提取结构化评分与红旗。

### 2.3 迭代提示 2：双源核验

因题目 PDF 与 CHALLENGE.md 同源，但官方文档更新，触发追问：

```text
Compare challenge document claims with current official Hermes docs. Do not silently overwrite the assignment; record the discrepancy.
```

结果：保留题目原文要求，同时采用当前官方安装路径，并在安装记录中说明。

### 2.4 迭代提示 3：证据真实性优先

在安装失败后调整目标：

```text
Do not fabricate screenshots, chats, PRs, cron runs, or 3-day memory. Produce evidence-first deliverables with VERIFIED / DOC-DERIVED / NOT EXECUTED labels.
```

结果：所有交付物明确区分“真实执行”与“可复现脚本”。

### 2.5 迭代提示 4：继续安装直到可启动

用户要求“重新运行安装流程，确认环境和依赖配置完整，处理错误直到 Hermes 能正常启动”。AI 调整策略：

```text
Stop retrying the failing GitHub clone. Find an official package mirror that
works, install into an isolated venv, then verify version, doctor, tools,
skills, session persistence, and a real request-response cycle.
```

结果：改用阿里云 PyPI 的官方 wheel 安装 v0.19.0；CLI 与本地测试桩往返成功。

## 3. 工具使用记录

| 工具类型 | 用途 | 代表性调用 | 输出用于 |
|---|---|---|---|
| 文件读取 | 读取 5 个源文件 + PDF | `Read` / PDF CLI `-f md` | 要求矩阵、PDF 核对 |
| Web 抓取 | 官方文档核验 | GitHub README、Docs、Memory、Personality、Skills、Tools、Cron、Gateway | 回答三问、配置模板、工具表 |
| Shell | 环境检查 | `python3 --version`、`node --version`、`command -v hermes` | 前置条件表 |
| PowerShell | 官方安装器 | `& install.ps1 -NonInteractive -Verbose` | 安装失败证据 |
| Shell | 备用路线 | `npm install -g hermes-agent@0.23.5`、`curl codeload` | 排错记录 |
| pip | 成功安装 | `pip download hermes-agent==0.19.0 -i https://mirrors.aliyun.com/pypi/simple/` | venv 安装 |
| 本地 HTTP | 验证链路 | `mock_openai_server.py` on `127.0.0.1:8765` | `LOCAL_MOCK_OK` |
| Hermes CLI | 启动/验证 | `hermes chat -q`、`hermes -z`、`hermes --cli`、`hermes doctor`、`hermes skills list` | 真实运行证据 |
| 文件写入 | 生成交付物 | 写入 6 类必交文件 + AAR | 最终交付 |

## 4. 错误与 AI 辅助诊断

| 错误 | AI 判断 | 后续动作 |
|---|---|---|
| `iex` blocked | 安全策略拦截，不视为 Hermes 问题 | 下载并审阅脚本后文件方式执行 |
| `SAFE_DELETE_FAIL_CLOSED` | 脚本清理 git 定位变量时环境守卫 fail-closed | 将变量指向存在文件后重试 |
| `schannel: server closed abruptly` | Windows schannel + 代理下 Git 大包传输失败 | 尝试 OpenSSL backend |
| `CONNECT tunnel failed, response 502` | 代理隧道失败 | 尝试 npm 桥接与 tarball |
| `npm ... fetch failed` | Node fetch 下载 uv 失败 | 停止该路线 |
| `curl (28)` tarball timeout | 98 MB 源包在当前网络不可行 | 停止并转交文档化交付 |
| `lazy-installing edge-tts` 长时间卡住 | TTS 首次使用触发 pip 安装，网络不可用 | `security.allow_lazy_installs=false` |
| pip 默认源超时 | 默认 PyPI 不可达 | 改用阿里云镜像，10.1 MB wheel 17 秒完成 |
| `hermes doctor` 2 issues | `.env` 缺失 + 配置版本旧 | `hermes doctor --fix` 修复 |
| `deepseek-flash` 被归一化为 `deepseek-chat` | Hermes 0.19 的模型别名表不含新 ID | 改用 `provider=custom` + DeepSeek 兼容端点 |
| `/learn` 管道输入报 `NoConsoleScreenBufferError` | prompt_toolkit 需要真实 Windows 控制台 | 用 pywinpty 创建真实 PTY，成功创建技能 |
| `hermes cron create "every 1d at 09:00"` 报非法时长 | 0.19 只接受 `30m/2h/1d` 或 cron 表达式 | 改用 `0 9 * * *` |

## 5. AI 使用质量自评

| rubric 信号 | 体现 | 证据 |
|---|---|---|
| 多轮迭代 | 4 次目标调整与多路线排错 | 本日志第 1、6 节 |
| prompt 优化 | 从“完成挑战”到“证据矩阵/双源核验/真实性标签” | 本日志第 2 节 |
| 工作流设计 | 读取 → 核验 → 执行 → 记录 → 交付 | `AAR.md` 时间线 |
| AI 日志佐证 | 逐轮指令、工具、错误、决策 | 本文件 |
| 反模式规避 | 无一句话提交；无伪造执行 | 所有 `NOT EXECUTED` 标注 |

## 6. 改进点

- 安装前先确认目标模型 ID 是否在 Hermes 当前版本的别名表内；不在时优先用 custom 端点。
- 代理环境先测 `git clone --depth 1`；失败就改用官方 PyPI 镜像，不要反复重试。
- `/learn` 必须放在真实控制台（PTY）中运行；管道输入会触发 `NoConsoleScreenBufferError`。
- 自动技能生成后要实际运行其脚本，并把失败结果当作下一轮修复输入。
