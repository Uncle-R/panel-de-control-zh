# Panel de Control（简体中文）

**简体中文** · [Español](README.es.md) · [English](README.en.md)

这是 [Panel de Control](https://github.com/Hooandee/panel-de-control) 的 **Uncle-R 中文发行分支**，由本分支维护中文翻译和适配。插件原作者及原文内容归属 **Hooandee**；下文依据 [README.en.md](README.en.md) 全文翻译，涉及作者开发、测试和反馈的说明均指上游作者。请从本分支的[最新发行版](https://github.com/Uncle-R/panel-de-control-zh/releases/latest)下载安装包。默认首页以本文件为准。

### 文档语言与更新规则

- `README.md`：默认中文说明，自动同步时保留 main 中的内容，不被上游覆盖。
- `README.es.md`：独立的西班牙语说明，随上游 `README.md` 更新。
- `README.en.md`：独立的英文说明，随上游同名文件更新。

英文和西语文档的语言导航会自动适配本分支；上游新功能的中文说明由人工补充，不阻塞插件自动更新。仅上述语言文档及旧中文入口的合并冲突可自动处理，其他文件冲突仍需人工解决。

<p align="center">
  <a href="https://github.com/Uncle-R/panel-de-control-zh/releases/latest"><img src="https://img.shields.io/github/v/release/Uncle-R/panel-de-control-zh?label=最新发行版&color=blue" alt="中文分支最新发行版"></a>
  <a href="https://github.com/Uncle-R/panel-de-control-zh/releases"><img src="https://img.shields.io/github/downloads/Uncle-R/panel-de-control-zh/total?label=下载量&color=brightgreen" alt="中文分支下载量"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/hooandee"><img src="https://img.shields.io/badge/Ko--fi-请作者喝杯咖啡-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
  <a href="https://www.patreon.com/hooandee"><img src="https://img.shields.io/badge/Patreon-支持原作者-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Patreon"></a>
  <a href="https://www.youtube.com/channel/UCDsSJByXklp6xc_WwQJI7Lw/join"><img src="https://img.shields.io/badge/YouTube-成为会员-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
  <a href="https://discord.gg/x2ZNARy"><img src="https://img.shields.io/badge/Discord-加入社区-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://linktr.ee/hooandee"><img src="https://img.shields.io/badge/原作者的所有链接-Linktree-43E660?style=for-the-badge&logo=linktree&logoColor=white" alt="Linktree"></a>
</p>

<h3 align="center">为你的 PC 掌机补上缺少的控制中心。</h3>

Panel de Control 集成在 Steam 的快速访问菜单中，从这里即可控制功耗、风扇、电池、显示、声音、HUD、启动选项，以及彻底改变 Steam 外观的主题。无需退出游戏，也无需打开终端。

Hooandee 负责开发，并在自己拥有的设备上测试每项功能。Panel 不会编造数据：如果设备不允许读取或修改某项内容，对应选项就不会显示；你看到的数值都来自实际读数。

插件基于 [Decky Loader](https://decky.xyz/) 运行。上游提供英语、西班牙语、意大利语、德语、巴西葡萄牙语和法语，本分支提供中文翻译与适配。

## 🎬 视频指南

视频使用西班牙语讲解，YouTube 的自动翻译字幕效果不错。

| [![深入了解 Panel de Control](https://img.youtube.com/vi/sDpXFTxG7NQ/hqdefault.jpg)](https://youtu.be/sDpXFTxG7NQ) | [![如何安装主题](https://img.youtube.com/vi/aENDY4BFcRE/hqdefault.jpg)](https://youtu.be/aENDY4BFcRE) | [![通过 Armada 在 ARM 上运行 Panel](https://img.youtube.com/vi/1BHufGK6nbo/hqdefault.jpg)](https://youtu.be/1BHufGK6nbo) | [![使用 Ambient 播放电视、音乐和背景](https://img.youtube.com/vi/tSKquRbJgeg/hqdefault.jpg)](https://youtu.be/tSKquRbJgeg) |
|:---:|:---:|:---:|:---:|
| **深入了解插件** | **如何安装主题** | **通过 Armada 在 ARM 上运行 Panel** | **电视、音乐和背景** |

## 功能介绍

⚡ **功耗。** 在设备实际支持的范围内调整 TDP，按自己的喜好设置预设，并为每款游戏单独保存配置。自动 TDP 会根据游戏需求增减功耗，让你在达到目标 FPS 的同时避免浪费电量。在手动 TDP 模式下，若 APU 受支持，打开 Boost 即可查看本次会话测得的峰值及当时的持续功耗限制。
在 OneXFly F1 Pro 上，如果 RyzenAdj 在启动时无法读取限制，且 Panel 能识别出唯一的 APU 功耗来源，自动 TDP 就会使用实测功耗。

🌀 **风扇。** 实时显示温度与转速（RPM），还可用手指绘制风扇曲线。随着使用时间增加，插件会学习每款游戏的发热情况，并推荐适合该游戏的曲线。
对于仅报告百分比的风扇，显示该百分比而非 RPM。
在掌机模式下，如果 Panel 能区分 APU 与自带风扇的 AMD 外置显卡（eGPU），监控和风扇曲线就会使用掌机本体的传感器。
在初代 Legion Go 上，如果 APU 温度较低、曲线设定不高于 50%，而风扇仍以 8,500–10,000 RPM 持续运行至少一分钟，Panel 会将控制权交还固件。
在 Steam Deck 上，重置后若曲线要求至少 3,000 RPM，或 APU 达到 85 °C，Panel 会检查风扇是否转动。如果转速持续为零，Panel 会将控制权交还系统。
切换模式时，每个配置都会保留其自定义曲线，返回“自定义”模式时会恢复。
拖动一个控制点不会改变相邻点的位置。如果多个点重叠在右上角，可逐个向左拖开。

🎨 **显示。** 一键切换色彩模式（原生、影院、鲜艳、舒适），也可进行精细调整；支持为 LCD 屏幕提供 OLED 风格效果、定时夜间模式，以及在屏幕支持时启用 HDR。
如果 Panel 为某款游戏启用 HDR 并确认切换成功，退出游戏时会在全局配置要求使用 SDR 的情况下恢复 SDR。

🎧 **声音。** 真正的系统级均衡器，提供预设、十段调节、扬声器与耳机独立曲线、低音增强和音量均衡。

🔋 **系统。** 查看电池健康度、设置充电上限、控制 CPU 和 GPU 频率、精确调整亮度与音量。“下载模式”可让设备以尽可能低的功耗持续下载游戏，屏幕会保持关闭，直到你触碰设备。
唤醒后若在 Panel 中调整亮度，下载模式会在本次会话中记住新的亮度。如果 Steam 支持自适应亮度，可以在亮度滑块旁将其关闭，让手动设置在重启后仍然保留。
在 Snapdragon 设备上，如果两次尝试均未确认成功，之后设备也不再提供充电上限功能，Panel 会发出提示，并允许清除已保存的偏好设置。

📊 **HUD。** 可选择 MangoHud 或 Panel 自带的 HUD，提供 11 个模板、34 种样式，以及完全支持手柄操作的编辑器：自行决定显示哪些指标、显示位置、形状与颜色，并在自己的 Steam 截图上预览。
如果只想显示两个数值，可添加 FPS，再到 **添加 → 温度** 中选择 CPU、GPU 或电池温度。各温度取决于设备提供的传感器，可单独显示而不附带负载或电量百分比。
**电池续航**显示电量、预计剩余时间和电池功率。**会话**显示时钟、本次会话时长和累计游玩时长。紧凑型电池胶囊在接通电源时，会从续航时间切换为充电状态。
在编辑器中还可添加 FPS/W（仅放电时）或相对于 30、40、60 FPS 的帧时间余量。负值表示上一帧未达到目标。
在**测试背景**第一行可选择自动、暗场景或亮场景，也可使用截图或游戏库图片。
当 Steam 要求确认退出游戏时，HUD v2 会隐藏。
在 **HUD v2 → HUD 快捷键**中，按下并松开手柄按钮或键盘按键，即可在不打开菜单的情况下切换 HUD 显示。快捷键适用于所有游戏。如果已启用 HUD，每次会话开始时都会显示。请选择 Steam 和游戏均未占用的快捷键。

🚀 **启动选项。** 将每款游戏的启动选项变成附带通俗说明的开关，包括 FSR4、HDR、缩放等，但只提供当前 Proton 版本支持的选项。
在 Steam 游戏库中打开游戏菜单，即可直接进入**启动选项**或**超分辨率**。
如果看到两套 HUD，可从该游戏的启动选项中移除 MangoHud，然后重新启动游戏。

在 SteamOS 上，游戏页面会显示针对当前游戏构建版本测试过的 Proton 版本。如果该版本已安装，且 Steam 正在自动选择 Proton，就可以在 Panel 中选用它。游戏更新后，仍可使用**恢复自动选择 Proton**。

🎮 **超分辨率。** 星标会标出在该游戏和设备上测试过的模式与模型，即使你选择了其他选项也会保留。例如在 Steam Deck LCD 上，Deep Rock Galactic 标记为 OptiScaler，Resident Evil Requiem 标记为 DLL。
关闭游戏后启用模组。在 Decky 上，Panel de Control 会从 Steam Deck Base 和 GitHub 下载兼容的软件包、校验文件，并安装 Steam 版。如果网站需要你操作，请选择**下载**，将压缩包保存到“下载”文件夹，不要解压。Panel de Control 会检测文件并继续安装。也可选择已有的压缩包。关闭 Eclipse 时会恢复原始文件，同时保留 Steam 更新。
在 Linux 上，可通过“添加模组”为该游戏选择单独的 DLL 文件，或 ZIP、7z、RAR 压缩包。
适用时，“启用”按钮上方会显示游戏内菜单的操作提示。
状态徽章会区分已配置的方案与日志确认的超分辨率方案。当 OptiScaler 记录初始化信息，或确认已创建 DX12 驱动上下文时，会显示版本。
如果日志未写明变体，请通过 OptiScaler 的水印识别 FSR4-i8（INT8）、FSR4-i8-2（RDNA2 INT8）、FSR4L-i8（INT8 Lite）或 FSR3。
在支持 DLSS Frame Generation 的兼容 DirectX 12 游戏中，可将 HelixSR-FG ×2 与 Apex ANR 搭配使用。请在游戏内启用 DLSS Frame Generation。
[OptiScaler 0.9.5 发行说明](https://github.com/optiscaler/OptiScaler/releases/tag/v0.9.5)
在 Linux 上，带有 Vulkan 游戏方案的受支持配置会在“高级”中提供“原生 Vulkan”。该实验性选项使用可用的 Vulkan 驱动，关闭后会恢复 D3D12 桥接。
如果启动选项已启用 GE-Proton 的 FSR 4 或帧生成，Panel 会保留这些设置，直到你确认替换。移除超分辨率组件时，只要你没有自行修改过相关设置，Panel 就会恢复此前被它替换的设置。
选择已安装的游戏即可配置超分辨率和帧生成。列表也能识别安装在其他 Steam 游戏库文件夹中的游戏。
在 Linux 上，如果找不到游戏文件夹，请选择**手动选择 .exe**，并选中该游戏在 Steam 游戏库中的可执行文件。
如果 Lossless Scaling 安装缺少部分文件，“修复”会保留游戏配置。
如果切换回其他工具的配置，Panel 会保存你的 Lossless Scaling 设置，并在重新启用各款游戏时恢复。

在使用 x86-64 Proton 的 Steam 上，Panel 会为受支持构建版本的 Monster Hunter: World 和 Digimon Story Time Stranger 配置 FSR 4.1.2。在 Digimon 中，通过 **Home → DigimonDLSS → Mode** 调整画质。在 Elden Ring 中，导入 [ERSS 6.2.0 压缩包](https://www.patreon.com/huutaiii/posts/erss-v6-free-for-125972766)，即可离线使用 FSR 和帧生成。按 **F1** 打开其设置。

**Windows 上的 Resident Evil 4 Remake。** 关闭游戏，在游戏页面中选择 [UpscalerBasePlugin 1.1.2 ZIP](https://www.nexusmods.com/site/mods/502?tab=files&file_id=2293)，然后再启用超分辨率。请在游戏内关闭 FSR 2。若要调整画质，请关闭游戏，在 Panel 中选择预设，再重新启动游戏。

**Proton 上的 GTA IV: The Complete Edition。** 在构建版本 14009960 上，于“超分辨率”中启用 DLSS-IV。Panel de Control 会安装 DLSS-IV 1.3.0 和 FusionFix 5.1.2，并配合 FSR 与 Vulkan 使用。请从干净的游戏文件夹开始。保持 FusionFix 的抗锯齿关闭。Mako 为可选项。

**Proton 和 Windows 上的 Sparking! ZERO。** 在构建版本 26908194 上，关闭其他注入器，并从游戏卡片下载 [DBSZ Upscaler 1.4.0 主 ZIP 包](https://www.nexusmods.com/dragonballsparkingzero/mods/1551?tab=files&file_id=3903)。该模组默认使用 FSR 4 INT8。如需可选的帧生成，请使用 **F5 → Enable Frame Generation（启用帧生成）**。

对于上述两款游戏，Panel de Control 会添加必需的 Steam 启动选项，并在禁用模组时仅移除自己添加的内容。对于已有的安装，请在游戏关闭时打开游戏卡片。

**Proton 上的 Rogue Trader。** 先启动游戏一次并关闭。在构建版本 27392449 上启用 EnhancedGraphics 2.2。Panel de Control 会下载模组和 NVIDIA DLL，并配置所选的超分辨率方案。兼容前缀必须位于该游戏的 Steam 游戏库中。通过 **Ctrl+F10 → EnhancedGraphics → DLSS** 调整画质。超分辨率组件与模组需要分别禁用。

在 Radeon RX 9000 上，Panel 优先使用 FSR 4.1.2 FP8。如果失败，可选择 INT8。如需使用 **DittoSR 0.7.1**，请选择对应的 OptiScaler 条目。Panel 会等待 DittoSR 确认已处理一帧后，才将其报告为已启用。

在 Linux 上使用 Mako 5.5 时，可为每款游戏选择自然饱和度（Vibrance）、清晰度（Clarity）、棕褐色（Sepia）或黑白（Black and white）效果。修改效果前请关闭游戏。

在 Linux 上，如果其他应用已为游戏配置 Mako，Panel de Control 会单独保存自己的配置。在 Windows 上，如果选择另一个文件夹中的可执行文件，Panel de Control 会先验证新的 OptiScaler 安装，再移除旧安装。在 DLL 模式下，选择可执行文件会保留已安装的库。

在 Linux 上使用 XeFG 时，如果运行时报告的上限低于所选倍率，游戏内视图会显示该上限。Windows 上的 Killer Instinct 会保留其内置 FSR 2，由玩家自行选择替代方案。诊断信息会指出被拒绝的纹理和缺失的运动矢量。

🧹 **清理。** 查看游戏着色器缓存（Shader Cache）与兼容前缀占用的空间，并快速释放。

🌄 **Ambient。** 为主页设置自己的背景，并使用可在游戏中持续播放的音乐、电台、YouTube、Twitch 和电视播放器。详见下文。

✨ **主题。** 直接在 Panel 中安装和更新主题，全面改变 Steam 的外观。Cromo 卡片会展示封面轮播，并说明如何启动游戏或打开游戏详情。抢先体验主题会带有 Early 标签，并通过 ZIP 包安装。兼容主题可在屏幕上显示掌机型号。
在支持的主题中，**游戏详情**分组集中提供各款游戏页面显示内容的相关设置。
如果 Cromo 的封面切换时没有滑动动画，或 Duo 的菜单、加载画面静止不动，请打开“主题”中的盾牌入口，检查 Steam 是否检测到“减少动态效果”。
通过 Decky 启用 Duo 后，Panel 会防止返回快速访问菜单时出现黑屏。使用 Duo 0.9.0 时，应用外观更改期间也会保持主页挂载。

🎮 **控制器（测试版）。** 通过 Handheld Daemon 和 InputPlumber 进行按键映射。在已安装但未启用 InputPlumber 的 Steam Deck 上，可为 L4、L5、R4 和 R5 分配截图或键盘按键，支持全局或按游戏设置。如果 Steam Input 已使用某个按钮，两项操作可能同时执行。
在 Zotac Zone 上，Panel 也能根据 InputPlumber 0.78.0 和 0.79.0 的键位映射识别左侧背键。
在运行 SteamOS 的 Legion Go 2 上，如果 InputPlumber 在开机时丢失控制器并耗尽重试次数，Panel 可在手柄模式且没有游戏运行时，重启该服务一次。

🟪 **配件。** 如果你的 Steam Machine 装有 JSAUX PIXEL 面板，Panel 无需额外安装其他软件即可控制它：显示时钟、动画作品、当前游戏的封面与统计数据、所在城市的天气，以及会对操作作出反应的宠物；还可使用绘画模式，通过手柄创作并制作动画。动画在显示屏上独立播放，因此几乎不会触及其内存。此功能为实验性功能。

🧩 **随心定制。** 调整标签页顺序、隐藏标签页、创建自己的视图并选择强调色。所有功能均可通过手柄操作，更新提示也会自动出现在快速访问菜单中。

## 📺 Ambient

在主页背景中放上自己的照片、视频或游戏美术图；选中某款游戏时，播放它的原声音乐或预告片，并选择两者中哪一个优先。如果封面看不清，可按需模糊或调暗背景，也可添加暗角，自由调整强度。

如果此前选择保留主题背景，可通过**仍然显示我的背景（Show mine anyway）**让 Ambient 重新为 Panel 接管背景，同时保留你的图片和设置。

它也是一个全能播放器：播放本地音乐、地图上的世界各地电台、YouTube、Twitch，或 M3U 列表中的电视频道。将内容加入队列，选择循环或随机播放，然后通过手柄控制的迷你播放器带入游戏。如果 Steam 移除迷你播放器，手柄控制权会返回 Steam，播放则继续。无需用方向键输入链接，只需用手机扫描二维码，再从手机发送链接。

该功能默认关闭，因此在你启用之前，Steam 会保持原样。[视频](https://youtu.be/tSKquRbJgeg)展示了实际效果。

## 📱 也支持 ARM

Panel 不仅适用于 PC。通过 Armada，它也能在 ARM 掌机上运行，识别设备型号和芯片，并且只显示硬件允许控制的项目。[视频](https://youtu.be/1BHufGK6nbo)逐步介绍了配置过程。

功耗旋钮可联动或分别调整 CPU 与 GPU：如果游戏更依赖图形性能，就可以降低 CPU，同时让 GPU 保持较高水平。

如果你拥有 AYN Thor，Panel 还可将下屏用作触控面板，让你在上屏游玩。

## 🪟 也支持 Windows

Panel 正以抢先体验形式登陆 Windows，提供 Xbox Game Bar 小组件和独立应用。主题已可像 Linux 上一样用于 Steam 大屏幕模式，无需 CSS Loader：直接在 Panel 中安装、启用和调整即可。键盘主题用于改变 Steam 屏幕键盘的样式；Windows 自带的触摸键盘保持不变。其他功能区会显示设备实际报告的信息，并逐步开放。在“主题”中还可选择 Panel 自身的外观：玻璃（Glass）、仪表（Instrument）或编辑风格（Editorial）。如果功能未按预期工作，可从“设置”向原作者发送报告。

在**设置 → 更新**中，可阅读发行说明并安装最新版本，不会丢失设置。每日检查为可选项，由你决定何时安装。

在大屏幕模式中使用 Cromo 时，按一次 Xbox 键打开 Game Bar，快速连按两次打开 Steam 菜单。在游戏中，双击会打开暂停菜单。

## 🕹️ 设备兼容性

Hooandee 会在自己拥有的设备上测试所有功能：**Steam Deck LCD 和 OLED、ROG Ally、ROG Ally X、ROG Xbox Ally X、Legion Go、Legion Go S、Legion Go 2 和 MSI Claw 8 AI+**；ARM 设备包括 **AYN Thor、AYN Odin 3、AYN Odin 2 Portal、Retroid Pocket 5、Retroid Pocket Nova 和 Anbernic RG Cube**。

此外也已支持更多设备：OneXFly Apex、GPD Win 5、GPD Win Mini、AOKZOE A1X、MSI Claw A8、MSI Claw 8 EX AI+、OneXPlayer X2 Mini Pro 等，甚至包括台式 PC、Steam Machine，以及运行 Linux 的 PS5。如果你的设备不在列表中，Panel 会检测它能够控制的内容，并据此显示功能。

在 Linux 上，Panel 能识别 **AYANEO FLIP 1S DS**，并在内核通过 `ayaneo_ec` 提供数据时显示风扇 RPM。全新安装时默认启用 TDP 控制，更新会保留已保存的 TDP 设置。请一次只使用一个 TDP 管理工具。自动 TDP 与低电量 TDP 保持功能具有独立设置；自动 TDP 启用时，保持功能不生效。
Panel 使用未修改的 RyzenAdj，无论电池供电还是接通电源，写入的 STAPM、快速 PPT 和慢速 PPT 目标均限制为 25 W。接管前会保存读取到的精确限制，即使这些限制超过 25 W，也能恢复。如果供电来源发生变化或无法确认，在重新确认原供电来源之前，Panel 不会写入已保存的限制。这恢复的是先前保存的快照，并非出厂默认值。CPU、GPU 和风扇控制仍由系统或你已有的工具负责。

## 📦 安装

先安装 [Decky Loader](https://decky.xyz/)，然后：

1. 从 Uncle-R 中文发行分支的[最新发行版](https://github.com/Uncle-R/panel-de-control-zh/releases/latest)下载 `Panel de Control.zip`。
2. 在 Decky 中进入**开发者模式 → 从 ZIP 安装插件（Developer Mode → Install Plugin from ZIP）**，选择该文件。

有新版本时，快速访问菜单中会出现通知。选择**稍后**可将其隐藏，直到下一个版本发布。你仍可随时从**设置**中更新。

## 💬 问题反馈与建议

如果遇到问题或希望添加某项功能，最快的反馈方式是在 Panel 内进入**设置 → 发送报告**，向上游作者反馈。你可以提交问题或建议；Panel 只会附带作者理解问题所需的设备技术信息，不含个人信息。也可在 GitHub 提交[上游 issue](https://github.com/Hooandee/panel-de-control/issues)。填写报告时，可选择受影响的功能区，包括 **UI / 界面**。

如果你拥有原作者没有的设备，你的报告对完善兼容性尤其有帮助。

## 🔒 隐私

用于生成建议的学习数据保存在你的设备上。你可以在“设置”中关闭学习或清除数据。

**设置 → 使用情况分析**默认开启。Panel de Control 会向 PostHog（欧盟）发送功能使用情况、操作结果、错误、设备型号、操作系统、版本、主题，以及是否有游戏正在运行。安装 ID 用于关联各次会话，并让支持人员将会话与主动提交的报告对应起来。如有可用记录，报告会引用自 Panel 启动以来最近一次已发送的会话。游戏名称、报告文本和屏幕录像不会发送给 PostHog。
关闭分析后，排队中的事件会被丢弃，传输也会停止。如果保存失败，本次会话中仍会保持停止传输。请在重启前重试保存。

在 Decky 上，统计数据包括操作时长，以及在可获取时记录的 TDP、启用的核心数、自动 TDP、音频、CPU Boost 和 SMT 的先前值、请求值与观测值。
Panel de Control 将操作分组保存在本地 JSONL 文件中。每个批次会在 15 分钟后发送；如果上下文发生变化、批次达到 128 KB 或发生紧急故障，则会提前发送。
待发送的批次会在重启后保留，已确认的批次会被删除。处理队列时，会丢弃超过七天的批次，并将队列缩减至 5 MB。

如果在 JSAUX PIXEL 显示屏上启用天气场景，Panel 会在该场景开启期间向 Open-Meteo 查询你所选城市的天气。
如果在选择城市时点击“使用我的位置”，Panel 会向 ipwho.is 查询基于 IP 的大致所在城市，仅查询这一次。

> [!WARNING]
> Panel 以 root 权限运行，会修改功耗、温控和固件设置。虽然设计时考虑了故障安全，但使用风险由你自行承担，且不提供任何担保。

## ❤️ 致谢

Hooandee 在使用 Aarron Lee 开发的 [SimpleDeckyTDP](https://github.com/aarron-lee/SimpleDeckyTDP) 后萌生了开发 Panel de Control 的想法。它促使作者打造一个更全面的工具，此后 Panel 走上了自己的发展道路。

也感谢掌机社区分享的一切，尤其是 [Handheld Daemon](https://github.com/hhd-dev/hhd)、[PowerControl](https://github.com/mengmeet/PowerControl)、[Fantastic](https://git.ngram.ca/NG-SD-Plugins/Fantastic)、[PowerTools](https://git.ngni.us/NG-SD-Plugins/PowerTools)、[RyzenAdj](https://github.com/FlyGoat/RyzenAdj)、[decky-steamgriddb](https://github.com/SteamGridDB/decky-steamgriddb)，以及承载这一切的 [Decky Loader](https://decky.xyz/)。许可详情见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 许可

[GPL-3.0](LICENSE) © Hooandee。如果发现安全问题，请按照[安全政策](SECURITY.md)私下告知原作者。
