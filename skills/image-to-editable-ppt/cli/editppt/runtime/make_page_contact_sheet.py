#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from _page_artifacts import write_pair


def separated_assets(manifest_path):
    if not manifest_path.is_file():
        return []
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    separated = {
        manifest_path.parent / item["path"] for item in manifest.get("asset_provenance", [])
        if item.get("path") and item.get("source_type") == "asset-sheet-separated"
    }
    # Show each placed file once, in placement order. Retries can leave
    # discarded sheets and unused splits on disk.
    placed = (manifest_path.parent / item["path"] for item in manifest.get("images", []) if item.get("path"))
    return list(dict.fromkeys(path for path in placed if path in separated))


def main():
    parser = argparse.ArgumentParser(
        prog="editppt page contact-sheet",
        description="Compare the source and preview and inspect separated assets in isolation.",
    )
    parser.add_argument("page_dir")
    parser.add_argument("--source", default="source.png")
    parser.add_argument("--preview", default="preview.png")
    parser.add_argument("--manifest", default="manifest.json", help="Page manifest for the optional asset strip.")
    parser.add_argument("--out", default="split_assets_contact.png")
    args = parser.parse_args()

    page_dir = Path(args.page_dir).resolve()
    source = page_dir / args.source
    preview = page_dir / args.preview
    out = page_dir / args.out
    if not source.exists():
        raise SystemExit(f"Missing source image: {source}")
    if not preview.exists():
        raise SystemExit(f"Missing preview image: {preview}")
    write_pair(source, preview, out, separated_assets(page_dir / args.manifest))


if __name__ == "__main__":
    main()
