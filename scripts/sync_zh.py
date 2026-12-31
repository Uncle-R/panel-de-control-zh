#!/usr/bin/env python3
"""Report the Simplified Chinese strings that upstream added or changed.

Upstream treats the Spanish catalog as the source of truth: every other
language must expose exactly the same key set and the same interpolation
placeholders. This script diffs the Spanish source against the Chinese
catalog so a translator only has to fill in what is listed, instead of
hunting for it by handafter every upstream merge.

Usage:
    python scripts/sync_zh.py            # list missing keys
    python scripts/sync_zh.py --emit     # print ready-to-paste TS entries
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# A catalog line looks like:  "some.key": "value",
# A catalog entry is "key": "value", and the value may sit on the same line or
# on the next one, so the two halves are matched separately.
KEY_ONLY = re.compile(r'^\s*"(?P<key>[A-Za-z0-9._-]+)":\s*$')
KEY_VALUE = re.compile(r'^\s*"(?P<key>[A-Za-z0-9._-]+)":\s*"(?P<value>.*)",?\s*$')
# A value on its own line, as produced by a formatter that wraps long strings.
VALUE_ONLY = re.compile(r'^\s*"(?P<value>.*)",?\s*$')
# Acronyms and product names that stay in Latin script in every locale.
KEEP_AS_IS = {
    "FPS", "GPU","CPU", "HUD", "VRAM", "RAM", "HDR", "SMT", "TDP",
    "Wine", "Proton", "Vulkan", "OpenGL", "DirectX", "FSR", "XeSS", "XeFG",
    "DLSS", "NVIDIA", "AMD", "Intel", "Steam", "SteamOS", "Decky", "MangoHud",
    "OptiScaler", "Lossless", "Scaling", "HelixSR-FG", "ANR", "Mako",
    "VRM", "SoC","APU", "iGPU", "dGPU", "USB", "PCIe", "TBW", "SNR",
    "VBWM", "VRR", "GFX", "LAN", "Wi-Fi", "OLED", "LCD", "IPS", "PWM",
    "UEFI", "BIOS", "UI", "API", "OS", "SDK","CLI", "PDF", "JSON",
    "YAML", "TOML", "HTTP", "HTTPS", "SSH","TCP", "UDP", "DNS", "URL",
    "GameMode", "vkBasalt", "Wine-GE","Proton-GE", "GE-Proton",
    "FSR3", "Beta", "HDR10", "DV", "VRAM",
    # Values that are pure product names, acronyms or unit formats.
    "Panel de Control", "Turbo", "Colores", "Magic Modules", "Gamma",
    "Wine/Proton", "Lite", "FSR FG", "XeSS FG","DLSS FG", "MAKO",
    "Mako Run", "Lossless Scaling", "Shader Cache","dxgi=n,b", "DX11",
    "DX12", "Handheld Daemon", "Handheld Daemon (HHD)", "InputPlumber",
    "Xbox", "DualSense", "Steam Input", "SimpleDeckyTDP", "PowerStation",
    "Apex ANR", "HelixSR-FG×2", "FSR 4", "NASA", "Bing", "Lofi",
    "Synthwave","RPG", "FPS", "CPU %", "GPU %", "RAM %",
    "CPU {cpu} · GPU {gpu}",
}

PLACEHOLDER= re.compile(r"\{(\w+)\}")


def read_catalog(path: pathlib.Path) -> dict[str, str]:
    """Pull every "key": "value" pair out of a TS catalog file."""
    result: dict[str, str] ={}
    if not path.exists():
        return result
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        match = KEY_VALUE.match(line)
        if match:
            result[match.group("key")] = match.group("value")
            continue
        match = KEY_ONLY.match(line)
        if match and index + 1 < len(lines):
            value = KEY_VALUE.match(lines[index + 1]) or VALUE_ONLY.match(lines[index + 1])
            if value is not None:
                result[match.group("key")] = value.group("value")
    return result


def spanish_source() -> dict[str, str]:
    """The Spanish catalog is the upstream source of truth."""
    index = (ROOT / "src" / "i18n" / "index.tsx").read_text(encoding="utf-8")
    start = index.index("const es: Record<string, string> = {")
    end = index.index("const en: Record<string, string> = {")
    return read_catalog_from_text(index[start:end])


def english_source() -> dict[str, str]:
    """English is the fallback locale, used to spot values left untranslated.

A Chinese value identical to the English one is only a problem when the
    English text is itself a translatable word: product names, acronyms and
    format placeholders are meant to stay identical in every locale.
    """
    index = (ROOT / "src" / "i18n" / "index.tsx").read_text(encoding="utf-8")
    start = index.index("const en: Record<string, string> = {")
    end = index.index("const themeIt")
    return read_catalog_from_text(index[start:end])


def read_catalog_from_text(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = KEY_VALUE.match(line)
        if match:
            result[match.group("key")] = match.group("value")
            continue
        match = KEY_ONLY.match(line)
        if match and index + 1 < len(lines):
            value = KEY_VALUE.match(lines[index + 1]) or VALUE_ONLY.match(lines[index + 1])
            if value is not None:
                result[match.group("key")] = value.group("value")
    return result


def placeholders(value: str) -> list[str]:
    return sorted(PLACEHOLDER.findall(value))


def spanish_accessories() -> dict[str, str]:
    """Upstream ships the accessories catalog as parallel per-language blocks."""
    accessories = (ROOT /"src" / "i18n" / "accessories.ts").read_text(encoding="utf-8")
    start = accessories.index("const es: Strings = {")
    end = accessories.index("const en: Strings = {")
    return read_catalog_from_text(accessories[start:end])


def spanish_ambient() -> dict[str, str]:
    """The ambient/UI strings live in their own catalog next to the source."""
    strings = (ROOT / "src" / "ambient" / "ui" / "strings.ts").read_text(encoding="utf-8")
    return read_catalog_from_text(strings)


def report(
    label: str,
    source: dict[str, str],
    zh: dict[str, str],
    emit: bool,
    untranslated: list[tuple[str, str]],
) -> tuple[list[str], list[str], list[tuple[str, list[str], list[str]]]]:
    missing = [key for key in source if key not in zh]
    extra = [key for key in zh if key not in source]

    broken: list[tuple[str, list[str], list[str]]] = []
    for key, value in zh.items():
        if key not in source:
            continue
        want = placeholders(source[key])
        got = placeholders(value)
        if want != got:
            broken.append((key, want, got))

    # A value identical to the English source usually means the entry was
    # seeded but never translated. Product names, acronyms and format
    # placeholders are expected to stay identical in every locale, so they
    # are skipped.
    english = english_source()
    for key, value in zh.items():
        if key not in english or value != english[key] or value == "":
            continue
        if value.strip() in KEEP_AS_IS or len(value) <= 3:
            continue
        # A value made only of placeholders, units and separators carries no
        # translatabletext: "{from}p -> {to}p", "{rate} MB/s" and so on.
        residue = PLACEHOLDER.sub("", value)
        for symbol in ("p", "W", "C", "°", "°C", "MB/s", "CPU", "GPU", "HelixSR-FG",
                       "×2", "→", "·", "\u0020"):
            residue = residue.replace(symbol, "")
        if residue.strip(" .%") =="":
            continue
        untranslated.append((f"{label}.{key}", value))

    print(f"[{label}] upstream={len(source)}zh={len(zh)} missing={len(missing)} stale={len(extra)} mismatch={len(broken)}")
    if extra:
        print(f"  stale keys (delete): {', '.join(extra[:12])}" + (" ..." if len(extra)> 12 else ""))
    for key, want, got in broken:
        print(f"  ! {key}: expected {{{','.join(want)}}} got {{{','.join(got)}}}")
    if missing:
        for key in missing:
            source_value = source[key]
            if emit:
                note = f"   // placeholders: {{{','.join(placeholders(source_value))}}}" if placeholders(source_value) else ""
                print(f'  "{key}": "{source_value}",{note}')
            else:
                print(f"    {key}   <- {source_value[:70]}")
    print("")
    return missing, extra, broken


def merge_catalogs(*paths: pathlib.Path) -> dict[str, str]:
    """Merge several Chinese catalog files into one key/value view."""
    merged: dict[str, str] = {}
    for path in paths:
        merged.update(read_catalog(path))
    return merged


def main() -> int:
    emit = "--emit" in sys.argv
    untranslated: list[tuple[str, str]] = []

    missing, extra, broken = report(
        "main",
        spanish_source(),
        merge_catalogs(
            ROOT / "src" / "i18n" / "zhCN.ts",
            ROOT / "src"/ "i18n" / "zhCNUpscaler.ts",
            ROOT / "src" / "i18n" / "zhCNMisc.ts",
            ROOT / "src" / "i18n" / "zhCN0119.ts",
            ROOT / "src" / "i18n" / "zhCN0121.ts",
),
        emit,
        untranslated,
    )
    accessories = report(
        "accessories",
        spanish_accessories(),
        read_catalog(ROOT / "src" / "i18n" / "accessoriesZhCN.ts"),
        emit,
        untranslated,
    )
    ambient = report(
        "ambient",
        spanish_ambient(),
        merge_catalogs(
            ROOT / "src" / "ambient" / "ui" / "stringsZhCN.ts",
            ROOT/ "src" / "ambient" / "ui" / "stringsZhCNAdditions.ts",
        ),
        emit,
        untranslated,
    )

    total_missing = len(missing) + len(extra) + len(broken)
    total_missing += sum(len(items) for items in accessories + ambient)
    if untranslated:
        print(f"Untranslated (value still equals upstream source): {len(untranslated)}")
        limit= len(untranslated) if "--all" in sys.argv else 20
        for key, value in untranslated[:limit]:
            print(f"  !{key}: {value[:60]}")
        if len(untranslated) > limit:
            print(f"  ... and {len(untranslated) - limit}more")
        print("")

    if total_missing == 0 and not untranslated:
        print("Chinese catalog is complete and in sync with upstream.")
    if "--advisory" in sys.argv:
        if broken or accessories[2] or ambient[2]:
            print("::error::中文占位符不匹配，停止发行。")
            return 1
        if total_missing or untranslated:
            print("::warning::缺译、过期键或待核对译文不阻断普通发行；缺译回退原文。")
        return 0
    return 1 if (total_missing or untranslated) else 0



if __name__ == "__main__":
    raise SystemExit(main())
