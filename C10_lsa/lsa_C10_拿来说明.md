---
owner: lsa
date: 2026-11-30
references: 7
---

# 拿来说明 — lsa 的 C10 参考来源

系统没有从零设计。以下 7 个来源都实际影响了本包的结构或规则；每项写清「拿了什么」与「改了什么」。

## 参考系统表

| 系统 | 我拿了什么 | 我改了什么 |
|---|---|---|
| Obsidian 文件夹笔记法 | 用文件夹 + Markdown 作为长期载体；按日期归档 L1/L2 | 用 KSTAR 四层替代自由标签，避免标签随时间失真 |
| Claude Code Skill 体系 | `SKILL.md` 的 frontmatter（name/description）与 What/When/Input/Steps/Tools/Output 六段格式 | 在每个 Skill 追加「使用次数 / 最近效果 / 迭代记录」，让生命周期可审计 |
| PARA 方法 | 「按使用状态分类」的思想，而不是按主题堆叠 | 用 KSTAR 四层（原始/经验/技能/身份）替代 Projects/Areas/Resources/Archives |
| LangChain Agent + Tool 模式 | Knowledge → Plan → Action → Result 的基本编排顺序 | 去掉代码编排，改为 Markdown 驱动的 K→S→T→Â→R̂→A→R→ΔR 循环，任何编辑器可复现 |
| KSTAR 认知框架（C10 课程） | S/T/A/R 结构、ΔR = R̂ − R 的学习信号 | 增加 Â（行动计划）与明确的阈值规则：2 次负 ΔR 改 Skill，3 次重构 |
| `challenge.json` / `rubric.json` 结构化规格 | `AGENT.md` 隐藏必交项、100 分五维、3 类红旗 | 与 CHALLENGE.md 定性权重并列映射，而不是二选一 |
| lsa 既有工作日志（2026-10-03 ~ 11-30） | 69 项审计、Git Data API 绕行、HTTP Range 分块下载、AAR 纠错等真实素材 | 抽象成 6 个 Skill 并写入使用次数、最近效果与迭代版本，不照搬原文 |

## 来源定位

| 来源 | 具体位置 |
|---|---|
| CHALLENGE.md | 资料包根目录，第一节目标、第三节五层、第五节提交、第六节评价、第十节检查清单 |
| C10.pdf | `materials/C10.pdf`，与 CHALLENGE.md 同源；PDF 提取有 24 张图片未并入文本，但未发现额外文字要求 |
| challenge.json / challenge.yaml | 资料包根目录，`deliverables` / `deliverables_pattern` 字段 |
| rubric.json | 资料包根目录，5 个维度与 3 个 red_flags |
| 工作日志 | `C:/Users/Administrator/WorkBuddy/挑战资料包/.workbuddy/memory/` 下 8 个日期文件 |
| Obsidian / PARA / LangChain | 作为方法论来源，未复制其专有文件或品牌资产 |
| Claude Code Skill 体系 | 只采用通用 Markdown frontmatter 约定，未复制任何专有 Skill 内容 |

## 我没有拿的东西

- 没有拿任何需要账号授权才能运行的 SaaS 服务作为系统核心。
- 没有拿向量数据库、图数据库或复杂编排框架；当前 L2 规模下收益低于维护成本。
- 没有拿其他人的真实姓名或身份作为示例；所有姓名位统一为 `lsa`。
- 没有把无法验证的「真实群发截图 / 真人演示录屏」当作参考结果复制进交付物。

## 归属结论

本包的原创部分集中在四处：① 把 KSTAR 四层映射到具体目录而非概念；② 6 个 Skill 的使用次数/效果/迭代三件套；③ ΔR 阈值触发的 Skill 生命周期；④ 双口径评分对齐与「边界 vs 缺陷」的写法。其余结构均可在上表中追溯到明确来源。
