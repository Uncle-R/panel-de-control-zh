#!/usr/bin/env python3
"""中文发行流水线：仅标准库；写权限阶段不执行候选分支中的代码。"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO = "Uncle-R/panel-de-control-zh"
UPSTREAM = "Hooandee/panel-de-control"
BASELINE = "scripts/zh-upstream.json"
SOURCES = (
    "src/i18n/index.tsx", "src/i18n/accessories.ts",
    "src/ambient/ui/strings.ts", "src/glossary/data.ts",
)
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
SHA = re.compile(r"[0-9a-f]{40}")
FILES = ("Panel de Control.zip", "SHA256SUMS", "notes.md")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def git(*args, check=True, authenticated=False):
    """令牌经环境中的限定 HTTP 头传递，不进入命令行或持久化配置。"""
    env = os.environ.copy()
    command = ["git"]
    if authenticated:
        token = base64.b64encode(("x-access-token:" + env["GH_TOKEN"]).encode()).decode()
        env.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.https://github.com/.extraheader",
                   GIT_CONFIG_VALUE_0="AUTHORIZATION: basic " + token)
    result = subprocess.run(command + list(args), env=env, text=True, encoding="utf-8", capture_output=True)
    if check and result.returncode:
        stderr = result.stderr or ""
        secret = env.get("GH_TOKEN", "")
        encoded = base64.b64encode(("x-access-token:" + secret).encode()).decode() if secret else ""
        for value in (secret, encoded):
            if value:
                stderr = stderr.replace(value, "[已隐藏]")
        stderr = re.sub(r"(?i)(authorization|proxy-authorization|extraheader)\s*[:=]\s*[^\s]+",
                        r"\1: [已隐藏]", stderr)
        stderr = re.sub(r"https?://[^/@\s]+@[^\s]+", "[已隐藏]", stderr, flags=re.IGNORECASE)
        stderr = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", stderr)
        detail = "；远端拒绝工作流改动，当前令牌缺少工作流写入权限" if re.search(
            r"refusing to allow .* to (?:create or update|create, update or delete) workflow",
            stderr, re.IGNORECASE) else ""
        diagnostic = " ".join(stderr.split())[:1200]
        if diagnostic:
            detail += "；GitHub 返回：" + diagnostic
        raise RuntimeError(f"Git 操作失败（退出码 {result.returncode}）" + detail)
    return result


def api(path, method="GET", data=None, raw=None, content_type=None):
    url = path if path.startswith("https://uploads.github.com/") else "https://api.github.com/" + path
    headers = {"Accept": "application/vnd.github+json", "Authorization": "Bearer " + os.environ["GH_TOKEN"],
               "X-GitHub-Api-Version": "2022-11-28"}
    if data is not None:
        raw = json.dumps(data).encode()
        content_type = "application/json"
    if content_type:
        headers["Content-Type"] = content_type
    request = urllib.request.Request(url, data=raw, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        if exc.code == 404 and method == "GET":
            return None
        raise RuntimeError(f"GitHub API {method} 请求失败（HTTP {exc.code}）") from None


def release_version(release):
    require(isinstance(release, dict) and not release.get("draft") and not release.get("prerelease"),
            "官方最新正式版本不存在")
    tag = release.get("tag_name", "")
    match = re.fullmatch("panel-de-control-v(" + VERSION + ")", tag)
    require(match is not None, "官方 tag 格式不合法")
    return match.group(1)


def read_json(ref, path):
    return json.loads(git("show", f"{ref}:{path}").stdout)


def validate_baseline(baseline, package):
    version = baseline.get("version", "")
    require(re.fullmatch(VERSION, version) is not None, "基线版本格式不合法")
    require(baseline.get("tag") == "panel-de-control-v" + version, "基线 tag/version 不一致")
    require(SHA.fullmatch(baseline.get("sha", "")) is not None, "基线 SHA 不合法")
    require(package.get("version") == version, "main 基线版本与 package.json 不一致，停止自动合并")


def ancestor(older, newer):
    return git("merge-base", "--is-ancestor", older, newer, check=False).returncode == 0


def fetch_official(tag, local):
    git("fetch", "--no-tags", "https://github.com/" + UPSTREAM + ".git",
        f"refs/tags/{tag}:refs/tags/{local}")
    return git("rev-parse", f"refs/tags/{local}^{{commit}}").stdout.strip()


def output(**values):
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        for key, value in values.items():
            stream.write(f"{key}={value}\n")


def readme_navigation(text):
    navigation = "[简体中文](README.md) · [Español](README.es.md) · [English](README.en.md)"
    text = text.replace("README.zh-CN.md", "README.md")
    lines = text.splitlines(keepends=True)
    for index, line in enumerate(lines):
        if "Español" in line and "English" in line:
            lines[index] = navigation + "\n"
            return "".join(lines)
    heading = re.search(r"(?m)^# [^\n]*\n", text)
    if heading:
        return text[:heading.end()] + "\n" + navigation + "\n" + text[heading.end():]
    return navigation + "\n\n" + text


def merge_upstream(upstream_sha, main_sha):
    readmes = ("README.md", "README.en.md", "README.es.md", "README.zh-CN.md")
    merged = git("merge", "--no-commit", "--no-ff", upstream_sha, check=False)
    conflicts = git("diff", "--name-only", "--diff-filter=U").stdout.splitlines()
    if merged.returncode and (not conflicts or set(conflicts) - set(readmes)):
        raise RuntimeError("合并失败，请人工创建候选分支；冲突文件：\n" +
                           ("\n".join(conflicts) or "（非文件冲突）"))
    main_files = git("ls-tree", "--name-only", main_sha, "--", *readmes).stdout.splitlines()
    upstream_files = git("ls-tree", "--name-only", upstream_sha, "--", *readmes).stdout.splitlines()
    if "README.md" in main_files:
        git("restore", "--source", main_sha, "--staged", "--worktree", "--", "README.md")
    for source, destination in (("README.md", "README.es.md"), ("README.en.md", "README.en.md")):
        if source in upstream_files:
            text = git("show", f"{upstream_sha}:{source}").stdout
            Path(destination).write_text(readme_navigation(text), encoding="utf-8")
            git("add", "--", destination)
    git("rm", "-f", "--ignore-unmatch", "--", "README.zh-CN.md")
    # 即使 README 是唯一变化，也提交双亲合并，保留官方版本祖先。
    if git("rev-parse", "--verify", "MERGE_HEAD", check=False).returncode == 0:
        git("commit", "--no-edit")


def prepare(candidate_ref, reviewed, revision=0):
    manual = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
    require(not reviewed or manual, "只有手动运行可以确认复核")
    require(not candidate_ref or manual, "候选分支只能通过手动运行指定")
    release = api(f"repos/{UPSTREAM}/releases/latest")
    upstream_version = release_version(release)
    require(isinstance(revision, int) and revision >= 0, "中文修订号必须为非负整数")
    require(not revision or (manual and reviewed and candidate_ref), "中文修订须手动指定候选并确认复核")
    version = upstream_version + (f"-zh.{revision}" if revision else "")
    if revision:
        previous = "zh-v" + upstream_version + (f"-zh.{revision - 1}" if revision > 1 else "")
        prior = api(f"repos/{REPO}/releases/tags/{previous}")
        require(prior is not None and not prior.get("draft"), "须先发布上一中文修订")
    tag = "zh-v" + version
    if api(f"repos/{REPO}/releases/tags/{tag}") is not None:
        print("该版本已有发行（包括草稿），不重复发布。")
        output(ready="false")
        return
    require(api(f"repos/{REPO}/git/ref/tags/{tag}") is None, "个人 tag 已存在但无发行，请人工检查")
    git("fetch", "--no-tags", "origin", "refs/heads/main:refs/remotes/origin/main")
    main_sha = git("rev-parse", "origin/main").stdout.strip()
    baseline = read_json(main_sha, BASELINE)
    validate_baseline(baseline, read_json(main_sha, "package.json"))
    upstream_sha = fetch_official(release["tag_name"], "zh-official-target")
    require(read_json(upstream_sha, "package.json").get("version") == upstream_version, "官方 tag 与包版本不一致")
    old_sha = fetch_official(baseline["tag"], "zh-official-baseline")
    require(old_sha == baseline["sha"], "官方基线 tag SHA 已改变")
    require(ancestor(old_sha, upstream_sha), "官方版本不是基线的后继，停止回退或分叉")
    changed = git("diff", "--name-only", old_sha, upstream_sha, "--", *SOURCES).stdout.strip()
    branch = candidate_ref or "sync/" + tag
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", branch) is not None and branch != "main",
            "候选必须是当前仓库的非 main 分支名")
    require(git("check-ref-format", "refs/heads/" + branch, check=False).returncode == 0, "候选分支名无效")
    exists = git("ls-remote", "--exit-code", "--heads", "origin", "refs/heads/" + branch, check=False)
    require(exists.returncode in (0, 2), "无法查询候选分支")
    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    if exists.returncode == 0:
        git("fetch", "--no-tags", "origin", "refs/heads/" + branch)
        git("checkout", "--detach", "FETCH_HEAD")
        require(ancestor(main_sha, "HEAD"), "候选不包含当前 main，请人工合并 main 后重试")
    else:
        require(not candidate_ref, "指定的候选分支不存在")
        git("checkout", "--detach", main_sha)
        merge_upstream(upstream_sha, main_sha)
    require(ancestor(upstream_sha, "HEAD"), "候选不包含官方 tag，请人工合并后重试")
    require(read_json("HEAD", "package.json").get("version") == upstream_version, "候选包版本不匹配")
    # 所有候选均保留 main 的可信工作流；以追加提交保留官方合并祖先。
    workflows = ".github/workflows"
    workflow_diff = git("diff", "--quiet", main_sha, "HEAD", "--", workflows, check=False)
    require(workflow_diff.returncode in (0, 1), "无法比较候选工作流")
    if workflow_diff.returncode:
        git("restore", "--source", main_sha, "--staged", "--worktree", "--", workflows)
        if git("diff", "--cached", "--name-only", "--", workflows).stdout.strip():
            git("commit", "-m", "chore: preserve trusted main workflows")
    # 首先保留候选；所有推送仅允许快进。
    git("push", "origin", f"HEAD:refs/heads/{branch}", authenticated=True)
    if changed:
        print("::warning::源语言文件有变化，缺译回退原文，不阻断发行：" + changed.replace("\n", ", "))
    target = {"tag": release["tag_name"], "sha": upstream_sha, "version": upstream_version}
    if read_json("HEAD", BASELINE) != target:
        Path(BASELINE).write_text(json.dumps(target, indent=2) + "\n", encoding="utf-8")
        git("add", "--", BASELINE)
        git("commit", "-m", f"chore: sync official release {upstream_version}")
        git("push", "origin", f"HEAD:refs/heads/{branch}", authenticated=True)
    output(ready="true", sha=git("rev-parse", "HEAD").stdout.strip(), version=version,
           upstream_sha=upstream_sha)


def verify_artifacts(directory):
    folder = Path(directory)
    require(sorted(p.name for p in folder.iterdir()) == sorted(FILES), "发行产物必须恰好包含 ZIP、校验文件和说明")
    require(all((folder / name).is_file() and not (folder / name).is_symlink() for name in FILES), "产物不能是链接或目录")
    digest = hashlib.sha256((folder / FILES[0]).read_bytes()).hexdigest()
    require((folder / "SHA256SUMS").read_text(encoding="utf-8") == f"{digest}  {FILES[0]}\n", "ZIP SHA256 不匹配")
    require((folder / FILES[0]).stat().st_size > 0 and (folder / "notes.md").stat().st_size > 0, "产物为空")
    return folder


def publish(sha, version, upstream_sha, directory):
    require(SHA.fullmatch(sha) is not None and SHA.fullmatch(upstream_sha) is not None, "发行 SHA 不合法")
    require(re.fullmatch(VERSION + r"(?:-zh\.[1-9][0-9]*)?", version) is not None, "发行版本不合法")
    upstream_version = version.split("-zh.")[0]
    folder = verify_artifacts(directory)
    tag = "zh-v" + version
    require(api(f"repos/{REPO}/releases/tags/{tag}") is None, "发行已存在，停止重复发布")
    require(api(f"repos/{REPO}/git/ref/tags/{tag}") is None, "发行 tag 已存在，停止")
    git("fetch", "--no-tags", "origin", sha)
    require(git("rev-parse", "FETCH_HEAD").stdout.strip() == sha, "构建 SHA 获取失败")
    require(read_json(sha, "package.json").get("version") == upstream_version, "发行版本不一致")
    baseline = read_json(sha, BASELINE)
    require(baseline == {"tag": "panel-de-control-v" + upstream_version, "sha": upstream_sha, "version": upstream_version}, "发行基线不一致")
    official = fetch_official(baseline["tag"], "zh-publish-official")
    require(official == upstream_sha and ancestor(official, sha), "发行不包含指定官方 tag")
    git("fetch", "--no-tags", "origin", "refs/heads/main:refs/remotes/origin/main")
    require(ancestor("origin/main", sha), "main 已更新且不能快进到构建 SHA，请重新运行")
    git("push", "origin", f"{sha}:refs/heads/main", authenticated=True)
    # 先创建草稿，只有所有附件上传并核验后才公开。
    release = api(f"repos/{REPO}/releases", "POST", {"tag_name": tag, "target_commitish": sha,
                  "name": tag, "body": (folder / "notes.md").read_text(encoding="utf-8"), "draft": True,
                  "prerelease": False})
    release_id = release["id"]
    for name in FILES:
        url = f"https://uploads.github.com/repos/{REPO}/releases/{release_id}/assets?name=" + urllib.parse.quote(name)
        api(url, "POST", raw=(folder / name).read_bytes(), content_type="application/octet-stream")
    assets = api(f"repos/{REPO}/releases/{release_id}/assets")
    expected = {name.replace(" ", "."): (folder / name).stat().st_size for name in FILES}
    require(sorted(a["name"] for a in assets) == sorted(expected), "草稿附件不完整，保持草稿")
    require(all(a["size"] == expected[a["name"]] for a in assets), "草稿附件大小不匹配")
    api(f"repos/{REPO}/releases/{release_id}", "PATCH", {"draft": False})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("--candidate-ref", default="")
    prep.add_argument("--reviewed", action="store_true")
    prep.add_argument("--revision", type=int, default=0)
    pub = sub.add_parser("publish")
    for name in ("sha", "version", "upstream-sha", "artifacts"):
        pub.add_argument("--" + name, required=True)
    args = parser.parse_args()
    require(os.environ.get("GITHUB_REPOSITORY") == REPO, "仅允许在个人发行仓库运行")
    if args.command == "prepare":
        prepare(args.candidate_ref, args.reviewed, args.revision)
    else:
        publish(args.sha, args.version, args.upstream_sha, args.artifacts)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, KeyError) as exc:
        print("发行停止：" + str(exc), file=sys.stderr)
        sys.exit(1)
