"""Build a deterministic, runtime-enabled skill ZIP and a single-file knowledge companion."""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def build(out):
    version = json.loads((ROOT / "data/algorithm-version.json").read_text())["skill_version"]
    paths = [ROOT / name for name in ("SKILL.md", "LICENSE", "CHANGELOG.md", "NOTICE.md", "agents/openai.yaml")]
    paths.append(ROOT / "scripts/sync.py")
    paths.extend(sorted((ROOT / "references").glob("*.md")))
    paths.extend(sorted((ROOT / "data").glob("*.json")))
    out.mkdir(parents=True, exist_ok=True)
    bundle = out / f"x-algorithm-{version}.zip"
    with zipfile.ZipFile(bundle, "w") as archive:
        for path in paths:
            entry = zipfile.ZipInfo("x-algorithm/" + path.relative_to(ROOT).as_posix(), (2026, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes().replace(b"\r\n", b"\n"))
    companion = out / f"x-algorithm-knowledge-{version}.md"
    parts = ["# X Algorithm Skill · portable knowledge edition\n\nEach heading below names a file in the native skill. Use the named section when the instructions refer to that file."]
    included = [paths[0], ROOT / "data/algorithm-version.json", ROOT / "CHANGELOG.md", *sorted((ROOT/"references").glob("*.md")), ROOT/"NOTICE.md", ROOT/"LICENSE"]
    for path in included:
        parts.append("## File — " + path.relative_to(ROOT).as_posix() + "\n\n" + path.read_text(encoding="utf-8").strip())
    companion.write_bytes(("\n\n".join(parts) + "\n").encode())
    feed = out / "knowledge.json"
    from sync import checked
    evidence = checked(dict(schema=1,
        version=json.loads((ROOT/"data/algorithm-version.json").read_text(encoding="utf8")),
        rules=json.loads((ROOT/"data/algorithm-rules.json").read_text(encoding="utf8"))))
    feed.write_bytes(json.dumps(evidence, ensure_ascii=False).encode("utf8"))
    checksums = "".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in (bundle, companion, feed))
    (out / "SHA256SUMS").write_bytes(checksums.encode())
    return bundle

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    print(build(parser.parse_args().output))
