# lsa_C10_skills — 技能库索引

> 维护者：lsa ｜ 更新：2026-12-01 ｜ 共 6 个可用 Skill

本库是 Agent 的 L3 记忆。每个 Skill 都是可复用的行动计划，不是说明文档；调用时必须按 `SKILL.md` 的步骤执行，并把结果写回 L2。

| Skill | 一句话触发 | 使用次数 | 最近一次效果 | 状态 |
|---|---|---:|---|---|
| `requirement-audit` | 有挑战文档/清单/rubric 要逐条核对 | 16 | C10 合并出 9 项必交，0 遗漏 | available |
| `evidence-based-aar` | 要写复盘、AAR、差距分析 | 11 | C10 系统级 AAR 覆盖 5 个必需小节 | available |
| `source-attribution` | 要写 AI 日志、拿来说明、来源归属 | 9 | C10 AI 日志含 11 轮与 3 次 prompt 演进 | available |
| `resilient-publish` | 网络/API/凭证受阻但要交付 | 8 | C7 通过 Git Data API 完成 15 文件提交 | available |
| `long-running-task` | 长下载、后台进程、视频生成 | 6 | C10 PNG→ffmpeg 一次合成 MP4 | available |
| `deployment-check` | Web App 上线验收 | 1 | C6 链接 HTTP 200 / 首屏 2.6s / 无控制台错误 | available |

## 方向覆盖（CHALLENGE.md 建议方向）

CHALLENGE.md 第 296–306 行建议写作、编程、调研、项目执行、反思各至少一个。现有 6 个 Skill 的覆盖情况如下，缺口如实标注，不用空壳凑数：

| 建议方向 | 对应 Skill | 覆盖状态 | 说明 |
|---|---|---|---|
| 写作 | `source-attribution` | 部分覆盖 | 写 AI 日志、拿来说明、来源归属；不覆盖公众号/长文写作 |
| 编程 | `resilient-publish`、`long-running-task` | 部分覆盖 | 发布排障、长任务/视频链；不覆盖通用 debug-workflow |
| 调研 | `requirement-audit` | 部分覆盖 | 文档/清单/rubric 调研核对；不覆盖 Web 搜索型 research-scanner |
| 项目执行 | `requirement-audit`、`evidence-based-aar` | 部分覆盖 | 交付审计、复盘整改；不覆盖 weekly-planning 型排期 |
| 反思 | `evidence-based-aar` | 覆盖 | 输入经历与 R̂/R，输出 AAR、差距、教训与下一步 |
| 部署验收（C6） | `deployment-check` | 覆盖 | HTTP 状态、首屏/主流程耗时、控制台错误、降级路径 |

缺口处理：不临时新建“看起来像”的 Skill。若后续真实任务连续出现 3 次同类写作/调研/排期需求，再按生命周期生成候选 Skill，并在本表更新为“覆盖”。

## 生命周期规则

1. 从 2–3 条相似 L2 经验中提炼候选 Skill。
2. 手动执行一次，记录 R̂、R、ΔR。
3. 有效则标为 `available`；连续 3 次命中则考虑 macro-skill。
4. 连续 2 次 ΔR < 0 → 修改步骤；连续 3 次 → 标记 `deprecated` 或重构。
5. 每次改动都在对应 `SKILL.md` 的「迭代改进记录」追加一行，不覆盖历史。

## 自进化 dry-run（2026-12-01）

按 CHALLENGE.md 第 253–264 行做了一次不改变文件的决策演练：

- 淘汰：无 Skill 连续 3 次不被调用或效果差，**0 个淘汰**。
- 组合：`requirement-audit` + `source-attribution` 仅 1 次同组合，未达 3 次，**0 个合并**。
- 优化：6 个 Skill 均有 v1.0→v1.2，保持现状。
- 记录：`../logs/2026-12-01_self_evolution_dry_run.md`。

## 与 Memory 的映射

- L1 原始输入：`../memory/L1_raw/`
- L2 KSTAR 经验：`../memory/L2_episodes/`
- L3 Skill：本目录（固定入口指针：`../memory/L3_skills/README.md`）
- L4 Identity/Tools：`../config/`
- Skill × 原件矩阵：`../evidence/SKILL_EVIDENCE.md`
