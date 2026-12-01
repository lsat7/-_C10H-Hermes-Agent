# lsa_C10H_自定义技能

本目录包含三类内容：

1. `SOUL.md`：为 Hermes Agent 编写的持久化人格文件，对应 Level 3 的 SOUL.md 定制要求。
2. `c10h-evidence-audit/`：手动编写的 agentskills.io 兼容技能，用于核验 Hermes 安装状态并生成证据清单。
3. `c10h-deliverable-audit/`：由 Hermes `/learn` 自动生成的技能，用于检查 C10H 交付目录的六项必交文件、命名与 AI 日志。

## 安装到 Hermes

```bash
mkdir -p "$HERMES_HOME/skills/productivity"
cp -r c10h-evidence-audit "$HERMES_HOME/skills/productivity/"
cp -r c10h-deliverable-audit "$HERMES_HOME/skills/productivity/"
cp SOUL.md "$HERMES_HOME/SOUL.md"
```

Windows PowerShell：

```powershell
$home = if ($env:HERMES_HOME) { $env:HERMES_HOME } else { "$env:LOCALAPPDATA\hermes" }
New-Item -ItemType Directory -Force "$home\skills\productivity"
Copy-Item -Recurse .\c10h-evidence-audit "$home\skills\productivity\"
Copy-Item -Recurse .\c10h-deliverable-audit "$home\skills\productivity\"
Copy-Item .\SOUL.md "$home\SOUL.md"
```

安装后在 Hermes 中使用 `/skills` 查看；调用示例：`Use the c10h-deliverable-audit skill to check this folder.`

## 状态（2026-12-01 12:20 更新）

已实际复制到 `%LOCALAPPDATA%\hermes\skills\productivity\`，并执行 `hermes skills list`；两个技能均为 `enabled`。SOUL.md 也已复制到 `%LOCALAPPDATA%\hermes\SOUL.md`，`hermes doctor` 显示 `persona configured`。
