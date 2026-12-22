import { describe, expect, it } from "vitest";
import { labelsForPatch, parseThemePatchLabels } from "./themePatchLabels";

describe("独立主题中文标签", () => {
  it("官方标签缺少中文时按主题提供名称和选项", () => {
    const source = parseThemePatchLabels({ Estilo: { name: { en: "Style" }, values: { "Rótulo": { en: "Neon sign" } } } });
    const before = JSON.stringify(source);
    const result = labelsForPatch(source, "Estilo", "zh-CN", "hooandee-neon");
    expect(result.name).toBe("样式");
    expect(result.option("Rótulo")).toBe("霓虹灯牌");
    expect(JSON.stringify(source)).toBe(before);
  });

  it("官方中文优先，缺失的单个选项仍可补译", () => {
    const source = parseThemePatchLabels({ Estilo: { name: { "zh-CN": "作者样式" }, values: { "Rótulo": { "zh-CN": "作者灯牌" } } } });
    const result = labelsForPatch(source, "Estilo", "zh-CN", "hooandee-neon");
    expect(result.name).toBe("作者样式");
    expect(result.option("Rótulo")).toBe("作者灯牌");
    expect(result.option("Chasis")).toBe("机壳");
  });

  it("按主题隔离，不翻译未知主题、配置或新选项", () => {
    expect(labelsForPatch({}, "Estilo", "zh-CN", "third-party").name).toBe("Estilo");
    expect(labelsForPatch({}, "Estilo", "zh-CN", "hooandee-loop").name).toBe("Estilo");
    expect(labelsForPatch({}, "New patch", "zh-CN", "hooandee-neon").name).toBe("New patch");
    expect(labelsForPatch({}, "Estilo", "zh-CN", "hooandee-neon").option("Future")).toBe("Future");
    expect(labelsForPatch({}, "__proto__", "zh-CN", "hooandee-neon").name).toBe("__proto__");
    expect(labelsForPatch({}, "Estilo", "zh-CN", "__proto__").name).toBe("Estilo");
  });

  it("不影响其他语言，并在重新加载主题后保留独立补译", () => {
    expect(labelsForPatch({}, "Estilo", "es", "hooandee-neon").name).toBe("Estilo");
    for (const source of [{}, parseThemePatchLabels({ Estilo: { name: { en: "New style" } } })]) {
      expect(labelsForPatch(source, "Estilo", "zh-CN", "hooandee-neon").name).toBe("样式");
    }
  });

  it.each([
    ["cromo", "Orden de Biblioteca", "Alfabético", "按字母顺序"],
    ["loop", "Trayectoria", "Órbita", "轨道"],
    ["eclipse", "Acento", "Tierra", "地球"],
    ["gallery", "Apariencia", "Oscuro", "深色"],
    ["luminous-atlas", "Forma de las portadas", "Cuadrada", "方形"],
    ["neon", "Estilo", "Rótulo", "霓虹灯牌"],
    ["vapor", "Estilo", "Caldera", "锅炉"],
    ["terciopelo", "Sonido", "Apagado", "关闭"],
    ["lobo-blanco", "Sonido", "Normal", "正常"],
  ])("覆盖 %s 官方稳定主题", (id, patch, option, expected) => {
    expect(labelsForPatch({}, patch, "zh-CN", `hooandee-${id}`).option(option)).toBe(expected);
  });
});
