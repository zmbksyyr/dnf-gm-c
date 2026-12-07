# 贡献指南

治理与重构在 `governance/cleanup` 分批提交，评审通过后合并到 `main`。每个提交只处理一个改动。

提交标题用 `type(scope): subject`。type 可选 `feat`、`fix`、`refactor`、`style`、`perf`、`test`、`docs`、`build`、`ci`、`chore`。正文写明原因、范围和验证结果；无自动化覆盖时写 `无自动化覆盖，验证方式=...`。

复用标准库和已有依赖。删除代码前检查全库引用、构建和测试。结构调整保持原行为。合并文档时在文首标注来源，原文存入 `docs/archive/`。

## 提交前检查

```powershell
tools\build.bat                  # 需要 zig；-Werror 兜住编译期问题
.\DNF_GM.exe --selftest          # CI 唯一自动化步骤
python tools\regress.py          # 需要真实库与桌面；skip 不计失败
python tools\db_integration.py --build
```

汇报回归结果时必须写明 **跑了哪些用例、skip 几个、skip 原因**；`src/` 之外的口令/调试输出多为契约，不要批量删。

## 不动的区域

- Win32 消息循环与 `wnd_proc` 分支顺序（`src/main.c`）
- 事务边界与 `FOR UPDATE` 锁序（`db.c`、`db_admin.c`、`db_mail.c`）
- 桥接协议列名：`src/gm_bridge.lua` 与 `src/db_online.c` 的字段名
- `src/mysql.c` 自带 MySQL 文本协议（单 exe 零依赖的前提）
- `src/ui.h` 的隐式连续控件编号
