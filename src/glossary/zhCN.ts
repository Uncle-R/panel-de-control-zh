// 中文内容按 ID 与上游目录合并，保留上游的顺序和其他语言。
import type { Lang } from "../i18n";
import {
  CATEGORIES as UPSTREAM_CATEGORIES,
  pick as upstreamPick,
  pickTerm as upstreamPickTerm,
  type GlossaryCategory as UpstreamCategory,
  type GlossaryTerm as UpstreamTerm,
} from "./data";

export interface GlossaryTerm extends UpstreamTerm {
  termZhCN: string;
  zhCN: string;
}

export interface GlossaryCategory extends UpstreamCategory {
  zhCN: string;
  terms: GlossaryTerm[];
}

/** Category titles in Simplified Chinese. */
const CATEGORY_ZH: Record<string, string> = {
  power: "功率与电池",
  image: "画面与流畅度",
  hardware: "芯片内部",
  cooling: "风扇与温度",
  general: "掌机那些事",
};

// 上游新增术语但尚未翻译时先显示原文；覆盖率测试会提示补齐。
const TERM_ZH: Record<string, { term: string; body: string }> = {
  // Power and battery
  tdp: {
    term: "TDP",
    body: "这里指芯片玩游戏时的功率限制，单位是瓦特。给得多，游戏跑起来更顺，但机器会变烫，电量掉得飞快；给得少，机器更凉快、能多玩一会儿，代价是性能上要稍微让一点。这个面板里，你最常动的就是它。",
  },
  watts: {
    term: "瓦特（W）",
    body: "这是衡量功率的单位。你看到「17 W」时，指的是芯片当下消耗的功率。瓦数越高，动力越足，热量也越大。",
  },
  "auto-tdp": {
    term: "自动 TDP",
    body: "不用自己设瓦数，机器会根据每个游戏的需求自行调高调低。激烈的战斗里它就猛冲，安静的菜单里它就收着，于是你不会在不知不觉中白费电量。",
  },
  boost: {
    term: "短时爆发",
    body: "当游戏突然需要更多动力时，比如走进新区域或读取存档，它会给出几秒钟的高功率输出。这样你能立刻感到一股推力，又不用把功耗一直维持在高位。",
  },
  "charge-limit": {
    term: "充电上限",
    body: "你可以让机器充到某个上限就停，比如 80%，而不是一直充到满。电池最怕长期满电，如果你平时都是插着电玩，这一项有助于减缓电池老化。",
  },
  "battery-health": {
    term: "电池健康度",
    body: "它表示电池充满后的容量与全新时相比还剩多少。电池会随使用而衰减，显示 90% 表示满充容量约为全新时的 90%；实际续航还取决于游戏和功耗。",
  },

  // Image and smoothness
  fps: {
    term: "FPS（帧率）",
    body: "每秒帧数，也就是游戏每秒给你画多少张画面。数字越高，一切动起来越顺。60 帧时手感像抹了黄油，掉到 30 帧以下就开始卡顿、让人烦躁。",
  },
  fsr: {
    term: "FSR",
    body: "AMD 的超分辨率技术：先以较低分辨率渲染，再重建为更清晰的画面，以减轻显卡负担、提高帧率。画质和性能取决于游戏、版本与质量档位；可以使用游戏内支持的功能，或在兼容游戏中通过面板的超分辨率工具配置。",
  },
  dlss: {
    term: "DLSS",
    body: "和 FSR 思路相同，但出自 NVIDIA。它能提高流畅度，画面也几乎依然锐利，不过只能在带 NVIDIA 显卡的机器上运行，而掌机通常不是这样（几乎都用 AMD）。",
  },
  xess: {
    term: "XeSS",
    body: "英特尔的超分辨率技术，通过重建低分辨率画面来提高帧率。实际画质和性能取决于游戏、显卡以及所选的质量档位。",
  },
  "frame-gen": {
    term: "帧生成",
    body: "机器会自己算出补充用的画面，插到真实画面之间，让动作看起来更顺滑。效果可以非常好，但有个代价：要占用一部分图形性能，操作的响应也可能稍微变慢一点。",
  },
  optiscaler: {
    term: "OptiScaler",
    body: "一个社区工具，可以在兼容游戏中替换或接入 FSR、XeSS 等超分辨率技术。面板的超分辨率功能可以帮助安装和配置受支持的游戏，但并非所有游戏都适用。",
  },
  vrr: {
    term: "VRR",
    body: "屏幕会跟着游戏的节奏调整刷新，这样帧率上下跳动时你就不会看到那些难看的撕裂画面。它不会提高你的帧率，但能让画面更干净，玩起来更舒服。",
  },
  refresh: {
    term: "刷新率（Hz）",
    body: "屏幕每秒刷新多少次。90 Hz 的屏幕每秒最多能显示 90 张画面，这个数字越高，游戏看起来可以越顺。",
  },

  // Inside the chip
  apu: {
    term: "APU",
    body: "这是机器的主芯片。它巧妙的地方在于把处理器和显卡合封在一颗里，既省空间又省电，掌机对此尤其受用。",
  },
  cpu: {
    term: "CPU（处理器）",
    body: "机器的大脑。它负责游戏逻辑、物理运算、敌人行为，以及所有不属于「把画面画到屏幕上」的事情。",
  },
  gpu: {
    term: "GPU（显卡）",
    body: "芯片里负责画出你所看到的一切的那部分。玩游戏时它通常是最卖力的那个，所以面板会重点观察它，用来判断你需要多少性能。",
  },
  "cores-threads": {
    term: "核心与线程",
    body: "核心就像处理器的手：手越多，能同时做的事情就越多。线程则是每只手各自的工作通道，有些芯片会给每个核心配两条通道，把性能榨得更尽。",
  },
  smt: {
    term: "多线程（SMT）",
    body: "让一个物理核心同时处理多个线程，提高处理器资源的利用率。开启或关闭后的性能、功耗和发热变化取决于游戏与处理器，并不是关闭就一定更省电。",
  },
  rdna: {
    term: "RDNA",
    body: "这是几乎所有这类掌机里 AMD 显卡技术的名字。每一代（RDNA 2、RDNA 3 等等）都更新、更强。简单说，它就是负责推动图形的那部分的「姓氏」。",
  },

  // Fans and temperature
  "fan-curve": {
    term: "风扇曲线",
    body: "它是一条规则，用来根据机器的温度决定风扇转多快。你可以调得安静一些以减少噪音，也可以调得更激进以便压低温度；面板还能通过观察你的游戏习惯，替你学会一条合适的曲线。",
  },
  rpm: {
    term: "RPM（转速）",
    body: "风扇每分钟转多少圈，也就是它转得多快。RPM 越高散热越好，但噪音也越明显。",
  },
  temp: {
    term: "温度",
    body: "芯片运行时的温度，单位是摄氏度。玩游戏时温度上升完全正常，这正是风扇和 TDP 要管的事：把温度按住，别让机器受罪。",
  },

  // The handheld world
  handheld: {
    term: "掌机（handheld）",
    body: "做成主机形状、可以捧在手里玩的电脑，比如 Steam Deck、ROG Ally 或 Legion Go。它们跑的是真正的 PC 游戏，靠电池供电，带到哪都能玩。",
  },
  decky: {
    term: "Decky Loader",
    body: "它是让你在掌机上安装这类插件的程序。你可以把它理解成一个应用商店，能给 Steam 菜单不断添加新功能。",
  },
  qam: {
    term: "快捷菜单（QAM）",
    body: "就是你在不退出游戏的情况下按一下按钮弹出的那个侧边菜单，在里面调亮度、音量以及安装像这个面板一样的插件。这里就是面板自己的家。",
  },
  telemetry: {
    term: "学习与遥测",
    body: "面板会记录每个游戏的运行表现（温度、功耗、风扇），以便为你推荐最合适的设置。所有数据都留在你的机器里，不会外传，你随时可以把它关掉。",
  },
};

export const CATEGORIES: GlossaryCategory[] = UPSTREAM_CATEGORIES.map((category) => ({
  ...category,
  zhCN: CATEGORY_ZH[category.id] ?? category.en,
  terms: category.terms.map((term) => {
    const zh = TERM_ZH[term.id];
    return {
      ...term,
      termZhCN: zh?.term ?? term.term,
      zhCN: zh?.body ?? term.en,
    };
  }),
}));

export function pick(entry: GlossaryCategory | GlossaryTerm, lang: Lang): string {
  if (lang === "zh-CN") return entry.zhCN;
  return upstreamPick(entry, lang);
}

export function pickTerm(entry: GlossaryTerm, lang: Lang): string {
  if (lang === "zh-CN") return entry.termZhCN;
  return upstreamPickTerm(entry, lang);
}
