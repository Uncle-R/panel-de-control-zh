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
ENTRY = re.compile(r'^\s*"(?P<key>[A-Za-z0-9._-]+)":\s*"(?P<value>.*)",?\s*$')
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
}

PLACEHOLDER= re.compile(r"\{(\w+)\}")


def read_catalog(path: pathlib.Path) -> dict[str, str]:
    """Pull every "key": "value" pair out of a TS catalog file."""
    result: dict[str, str] ={}
    if not path.exists():
        return result
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ENTRY.match(line)
        if match:
            result[match.group("key")] = match.group("value")
    return result


def spanish_source() -> dict[str, str]:
    """The Spanish catalog is the upstream source of truth."""
    index = (ROOT / "src" / "i18n" / "index.tsx").read_text(encoding="utf-8")
    start = index.index("const es: Record<string, string> = {")
    end = index.index("const en: Record<string, string> = {")
    return read_catalog_from_text(index[start:end])


def read_catalog_from_text(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in text.splitlines():
        match = ENTRY.match(line)
        if match:
            result[match.group("key")] = match.group("value")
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

    # A value identical to the upstream source usually means the entry was
    # seeded but never translated. Brand names (FPS, GPU, HUD) are expected to
    #stay identical across locales, so they are skipped.
    for key, value in zh.items():
        if key not in source or value != source[key] or value == "":
            continue
        if value.strip() in KEEP_AS_IS or len(value) <=3:            continue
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


def main() -> int:
    emit = "--emit" in sys.argv
    untranslated: list[tuple[str, str]] = []

    missing, extra, broken = report(
        "main",
        spanish_source(),
        read_catalog(ROOT /"src" / "i18n" / "zhCN.ts"),
        emit,
        untranslated,
    )
    report(
        "accessories",
        spanish_accessories(),
        read_catalog(ROOT / "src" / "i18n" / "accessoriesZhCN.ts"),
        emit,
        untranslated,
)
    report(
        "ambient",
        spanish_ambient(),
        read_catalog(ROOT / "src" / "ambient" / "ui" / "stringsZhCN.ts"),
        emit,
untranslated,
    )

    total_missing = len(missing) + len(extra) + len(broken)
    if untranslated:
        print(f"Untranslated (value still equals upstream source): {len(untranslated)}")
        for key, value in untranslated[:20]:
            print(f"  ! {key}: {value[:60]}")
        if len(untranslated) > 20:
            print(f"  ... and {len(untranslated)- 20} more")
        print("")

    if total_missing == 0 and not untranslated:
        print("Chinese catalog is complete and in sync with upstream.")
    return 1 if (total_missing or untranslated)else 0


if __name__ == "__main__":
    raise SystemExit(main())
