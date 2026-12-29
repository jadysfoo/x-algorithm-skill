"""Compare complete Git trees and releases. Never execute or import upstream content."""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
REPO = "xai-org/x-algorithm"
API = "https://api.github.com/repos/" + REPO
WEB = "https://github.com/" + REPO
HEX = re.compile(r"[0-9a-f]{40}")
CATEGORIES = (
    ("documentation", r"^(README\.md|docs/)"),
    ("cold start", r"cold_start|exploration"),
    ("deduplication", r"dedup|duplicates"),
    ("freshness / seen state", r"age_filter|previously_seen|previously_served"),
    ("author diversity / graph", r"diversity|follow|socialgraph"),
    ("visibility / labels", r"^(visibility|under-the-hood|safety-label|botmaker|scarecrow|abuse-|takedowns|adult-content|user-cred|agatha|bdsm|pnsfwmedia|media-model-proxy|grox|clip)"),
    ("retrieval", r"/sources/|^(thunder|simclusters)/|retriev"),
    ("filtering", r"/filters?/"),
    ("scoring / signals / weights", r"^(vm-ranker|xai-value-model|phoenix|phoenix-rankall[^/]*)/|/(params|scorers|selectors)/"),
    ("pipeline / hydration", r"^(home-mixer|candidate-pipeline)/"),
)

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def get(endpoint):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "x-algorithm-skill-monitor"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    with urlopen(Request(API + endpoint, headers=headers), timeout=30) as response:
        return json.load(response)

def sha(value):
    if not isinstance(value, str) or not HEX.fullmatch(value):
        raise ValueError("Incomplete SHA in upstream data")
    return value

def observed(fetch):
    repo = fetch("")
    if repo["full_name"] != REPO or not repo["default_branch"]:
        raise ValueError("Upstream identity or branch changed unexpectedly")
    branch = repo["default_branch"]
    head = sha(fetch("/commits/" + quote(branch, safe=""))["sha"])
    releases = []
    page = 1
    while True:
        rows = fetch(f"/releases?per_page=100&page={page}")
        if not isinstance(rows, list):
            raise ValueError("Missing release data")
        for row in rows:
            releases.append({key: row[key] for key in ("id", "tag_name", "published_at", "prerelease", "body")})
        if len(rows) < 100:
            break
        page += 1
    return dict(repository=REPO, branch=branch, commit=head, releases=releases)

def tree(revision, fetch):
    value = fetch("/git/trees/" + sha(revision) + "?recursive=1")
    if value.get("truncated") is not False or not value.get("tree"):
        raise ValueError("Incomplete upstream tree")
    return {row["path"]: sha(row["sha"]) for row in value["tree"] if row["type"] == "blob"}

def classify(path):
    if re.search(r"(^|/)(tests?|fixtures|examples)/|(^|/)(test_|performance_test)|_test\.", path):
        return ["tests / examples"]
    return [name for name, pattern in CATEGORIES if re.search(pattern, path)] or ["other"]

def inspect(old, rules, fetch=get):
    new = observed(fetch)
    changes = []
    base, head = old["commit"], new["commit"]
    if base != head:
        before, after = tree(base, fetch), tree(head, fetch)
        for path in sorted(before.keys() | after.keys()):
            if before.get(path) != after.get(path):
                changes.append(dict(path=path, before=before.get(path), after=after.get(path),
                                    categories=classify(path)))
    affected = set()
    paths = {item["path"] for item in changes}
    sources = {s["id"]: s["path"] for s in read_json(ROOT / "data/sources.json")}
    for rule in rules:
        if any(sources[key] in paths for key in rule["source_ids"]):
            affected.add(rule["id"])
    identity = json.dumps([old, new], sort_keys=True).encode()
    return dict(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                changed=old != new, key=hashlib.sha256(identity).hexdigest()[:24],
                old=old, observed=new, compare=f"{WEB}/compare/{base}...{head}",
                files=changes, directly_affected_rules=sorted(affected))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / ".monitor/report.json")
    args = parser.parse_args()
    try:
        report = inspect(read_json(ROOT / "data/source-snapshot.json"), read_json(ROOT / "data/algorithm-rules.json"))
    except (OSError, URLError, ValueError, KeyError, TypeError) as error:
        print(f"Upstream check failed: {error}", file=sys.stderr)
        return 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.output.with_suffix(".tmp")
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(args.output)
    print(f"Checked {report['observed']['commit']} at {report['checked_at']}. Changed: {report['changed']}.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
