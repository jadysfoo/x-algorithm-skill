"""Validate the repository, links, installed skill shape, and optionally pinned source lines."""
import argparse
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

def require(value, message):
    if not value:
        raise ValueError(message)

def validate(upstream=None):
    version = read("algorithm-version.json")
    snap = read("source-snapshot.json")
    sources = read("sources.json")
    rules = read("algorithm-rules.json")
    require(version["upstream_commit"] == snap["commit"] and version["upstream_branch"] == snap["branch"], "Snapshot mismatch")
    require(re.fullmatch("[a-f0-9]{40}", snap["commit"]), "Expected full SHA")
    require(datetime.fromisoformat(version["last_verified_at"].replace("Z", "+00:00")).tzinfo, "Verification timezone")
    require(datetime.fromisoformat(version["last_checked_at"].replace("Z", "+00:00")).tzinfo, "Check timezone")
    require(len(sources) == version["source_count"] == len({s["id"] for s in sources}), "Source count mismatch")
    refs = {s["id"]:s for s in sources}
    for src in sources:
        if src["path"]:
            require(src["url"] == f"https://github.com/{snap['repository']}/blob/{snap['commit']}/{src['path']}#L{src['line']}", "Source permalink mismatch")
            require(src["commit"] == snap["commit"], "Source version mismatch")
            if upstream:
                lines = (upstream / src["path"]).read_text(encoding="utf-8").splitlines()
                require(src["symbol"] in lines[src["line"]-1], "Missing anchor: " + src["id"])
        else:
            require(urlparse(src["url"]).netloc == "help.x.com", "External policy host")
    if upstream:
        actual = subprocess.check_output(["git","-C",str(upstream),"rev-parse","HEAD"], text=True).strip()
        require(actual == snap["commit"], "Upstream checkout is at a different revision")
    require(len(rules) == len({r["id"] for r in rules}), "Duplicate rule ID")
    for r in rules:
        require(r["status"] in {"verified","partially_verified","unverified","experimental","deprecated","unknown"}, "Unknown status")
        require(r["evidence_grade"] in "ABCD" and len(r["evidence_grade"]) == 1, "Unknown grade")
        require(all(k in refs for k in r["source_ids"]) and r["source_ids"], "Missing source")
        primary = refs[r["source_ids"][0]]
        require(r["source"] == primary["url"] and r["path"] == primary["path"] and r["commit"] == primary["commit"], "Rule source mismatch")
        require(r["scope"] and r["creator_implication"] and r["detection"] and r["cannot_determine"], "Incomplete rule")
        require(type(r["experiment_sensitive"]) is bool and type(r["current_production_confirmed"]) is bool, "Missing certainty fields")
        if r["status"] == "verified":
            require(bool(r["verified_on"]), "Verification date required")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"^---\n(.+?)\n---\n",skill,re.S)
    require(front, "Missing YAML frontmatter")
    fields = dict(line.split(": ",1) for line in front[1].splitlines())
    require(fields["name"] == "x-algorithm" and 1 <= len(fields["description"]) <= 1024, "Invalid metadata")
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if any(part.startswith(".") for part in relative.parts[:-1]) or "dist" in relative.parts:
            continue
        for link in re.findall(r"!?\[[^\]]*\]\(([^\s()]+)\)", path.read_text(encoding="utf-8")):
            dest = urlparse(link)
            if not dest.scheme and dest.path:
                require((path.parent / unquote(dest.path)).exists(), f"Broken link {relative}: {link}")
    dims = read("scoring-rubric.json")["dimensions"]
    require([d["maximum"] for d in dims] == [15,15,15,15,15,10,10,5] and all(len(d["anchors"])==5 for d in dims), "Invalid rubric")
    print(f"Validated {len(rules)} rules, {len(sources)} source anchors, skill metadata, rubric and local Markdown links.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path)
    validate(parser.parse_args().upstream)
