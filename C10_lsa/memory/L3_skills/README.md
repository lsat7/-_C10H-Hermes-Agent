# L3 Skill — 记忆层指针

本目录是 KSTAR 四层记忆中 **L3 Skill** 的固定入口，对应 CHALLENGE.md 第 217–229 行示例中的 `memory/L3_skills/`。

规范 Skill 库放在仓库根目录的 `lsa_C10_skills/`，不在此处重复存放，避免出现两套会漂移的副本。加载顺序：

1. 先读本文件，确认 L3 的位置与状态；
2. 再读 `../../lsa_C10_skills/README.md` 的索引；
3. 按任务命中具体 `../../lsa_C10_skills/<skill-name>/SKILL.md`。

## 当前可用 Skill

| Skill | 路径 | 状态 |
|---|---|---|
| `requirement-audit` | `../../lsa_C10_skills/requirement-audit/SKILL.md` | available |
| `evidence-based-aar` | `../../lsa_C10_skills/evidence-based-aar/SKILL.md` | available |
| `source-attribution` | `../../lsa_C10_skills/source-attribution/SKILL.md` | available |
| `resilient-publish` | `../../lsa_C10_skills/resilient-publish/SKILL.md` | available |
| `long-running-task` | `../../lsa_C10_skills/long-running-task/SKILL.md` | available |
| `deployment-check` | `../../lsa_C10_skills/deployment-check/SKILL.md` | available |

## 维护规则

- 新增 Skill：在 `lsa_C10_skills/` 建目录与 `SKILL.md`，再更新 `lsa_C10_skills/README.md` 和本表。
- 淘汰 Skill：在 `SKILL.md` 标记 `deprecated` 并写明原因；本表同步改状态，不直接删除历史文件。
- 本目录只做指针，不复制 Skill 正文；避免“两份内容不一致”成为新的维护负担。
