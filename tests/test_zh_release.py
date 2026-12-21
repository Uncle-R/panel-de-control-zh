"""中文发行流程的离线测试，不访问 GitHub，也不构建前端。"""
import importlib.util
import json
from pathlib import Path
import subprocess
import shlex
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "zh_release", Path(__file__).resolve().parents[1] / "scripts" / "zh_release.py"
)
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)


@pytest.mark.parametrize("tag", ["panel-de-control-v0.111.0", "panel-de-control-v1.2.3"])
def test_official_version(tag):
    assert release.release_version({"tag_name": tag}) == tag.removeprefix("panel-de-control-v")


@pytest.mark.parametrize("tag", ["v1.2.3", "panel-de-control-v01.2.3", "panel-de-control-v1.2.3-rc1",
                                "panel-de-control-v1.2.3\n", "--upload-pack=evil", "panel-de-control-v1.2"])
def test_reject_noncanonical_tags(tag):
    with pytest.raises(RuntimeError):
        release.release_version({"tag_name": tag})


@pytest.mark.parametrize("value", [None, {"tag_name": "panel-de-control-v1.2.3", "draft": True},
                                  {"tag_name": "panel-de-control-v1.2.3", "prerelease": True}])
def test_only_official_releases(value):
    with pytest.raises(RuntimeError):
        release.release_version(value)


def test_baseline_version_and_sha():
    baseline = {"tag": "panel-de-control-v1.2.3", "version": "1.2.3", "sha": "a" * 40}
    release.validate_baseline(baseline, {"version": "1.2.3"})
    for key, value in [("tag", "v1.2.3"), ("version", "1.2.4"), ("sha", "short")]:
        with pytest.raises(RuntimeError):
            release.validate_baseline({**baseline, key: value}, {"version": "1.2.3"})


def test_packaging_keeps_upstream_version_and_adds_chinese_release(tmp_path, monkeypatch):
    workflow = Path(__file__).resolve().parents[1] / ".github/workflows/zh-release.yml"
    command = next(
        line.strip() for line in workflow.read_text(encoding="utf-8").splitlines()
        if line.strip().startswith("python -c ")
    )
    package = tmp_path / "package.json"
    package.write_text(json.dumps({"name": "panel-de-control", "version": "0.115.0"}), encoding="utf-8")
    monkeypatch.setenv("RELEASE_VERSION", "0.115.0-zh.1")
    subprocess.run([sys.executable, "-c", shlex.split(command)[2], str(package)], check=True)
    assert json.loads(package.read_text(encoding="utf-8")) == {
        "name": "panel-de-control", "version": "0.115.0", "zhReleaseVersion": "0.115.0-zh.1",
    }


def make_artifacts(path):
    (path / release.FILES[0]).write_bytes(b"zip-payload")
    digest = release.hashlib.sha256(b"zip-payload").hexdigest()
    (path / "SHA256SUMS").write_text(f"{digest}  {release.FILES[0]}\n", encoding="utf-8")
    (path / "notes.md").write_text("中文发行说明", encoding="utf-8")


def test_artifact_integrity(tmp_path):
    make_artifacts(tmp_path)
    assert release.verify_artifacts(tmp_path) == tmp_path
    (tmp_path / release.FILES[0]).write_bytes(b"tampered")
    with pytest.raises(RuntimeError, match="SHA256"):
        release.verify_artifacts(tmp_path)


def test_unexpected_artifact_rejected(tmp_path):
    make_artifacts(tmp_path)
    (tmp_path / "unexpected.sh").write_text("exit 0", encoding="utf-8")
    with pytest.raises(RuntimeError, match="恰好"):
        release.verify_artifacts(tmp_path)


def test_manual_review_only(monkeypatch):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    with pytest.raises(RuntimeError, match="手动"):
        release.prepare("", True)
    with pytest.raises(RuntimeError, match="手动"):
        release.prepare("sync/test", False)


def test_duplicate_release_skips(monkeypatch):
    monkeypatch.setattr(release, "api", lambda path: {"tag_name": "panel-de-control-v1.2.3"})
    values = {}
    monkeypatch.setattr(release, "output", lambda **kwargs: values.update(kwargs))
    release.prepare("", False)
    assert values == {"ready": "false"}


@pytest.mark.parametrize("revision", [-1, 1])
def test_revision_requires_manual_reviewed_candidate(monkeypatch, revision):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    monkeypatch.setattr(release, "api", lambda path: {"tag_name": "panel-de-control-v1.2.3"})
    with pytest.raises(RuntimeError):
        release.prepare("", False, revision)


def test_auth_header_not_in_arguments(monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "test-secret-token")
    captured = {}

    def run(command, **kwargs):
        captured.update(command=command, **kwargs)
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(subprocess, "run", run)
    release.git("push", "origin", "HEAD:refs/heads/sync/test", authenticated=True)
    assert "test-secret-token" not in str(captured["command"])
    assert captured["env"]["GIT_CONFIG_KEY_0"] == "http.https://github.com/.extraheader"
    assert captured["env"]["GIT_CONFIG_VALUE_0"].startswith("AUTHORIZATION: basic ")


@pytest.mark.parametrize("workflow_denied", [False, True])
def test_git_failure_does_not_expose_credentials(monkeypatch, workflow_denied):
    secret = "test-secret-token"
    encoded = release.base64.b64encode(("x-access-token:" + secret).encode()).decode()
    url = "https://x-access-token:" + secret + "@github.com/private/repo.git"
    stderr = f"fatal: {url}\nAuthorization: basic {encoded}\n"
    if workflow_denied:
        stderr += "refusing to allow a GitHub App to create or update workflow `.github/workflows/ci.yml` without `workflows` permission"
    monkeypatch.setenv("GH_TOKEN", secret)
    monkeypatch.setattr(subprocess, "run", lambda command, **kwargs:
                        subprocess.CompletedProcess(command, 1, "", stderr))
    with pytest.raises(RuntimeError) as error:
        release.git("push", url, authenticated=True)
    message = str(error.value)
    assert secret not in message
    assert encoded not in message
    assert url not in message
    assert "github.com" not in message
    assert ("工作流写入权限" in message) == workflow_denied
    assert "退出码 1" in message
    assert "fatal:" in message
    assert "[已隐藏]" in message
    assert "\n" not in message
    assert "::error::" not in message


@pytest.fixture
def candidate_repo(tmp_path, monkeypatch, request):
    """真实本地 Git 拓扑，远端推送替换为记录，不触碰真实仓库。"""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    release.git("init")
    release.git("config", "user.name", "Test")
    release.git("config", "user.email", "test@example.invalid")
    (tmp_path / "package.json").write_text('{"version":"1.0.0"}', encoding="utf-8")
    source = tmp_path / release.SOURCES[0]
    source.parent.mkdir(parents=True)
    source.write_text("source old", encoding="utf-8")
    workflow_case = getattr(request, "param", None)
    workflows = tmp_path / ".github" / "workflows"
    if workflow_case in ("changes", "upstream_absent", "unchanged"):
        workflows.mkdir(parents=True)
        (workflows / "modified.yml").write_text("trusted original\n", encoding="utf-8")
    if workflow_case == "changes":
        (workflows / "deleted.yml").write_text("trusted deleted upstream\n", encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "official baseline")
    old = release.git("rev-parse", "HEAD").stdout.strip()
    (tmp_path / "scripts").mkdir()
    baseline = {"tag": "panel-de-control-v1.0.0", "sha": old, "version": "1.0.0"}
    (tmp_path / release.BASELINE).write_text(json.dumps(baseline), encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "personal main")
    main = release.git("rev-parse", "HEAD").stdout.strip()
    release.git("update-ref", "refs/remotes/origin/main", main)
    release.git("checkout", "--detach", old)
    (tmp_path / "package.json").write_text('{"version":"1.1.0"}', encoding="utf-8")
    source.write_text("source new", encoding="utf-8")
    if workflow_case in ("changes", "main_absent"):
        workflows.mkdir(parents=True, exist_ok=True)
        (workflows / "added.yml").write_text("upstream new workflow\n", encoding="utf-8")
    if workflow_case == "changes":
        (workflows / "modified.yml").write_text("upstream modified\n", encoding="utf-8")
        (workflows / "deleted.yml").unlink()
    if workflow_case == "upstream_absent":
        (workflows / "modified.yml").unlink()
    release.git("add", ".")
    release.git("commit", "-m", "official next")
    target = release.git("rev-parse", "HEAD").stdout.strip()
    release.git("checkout", "--detach", main)
    pushes = []
    original = release.git

    def fake_git(*args, **kwargs):
        if args[0] == "fetch" and "origin" in args:
            return subprocess.CompletedProcess(args, 0, "", "")
        if args[0] == "push":
            pushes.append(args)
            return subprocess.CompletedProcess(args, 0, "", "")
        if args[0] == "ls-remote":
            return subprocess.CompletedProcess(args, 2, "", "")
        return original(*args, **kwargs)

    monkeypatch.setattr(release, "git", fake_git)
    monkeypatch.setattr(release, "fetch_official", lambda tag, local: old if tag.endswith("1.0.0") else target)
    monkeypatch.setattr(release, "api", lambda path: {"tag_name": "panel-de-control-v1.1.0"} if path.endswith("latest") else None)
    values = {}
    monkeypatch.setattr(release, "output", lambda **kwargs: values.update(kwargs))
    return tmp_path, pushes, values, target, original


@pytest.mark.parametrize("candidate_repo", ["changes", "main_absent", "upstream_absent", "unchanged"], indirect=True)
@pytest.mark.parametrize("reviewed_candidate", [False, True])
def test_prepare_preserves_main_workflows(candidate_repo, monkeypatch, reviewed_candidate):
    path, pushes, values, target, original = candidate_repo
    main = original("rev-parse", "origin/main").stdout.strip()
    if reviewed_candidate:
        original("merge", "--no-edit", target)
    real_git = release.git
    pushed_shas = []
    restores = []

    def tracked_git(*args, **kwargs):
        if reviewed_candidate and args[0] == "ls-remote":
            return subprocess.CompletedProcess(args, 0, "existing", "")
        if reviewed_candidate and args == ("checkout", "--detach", "FETCH_HEAD"):
            return original("checkout", "--detach", "HEAD")
        if args[0] == "push":
            pushed_shas.append(original("rev-parse", "HEAD").stdout.strip())
        if args[0] == "restore":
            restores.append(args)
        return real_git(*args, **kwargs)

    monkeypatch.setattr(release, "git", tracked_git)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch" if reviewed_candidate else "schedule")
    release.prepare("reviewed" if reviewed_candidate else "", reviewed_candidate)
    assert len(pushes) == 2
    for sha in pushed_shas:
        assert original("diff", "--name-only", main, sha, "--", ".github/workflows").stdout == ""
        assert original("merge-base", "--is-ancestor", target, sha).returncode == 0
        assert original("merge-base", "--is-ancestor", main, sha).returncode == 0
        assert original("show", f"{sha}:{release.SOURCES[0]}").stdout == "source new"
        assert json.loads(original("show", f"{sha}:package.json").stdout)["version"] == "1.1.0"
    workflow_changed = bool(original("diff", "--name-only", main, target, "--", ".github/workflows").stdout)
    assert bool(restores) == workflow_changed
    assert original("rev-list", "--count", f"{target}..{values['sha']}", "--", ".github/workflows").stdout.strip() == ("1" if workflow_changed else "0")
    assert values["ready"] == "true"


def test_changed_source_does_not_block_release(candidate_repo, capsys):
    path, pushes, values, _, _ = candidate_repo
    release.prepare("", False)
    assert "::warning::" in capsys.readouterr().out
    assert len(pushes) == 2
    assert pushes[0][-1] == "HEAD:refs/heads/sync/zh-v1.1.0"
    assert values["ready"] == "true"
    assert json.loads((path / release.BASELINE).read_text())["version"] == "1.1.0"


def test_manual_review_advances_baseline(candidate_repo):
    path, pushes, values, target, original = candidate_repo
    release.prepare("", True)
    assert values["ready"] == "true"
    assert values["version"] == "1.1.0"
    assert original("merge-base", "--is-ancestor", target, values["sha"]).returncode == 0
    assert json.loads((path / release.BASELINE).read_text())["sha"] == target
    assert len(pushes) == 2


def test_reviewed_revision_keeps_upstream_package_version(candidate_repo, monkeypatch):
    path, _, values, target, original = candidate_repo
    original("merge", "--no-edit", target)
    real_git = release.git

    def existing(*args, **kwargs):
        if args[0] == "ls-remote":
            return subprocess.CompletedProcess(args, 0, "existing", "")
        if args == ("checkout", "--detach", "FETCH_HEAD"):
            return original("checkout", "--detach", "HEAD")
        return real_git(*args, **kwargs)

    monkeypatch.setattr(release, "git", existing)
    monkeypatch.setattr(release, "api", lambda path:
                        {"tag_name": "panel-de-control-v1.1.0"} if path.endswith("latest") else
                        {"draft": False} if path.endswith("/tags/zh-v1.1.0") else None)
    release.prepare("translate/followup", True, 1)
    assert values["version"] == "1.1.0-zh.1"
    assert json.loads((path / "package.json").read_text())["version"] == "1.1.0"
    assert values["upstream_sha"] == target


def test_unchanged_sources_advance_automatically(candidate_repo):
    path, _, values, _, original = candidate_repo
    original("checkout", "--detach", "HEAD~1")
    (path / "package.json").write_text('{"version":"1.1.0"}', encoding="utf-8")
    original("add", ".")
    original("commit", "-m", "version only")
    target = original("rev-parse", "HEAD").stdout.strip()
    old_fetch = release.fetch_official
    release.fetch_official = lambda tag, local: old_fetch(tag, local) if tag.endswith("1.0.0") else target
    try:
        release.prepare("", False)
    finally:
        release.fetch_official = old_fetch
    assert values["ready"] == "true"
    assert json.loads((path / release.BASELINE).read_text())["sha"] == target


def test_existing_candidate_is_not_remerged(candidate_repo, monkeypatch):
    _, pushes, _, _, original = candidate_repo
    calls = []
    fake = release.git

    def existing(*args, **kwargs):
        calls.append(args)
        if args[0] == "ls-remote":
            return subprocess.CompletedProcess(args, 0, "existing", "")
        if args == ("checkout", "--detach", "FETCH_HEAD"):
            return original("checkout", "--detach", "HEAD")
        return fake(*args, **kwargs)

    monkeypatch.setattr(release, "git", existing)
    with pytest.raises(RuntimeError, match="不包含官方"):
        release.prepare("reviewed", True)
    assert not any(args[0] == "merge" for args in calls)
    assert not pushes


@pytest.fixture
def readme_repo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    release.git("init")
    release.git("config", "user.name", "Test")
    release.git("config", "user.email", "test@example.invalid")
    release.git("config", "core.autocrlf", "false")
    documents = {
        "README.md": "# 中文首页\n\n[Español](README.es.md) · [English](README.en.md)\n\n原有中文说明。\n",
        "README.en.md": "# Original\n\n[Español](README.md) · **English**\n\nOriginal\n",
        "README.es.md": "Old Spanish copy\n",
        "README.zh-CN.md": "Old Chinese entry\n",
        "code.txt": "original\n",
    }
    for name, text in documents.items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "base")
    base = release.git("rev-parse", "HEAD").stdout.strip()
    return tmp_path, base


@pytest.mark.parametrize("conflicting", [False, True])
def test_merge_readmes_preserves_chinese_and_upstream_parents(readme_repo, conflicting):
    path, base = readme_repo
    chinese = "# 中文首页\n\n保留中文正文与格式。\n" if conflicting else (path / "README.md").read_text(encoding="utf-8")
    (path / "README.md").write_text(chinese, encoding="utf-8")
    if conflicting:
        for name in ("README.en.md", "README.es.md", "README.zh-CN.md"):
            (path / name).write_text("Personal edits\n", encoding="utf-8")
    (path / "personal.txt").write_text("personal\n", encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "personal main")
    main = release.git("rev-parse", "HEAD").stdout.strip()
    original_chinese = (path / "README.md").read_bytes()
    release.git("checkout", "--detach", base)
    for name, language in (("README.md", "Español"), ("README.en.md", "English")):
        (path / name).write_text(
            f"# {language}\n\n[简体中文](README.zh-CN.md) · [Español](README.md) · **English**\n\nNew {language} feature\n",
            encoding="utf-8")
    for name in ("README.es.md", "README.zh-CN.md"):
        (path / name).write_text("Upstream edits\n", encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "upstream README only")
    upstream = release.git("rev-parse", "HEAD").stdout.strip()
    release.git("checkout", "--detach", main)
    release.merge_upstream(upstream, main)
    assert (path / "README.md").read_bytes() == original_chinese
    for name, language in (("README.es.md", "Español"), ("README.en.md", "English")):
        text = (path / name).read_text(encoding="utf-8")
        assert f"New {language} feature" in text
        assert "[简体中文](README.md) · [Español](README.es.md) · [English](README.en.md)" in text
        assert "README.zh-CN.md" not in text
    assert not (path / "README.zh-CN.md").exists()
    assert release.git("show", "-s", "--format=%P", "HEAD").stdout.split() == [main, upstream]
    assert release.ancestor(upstream, "HEAD")
    assert release.git("status", "--porcelain").stdout == ""


@pytest.mark.parametrize("conflict_path", ["code.txt", "README.fr.md"])
def test_merge_rejects_non_allowlisted_conflicts_without_commit(readme_repo, conflict_path):
    path, base = readme_repo
    for name in ("README.md", conflict_path):
        (path / name).write_text("Personal change\n", encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "personal main")
    main = release.git("rev-parse", "HEAD").stdout.strip()
    release.git("checkout", "--detach", base)
    for name in ("README.md", conflict_path):
        (path / name).write_text("Upstream change\n", encoding="utf-8")
    release.git("add", ".")
    release.git("commit", "-m", "conflicting upstream")
    upstream = release.git("rev-parse", "HEAD").stdout.strip()
    release.git("checkout", "--detach", main)
    with pytest.raises(RuntimeError, match=conflict_path):
        release.merge_upstream(upstream, main)
    assert release.git("rev-parse", "HEAD").stdout.strip() == main
    assert conflict_path in release.git("diff", "--name-only", "--diff-filter=U").stdout.splitlines()


@pytest.mark.parametrize("version", ["1.2.3", "1.2.3-zh.1"])
def test_publish_accepts_github_dotted_asset_name(tmp_path, monkeypatch, version):
    make_artifacts(tmp_path)
    sha, upstream = "a" * 40, "b" * 40
    calls = []

    def api(path, method="GET", data=None, **kwargs):
        calls.append((path, method, data))
        if method == "POST" and path.endswith("/releases"):
            return {"id": 42}
        if method == "GET" and path.endswith("/assets"):
            return [{"name": name.replace(" ", "."), "size": (tmp_path / name).stat().st_size}
                    for name in release.FILES]
        return None

    monkeypatch.setattr(release, "api", api)
    monkeypatch.setattr(release, "git", lambda *a, **k: subprocess.CompletedProcess(a, 0, sha, ""))
    monkeypatch.setattr(release, "ancestor", lambda *a: True)
    monkeypatch.setattr(release, "fetch_official", lambda *a: upstream)
    monkeypatch.setattr(release, "read_json", lambda ref, path: {"version": "1.2.3"} if path == "package.json" else
                        {"version": "1.2.3", "tag": "panel-de-control-v1.2.3", "sha": upstream})
    release.publish(sha, version, upstream, tmp_path)
    creation = next(data for _, method, data in calls if method == "POST" and data)
    assert creation["tag_name"] == "zh-v" + version
    assert calls[-1][1:] == ("PATCH", {"draft": False})


def test_publish_upload_failure_keeps_draft(tmp_path, monkeypatch):
    make_artifacts(tmp_path)
    sha, upstream = "a" * 40, "b" * 40
    calls = []

    def api(path, method="GET", data=None, **kwargs):
        calls.append((path, method, data))
        if method == "POST" and path.endswith("/releases"):
            assert data["draft"] is True
            return {"id": 42}
        if method == "POST":
            raise RuntimeError("upload failed")
        return None

    monkeypatch.setattr(release, "api", api)
    monkeypatch.setattr(release, "git", lambda *a, **k: subprocess.CompletedProcess(a, 0, sha, ""))
    monkeypatch.setattr(release, "ancestor", lambda *a: True)
    monkeypatch.setattr(release, "fetch_official", lambda *a: upstream)
    monkeypatch.setattr(release, "read_json", lambda ref, path: {"version": "1.2.3"} if path == "package.json" else
                        {"version": "1.2.3", "tag": "panel-de-control-v1.2.3", "sha": upstream})
    with pytest.raises(RuntimeError, match="upload failed"):
        release.publish(sha, "1.2.3", upstream, tmp_path)
    assert not any(method == "PATCH" for _, method, _ in calls)
