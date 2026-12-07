# 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循语义化版本。
历史逐条验证记录保留在 git log 与各仓库原有文档中；需要追溯时以提交历史为准。

## [Unreleased]

### Added

- 治理基线：新增 `CONTRIBUTING.md`、`.editorconfig`，建立 `governance/cleanup` 分支与提交约定。
- `tools/check_bridge.py` 与自测：校验 C/Lua 桥接注册表一致，已接入 CI。
<!-- governance-wave -->

### Changed

- PVF 物品名称、类型、堆叠上限与路径共用完整 `.lst` 顺序：主清单优先，扩展清单按路径排序，重复 ID 首条胜出；缓存版本同步升级。
- 在线桥接 C 侧改为按 `src/bridge_proto.h` 的版本表构造 SQL，版本上界只出现一次。
- 日期哨兵收敛为 `GM_TS_NEVER/BAN_FOREVER/ZERO`；解锁全图改为 `{id,diff}` 数组。
- 物品类型的中文名/入库类型/附件类别合并为一张表；PVF 物品路径按目录扫描 `.lst`，不再写死两个文件名。
- README 桥接版本表补齐 v1/v6/v11；`docs/audit.md` 增加目录与"当前结论"提示。
- 删除未使用的宏与 `DNF_GM_CRASH_TEST` 崩溃钩子。
