/**
 * 0.121.0 新增或改写的文案（从西班牙语基准同步）。
 * 单独成文件，避免与上游热点词典产生合并冲突。
 */
export const zhCN_0121_ADDITIONS: Record<string, string> = {
  "tdp.conflict.disable": "禁用 {name}",
  "tdp.conflict.leave": "不使用 Panel de Control 控制 TDP",
  "tdp.conflict.plugin.desc": "也可以管理 TDP。",
  "tdp.conflict.take.left": "仍在运行：{names}。请在“功耗”中或从 Decky 关闭它们。",
  "tdp.control.panel": "由 Panel de Control 控制 TDP",
  "tdp.ownership.elsewhere": "当前由其他程序管理功耗。等 Panel de Control 重新接管后，这里选择的数值才会生效。",
  "tdp.ownership.untouched": "Panel de Control 保持当前功耗不变。选择一个数值即可由它管理功耗。",
  "tdp.ownership.yielded": "有程序一直在改动功耗，而你安装的另一个插件也能管理它。在你选定由谁负责之前，Panel de Control 已停止纠正功耗。",
  "up.error.external_conflict": "原位置出现了新文件。备份副本已保留。",
  "up.error.external_failed": "无法移动该模组的文件",
  "up.error.external_half_moved": "只移动了模组的一部分。请腾出空间后重试",
  "up.error.external_locked": "请先移除 Panel de Control 的升频器",
  "up.error.external_missing": "该模组已不在游戏中",
  "up.external.confirm.body": "将从此游戏中移除，并保留一份副本，方便你随时放回。游戏本身可能也会用到的文件会留在游戏目录中。",
  "up.external.confirm.title": "移除 {name}？",
  "up.external.helixsr": "需使用其自带的安装程序移除。",
  "up.external.linked": "游戏目录是链接。请手动移除该模组。",
  "up.external.locked": "要更改它们，请先移除 Panel de Control 的升频器。",
  "up.external.remove": "移除",
  "up.external.restore": "放回",
  "up.external.saved": "已移除。已保留一份副本。",
  "up.external.savedLinked": "已移除。游戏目录是链接：副本仍安全保留。",
  "up.external.title": "外部模组",
  "up.external.unknown": "无法识别。它可能是游戏自带的一部分。",
  "up.fg.hdr": "HDR",
  "up.fg.hdrHint": "显示游戏的 HDR。若显示异常，请将其关闭",
  "up.launch.repaired": "缺少生成帧所需的文件。Panel de Control 已将其补回。",
  "up.lsfg4.intel": "在 Intel 显卡上可能大幅降低 FPS。Mako 或 Lossless Scaling 3.1 表现更好",
};
