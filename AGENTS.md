# AI Rules

- 文档按 UTF-8 读取，中文不是乱码。PowerShell 5.1 的 `Get-Content` 默认按 ANSI 解码，读中文请加 `-Encoding utf8` 或改用 Python。
- 构建：`tools\build.bat`（需要 zig，产物在 `..\_build\DNF_GM_C\`）；自检：`DNF_GM.exe --selftest`。
- 回归：`python tools\regress.py`，需要真实数据库与桌面；`skip` 不计失败，汇报时必须列明 skip 数与原因。
- 单 exe、零运行时依赖是产品前提：不引入第三方库，不重写 `src/mysql.c`。
- 改 DB/UI 前先读 `docs/knowledge.md`；改桥接前先读 `docs/bridge.md`。
- `src/ui.h` 的控件编号、事务锁序、`gm_bridge.lua` 的列名不得顺手改动。
