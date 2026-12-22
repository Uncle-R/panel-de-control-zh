/**
 * Upscaler strings added upstream after the initial Chinese translation.
 *
* Kept in a separate module so the translation stays organised by upstream
 * feature area and is easy to re-sync: `scripts/sync_zh.py` reports every
 * Spanish key that has no Chinese counterpart, and the entries here close
 * those gaps.
 *
 * Terminology follows the rest of the Chinese catalog:Panel de Control is
 * referred to as "Panel de Control", the upscaler as "超分辨率", frame
 * generation as "帧生成", and product names stay in their original Latin
 * spelling.
 */
export const zhCN_UPSCALER_ADDITIONS: Record<string, string> = {
  // Upscaler model and mode
  "up.model.lossy": "有损（与 AMD 不一致）",
  "up.model.tested": "已验证的安装包",
  "up.mode.tested": "已验证的模式",

  // Frame generation: HelixSR-FG and ANR
  "up.fg.pick.anr": "Apex ANR",
  "up.fg.pick.helixsr-fg": "HelixSR-FG ×2",
  "up.fg.hint.helixsr-fg": "Panel 将通过 OptiScaler 10 安装 HelixSR-FG。随后在游戏中启用 DLSS 帧生成。",
  "up.fg.beta": "测试版",
  "up.fg.new": "新增",
  "up.switch.engine": "正在准备 {name}…",
  "up.switch.branch": "正在 Steam 中切换 Lossless Scaling 版本…",
  "up.switch.download": "Steam 正在下载 Lossless Scaling…",
  "up.switch.migrate": "正在将你的游戏迁移到 {name}…",
  "up.switch.restore": "正在恢复之前的 Lossless Scaling 版本…",
  "up.switch.busy": "另一个游戏正在切换 Lossless Scaling 版本。",
  "up.switch.stuck": "Steam 仍在使用另一个 Lossless Scaling 版本。请连接网络后重新选择该选项。",
  "up.switch.moved": "你的另外 {count} 个游戏也已启用 {name}。",
  "up.switch.timeout": "Steam 尚未下载 Lossless Scaling。请重试。",
  "up.switch.offline": "Steam 处于离线状态。",
  "up.lsfg4.unavailable": "你的 Lossless Scaling 不包含 LSFG 4。请在 Steam 中更新。",
  "up.switch.branchFailed": "Steam 无法切换 Lossless Scaling 版本。",
  "up.switch.someFailed": "有 {count} 个游戏无法切换版本。",
  "up.switch.skipped": "有 {count} 个未安装的游戏保持原有设置。重新安装后，请在各自的游戏页面中重新启用。",
  "up.switch.unchecked": "无法检查你的其他游戏。如果某个游戏没有生成帧，请在其游戏页面中重新启用。",
  "up.lsfg4.fallback": "LSFG 4 未能启动：Mako 正在使用自带模型。请更新 Lossless Scaling。",
  "up.reactivate": "重新启用 {name}",
  "up.fg.hint.anr": "Panel 会让游戏保持 OptiScaler 10（必要时使用 FSR 4.1.2）并加入 ANR。随后在游戏中将其作为 DLSS Frame Generation 启用。",
  "up.fg.hint.anrGame": "在游戏的图形设置中将其作为 DLSS Frame Generation 启用。",
  "up.fg.xemfg.arcOnly": "XeMFG ×3/×4 需要 Intel Arc 和 DirectX 12。请使用无边框窗口；所选倍率不会校验生成的帧。",
  "up.fg.xemfg.maxObserved": "XeFG 报告的最大倍率为 ×{maximum}，你请求的是 ×{requested}。它无法统计实际呈现的帧。",
  "up.fg.pick.skyrim": "FSR FG（Community Shaders）",
  "up.fg.skyrimNeedsInstall": "请先启用超分辨率，才能配置该模组的帧生成。",

  // Frame generation errors
  "up.error.helixsr_fg_build": "HelixSR-FG 需要 OptiScaler 10，而当前 GPU 不支持。",
  "up.error.helixsr_fg_layout": "HelixSR-FG 安装包缺少所需文件。",
  "up.error.helixsr_fg_conflict": "该目录中已存在 HelixSR-FG 文件，已为你保留。",
  "up.error.anr_build": "ANR 需要 OptiScaler10，而当前 GPU 不支持。",
  "up.error.anr_layout": "已发布的 ANR 版本改变了格式，旧版本无法继续使用。",

  // Frame generation overlay states
"up.overlay.fgPrepared": "已准备",
  "up.overlay.fgLoaded": "已载入",
  "up.overlay.active": "{provider} 已启用",
  "up.overlay.profile": "配置 {profile}",

  // Native Vulkan
  "up.vulkan.native": "原生 Vulkan",
  "up.vulkan.native.caption": "实验性功能。取决于游戏的 Vulkan 驱动。",
  "up.error.native_vulkan_unavailable": "当前游戏与超分辨率方案组合不支持原生 Vulkan。",
  "up.error.native_vulkan_reinstall": "请保存此设置，之后可使用该 Vulkan 路径重新安装超分辨率方案。",

  // GE-Proton
  "up.ge.fsr": "FSR 4",
  "up.ge.mlfg": "帧生成",
  "up.ge.title": "该设置由 GE-Proton 管理",
  "up.ge.body":"要在 Panel de Control 中使用 {features}，请在本次安装期间关闭 GE-Proton 的该设置。移除超分辨率方案后会恢复，前提是启动选项没有变化。",
  "up.ge.replace": "改用 Panel de Control",
  "up.error.ge_upgrade_conflict": "GE-Proton 已启用该设置。请打开游戏页面选择是否替换。",
  "up.error.ge_upgrade_unreadable": "无法检查 Steam 的启动选项。请检查后重试。",
  "up.error.ge_upgrade_cancelled": "已保留 GE-Proton 的设置。",

  // OptiScaler release channel
  "up.error.optiscaler_release_unsupported": "所选 OptiScaler 发布通道不支持该帧生成版本或配置。",

  // Proton
  "up.proton.tested": "已用 {version} 验证",
  "up.proton.apply": "改用已验证的 Proton",
  "up.proton.reset": "恢复为自动 Proton",
  "up.proton.error": "无法确认该更改。请在 Steam 的「兼容性」中检查。",

  // Manual executable and engine updates
  "up.exe.choose": "手动选择 .exe",
  "up.engine.update": "更新到 {name}",
  "up.engine.downloading": "正在下载 {name}…",
  "up.engine.busy": "请关闭正在使用 {name} 的游戏后重试。",
  "up.engine.gameRunning": "请关闭游戏后重试。",
  "up.engine.updateFailed": "无法下载更新。请重试。",

  // Library and catalog availability
  "up.list.unavailable.unifideck_no_exe":"没有 Panel 可用的可执行文件",
  "up.list.unavailable.unifideck_missing": "未找到游戏文件",
  "up.librariesOffline": "Steam 库不可用：{count}（SD 卡或磁盘未挂载）。Steam 重新识别后，对应游戏会出现在这里。",
  "up.catalogError": "超分辨率方案目录不可用，该功能已停用。",
  "up.recipe.windowsComponentsTool": "游戏中缺少 Visual C++ 2022，且无法自动安装。请安装 protontricks 后重试",

  // Mako
  "up.mako.foreign": "此游戏使用的是 Mako 插件的那套配置，与 Panel de Control 不兼容。",
  "up.mako.foreignHdr": "此游戏的 HDR 来自该插件。",
  "up.mako.usePanel": "改用 Panel de Control",
  "up.mako.hdr": "HDR",
"up.mako.hdrHint": "通过 Mako 显示游戏的 HDR。若显示异常，请将其关闭。",
  "up.mako.shaders": "Mako 视觉效果",
  "up.mako.shadersHint": "重启游戏后生效视觉效果。",
  "up.mako.shadersCloseGame": "请关闭游戏以准备视觉效果。",
  "up.mako.shaders.effect": "特效",
  "up.mako.shaders.vibrance": "鲜艳度",
  "up.mako.shaders.clarity": "清晰度",
  "up.mako.shaders.sepia": "棕褐色",
  "up.mako.shaders.monochrome": "黑白",
  "up.mako.fgMode": "MAKO FG 模式",
  "up.mako.fgMode.quality": "画质",
  "up.mako.fgMode.balanced": "平衡",
  "up.mako.fgMode.performance": "性能",
  "up.mako.fgMode.extra-performance": "极致性能",

  // Status and fallback
  "up.status.loadedNeedsMod": "OptiScaler 已载入，但缺少该游戏要求的模组，没有可放大的内容。Wiki 页面会标明是哪一个。",
  "up.input.activate": "在游戏中选择 {input}。",
"up.input.gameFsrMako": "在游戏中使用 AMD FSR。DLSS 可能导致画面全黑。若要生成帧，请在 Panel de Control中选择 Mako，并关闭游戏自带的帧生成。",
  "up.autoRepair.success": "游戏更新后，Panel 已重新安装超分辨率方案。",
  "up.autoCorrection.release":"由于旧版本在此游戏中失效，Panel 已切换 OptiScaler 版本。",
  "up.autoCorrection.vulkan": "由于FSR 4 无法接收画面，Panel 已启用原生 Vulkan。",
  "up.autoCorrection.vulkanExhausted": "原生 Vulkan 未能解决此游戏的问题。",
  "up.autoCorrection.exhausted": "所有 OptiScaler 版本在此游戏中均无法工作。",
  "up.fallback.fsr3Active": "{to} 已启用 · 配置 {from}",
  "up.fallback.reason.fsr3_active":"日志确认 FSR 3 已初始化",

  // Quality
  "up.quality.useGame": "使用游戏的画质",
  "up.quality.useGameCaption":"游戏的预设和 OptiScaler 菜单共同决定分辨率",

  // Lossless Scaling on ARM
  "up.lsfg.armNoLayer": "在 ARM64 上没有可安装的 lsfg-vk 层。请先安装原生 Vulkan 层 v1",

  // Game-specific notices
  "up.notice.rdr2Dx12": "在「设置→ 图形」中把图形 API 设为 DirectX 12，并启用 AMD FSR 2。",
  "up.notice.warframeDx12": "Warframe 默认以 DirectX 11 启动，而放大器在该模式下会黑屏。在其启动器中打开 Settings，把 Graphics API 设为 DirectX 12；随后在游戏的 Options → Video 中把 Upscaling Method 设为 DLSS",

  // Mods
  "up.mod.add": "添加模组",
  "up.mod.title": "游戏模组",
  "up.mod.named": "模组 {name}",
  "up.mod.required": "放大所必需",
  "up.mod.state.ready": "就绪",
  "up.mod.state.pending": "等待中",
  "up.mod.state.active": "已部署",
  "up.mod.state.removing": "正在移除",
  "up.mod.waitingCaption": "文件进入「下载」文件夹后才会自动添加",
  "up.mod.downloading": "正在下载… {size} MB",
  "up.mod.password": "文件密码",
  "up.mod.usePassword":"使用密码",
  "up.mod.apply": "重新安装以应用",
  "up.error.mod_password": "该文件有密码保护：密码在模组页面上",
  "up.error.mod_password_wrong": "密码与该文件不符",
  "up.error.mod_conflict": "该模组自带 OptiScaler 文件：请使用不含 OptiScaler 的版本",
  "up.error.mod_layout": "该模组的文件分散在游戏目录中，请手动安装",
  "up.error.mod_unsafe": "该文件包含无效路径，或体积过大",
  "up.error.mod_unreadable": "无法读取该文件",
  "up.error.watch_expired": "15 分钟内「下载」文件夹没有收到文件。请重新下载或手动选择文件",
  "up.error.transition_interrupted": "一次未完成的安装被撤销了。请重新应用。",
  "up.error.skyrim_dependencies": "请安装缺失的模组，然后重新启用 FSR。",
  "up.error.mod_launch_conflict": "请检查 Steam 的启动选项，然后重新启用超分辨率方案。",

  // User files
  "up.userFile.name.skyrim-engine-fixes": "Engine Fixes（第一部分）",
  "up.userFile.name.skyrim-engine-fixes-preloader": "Engine Fixes（第二部分）",
  "up.userFile.info.skyrim-engine-fixes": "适用于 Skyrim 1.7.99 的测试版",
  "up.userFile.info.skyrim-engine-fixes-preloader": "预加载器",

  // Eclipse mod
  "up.eclipse.enable": "启用 Eclipse 模组",
  "up.eclipse.disable": "停用 Eclipse 模组",
  "up.eclipse.older": "该模组针对游戏的较早版本，仍可试用。",
  "up.eclipse.changed": "安装内容已变化。请先停用该模组再重试。",
  "up.eclipse.failed": "无法应用更改。请检查模组文件和可用空间。",
};
