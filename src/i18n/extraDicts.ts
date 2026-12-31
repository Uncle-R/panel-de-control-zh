/**
 * Extension point for catalogs that ship outside the main dictionaryfile.
 *
 * Upstream adds a new language by editing `DICTS` in `./index.tsx`, which
 * means every fork that only wants to contribute a translation has to touch
 * the same hot spot and resolve a merge conflict on each language addition.
 *
 * Keeping the extra catalogs here lets a translation ship as a self-contained
 * module: `./index.tsx` spreads `EXTRA_DICTS` into `DICTS`, and a locale can
 * register itself without editing any upstream-owned file.
 */
import type { Lang } from "./languages";

import { zhCN } from "./zhCN";
import { zhCN_UPSCALER_ADDITIONS } from "./zhCNUpscaler";
import {zhCN_MISC_ADDITIONS } from "./zhCNMisc";
import { zhCN_0119_ADDITIONS } from "./zhCN0119";
import { zhCN_0121_ADDITIONS } from "./zhCN0121";
import { ACCESSORIES_STRINGS_ZH_CN } from "./accessoriesZhCN";

const zhCNStrings: Record<string, string> = {
  ...zhCN,
  ...zhCN_UPSCALER_ADDITIONS,
  ...zhCN_MISC_ADDITIONS,
  ...zhCN_0119_ADDITIONS,
  ...zhCN_0121_ADDITIONS,
  ...ACCESSORIES_STRINGS_ZH_CN,
};

export const EXTRA_DICTS = {
  "zh-CN": zhCNStrings,
} satisfies Partial<Record<Lang, Record<string, string>>>;
