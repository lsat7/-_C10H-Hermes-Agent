---
owner: lsa
updated: 2026-11-30
principle: 3-5 个核心工具 + 清晰串联 > 20 个工具但不知道怎么调用
---

# Tools / Access — lsa

## 核心工具清单

| 类别 | 具体工具 | 用途 | 调用方式 |
|---|---|---|---|
| LLM | WorkBuddy 内置模型 | 推理、结构化写作、复盘、代码生成 | 直接对话；先喂 `AGENT.md` + 相关 Skill + 相关记忆 |
| 文件与命令 | 本地文件系统 + Bash/Shell | 递归读取、批量写入、grep 校验、目录归档 | 绝对路径；写前确认父目录存在 |
| 脚本运行时 | Python 3 标准库 | 批量改名、JSON/YAML 解析、文本计数、HTML 生成 | `python <script.py>`；优先零第三方依赖 |
| 浏览器 | Chrome headless | 把 HTML 幻灯片渲染为 PNG，验证页面可见性 | `--headless --screenshot --window-size`；必须绝对路径 |
| 媒体 | ffmpeg（Playwright 自带） | 把 PNG 序列合成 MP4 | concat demuxer + libx264；输出后逐帧抽检 |

## 外部服务（按需，不属于日常五件套）

| 服务 | 用途 | 边界 |
|---|---|---|
| GitHub REST / Git Data API | 在网络受限时提交文件 | 令牌只走环境变量；不得落盘或出现在日志 |
| WebSearch / WebFetch | 补充外部事实 | 只用于任务确实需要；结论要能回溯到来源 |

## Action 公式落地

`Action = Plan × Access Token × Energy`

- Plan：由 `lsa_C10_skills/` 中的 Skill 提供，不允许临场拍脑袋。
- Access Token：本表列出的是 lsa 已实际调用过的工具；没列的工具默认不可用。
- Energy：由任务优先级决定；长任务必须拆成可恢复的阶段，避免一次性耗尽。

## 调用规则

1. 能用本地文件/Shell 解决的，不调用外部 API。
2. 需要生成图片时优先 Chrome headless；本机无 PIL/matplotlib 时不要反复尝试安装。
3. 需要生成视频时优先 PNG 序列 + ffmpeg；不要手工改 MP4 box 结构。
4. 网络类操作先判断 `github.com` 是否被代理拦截；若 502，走 `api.github.com`。
5. 任何工具失败都写入当天 `logs/`，写清错误原文与降级路径。

## 已验证的调用链

- CHALLENGE.md + PDF + JSON/YAML 交叉核对 → Markdown 交付物
- HTML → Chrome headless PNG → ffmpeg concat → MP4
- 本地文件 → Git Data API（blob → tree → commit → ref）→ 远端仓库

## 不使用的工具

- 需要付费或账号授权但未获授权的服务
- 会在工作区外留下不可清理状态的常驻进程
- 无法验证输出的「一键生成」黑箱
