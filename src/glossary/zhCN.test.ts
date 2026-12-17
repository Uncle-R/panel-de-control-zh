import { describe, it, expect } from "vitest";
import { CATEGORIES, pick, pickTerm } from "./zhCN";
import { CATEGORIES as UPSTREAM_CATEGORIES } from "./data";

describe("Chinese glossary", () => {
  const terms = CATEGORIES.flatMap((c) => c.terms);

  it("covers every upstream category", () => {
    expect(CATEGORIES.map((c) => c.id)).toEqual(UPSTREAM_CATEGORIES.map((c) => c.id));
  });

  it("covers every upstream term", () => {
    const upstream = UPSTREAM_CATEGORIES.flatMap((c) => c.terms).map((t) => t.id);
    expect(terms.map((t) => t.id).sort()).toEqual([...upstream].sort());
  });

  it("has a non-empty Chinese title for each category", () => {
    for (const c of CATEGORIES) {
      expect(c.zhCN.trim()).not.toBe("");
      expect(c.zhCN).not.toBe(c.en);
    }
  });

  it("has a Chinese name and explanation for each term", () => {
    for (const t of terms) {
      expect(t.termZhCN.trim()).not.toBe("");
      expect(t.zhCN.trim()).not.toBe("");
      expect(t.zhCN).not.toBe(t.en);
    }
  });

  it("uses unique Chinese term names", () => {
    const names = terms.map((t) => t.termZhCN);
    expect(new Set(names).size).toBe(names.length);
  });

  it("does not use em dashes in Chinese text", () => {
    const chinese = CATEGORIES.flatMap((category) => [
      category.zhCN,
      ...category.terms.flatMap((term) => [term.termZhCN, term.zhCN]),
    ]);

    expect(chinese.some((value) => value.includes("—"))).toBe(false);
  });

  it("returns the Chinese text for the Simplified Chinese locale", () => {
    const battery = terms.find((t) => t.id === "battery-health");
    expect(pickTerm(battery!, "zh-CN")).toBe("电池健康度");
    expect(pick(battery!, "zh-CN")).toBe(battery!.zhCN);

    const power = CATEGORIES.find((c) => c.id === "power");
    expect(pick(power!, "zh-CN")).toBe("功率与电池");
  });

  it("keeps the other languages untouched", () => {
    const tdp = terms.find((t) => t.id === "tdp");
    expect(pick(tdp!, "en")).toBe(tdp!.en);
    expect(pickTerm(tdp!, "es")).toBe(tdp!.term);
    expect(pickTerm(tdp!, "it")).toBe(tdp!.termIt);
    expect(pickTerm(tdp!, "de")).toBe(tdp!.termDe);
    expect(pickTerm(tdp!, "pt-BR")).toBe(tdp!.termPtBR);
    expect(pickTerm(tdp!, "fr")).toBe(tdp!.termFr);
  });
});
