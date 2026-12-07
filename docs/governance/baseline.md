# 治理基线（W0）

2026-12-07 · `governance/cleanup` · Windows 10 x64 19044 · Python 3.14.6 · Go 1.26.4 · zig 0.17.0

## 检查结果

| 检查 | 命令 | 结果 | 备注 |
|---|---|---|---|
| 构建 | `tools\build.bat` | **通过** | zig 0.17.0；产物 `..\_build\DNF_GM_C\DNF_GM.exe`（652,800 B） |
| 自检 | `DNF_GM.exe --selftest` | **通过**（exit 0） | 覆盖编码、MD5/SHA1、zlib 往返、物品 blob、PVF 解密、UTF-8 边界 |
| GUI 回归 | `python tools\regress.py` | 未运行 | 需要真实 MySQL 与可交互桌面，本环境不具备；`skip` 不计失败 |
| DB 故障注入 | `python tools\db_integration.py --build` | 未运行 | 需要建表/触发器权限 |

DB/UI 改动应补最小回归，或在提交中记录验证方式、未覆盖范围及跳过数和原因。
