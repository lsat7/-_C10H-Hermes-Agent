---
name: requirement-audit
description: 当任务给出挑战文档、清单或 rubric 时，逐条抽取必交项、隐藏项与命名约束并输出可勾选对照表
---

# Skill: requirement-audit

## What（做什么）

把多份要求文档合并成一份无遗漏的验收清单，并标出冲突口径与隐藏必交项。

## When to Use（什么时候用）

- 收到 CHALLENGE.md + JSON/YAML + PDF 的组合资料包
- 用户说「逐条核对」「检查是否满足条件」「不要遗漏」
- 交付前需要证明每项要求都有对应文件

## Input（输入）

- 资料包根目录绝对路径
- 用户附加约束（姓名、额外文件、输出形式）
- 可选：已有交付目录，用于比对

## Steps（步骤）

1. 用 `find` 或 Glob 递归列出全部文件，包括 `materials/` 与无扩展名文件。
2. 依次读取 Markdown / JSON / YAML；PDF 用文本提取工具转成 Markdown 后核对。
3. 从主 Markdown 抽取「提交内容」表格，记录每个文件名模板。
4. 单独扫描 JSON/YAML 的 `deliverables` / `required_deliverables` / `deliverables_pattern`，补齐主 Markdown 未列的隐藏项。
5. 把两套 rubric 分开记录：定性权重与 100 分数值维度都要覆盖。
6. 抽取所有硬约束：命名、数量、格式、禁止项、额外文件。
7. 生成对照表：左列原文要求，中列实交路径，右列状态。
8. 交付前用 grep 再扫一次：占位符、旧姓名、汉字姓名、空文件。

## Tools（需要什么工具）

- 本地文件系统 + Shell/Glob
- Markdown 读取工具
- PDF 文本提取工具
- ripgrep/Grep

## Output（输出）

- 一张「原文要求 × 实交文件 × 状态」对照表
- 一份冲突口径说明
- 一份终检结果（0 遗漏 / 有遗漏及位置）

## 使用次数记录

- 累计 16 次。代表任务：C2G 69 项审计、C2A 篇幅口径核对、C4A 七项必交审计、C5 九项必交审查、C7 命名冲突处理、C8 验收条目核对、C9 29 项交付核对、C10 九项清单合并。

## 最近一次使用的效果

2026-11-30 用于 C10：从 CHALLENGE.md 抽到 7 项，从 challenge.json/yaml 补到 `AGENT.md`，从用户附加要求补到 `AAR.md`，最终 9 项全部落盘，终检 0 遗漏。R̂ = 9 项，R = 9 项，ΔR = 0。

## 迭代改进记录

- v1.0（2026-10-03）：只核对主 Markdown 表格。
- v1.1（2026-11-21）：新增步骤 4，专门扫结构化文件中的隐藏必交项；起因是 C5A 的 `README.md` 只出现在 `required_deliverables`。
- v1.2（2026-11-30）：新增步骤 8，终检时同时扫汉字姓名与占位符；起因是 C10 用户附加约束。
