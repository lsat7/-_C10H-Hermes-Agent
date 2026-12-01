---
owner: lsa
date: 2026-11-30
video: lsa_C10_demo.mp4
duration_seconds: 90.06
resolution: 1280x720
fps: 30
frames: 2702
codec: H.264 / yuv420p
size_bytes: 920385
sha256: 95745f6de4200aaf08a5e4790cba3ef94194ac9da210881a88817f240c8ef53e
---

# lsa_C10_demo_script.md — 演示视频逐字分镜

说明：幕 0–8 保留 2026-11-30 构建时的“5 个 Skill”口径；2026-12-01 P1 补入第 6 个 `deployment-check` 后，当前系统为 6 个 Skill，幕 14–17 的端到端任务反映新增后的状态。

视频文件：`lsa_C10_demo.mp4`。全片 18 幕：前 9 幕展示 KSTAR 循环的概念与实跑参数；幕 9–13 展示**本次 P0 复核会话中真实执行的终端回显**；幕 14–17 展示一次**真实端到端任务**（输入 → 调用 `requirement-audit` → 产出复核文件 → 写回 L2/日志）。终端回显原样捕获于 `evidence/2026-11-30_C10_终端回显.md` 与 `evidence/2026-12-01_P0_E2E_终端回显.md`，未伪造、未补写输出；概念幕不冒充真人 GUI 录屏。

## 幕 0（00:00–00:05）— 封面

- 角标：00
- 眉题：CHALLENGE 10 · DEMO
- 主标题：一次完整的 KSTAR 循环
- 副标题：lsa 的长期智能体 / 第二大脑
- 正文：
  - K → S → T → Â → R̂ → A → R → ΔR → Update
  - 2026-11-30 ｜ 纯 Markdown 驱动 ｜ 五层架构
- 页脚：本演示逐幕展示系统如何把一次任务变成可积累的经验

## 幕 1（00:05–00:10）— K Knowledge

- 角标：01
- 眉题：K · KNOWLEDGE
- 主标题：从记忆中检索
- 副标题：先读什么，决定后面不会重来
- 正文：
  - AGENT.md → config/identity.md → config/tools.md
  - L1 原始输入：C10 挑战原文摘录与现场观察
  - L2 经验：8 个真实使用场景，跨度 58 天
  - L3 Skill：5 个可调用行动计划
- 页脚：命中 Skill：requirement-audit / evidence-based-aar / source-attribution

## 幕 2（00:10–00:15）— S Situation

- 角标：02
- 眉题：S · SITUATION
- 主标题：评估当前情境
- 副标题：约束比目标更容易被漏掉
- 正文：
  - 两套口径并存：CHALLENGE.md 定性权重 + rubric.json 100 分
  - 用户附加约束：姓名位统一 lsa，严禁汉字姓名
  - 额外交付：AAR.md；最终回复需逐份全文输出
  - 诚信边界：使用记录必须来自真实工作日志
- 页脚：不可代办：真实账号群发、真人授权、真人计时 —— 只写边界，不伪造

## 幕 3（00:15–00:20）— T Task

- 角标：03
- 眉题：T · TASK
- 主标题：明确任务并拆解
- 副标题：把「一份作业」拆成可验证的 9 项
- 正文：
  - CHALLENGE.md 表格 7 项 + AGENT.md + AAR.md = 9 项
  - 建立五层架构与 KSTAR 四层记忆的真实路径
  - 生成 5 个有使用记录、效果、迭代记录的 Skill
  - 制作展示完整循环的 MP4 与逐字稿
- 页脚：验收口径：每项要求都指向一个可打开、可阅读的文件

## 幕 4（00:20–00:25）— Â Action Plan + R̂

- 角标：04
- 眉题：Â · ACTION PLAN + R̂
- 主标题：先写计划，再写预期
- 副标题：R̂ 必须先于执行写下来
- 正文：
  - 顺序：核对要求 → 搭系统骨架 → 写证据文档 → 视频与终检
  - R̂-1：9 项文件一次齐备
  - R̂-2：0 个汉字姓名、0 个占位符
  - R̂-3：约 45 分钟完成，0 返工
- 页脚：ΔR = R̂ − R；没有 R̂，就没有学习信号

## 幕 5（00:25–00:30）— A Action

- 角标：05
- 眉题：A · ACTION
- 主标题：执行：调用 Skill 与工具
- 副标题：工具不在多，在能串起来
- 正文：
  - requirement-audit：合并 9 项必交清单
  - evidence-based-aar / source-attribution：写 AAR 与 AI 日志
  - Chrome headless：14 幕 HTML → PNG
  - ffmpeg：PNG 序列 → H.264 MP4
- 页脚：约束：令牌零落盘；视频不手工改 MP4 box 结构

## 幕 6（00:30–00:35）— R Result

- 角标：06
- 眉题：R · RESULT
- 主标题：记录实际结果
- 副标题：数字、路径、失败都要留下
- 正文：
  - 9 项必交文件 + 五层系统 + 5 个 Skill 全部落盘
  - 使用记录 8 个场景，跨度 58 天
  - 终检修正 1 处中英混排笔误
  - 实际耗时约 70 分钟，超过预期
- 页脚：前 9 幕为概念演示，后 5 幕为真实终端回显，不伪造 GUI 录屏

## 幕 7（00:35–00:40）— ΔR Gap

- 角标：07
- 眉题：ΔR · GAP
- 主标题：计算偏差
- 副标题：偏差不是失败，是学习信号
- 正文：
  - 交付项：R̂ = 9，R = 9 → ΔR = 0
  - 质量项：R̂ = 0 处笔误，R = 1 处 → ΔR = −1
  - 时间项：R̂ ≈ 45 分钟，R ≈ 70 分钟 → ΔR ≈ −25 分钟
  - 处置：ΔR < 0 单次 → 写 L2；同类再犯 → 改 Skill
- 页脚：连续 2 次负 ΔR 修改步骤；连续 3 次重构或废弃 Skill

## 幕 8（00:40–00:45）— Update / Evolution

- 角标：08
- 眉题：UPDATE · EVOLUTION
- 主标题：写回记忆，系统变强
- 副标题：L1 → L2 → L3 → L4 的闭环在此完成
- 正文：
  - L2：新增 2026-11-30 KSTAR 经验与当天执行日志
  - L3：requirement-audit / source-attribution 升级到 v1.2
  - L4：原则不变；术语白名单检查加入质量门禁
  - 长期性：复制目录即可迁移，不依赖任何平台
- 页脚：能力会遗忘，系统不会；人 + Agent 的共生体持续进化

## 幕 9（00:45–00:50）— P0 操作片段 1：必交检查

- 角标：09
- 眉题：P0 · OPERATION SEGMENT
- 主标题：真实终端回显片段
- 副标题：以下命令输出来自本次复核会话，未改写
- 终端原文：

```text
=== C10 P0 REAL TERMINAL TRANSCRIPT 2026-11-30 ===
BASE=C:/Users/Administrator/WorkBuddy/挑战资料包/C10_lsa
--- 1 required files ---
OK lsa_C10_architecture.md
OK lsa_C10_demo.mp4
OK lsa_C10_skills
OK lsa_C10_usage_log.md
OK lsa_C10_AAR.md
OK lsa_C10_AI日志.md
OK lsa_C10_拿来说明.md
OK AGENT.md
OK AAR.md
```

- 页脚：原件：evidence/2026-11-30_C10_终端回显.md

## 幕 10（00:50–00:55）— P0 操作片段 2：循环与 Skill 定位

- 角标：10
- 眉题：P0 · VERIFY LOOP
- 主标题：循环与 Skill 可定位
- 副标题：执行前先确认入口存在
- 终端原文：

```text
--- 2 skill count ---
5
--- 3 KSTAR loop ---
26:## 3. KSTAR 认知循环
--- 4 usage scenario 1 ---
12:## 使用场景 1：用 `requirement-audit` 做 69 项交付审计
--- 5 system AAR ---
11:### 什么设计是对的
```

- 页脚：Skill 数=5；KSTAR / usage / AAR 均有可定位行号

## 幕 11（00:55–01:00）— P0 操作片段 3：证据与扫描

- 角标：11
- 眉题：P0 · EVIDENCE
- 主标题：证据原件已补入
- 副标题：历史日志摘录与终端回显同包交付
- 终端原文：

```text
--- 6 evidence files ---
2026-10-03_C2G_审计原件.md
2026-10-04_C2A_口径原件.md
2026-10-07_C4D_长任务原件.md
2026-11-21_隐藏必交与双口径原件.md
2026-11-29_C7_C8_C9_AAR原件.md
--- 7 forbidden scan ---
CLEAN 0 hits
```

- 页脚：姓名/占位符扫描 0 命中；evidence/INDEX.md 逐项映射

## 幕 12（01:00–01:05）— P0 操作片段 4：Skill 应用

- 角标：12
- 眉题：P0 · SKILL APPLIED
- 主标题：Skill 步骤被实际应用
- 副标题：requirement-audit 第 8 步落地
- 终端原文：

```text
--- 9 skill step applied ---
33:8. 交付前用 grep 再扫一次：占位符、旧姓名、汉字姓名、空文件。
--- 10 linked historical evidence ---
35:L81 - **核验结果：69 PASS / 0 WARN / 0 FAIL**（源目录与桌面端包均已通过）
```

- 页脚：Skill 步骤 ↔ 历史审计原件，形成可追溯闭环

## 幕 13（01:05–01:10）— P0 操作片段 5：写回闭环

- 角标：13
- 眉题：P0 · WRITEBACK
- 主标题：写回 L2 与日志
- 副标题：执行结束后留下学习信号
- 终端原文：

```text
--- 11 l2 episode ---
33:## ΔR = R̂ − R
--- 12 log writeback ---
39:- 未触发新 Skill：同类做法已由 `requirement-audit` 覆盖；只做步骤级迭代。
```

- 页脚：完整循环已记录：K → S → T → Â → R̂ → A → R → ΔR → Update

## 幕 14（01:10–01:15）— 端到端 1：输入任务

- 角标：14
- 眉题：P0 · E2E INPUT
- 主标题：输入任务
- 副标题：从 L1 原始输入开始
- 终端原文：

```text
--- input ---
# L1 原始输入 — 2026-12-01 端到端任务

## 用户输入（原样）

> 对 `C10_lsa` 当前交付包做一次轻量复核：
> 检查 9 项必交文件、5 个 Skill、
> 是否有汉字姓名或占位内容。
> 输出 PASS/FAIL 清单，并写回 L2 与日志。
```

- 页脚：原件：memory/L1_raw/2026-12-01_P0任务输入.md

## 幕 15（01:15–01:20）— 端到端 2：调用 Skill

- 角标：15
- 眉题：P0 · E2E SKILL
- 主标题：调用 requirement-audit
- 副标题：路由命中后按 Steps 执行
- 终端原文：

```text
--- skill selected ---
2:name: requirement-audit
24:## Steps（步骤）

执行方式：只读检查，不改既有交付物；
保留真实 stdout，不用“基本没问题”替代。
```

- 页脚：路由规则：AGENT.md 第 4 节；Skill：lsa_C10_skills/requirement-audit/SKILL.md

## 幕 16（01:20–01:25）— 端到端 3：产出文件

- 角标：16
- 眉题：P0 · E2E OUTPUT
- 主标题：产出复核文件
- 副标题：PASS/FAIL 清单落盘
- 终端原文：

```text
--- output ---
49 C:/Users/Administrator/WorkBuddy/挑战资料包/C10_lsa/output/2026-12-01_合规复核输出.md
9:| 9 项必交文件存在 | PASS（9/9）
18:本轮 6 项检查全部 PASS
```

- 页脚：产出：output/2026-12-01_合规复核输出.md（49 行）

## 幕 17（01:25–01:30）— 端到端 4：写回 L2/日志

- 角标：17
- 眉题：P0 · E2E WRITEBACK
- 主标题：写回 L2 与日志
- 副标题：执行结束后留下学习信号
- 终端原文：

```text
--- writeback ---
32:## ΔR = R̂ − R
30:- 9/9 必交、5/5 Skill、0 姓名/占位、
  7 evidence、0 空文件，全部 PASS。
```

- 页脚：写回：memory/L2_episodes/2026-12-01_KSTAR_P0.md + logs/2026-12-01.md

## 生成与核验记录

- 生成链路：Python 标准库生成 14 个 HTML → Chrome headless 逐幕截图（1280×720）→ ffmpeg concat + libx264；再追加 4 幕端到端片段并重编码。
- 视频参数：90.06 秒，2702 帧，30 fps，1280×720，H.264 / yuv420p，920385 字节。
- SHA-256：`95745f6de4200aaf08a5e4790cba3ef94194ac9da210881a88817f240c8ef53e`。
- 解码核验：ffmpeg 全片解码到 null 输出，2702 帧全部成功，无错误输出。
- 真实性说明：幕 9–13 与幕 14–17 的文本来自真实 Bash stdout，原件见 `evidence/2026-11-30_C10_终端回显.md`、`evidence/2026-12-01_P0_E2E_终端回显.md`；幕 0–8 为概念演示，不冒充 GUI 录屏；未手工重排 MP4 box 结构。
