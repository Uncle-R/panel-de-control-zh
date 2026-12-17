// @vitest-environment happy-dom
import { cleanup, render } from "@testing-library/react";
import { createElement } from "react";
import { afterEach, describe, expect, it } from "vitest";

import type { HudPiece, HudSnapshot } from "../core/types";
import { PieceView, type LiveSource } from "./pieces";

afterEach(cleanup);

import { HUD_EDITOR_STRINGS } from "./editor/strings";
import { HUD_V2_STRINGS as BASE } from "./strings";

const HUD_V2_STRINGS = Object.fromEntries(Object.entries(BASE).map(([lang, table]) => [lang, { ...table, ...HUD_EDITOR_STRINGS[lang as keyof typeof BASE] }])) as typeof BASE;

describe("custom HUD copy", () => {
  const languages = Object.keys(HUD_V2_STRINGS) as (keyof typeof HUD_V2_STRINGS)[];
  const keys = Object.keys(HUD_V2_STRINGS.es).sort();

  it("覆盖七种语言并保持键名一致", () => {
    expect(languages.sort()).toEqual(["de", "en", "es", "fr", "it", "pt-BR", "zh-CN"]);
    for (const lang of languages) {
      expect(Object.keys(HUD_V2_STRINGS[lang]).sort()).toEqual(keys.filter((key) => lang !== "zh-CN" || key in HUD_V2_STRINGS[lang]));
    }
  });

  it("所有已有译文保留英文词条的全部占位符", () => {
    for (const lang of languages) {
      for (const key of keys) {
        const text = HUD_V2_STRINGS[lang][key];
        if (lang === "zh-CN" && text === undefined) continue;
        const placeholders = (value: string) => (value.match(/\{[^}]+\}/g) ?? []).sort();
        expect(placeholders(text), `${lang}: ${key}`).toEqual(placeholders(HUD_V2_STRINGS.en[key]));
      }
    }
  });

  it.each([
    ["Charging", "hud2.battery.charging", "⚡ "],
    ["Full", "hud2.battery.full", "✓ "],
    ["Not charging", "hud2.battery.idle", ""],
  ])("中文缺失 %s 标签时逐键回退英语", (status, key, prefix) => {
    const chinese = BASE["zh-CN"][key];
    const piece: HudPiece = {
      id: "battery", kind: "metric", metric: "battery_compact", shape: "pill", x: 0, y: 0, anchor: "tl",
      style: { font: "inter", size: 3, color: "#ffffff", opacity: 1, radius: 0, shadow: "none", label: false, unit: false },
    };
    const snapshot: HudSnapshot = {
      at: 0, appid: null, values: { battery_compact: 68 }, series: { frametime: [], fps: [] },
      sources: { fps: "gamescope" }, batteryDetail: { status, seconds: null },
    };
    const source: LiveSource = { latest: () => snapshot, subscribe: () => () => undefined };
    try {
      delete BASE["zh-CN"][key];
      const { container } = render(createElement(PieceView, { piece, source, locale: "zh-CN" }));
      expect(container.textContent).toBe(`68${prefix}${BASE.en[key]}`);
    } finally {
      if (chinese === undefined) delete BASE["zh-CN"][key];
      else BASE["zh-CN"][key] = chinese;
    }
  });
});
