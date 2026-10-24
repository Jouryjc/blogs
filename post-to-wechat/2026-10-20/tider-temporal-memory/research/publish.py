#!/usr/bin/env python3
"""Submit the reviewed Markdown through the existing WeChat API wrapper."""
import argparse
import json
import re
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["dry-run", "publish", "update"])
parser.add_argument("--output-stem")
args = parser.parse_args()
article_dir = Path(__file__).resolve().parent.parent
source = article_dir / "article-anti-ai.md"
frontmatter = source.read_text().split("---", 2)[1]

def metadata(key):
    match = re.search(rf"^{key}: (.+)$", frontmatter, re.MULTILINE)
    if not match:
        raise SystemExit(f"Required metadata missing: {key}")
    return json.loads(match.group(1))

image_paths = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", source.read_text())
assert image_paths == ["imgs/paper/teaser1.png", "imgs/paper/frame1.png", "imgs/paper/lifebench_controller_ablation_delta_heatmap.png"]
for name in ["imgs/article-cover.png", *image_paths]:
    asset = article_dir / name
    if not asset.is_file() or asset.stat().st_size == 0:
        raise SystemExit(f"Required image missing: {name}")

command = [
    "npx", "-y", "bun",
    "/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts",
    str(source), "--theme", "grace", "--color", "#0F4C81",
    "--title", metadata("title"), "--summary", metadata("summary"),
    "--author", metadata("author"),
    "--cover", str(article_dir / "imgs" / "article-cover.png"),
]
if args.mode == "dry-run":
    command.append("--dry-run")
canonical_path = article_dir / "wechat-publish.json"
canonical = json.loads(canonical_path.read_text()) if canonical_path.exists() else {}
if args.mode == "update" or (args.mode == "dry-run" and canonical.get("success")):
    assert canonical.get("success") and canonical.get("media_id"), "No confirmed canonical draft"
    command.extend(["--update-media-id", canonical["media_id"], "--index", "0"])
stem = args.output_stem or {"dry-run": "wechat-dry-run", "publish": "wechat-publish", "update": "wechat-update"}[args.mode]
output_path = article_dir / f"{stem}.json"
log_path = article_dir / f"{stem}.log"
if args.mode == "publish" and output_path.exists():
    previous = json.loads(output_path.read_text())
    if previous.get("success") and previous.get("media_id"):
        raise SystemExit("A confirmed draft already exists; use its media_id for revisions")
with output_path.open("w") as stdout, log_path.open("w") as stderr:
    result = subprocess.run(command, cwd=article_dir.parents[2], stdout=stdout, stderr=stderr)
if result.returncode:
    raise SystemExit(f"WeChat wrapper exited {result.returncode}; inspect {log_path}")
data = json.loads(output_path.read_text())
if args.mode == "dry-run":
    assert data["title"] == metadata("title")
    assert data["author"] == "蒸馏小余"
    assert data["placeholderImageCount"] == 3
    print(json.dumps({"mode": args.mode, "success": True, "title": data["title"], "inline_images": 3}, ensure_ascii=False))
else:
    assert data.get("success") and data.get("media_id"), "No confirmed draft media_id"
    if args.mode == "update":
        assert data.get("updated") is True
        assert data["media_id"] == canonical["media_id"]
    print(json.dumps({"mode": args.mode, "success": True, "media_id": data["media_id"]}, ensure_ascii=False))
