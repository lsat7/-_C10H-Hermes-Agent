---
name: resilient-publish
description: 当 git push 或外部 API 因代理、空仓库、凭证受限失败时，切换到可验证的等价提交路径
---

# Skill: resilient-publish

## What（做什么）

在网络或权限受限时，仍能完成可验证的交付：判断失败类型，选择等价路径，保留证据，不泄漏凭证。

## When to Use（什么时候用）

- `git push` 返回 502、超时、CONNECT tunnel failed
- 目标仓库为空，Git Data API 建 blob 返回 409
- 大文件下载/上传被截断
- 需要证明远端内容与本地逐字节一致

## Input（输入）

- 目标仓库/服务地址
- 本地待提交路径
- 可用凭证的作用域（只读/写/无）
- 错误原文

## Steps（步骤）

1. 先测 `api.github.com` 与 `github.com` 的连通性，区分「代理拦截」与「凭证错误」。
2. 若 git 智能 HTTP 不通但 API 可达：改用 Git Data API（blob → tree → commit → ref）。
3. 若仓库为空：先用 Contents API 写首个 README 建立初始 commit，再走 Git Data API。
4. 中文路径用 `urllib.parse.quote(rel, safe="/")` 编码。
5. 令牌只经环境变量传入；不得写入脚本、remote URL、提交信息或日志。
6. 大文件不用 Contents API 拉取整体验证；用 git blob SHA 比对。
7. 提交后用递归树核对文件数、中文路径、`truncated=false`。
8. 把失败原文、绕行方式、验证结果写入 AI 日志与 AAR。

## Tools（需要什么工具）

- git / curl / Python 标准库
- GitHub REST API（Contents、Git Data）
- Grep / SHA256 校验

## Output（输出）

- 远端提交 SHA 与验证结论
- 失败与绕行记录
- 0 凭证泄漏的确认

## 使用次数记录

- 累计 8 次。代表任务：C2A、C4、C4A、C4B、C4C、C4D、C5 推送排障，C7 2026-11-30 通过 Git Data API 提交 15 个文件。

## 最近一次使用的效果

2026-11-30 C7 交付包上传：git 通道 502，改用 Git Data API 完成 15 文件上传，提交 `b6ea39a8365927700d9b899b7e14fdf0667f9666`，远端树 18 项，令牌零落盘。R̂ = 上传成功且无泄漏，R = 上传成功且无泄漏，ΔR = 0。

## 迭代改进记录

- v1.0（2026-10-04）：只记录 Git Data API 四步。
- v1.1（2026-10-05）：新增空仓库需先用 Contents API 初始化的判断。
- v1.2（2026-11-30）：新增大文件用 git blob SHA 而非下载整体验证；起因是 C4D 16MB 视频拉取出现 `IncompleteRead`。
