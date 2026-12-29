"""Publish metadata-only review notices using the current repository's gh identity."""
import json
import os
import subprocess
from pathlib import Path
from urllib.parse import quote
from check_algorithm_updates import ROOT, WEB, read_json

def run(*args, data=None):
    return subprocess.run(args, input=data, text=True, encoding="utf-8", capture_output=True, check=True).stdout

def gh(*args):
    return run("gh", *args)

def issues_with_marker(marker, rows):
    return [row for row in rows if "pull_request" not in row and row["user"]["login"] == "github-actions[bot]"
            and marker in (row["body"] or "")]

def summary(report):
    old, new = report["old"], report["observed"]
    categories = sorted({c for f in report["files"] for c in f["categories"]})
    parts = [f"<!-- upstream:{report['key']} -->", "## Upstream review requested", "",
             f"Observed {report['checked_at']}. [Official diff]({report['compare']}).", "",
             f"Base: `{old['commit']}`. Head: `{new['commit']}`.",
             f"Branch change: {old['branch'] != new['branch']}. Release change: {old['releases'] != new['releases']}.",
             f"Files changed: {len(report['files'])}. Areas: {', '.join(categories) or 'metadata only'}.",
             "Direct citations to recheck: " + (", ".join(report["directly_affected_rules"]) or "none") + ".",
             "", "Inspect added and removed parameters, call sites, gates, tests and configuration in the diff. "
             "Classifications describe review areas. A changed file alone establishes no production behavior.", ""]
    for item in report["files"][:45]:
        path = quote(item["path"], safe="/._-")
        revision = new["commit"] if item["after"] else old["commit"]
        parts.append(f"- [{path}]({WEB}/blob/{revision}/{path}) · {', '.join(item['categories'])}")
    if len(report["files"]) > 45:
        parts.append("The full file list is in the structured report and the official diff.")
    return "\n".join(parts)

def main():
    report = read_json(ROOT / ".monitor/report.json")
    if not report["changed"]:
        return
    repo = os.environ["GITHUB_REPOSITORY"]
    base = os.environ["BASE_BRANCH"]
    marker = f"<!-- upstream:{report['key']} -->"
    title = f"Review upstream snapshot {report['observed']['commit'][:12]} ({report['key'][:6]})"
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{repo}/issues?state=all&per_page=100"))
    matches = issues_with_marker(marker, (row for page in pages for row in page))
    body = ROOT / ".monitor/issue.md"
    body.write_text(summary(report), encoding="utf-8")
    if not matches:
        print(gh("issue", "create", "--repo", repo, "--title", title, "--body-file", str(body)).strip())
    elif matches[0]["state"] == "closed":
        return
    branch = "review/upstream-" + report["key"]
    prs = json.loads(gh("pr", "list", "--repo", repo, "--state", "all", "--head", branch, "--json", "number"))
    if prs:
        return
    # Only write the generated review report. The verified baseline requires human edits.
    target = ROOT / "reviews" / (report["key"] + ".json")
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    run("git", "config", "user.name", "github-actions[bot]")
    run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    if not run("git", "ls-remote", "--heads", "origin", "refs/heads/" + branch).strip():
        run("git", "switch", "-c", branch)
        run("git", "add", "--", str(target.relative_to(ROOT)))
        run("git", "commit", "-m", "Record pending upstream review")
        run("git", "push", "origin", "HEAD:refs/heads/" + branch)
    try:
        print(gh("pr", "create", "--repo", repo, "--base", base, "--head", branch, "--draft",
                 "--title", title, "--body-file", str(body)).strip())
    except subprocess.CalledProcessError as error:
        if "not permitted to create" not in error.stderr.lower():
            raise
        print("Repository settings disallow bot-created pull requests. The review issue and branch are available.")

if __name__ == "__main__":
    main()
