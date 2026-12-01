# C10 Build Your Own Agent — lsa 交付包

> 挑战 ID：ch-20260717031601-4cwlrx ｜ 作者：lsa ｜ 构建日期：2026-11-30 ｜ 版本：2026-12-01
>
> GitHub 归档：<https://github.com/lsat7/-_C10H-Hermes-Agent/tree/main/C10_lsa>

本目录是 lsa 的长期智能体系统快照：纯 Markdown 驱动，无专有平台依赖，可直接复制到一个空文件夹继续使用。系统把 C1–C9 的真实工作日志作为 L1/L2 素材，把重复做法抽象成 6 个可调用 Skill，并用 KSTAR 循环把每次使用变成可积累的经验。

## 一键理解

- 主配置：`AGENT.md`（每次使用时先读它）
- 身份与工具：`config/identity.md`、`config/tools.md`
- 记忆四层：`memory/L1_raw/`、`memory/L2_episodes/`、`memory/L3_skills/`（L3 指针，规范库在 `lsa_C10_skills/`）、`config/`（L4）
- 技能库：`lsa_C10_skills/`（6 个真实使用过的 Skill）
- 使用证据：`lsa_C10_usage_log.md`、`logs/`（2026-11-30、2026-12-01）
- 系统复盘：`lsa_C10_AAR.md`；任务过程复盘：`AAR.md`
- AI 过程记录：`lsa_C10_AI日志.md`
- 参考来源：`lsa_C10_拿来说明.md`
- 证据原件：`evidence/`（历史工作日志摘录 + 真实终端回显 + 逐项索引）
- 演示：`lsa_C10_demo.mp4`（18 幕，含真实终端回显与端到端任务）；逐字分镜：`lsa_C10_demo_script.md`

## 5 分钟验收路径

1. **看架构**：`lsa_C10_architecture.md` 的 §1（四系统映射）、§2（五层图）、§5（C1–C9 沉淀对照）。
2. **看真实使用**：`lsa_C10_usage_log.md` 10 个场景 → `evidence/INDEX.md` 逐项映射 → `evidence/SKILL_EVIDENCE.md` 每个 Skill 至少 1 条原件。
3. **看 Skill**：`lsa_C10_skills/README.md` 的 6 个 Skill 与生命周期；重点看 `deployment-check`（C6）和 `requirement-audit`（69 项审计）。
4. **看 Demo**：`lsa_C10_demo.mp4` 的 00:45–01:30，包含真实终端回显与一次“输入→Skill→输出→写回”的端到端任务。
5. **看反思**：`lsa_C10_AAR.md`（系统级）与 `AAR.md`（任务过程）；`lsa_C10_AI日志.md` Round 11 记录本轮修订。

## 快速开始

1. 打开 `AGENT.md`，按其中的「加载顺序」读取身份、工具、相关记忆和相关 Skill。
2. 把新任务写进 `memory/L1_raw/`（按日期新建 Markdown 文件）；本交付包已内嵌一条真实任务样例。
3. 按 `AGENT.md` 的 KSTAR 循环执行：K → S → T → Â → R̂ → A → R → ΔR → 更新记忆。
4. 在 `logs/` 追加当天循环记录，在 `lsa_C10_usage_log.md` 追加真实使用场景。
5. 若同类做法出现第 3 次，按 `lsa_C10_skills/README.md` 的生命周期提炼或迭代 Skill。

## 版本快照（2026-12-01）

| 项目 | 当前值 |
|---|---|
| 交付文件 | 40 个，0 空文件 |
| 必交项 | 7 项 `lsa_C10_*` + `AGENT.md` + `AAR.md`，全部齐备 |
| Skill | 6 个，均有使用次数、最近效果、v1.0→v1.2 迭代记录 |
| 使用记录 | 10 个场景，59 天跨度（2026-10-03 ~ 2026-12-01） |
| 证据原件 | 12 个文件：10 个场景原件 + Skill×evidence 矩阵 + 59 天时间线 |
| Demo | 18 幕，90.06 秒，2702 帧，1280×720，H.264 |
| Demo SHA-256 | `95745f6de4200aaf08a5e4790cba3ef94194ac9da210881a88817f240c8ef53e` |
| 卫生检查 | 0 汉字姓名、0 占位符、0 空文件 |

## 目录结构

```text
C10_lsa/
├── AGENT.md
├── README.md
├── config/
│   ├── identity.md
│   └── tools.md
├── memory/
│   ├── L1_raw/
│   │   ├── 2026-11-30_C10输入.md
│   │   └── 2026-12-01_P0任务输入.md
│   ├── L2_episodes/
│   │   ├── 2026-11-30_KSTAR_C10.md
│   │   └── 2026-12-01_KSTAR_P0.md
│   └── L3_skills/
│       └── README.md（指向 lsa_C10_skills/）
├── lsa_C10_skills/
│   ├── README.md
│   ├── requirement-audit/SKILL.md
│   ├── evidence-based-aar/SKILL.md
│   ├── source-attribution/SKILL.md
│   ├── resilient-publish/SKILL.md
│   ├── long-running-task/SKILL.md
│   └── deployment-check/SKILL.md
├── output/
│   └── 2026-12-01_合规复核输出.md
├── logs/
│   ├── 2026-11-30.md
│   ├── 2026-12-01.md
│   └── 2026-12-01_self_evolution_dry_run.md
├── evidence/
│   ├── INDEX.md
│   ├── 2026-10-03_C2G_审计原件.md
│   ├── 2026-10-04_C2A_口径原件.md
│   ├── 2026-10-07_C4D_长任务原件.md
│   ├── 2026-11-21_隐藏必交与双口径原件.md
│   ├── 2026-11-29_C6_部署原件.md
│   ├── 2026-11-29_C7_C8_C9_AAR原件.md
│   ├── 2026-11-30_C7_上传原件.md
│   ├── 2026-11-30_C10_终端回显.md
│   ├── 2026-12-01_P0_E2E_终端回显.md
│   ├── SKILL_EVIDENCE.md
│   └── TIMELINE.md
├── lsa_C10_architecture.md
├── lsa_C10_usage_log.md
├── lsa_C10_AAR.md
├── lsa_C10_AI日志.md
├── lsa_C10_拿来说明.md
├── AAR.md
├── lsa_C10_demo_script.md
└── lsa_C10_demo.mp4
```

## 必交项对照

| CHALLENGE.md 原要求 | 本包文件 | 状态 |
|---|---|---|
| `姓名_C10_architecture.md` | `lsa_C10_architecture.md` | 已提交 |
| `姓名_C10_demo.mp4` 或录屏 | `lsa_C10_demo.mp4`（18 幕，含真实终端回显与端到端任务）+ `lsa_C10_demo_script.md` | 已提交 |
| `姓名_C10_skills/`（≥5 个真实 Skill） | `lsa_C10_skills/`（6 个，均有使用记录与迭代记录） | 已提交 |
| `姓名_C10_usage_log.md` | `lsa_C10_usage_log.md` | 已提交 |
| `姓名_C10_AAR.md` | `lsa_C10_AAR.md` | 已提交 |
| `姓名_C10_AI日志.md` | `lsa_C10_AI日志.md` | 已提交 |
| `姓名_C10_拿来说明.md` | `lsa_C10_拿来说明.md` | 已提交 |
| challenge.json / yaml 的 `AGENT.md` | `AGENT.md` | 已提交 |
| 用户额外要求的 `AAR.md` | `AAR.md` | 已提交 |

## 自检命令（只读）

在 `C10_lsa/` 目录执行：

```bash
# 文件数、空文件
find . -type f | wc -l
find . -type f -empty

# Skill 数
find lsa_C10_skills -name SKILL.md | wc -l

# 姓名/占位符扫描（应 0 命中）
grep -R -n -E '张三|郭承然|李思脑|只如初见|阿念|____|TODO|待填' . || true

# Demo 校验
shasum -a 256 lsa_C10_demo.mp4
```

## 已知边界

- **C1 翻译不纳入本次范围**：没有真实翻译任务日志，不虚构 `translation-skill`；C6 已用 `deployment-check` 补上。
- **59 天是跨度，不是每日连续**：实际活跃 9 天，详见 `evidence/TIMELINE.md`；只主张“跨 59 天持续使用”。
- **使用次数是汇总值**：`evidence/SKILL_EVIDENCE.md` 证明每个 Skill 至少有一次可回溯执行，不证明每次调用都有独立日志。
- **Demo 不是 GUI 录屏**：幕 0–8 为概念演示，幕 9–17 为真实终端回显与端到端文件操作；不冒充鼠标键盘录屏。
- **三个月后是否仍在使用**是未来事件，当前只给回测计划，不给结果。

## 长期性说明

本系统的使用记录覆盖 2026-10-03 至 2026-12-01，共 59 天，超过挑战检查清单的「至少 2 周」。所有 Skill 的示例都来自既有工作日志中的真实任务，没有为凑数临时编写；`evidence/` 提供历史日志摘录、真实终端回显与逐项索引，便于评审独立回溯。无法代为完成的真实外部动作（例如真实账号群发）已在对应文档中明确标注，不伪装为已完成。
