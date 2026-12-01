---
owner: lsa
version: 1.0.0
date: 2026-11-30
challenge: C10 Build Your Own Agent
---

# lsa_C10_architecture.md — 系统架构说明

## 0. 一句话结论

这是一个**纯 Markdown 驱动的个人 Agent 操作系统**：五层都存在且可工作，L1→L2→L3 的转化有真实记录，每次使用都走 KSTAR 循环并把偏差写回 Skill。它不依赖某个 AI 平台，复制到空文件夹后加载 `AGENT.md` 即可继续运行。

## 1. 设计目标与取舍

| 目标 | 落地方式 | 取舍理由 |
|---|---|---|
| 不遗忘 | L1/L2 按日期留痕，使用记录覆盖 59 天 | 纯文件比数据库更易迁移和审阅 |
| 可执行 | 6 个 Skill 都是行动计划，含使用记录与迭代记录 | 拒绝空壳 Skill |
| 会进化 | ΔR 连续为负时强制修改 Skill | 把「学习」写成规则，不靠自觉 |
| 可独立使用 | 无第三方服务依赖；视频/日志可离线打开 | 挑战明确要求「不依赖平台」 |
| 可评分 | 同时覆盖 CHALLENGE.md 定性权重与 rubric.json 100 分 | 两套口径并存，不能只满足一套 |

### 1.1 四个系统的落地映射

CHALLENGE.md 第 16–21 行把 Agent 系统拆成“知识 / 执行 / 决策 / 进化”四个系统。本包不是再建四套模块，而是把五层按四种使用视角映射：

| 挑战中的系统 | 本系统落点 | 可打开证据 | 当前状态 |
|---|---|---|---|
| 知识系统 | L1 原始输入 + L2 KSTAR 经验 + 使用记录 | `memory/L1_raw/`、`memory/L2_episodes/`、`lsa_C10_usage_log.md`、`evidence/` | 已落地 |
| 执行系统 | L3 Skill + 工具层 + 路由规则 | `lsa_C10_skills/*/SKILL.md`、`config/tools.md`、`AGENT.md` 第 4 节 | 已落地 |
| 决策系统 | Agent Loop 的 S/T/Â + ΔR 阈值 + Skill 路由 | `AGENT.md` 第 3–4 节、`lsa_C10_AAR.md` 的 ΔR 教训 | 已落地 |
| 进化系统 | Skill 生命周期 + 迭代记录 + AAR 改进项 | `lsa_C10_skills/README.md` 生命周期、各 `SKILL.md` 迭代记录 | 已落地 |

一句话：知识系统负责“记住”，执行系统负责“做出”，决策系统负责“选对”，进化系统负责“下次更好”；四者共用同一套 L1–L4 记忆与 KSTAR 循环。

## 2. 五层架构总览

```text
┌──────────────────────────────────────────────┐
│ Layer 5 Interface                            │
│ Markdown 驱动：AGENT.md + L1_raw + logs      │
├──────────────────────────────────────────────┤
│ Layer 4 Tool / Access                        │
│ LLM / 文件系统 / Python / Chrome / ffmpeg    │
│ 按需：GitHub REST API、WebSearch              │
├──────────────────────────────────────────────┤
│ Layer 3 Agent Loop                           │
│ K → S → T → Â → R̂ → A → R → ΔR → Update     │
├──────────────────────────────────────────────┤
│ Layer 2 Skill System                         │
│ 6 个真实 Skill + 生命周期 + 路由规则          │
├──────────────────────────────────────────────┤
│ Layer 1 Memory                               │
│ L1_raw / L2_episodes / L3_skills / L4 config │
└──────────────────────────────────────────────┘
```

## 3. 逐层说明

### Layer 1：Memory（KSTAR 四层）

| 层 | 本系统位置 | 存什么 | 可检索方式 |
|---|---|---|---|
| L1 原始输入 | `memory/L1_raw/2026-11-30_C10输入.md` | 挑战原文摘录、现场观察、工具输出 | 按日期 + 关键词文件名 |
| L2 KSTAR 经验 | `memory/L2_episodes/2026-11-30_KSTAR_C10.md` | S/T/A/R/R̂/ΔR 与更新动作 | 按日期 + grep `ΔR` |
| L3 Skill | `memory/L3_skills/README.md` → `lsa_C10_skills/*/SKILL.md` | 6 个可调用行动计划 | 先读 L3 指针，再读 `lsa_C10_skills/README.md` 索引 |
| L4 Identity | `config/identity.md`、`config/tools.md` | 角色、原则、工具与调用边界 | 每次任务固定加载 |

**转化链已在系统中跑通：**

- L1 的原始要求 → L2 的「S/T/约束」段落。
- L2 的「用 Chrome + ffmpeg 生成视频」→ L3 `long-running-task` 的步骤 4。
- L3 被 `AGENT.md` 的路由表调用 → 生成本次交付物。
- 本次交付的 ΔR 又写回 L2，并触发 `requirement-audit` v1.2、`source-attribution` v1.2 两次步骤级迭代。

### Layer 2：Skill System

| Skill | 触发 | 真实来源 | 迭代痕迹 |
|---|---|---|---|
| `requirement-audit` | 清单/挑战文档核对 | C2G 69 项审计、C5 必交审查、C10 合并清单 | v1.0→v1.2 |
| `evidence-based-aar` | 复盘/AAR | C2A、C3、C7、C8、C9 的反思文档 | v1.0→v1.2 |
| `source-attribution` | AI 日志/拿来说明 | C2G、C7、C10 的 AI 使用记录 | v1.0→v1.2 |
| `resilient-publish` | 网络/API 受阻 | C4X/C5/C7 的 Git Data API 绕行 | v1.0→v1.2 |
| `long-running-task` | 长下载/视频/后台 | C4D 分块下载、C10 视频合成 | v1.0→v1.2 |

生命周期状态：全部 `available`；没有废弃 Skill，因为每个 Skill 在 2026-10 至 2026-11 的真实任务中都被调用过至少 6 次。

### Layer 3：Agent Loop

`AGENT.md` 第 3 节定义完整循环。本次构建的一次实跑记录在 `logs/2026-11-30.md` 与 `memory/L2_episodes/2026-11-30_KSTAR_C10.md`：

- K：读 6 个资料文件 + 8 天工作日志。
- S：两套口径、附加约束、禁止编造。
- T：9 项文件 + 五层系统 + 演示视频。
- Â/R̂：先核对→再写系统→再写证据→最后视频与终检；R̂=45 分钟/0 返工。
- A：创建 11 个目录、写入文件、生成视频。
- R：9 项齐备，1 处笔误修复，实际约 70 分钟。
- ΔR：时间 −25 分钟、质量 −1、交付项 0。
- Update：写 L2 + 迭代 2 个 Skill。

### Layer 4：Tool / Access

`config/tools.md` 明确 5 个核心工具与 2 个按需服务。设计上遵循 `Action = Plan × Access Token × Energy`：

- Plan 来自 Skill，不来自临场发挥；
- Access 只列已实际调用过的工具；
- Energy 通过阶段化任务管理，长任务不一次耗尽。

关键降级链：git 502 → Git Data API；无 PIL → Chrome headless 截图；单连接下载停滞 → HTTP Range 并发；MP4 结构不确定 → 不手工改 box。

### Layer 5：Interface

默认 Markdown 驱动，最低门槛：任何文本编辑器 + 一个支持文件读取的 AI 即可运行。交互入口：

1. `AGENT.md` 是唯一启动文件；
2. 新输入放 `memory/L1_raw/`（按日期新建 Markdown 文件）；
3. 每次循环写 `logs/`；
4. 用户可直接阅读 9 项必交文件验收。

未实现 Chat UI 与 Voice：不是遗漏，而是主动取舍——本系统的价值在可迁移的记忆与技能，不在界面。

## 4. 三个原则如何体现

### 拿来主义

`lsa_C10_拿来说明.md` 列 7 个参考系统，每项写清「拿了什么 / 改了什么」。关键取舍：用 KSTAR 四层替代 PARA 四层；用 Markdown 替代 LangChain 的复杂编排；保留 Claude Code Skill 的 frontmatter 格式但加生命周期字段。

### 自进化

CHALLENGE.md 第 253–264 行要求四项能力。逐项落地如下：

| 能力 | 触发规则 | 本包证据 | 当前状态 |
|---|---|---|---|
| 从经验中生成 Skill | 同类做法连续 3 次 → 抽象为 Skill | 6 个 Skill 均从 2026-10 至 11 的重复任务中抽象；索引见 `lsa_C10_skills/README.md` | 已发生（6 个） |
| 优化已有 Skill | ΔR 连续 2 次负 → 修改步骤或工具 | 6 个 `SKILL.md` 均有 v1.0→v1.2 迭代记录 | 已发生（6 个） |
| 淘汰无效 Skill | 连续 3 次不被调用或效果差 → 标记 `deprecated` | `AGENT.md` 第 3 节与 `lsa_C10_skills/README.md` 第 4 条已写规则 | 规则已定义，尚未触发 |
| Skill 组合 | 两个 Skill 连续 3 次同组合调用 → 合并 macro-skill | `AGENT.md` 第 4 节已写规则；usage log 场景 8 已出现 1 次五连组合 | 规则已定义，尚未达 3 次 |

补充：本次构建发生了 2 次步骤级迭代（`requirement-audit` v1.2、`source-attribution` v1.2），证据在对应 `SKILL.md` 的「迭代改进记录」。

### 长期性

- 数据可积累：L1/L2/logs 按日期追加，不覆盖。
- 可扩展：新增 Skill 只需在 `lsa_C10_skills/` 建目录并更新索引。
- 可持续使用：使用跨度 59 天，且交付物全部为纯文本/MP4，无平台锁定。

## 5. C1–C9 沉淀对照

CHALLENGE.md 第 390–406 行要求 C1–C9 都应沉淀到 C10。按“已沉淀 / 部分沉淀 / 未沉淀”如实标注，不用空壳 Skill 凑数：

| 来源 | 应沉淀为 | 本包落点 | 状态 |
|---|---|---|---|
| C1 翻译 | L2 翻译经验 + L3 translation-skill | 无真实翻译任务日志；本包不虚构 translation-skill，明确不纳入本次范围 | 不纳入本次范围（scope 已声明） |
| C2 论文 | L2 写作经验 + L3 paper-writing-skill | C2A 篇幅口径 → `evidence/2026-10-04_C2A_口径原件.md` + `requirement-audit` v1.0 | 已沉淀 |
| C3 讨论 | L2 沟通经验 + L3 discussion-summarizer-skill | C3 七维 AAR → `evidence/2026-11-21_隐藏必交与双口径原件.md` + `evidence-based-aar` | 已沉淀 |
| C4 技能 | 直接进入 L3 Skill 库 | 6 个 `SKILL.md` 沿用 C4 的 skill.md 格式与“可复用行动计划”定义 | 已沉淀 |
| C5 GitHub | L4 工具层 + git workflow skill | `resilient-publish`（Git Data API 绕行）+ `config/tools.md` | 已沉淀 |
| C6 Web App | L4 工具层 + deployment skill | `deployment-check`（HTTP 200 / 首屏 2.6s / AI 4.2s / 无控制台错误）+ `evidence/2026-11-29_C6_部署原件.md` | 已沉淀 |
| C7 内容 | L3 content-production-skill | C7 12 轮 AI 日志 / 11 条归属 → `source-attribution` + `evidence/2026-11-29_C7_C8_C9_AAR原件.md` | 已沉淀 |
| C8 项目执行 | L2 大量 KSTAR + L3 project-execution skills | C8 审计整改 → `requirement-audit` + `evidence-based-aar` + `evidence/2026-11-29_C7_C8_C9_AAR原件.md` | 已沉淀 |
| C9 自驱项目 | L2 自驱经验 + L3 self-management skills | C9 retrolens 复盘/长任务 → `evidence-based-aar` + `long-running-task` | 已沉淀 |

缺口处理：C6 已用真实部署记录补为 `deployment-check`；C1 因无真实翻译任务素材，明确写为“不纳入本次范围”，不冒充已沉淀。若后续出现真实翻译任务，再按“同类 3 次 → 生成候选 Skill”的规则补入，并在本表改为“已沉淀”。

## 6. 评分口径映射

| rubric.json 维度 | 分值 | 对应证据 |
|---|---:|---|
| systemArchitecture 系统架构 | 25 | 本文件五层图 + `AGENT.md` + config |
| memorySystem 记忆系统 | 20 | L1/L2/L3/L4 四个真实目录 + 转化链 |
| artifactCompleteness 产物完整性 | 15 | README 对照表 + 9 项文件 + 18 幕视频 + `evidence/` 原件 |
| aiUsage AI 使用质量 | 20 | `lsa_C10_AI日志.md` 11 轮 + prompt 演进 + 纠错 |
| reflectionQuality 复盘质量 | 20 | `lsa_C10_AAR.md` 与 `AAR.md`，含失败经验与指标 |

CHALLENGE.md 的定性权重（系统性、实用性最高）由「五层闭环 + 59 天真实使用记录」直接覆盖；清晰度由本文件与 README 的目录结构覆盖。

## 7. 已知限制

- 没有向量检索；当前规模下按目录 + grep 足够，超过 500 条 L2 经验后再引入索引。
- 没有自动触发器；「连续 3 次」需要人工在 logs 中确认。
- 视频前 9 幕为自动生成幻灯片，后 5 幕为真实终端回显；不是真人 GUI 屏幕录制。分镜逐字稿在 `lsa_C10_demo_script.md`，真实 stdout 原件在 `evidence/2026-11-30_C10_终端回显.md`，不伪装为 GUI 录屏。

## 8. 复现步骤

1. 复制整个 `C10_lsa/` 到任意目录。
2. 用文本编辑器打开 `AGENT.md`，按加载顺序读文件。
3. 任选 `lsa_C10_usage_log.md` 中的一个场景，按对应 Skill 的 Steps 重跑一次。
4. 在 `logs/` 追加当天记录；若 ΔR < 0，修改对应 Skill 的 Steps 并在迭代记录追加一行。
5. 需要演示时，按 `lsa_C10_demo_script.md` 的 9 幕内容重新生成或直接播放 MP4。
