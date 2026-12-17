var fs = require("fs");
var path = require("path");
var base = "";
var problems = [];

var touched = [
  "src/i18n/index.tsx",
  "src/i18n/extraDicts.ts",
  "src/i18n/languages.ts",
  "src/i18n/detect.ts",
  "src/components/LanguageSelector.tsx",
  "src/i18n/zhCN.ts",
  "src/i18n/zhCNUpscaler.ts",
  "src/i18n/zhCNMisc.ts",
  "src/i18n/accessoriesZhCN.ts",
  "src/ambient/ui/stringsZhCN.ts",
  "src/ambient/ui/stringsZhCNAdditions.ts"
];

touched.forEach(function(rel) {
  var text = fs.readFileSync(base + rel, "utf8");
  var re = /from\s+"(\.[^"]+)"/g;
  var m;
  while ((m = re.exec(text)) !== null) {
    var target = path.join(path.dirname(base + rel), m[1]);
    var ok = fs.existsSync(target) || fs.existsSync(target +".ts") || fs.existsSync(target + ".tsx");
    if (!ok) problems.push("UNRESOLVED IMPORT " + rel + " ->" + m[1]);
  }
});
console.log("1. import resolution: done");

var pairs = [
  ["src/i18n/zhCN.ts", "zhCN"],
  ["src/i18n/zhCNUpscaler.ts", "zhCN_UPSCALER_ADDITIONS"],
  ["src/i18n/zhCNMisc.ts", "zhCN_MISC_ADDITIONS"],
  ["src/ambient/ui/stringsZhCN.ts", "zhCN"],
  ["src/ambient/ui/stringsZhCNAdditions.ts", "zhCN_AMBIENT_ADDITIONS"],
  ["src/i18n/accessoriesZhCN.ts", "ACCESSORIES_STRINGS_ZH_CN"]
];
pairs.forEach(function (pair) {
  var text = fs.readFileSync(base + pair[0], "utf8");
  var lines = text.split("\n");
  var found =lines.some(function (l) {
    return l.indexOf("export const " + pair[1])=== 0 || l.indexOf("export const " + pair[1] + ":") === 0;
  });
  if (!found) problems.push("MISSING EXPORT " + pair[1] + " in " + pair[0]);
});
console.log("2. named exports: done");

var sel = fs.readFileSync(base + "src/components/LanguageSelector.tsx", "utf8");
var langs = fs.readFileSync(base + "src/i18n/languages.ts", "utf8");
var langList = [];
var lm;
var langRe = /data:\s*"([^"]+)"/g;
while ((lm = langRe.exec(langs)) !== null) langList.push(lm[1]);
var flagBlock= sel.slice(sel.indexOf("FLAG_SVGS"), sel.indexOf("};", sel.indexOf("FLAG_SVGS")));
langList.forEach(function (l) {
  var hasBare = flagBlock.indexOf("  " + l + ":") !== -1;
  var hasQuoted = flagBlock.indexOf('"' + l + '":') !== -1;
  if (!hasBare && !hasQuoted) problems.push("MISSING FLAG for " + l);
});
console.log("3. flags for " + langList.length + " languages: done");

function keySet(rel) {
  var text = fs.readFileSync(base + rel, "utf8");
  var set = {};
  var re = /^\s*"([a-zA-Z0-9._-]+)":/gm;
  var m;
  while ((m = re.exec(text)) !== null) set[m[1]] = true;
  return set;
}
var main = keySet("src/i18n/zhCN.ts");
var ups = keySet("src/i18n/zhCNUpscaler.ts");
var mis = keySet("src/i18n/zhCNMisc.ts");
var amb = keySet("src/ambient/ui/stringsZhCN.ts");
var ambAdd = keySet("src/ambient/ui/stringsZhCNAdditions.ts");
var acc = keySet("src/i18n/accessoriesZhCN.ts");
var all = [ups, mis, amb, ambAdd, acc];
all.forEach(function (set) {
Object.keys(set).forEach(function (k) { if (main[k]) problems.push("COLLISION with main: " + k); });
});
[[ups, mis], [ups, amb], [mis, amb], [amb, ambAdd], [amb, acc]].forEach(function (pair) {
Object.keys(pair[1]).forEach(function (k) { if (pair[0][k]) problems.push("COLLISION between sets: " + k); });
});
console.log("4. key collisions: done");

var idx = fs.readFileSync(base + "src/i18n/index.tsx", "utf8");
if (idx.indexOf("...EXTRA_DICTS") === -1) problems.push("DICTS does not spread EXTRA_DICTS");
if (idx.indexOf('import { EXTRA_DICTS } from "./extraDicts";') === -1) problems.push("EXTRA_DICTS not imported in index.tsx");
console.log("5. DICTS wiring: done");

console.log("");
if (problems.length === 0) {
  console.log("=== ALL CHECKS PASSED ===");
} else {
  console.log("=== PROBLEMS (" + problems.length+ ") ===");
  problems.forEach(function (p) { console.log("  - " + p); });
}
