# GM 审查与联调记录

历史实测按账号归属、在线存档和恢复三条线查阅。操作限制见[使用说明](../README.md)，字段和事务依据见[项目知识](knowledge.md)。原始失败、复跑结果、SQL 对照及现场收据保存在[完整审查记录](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md)。

## 在线修改

| 范围 | 验证与使用边界 |
|---|---|
| 活跃角色与存档 | GM 以游戏端确认的频道、角色和存档回执判定成功。残留在线标记、排队和数据库写入需分别核对。[独立桥接及心跳](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L113) |
| 点券、金币与复活币 | 入账和刷新分开判断，遇到部分到账先读回。两端各执行 16 次余额调用，14 次确认、2 次拒绝；覆盖并发累加和重登。[余额、通知与恢复](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L958) |
| 疲劳、技能点 | 疲劳保存的是消耗量，方向以 11 月 30 日更正为准。SP/TP 受 16 位通知限制，QP 使用 32 位。[疲劳更正](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L233) · [SP/TP](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L217) |
| 等级、PVP、装备、任务 | 等级由匹配 PVF 提供经验曲线。各操作分别核对所属角色、写入、通知和重登；任务奖励还需在游戏内领取。[等级与 PVP](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L592) · [任务](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L49) · [负重与装备](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L128) |

## 离线修改与恢复

六类容器、职业、宠物、时装、改名与克隆均在写入时重查归属和登录状态。金库初始容量和副职业上限取匹配 PVF。各项的表、锁序、幂等和故障回滚分别记录。[容器与克隆](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L732) · [备份与金库](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L781) · [邮件与副职业](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L865)

## 原 ELF 联调与中文修复（2026-11-18）

原游戏的存储字节、数据库连接编码和客户端显示分别核对。Windows GM 连接 Linux 数据库的结果只覆盖实际测试的路径。[原 ELF 与编码记录](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L305)

## 资源、命令行与数据库回归

- 真实 PVF 校准覆盖名称、类型、容量与解密。CLI 在普通路径、中文空格路径和含选项字样的路径输出了相同的 411295 条清单。[资源校准](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L447) · [CLI 回归](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L930)
- 11 月 21 日 Windows 数据库副本初跑 85 项，74 通过、1 失败、10 跳过；修正断言并准备附件后邮件专项 7 项通过。Linux 数据库副本 81 通过、4 跳过。两端各 330 张基表还原校验一致。[完整结果与跳过原因](https://github.com/zmbksyyr/dnf-gm-c/blob/75b256f01ff2fb2212b2e14ffe9898efdfb1c34b/docs/audit.md?plain=1#L930)
- 11 月 23 日的余额联调核对了存档、重登和单项通知，其他在线修改、完整客户端显示和整服负载另计。收据为 `x/acceptance-20261121/native-skill-semantics/gm-online-stage-audit.json`。
