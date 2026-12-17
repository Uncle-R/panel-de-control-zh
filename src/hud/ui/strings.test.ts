import { describe, expect, it } from "vitest";

import { HUD_EDITOR_STRINGS } from "./editor/strings";
import { HUD_V2_STRINGS as BASE } from "./strings";

const HUD_V2_STRINGS = Object.fromEntries(Object.entries(BASE).map(([lang, table]) => [lang, { ...table, ...HUD_EDITOR_STRINGS[lang as keyof typeof BASE] }])) as typeof BASE;

describe("custom HUD copy", () => {
  const languages = Object.keys(HUD_V2_STRINGS) as (keyof typeof HUD_V2_STRINGS)[];
  const keys = Object.keys(HUD_V2_STRINGS.es).sort();

  it("覆盖七种语言并保持键名一致", () => {
    expect(languages.sort()).toEqual(["de", "en", "es", "fr", "it", "pt-BR", "zh-CN"]);
    for (const lang of languages) expect(Object.keys(HUD_V2_STRINGS[lang]).sort()).toEqual(keys);
  });

  it("中文保留英文词条的全部占位符", () => {
    for (const key of keys) {
      const placeholders = (text: string) => (text.match(/\{[^}]+\}/g) ?? []).sort();
      expect(placeholders(HUD_V2_STRINGS["zh-CN"][key]), key).toEqual(placeholders(HUD_V2_STRINGS.en[key]));
    }
  });
});
