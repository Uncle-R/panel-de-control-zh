/**
 * Ambient (Dynamic Game Backgrounds) strings added upstream afterthe
 * initial Chinese translation: background filters and per-game audio source
 * selection.
 *
 * Terminology follows therest of the Chinese catalog: Apple Music stays in
 * its original Latin spelling, matching the existing ambient entries.
 */
export const zhCN_AMBIENT_ADDITIONS: Record<string, string> = {
  // Background filters
  "ambient.filters.title": "背景滤镜",
  "ambient.filters.blur": "模糊",
  "ambient.filters.dim": "变暗",
  "ambient.filters.vignette": "暗角",
  "ambient.filters.off": "已关闭",
  "ambient.filters.desc": "柔化并压暗背景，让前景内容更易阅读。",

  // Per-game audio source
  "ambient.game.audio": "游戏的音频来源",
  "ambient.game.audio.auto": "自动",
  "ambient.game.audio.trailerFirst":"优先预告片",
  "ambient.game.audio.musicOnly": "仅 Apple Music",
  "ambient.game.audio.trailerOnly": "仅预告片",
  "ambient.game.audio.auto.desc": "播放 Apple Music 曲目；若没有则播放预告片的声音。",
  "ambient.game.audio.trailerFirst.desc": "播放预告片的声音；若游戏没有预告片，则播放 Apple Music 曲目。",
  "ambient.game.audio.musicOnly.desc": "只播放 Apple Music 曲目；没有曲目时预告片保持静音。",
  "ambient.game.audio.trailerOnly.desc": "只播放预告片的声音；需要游戏自身的预告片处于启用状态。",

  // Trailers
  "ambient.game.trailers.covered":
    "只要主题的背景处于优先位置，预告片就不会播放。若要观看，请选择「仍要显示我的」。",
};
