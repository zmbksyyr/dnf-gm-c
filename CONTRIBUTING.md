# 贡献指南

## 分支

- `main` 只接受评审通过的合并，**不直接提交**。
- 治理与重构在 `governance/cleanup` 上进行，按批次提交，一批一个原子提交。

## 提交信息

Conventional Commits：`type(scope): subject`

- type：`feat` / `fix` / `refactor` / `style` / `perf` / `test` / `docs` / `build` / `ci` / `chore`
- scope：受影响的包或文件域
- body 写三件事：**为什么改、影响范围、怎么验证**
- 无自动化覆盖的改动必须写：`无自动化覆盖，验证方式=...`

## 通用规则

- 不新增第三方依赖；标准库或已有依赖能解决的，不引入新包。
- 删除代码前先确认无引用（grep 全库 + 构建 + 测试）。
- 结构调整只搬代码、不改行为；每批改动后跑对应验证。
- 文档合并时在文首标注「合并自 xxx」，原文进 `docs/archive/`。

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
