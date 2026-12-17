/**
 * Strings added upstream after the initial Chinese translation, outside the
 * upscalerarea: theme health checks, per-game parameters, controller
 * remapping, system settings, TDP reporting and theissue-report categories.
 *
 * Terminology follows the rest of the Chinese catalog.
 */
export const zhCN_MISC_ADDITIONS: Record<string, string> = {
  // Theme health: reduced motion
  "themes.health.reduced_motion.title": "Steam 要求减少动态效果",
  "themes.health.reduced_motion.detail":
    "Steam 要求减少动态效果。若只想在 Duo 中恢复过渡效果，请在 Steam 设置中选择「菜单和加载动画 → 已启用」。如果没有该项，请更新 Duo。",
  "themes.health.cromo_reduced_motion.title": "Steam 已启用减少动态效果",
  "themes.health.cromo_reduced_motion.detail":
    "Steam 表示已启用减少动态效果。Cromo 会直接切换封面而不使用滑动动画，以尊重这一偏好。",
  "themes.action.activated": "主题已启用",

  // Per-game parameters
  "params.duplicateHud":
    "如果你已经在使用 Steam 或 Panel 的 HUD，MangoHud 可能还会再显示一个。更改会在重新打开游戏后生效。",
  "params.removeMangoHud": "从此游戏中移除 MangoHud",

  // Controller remapping
  "mandos.desc.selective":
    "为背键添加快捷操作。如果某个按键在 Steam Input 中已有动作，两者可能会同时触发。",
  "mandos.remap.failed":
    "无法应用该快捷操作。请确认已安装 InputPlumber 后重试。",

  // System settings
  "system.adaptiveBrightness":"自动亮度",
  "system.adaptiveBrightness.desc":
    "Steam 会根据环境光线调整亮度。若要在重启后保持所选亮度，请将其关闭。",
  "system.eco.desc.screenOnly": "下载游戏时降低屏幕功耗。",
  "system.battery.limit.unconfirmed":
    "设备未确认 {percent}% 的充电上限，电池可能仍会继续充电。",
  "system.battery.limit.forget": "清除已保存的充电上限",

  // TDP reporting
  "tdp.boost.gamePeak": "本次对局实测峰值：{watts} W。当时的持续上限：{pl1} W。",
  "tdp.monitor.reactivateFailed":
    "无法重新启用 TDP 控制。请先确认没有其他程序正在控制 TDP，然后重试。",

  //Issue report categories
  "report.cat.ui": "界面",
  "report.cat.accessories": "配件",
};
