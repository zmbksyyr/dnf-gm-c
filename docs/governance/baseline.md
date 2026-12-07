# 治理基线（W0）

- 日期：2026-12-07
- 分支：`governance/cleanup`
- 环境：Windows 10 x64 19044 · Python 3.14.6 · Go 1.26.4 · zig 0.17.0
- 记录人：治理执行（提交身份沿用仓库既有 `Codex <codex@openai.com>`）

## 检查结果

| 检查 | 命令 | 结果 | 备注 |
|---|---|---|---|
| 构建 | `tools\build.bat` | **通过** | zig 0.17.0；产物 `..\_build\DNF_GM_C\DNF_GM.exe`（652,800 B） |
| 自检 | `DNF_GM.exe --selftest` | **通过**（exit 0） | 覆盖编码、MD5/SHA1、zlib 往返、物品 blob、PVF 解密、UTF-8 边界 |
| GUI 回归 | `python tools\regress.py` | 未运行 | 需要真实 MySQL 与可交互桌面，本环境不具备；`skip` 不计失败 |
| DB 故障注入 | `python tools\db_integration.py --build` | 未运行 | 需要建表/触发器权限 |

## 结论

`src/` 的编译期问题由 `-Werror` 兜住，纯函数由 `--selftest` 覆盖。
**DB 层与 UI 层在本环境无自动化覆盖**，属于方案定义的"高风险区"：后续改动必须先补最小测试，
或在提交信息中写明验证方式与未覆盖范围，并记录 skip 数与原因。
