"""中文发行完整度策略，不依赖当前词典内容。"""
import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "sync_zh_policy", Path(__file__).resolve().parents[1] / "scripts" / "sync_zh.py"
)
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


@pytest.mark.parametrize("advisory,missing,stale,broken,expected", [
    (True, ["new.key"], [], [], 0),
    (True, [], ["retired.key"], [], 0),
    (True, [], [], ["bad.placeholder"], 1),
    (False, ["new.key"], [], [], 1),
    (False, [], ["retired.key"], [], 1),
    (False, [], [], [], 0),
])
@pytest.mark.parametrize("catalog", ["main", "accessories", "ambient"])
def test_release_policy(monkeypatch, advisory, missing, stale, broken, expected, catalog):
    monkeypatch.setattr(sys, "argv", ["sync_zh.py"] + (["--advisory"] if advisory else []))
    monkeypatch.setattr(sync, "spanish_source", lambda: {})
    monkeypatch.setattr(sync, "spanish_accessories", lambda: {})
    monkeypatch.setattr(sync, "spanish_ambient", lambda: {})
    monkeypatch.setattr(sync, "merge_catalogs", lambda *args: {})
    monkeypatch.setattr(sync, "read_catalog", lambda *args: {})
    monkeypatch.setattr(sync, "report", lambda label, *args:
                        (missing, stale, broken) if label == catalog else ([], [], []))
    assert sync.main() == expected
