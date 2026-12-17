import { describe, expect, it } from "vitest";

import { SUPPORTED_LANGUAGES } from "../i18n/languages";
import { PRESENTATIONS, themeCoverFor, themeDescriptionFor, themeTaglineFor, themeTaglineWraps } from "./themePresentation";
import type { PublishedThemeRelease } from "./remotePublication";

function release(catalogId: string, cssLoaderName: string): PublishedThemeRelease {
  return {
    catalogId,
    cssLoaderName,
    description: { es: "Descripción publicada.", en: "Published description.", it: "Descrizione pubblicata." },
  } as PublishedThemeRelease;
}

describe("themeCoverFor", () => {
  it("gives each Hooandee theme its own cover", () => {
    const gallery = themeCoverFor(release("hooandee-gallery", "Hooandee Gallery"));
    const atlas = themeCoverFor(release("hooandee-luminous-atlas", "Hooandee Luminous Atlas"));
    const eclipse = themeCoverFor(release("hooandee-eclipse", "Hooandee Eclipse"));
    const vida = themeCoverFor(release("hooandee-vida", "Hooandee Vida"));
    const cromo = themeCoverFor(release("hooandee-cromo", "Hooandee Cromo"));
    const blades = themeCoverFor(release("hooandee-blades", "Hooandee Blades"));

    expect(gallery).toBeTruthy();
    expect(atlas).toBeTruthy();
    expect(eclipse).toBeTruthy();
    expect(vida).toBeTruthy();
    expect(cromo).toBeTruthy();
    expect(blades).toBeTruthy();
    expect(new Set([gallery, atlas, eclipse, vida, blades, cromo]).size).toBe(6);
  });

  it("gives no cover to an unknown theme or one whose identity does not match", () => {
    expect(themeCoverFor(release("someone-else", "Hooandee Luminous Atlas"))).toBeUndefined();
    expect(themeCoverFor(release("hooandee-luminous-atlas", "Other Name"))).toBeUndefined();
  });
});

describe("themeDescriptionFor", () => {
  it("requires every original language and checks placeholders in existing translations", () => {
    for (const presentation of Object.values(PRESENTATIONS)) {
      for (const field of [presentation.description, presentation.tagline]) {
        for (const lang of SUPPORTED_LANGUAGES) {
          const value = field[lang];
          if (lang === "zh-CN" && value === undefined) continue;
          expect(value?.trim()).toBeTruthy();
          expect(value?.match(/\{\w+\}/g) ?? []).toEqual(field.en.match(/\{\w+\}/g) ?? []);
        }
      }
    }
  });

  it("falls back to local English before published text when Chinese fields are missing", () => {
    const theme = release("hooandee-cromo", "Hooandee Cromo");
    const presentation = PRESENTATIONS[theme.catalogId];
    const description = presentation.description as { "zh-CN"?: string };
    const tagline = presentation.tagline as { "zh-CN"?: string };
    const savedDescription = description["zh-CN"];
    const savedTagline = tagline["zh-CN"];
    try {
      delete description["zh-CN"];
      delete tagline["zh-CN"];
      expect(themeDescriptionFor(theme, "zh-CN")).toBe(presentation.description.en);
      expect(themeTaglineFor(theme, "zh-CN")).toBe(presentation.tagline.en);
    } finally {
      if (savedDescription === undefined) delete description["zh-CN"];
      else description["zh-CN"] = savedDescription;
      if (savedTagline === undefined) delete tagline["zh-CN"];
      else tagline["zh-CN"] = savedTagline;
    }
  });
  const hooandee = [
    ["hooandee-cromo", "Hooandee Cromo"],
    ["hooandee-blades", "Hooandee Blades"],
    ["hooandee-vida", "Hooandee Vida"],
    ["hooandee-duo", "Hooandee Duo"],
    ["hooandee-gallery", "Hooandee Gallery"],
    ["hooandee-luminous-atlas", "Hooandee Luminous Atlas"],
    ["hooandee-eclipse", "Hooandee Eclipse"],
  ] as const;

  it("describes every Hooandee theme in every language from one place", () => {
    for (const [catalogId, cssLoaderName] of hooandee) {
      const lines = SUPPORTED_LANGUAGES.map((lang) => themeDescriptionFor(release(catalogId, cssLoaderName), lang));
      for (const line of lines) expect(line).not.toMatch(/published|publicada|pubblicata/i);
      const translatedLines = SUPPORTED_LANGUAGES
        .filter((lang) => PRESENTATIONS[catalogId].description[lang] !== undefined)
        .map((lang) => themeDescriptionFor(release(catalogId, cssLoaderName), lang));
      expect(new Set(translatedLines).size).toBe(translatedLines.length);
    }
  });

  it("keeps the published text for themes that are not Hooandee's or whose identity does not match", () => {
    expect(themeDescriptionFor(release("someone-else", "Someone"), "es")).toBe("Descripción publicada.");
    expect(themeDescriptionFor(release("someone-else", "Someone"), "de")).toBe("Published description.");
    expect(themeDescriptionFor(release("hooandee-eclipse", "Other Name"), "it")).toBe("Descrizione pubblicata.");
  });
});

describe("themeTaglineFor", () => {
  const hooandee = [
    ["hooandee-cromo", "Hooandee Cromo"],
    ["hooandee-duo", "Hooandee Duo"],
    ["hooandee-gallery", "Hooandee Gallery"],
    ["hooandee-luminous-atlas", "Hooandee Luminous Atlas"],
    ["hooandee-eclipse", "Hooandee Eclipse"],
    ["hooandee-vida", "Hooandee Vida"],
    ["hooandee-blades", "Hooandee Blades"],
  ] as const;

  it("keeps localized taglines within the card’s line budget", () => {
    for (const [catalogId, cssLoaderName] of hooandee) {
      for (const lang of SUPPORTED_LANGUAGES) {
        if (lang === "zh-CN" && PRESENTATIONS[catalogId].tagline[lang] === undefined) continue;
        const theme = release(catalogId, cssLoaderName);
        const line = themeTaglineFor(theme, lang);
        expect(line).not.toMatch(/published|publicada|pubblicata/i);
        expect(line.length).toBeLessThanOrEqual(themeTaglineWraps(theme) ? 96 : 48);
      }
    }
  });

  it("falls back to the published description for other themes", () => {
    expect(themeTaglineFor(release("someone-else", "Someone"), "es")).toBe("Descripción publicada.");
    expect(themeTaglineFor(release("hooandee-duo", "Other Name"), "en")).toBe("Published description.");
  });
});
