import json
import shutil
import subprocess
import sys
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent


def run(command):
    print("+ " + " ".join(str(part) for part in command), flush=True)
    subprocess.run([str(part) for part in command], check=True)


def resolve_under_page(page_dir, value):
    path = Path(value).expanduser()
    if path.is_absolute():
        return path
    return page_dir / path


def imagegen_chroma_helper():
    helper = SCRIPT_DIR / "remove_chroma_key.py"
    if not helper.exists():
        raise SystemExit(f"Missing chroma helper: {helper}")
    return helper


def process_asset_sheet(args, page_dir):
    chroma = resolve_under_page(page_dir, args.chroma)
    alpha = resolve_under_page(page_dir, args.alpha)
    if not args.asset_sheet_source and not chroma.exists() and not alpha.exists():
        return

    from PIL import Image

    source = resolve_under_page(page_dir, args.asset_sheet_source) if args.asset_sheet_source else (
        alpha if args.skip_chroma else chroma
    )
    if not source.exists():
        raise SystemExit(f"Asset sheet source does not exist: {source}")
    with Image.open(source) as image:
        extrema = image.convert("RGBA").getchannel("A").getextrema()
    has_alpha = extrema[0] == 0 and extrema[1] > 0
    if extrema[1] == 0:
        raise SystemExit("Asset sheet is fully transparent and contains no foreground")
    if args.skip_chroma and not has_alpha:
        raise SystemExit("--skip-chroma requires real transparent background and nonempty foreground")

    same_alpha = source.resolve() == alpha.resolve()
    if alpha.exists() and not args.force_chroma and not (same_alpha and args.skip_chroma):
        raise SystemExit(f"Output already exists: {alpha} (use --force-chroma to overwrite)")

    if has_alpha:
        alpha.parent.mkdir(parents=True, exist_ok=True)
        if not same_alpha:
            shutil.copy2(source, alpha)
        print(f"Using original alpha: {alpha}")
    else:
        if source.resolve() != chroma.resolve():
            chroma.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, chroma)
        command = [
            sys.executable, imagegen_chroma_helper(), "--input", chroma,
            "--out", alpha, "--auto-key", "border", "--soft-matte",
            "--transparent-threshold", args.transparent_threshold,
            "--opaque-threshold", args.opaque_threshold,
        ]
        if args.despill:
            command.append("--despill")
        if args.force_chroma:
            command.append("--force")
        run(command)

    if args.skip_split:
        return
    if not alpha.exists():
        raise SystemExit(f"Alpha sheet does not exist: {alpha}")

    command = [
        sys.executable,
        SCRIPT_DIR / "split_alpha_components.py",
        "--input",
        alpha,
        "--out-dir",
        resolve_under_page(page_dir, args.assets_dir),
        "--sort",
        args.split_sort,
        "--min-area",
        args.split_min_area,
        "--merge-gap",
        args.split_merge_gap,
        "--merge-union-growth",
        args.split_merge_union_growth,
        "--manifest",
        resolve_under_page(page_dir, args.split_manifest),
    ]
    if getattr(args, "regions", None):
        command.extend(["--regions", resolve_under_page(page_dir, args.regions)])
    if args.square_assets:
        command.append("--square")
    if args.asset_names:
        command.extend(["--names", args.asset_names])
    run(command)


def fit_image(image, size):
    if image.size == size:
        return image
    return image.resize(size)


def write_pair(source_path, preview_path, out_path, assets=()):
    from PIL import Image, ImageDraw

    source = Image.open(source_path).convert("RGB")
    rebuilt = Image.open(preview_path).convert("RGB")
    source = fit_image(source, rebuilt.size)

    label_h = 32
    gap = 18
    width, height = rebuilt.size
    sheet_w = width * 2 + gap
    cols = max(1, sheet_w // 184)
    rows = (len(assets) + cols - 1) // cols
    if rows:
        # Balance the last row and leave more room for long, thin strokes.
        cols = (len(assets) + rows - 1) // rows
    cell_w, cell_h = sheet_w // cols, 152
    canvas = Image.new("RGB", (sheet_w, height + label_h + rows * cell_h), "#f5f7fb")
    canvas.paste(source, (0, label_h))
    canvas.paste(rebuilt, (width + gap, label_h))
    draw = ImageDraw.Draw(canvas)
    draw.text((10, 9), "origin", fill="black")
    draw.text((width + gap + 10, 9), "preview", fill="black")
    # A contrasting matte reveals white remnants and gaps that disappear
    # when adjacent fragments are composited on the original background.
    for index, path in enumerate(assets):
        row, col = divmod(index, cols)
        x = col * cell_w
        y = label_h + height + row * cell_h
        tile = Image.new("RGB", (cell_w, cell_h), "#f5f7fb")
        label = ImageDraw.Draw(tile)
        label.rectangle((4, 8, cell_w - 5, 127), fill="#7d8b9c")
        try:
            with Image.open(path) as asset:
                thumb = asset.convert("RGBA")
            thumb.thumbnail((cell_w - 16, 112), Image.Resampling.LANCZOS)
            tile.paste(thumb, ((cell_w - thumb.width) // 2, 68 - thumb.height // 2), thumb)
        except OSError as exc:
            print(f"Warning: cannot preview separated asset {path}: {exc}", file=sys.stderr)
            label.text((8, 60), "Preview unavailable", fill="#721c24")
        label.text((6, 132), f"{index + 1}  {path.name}", fill="#19324b")
        canvas.paste(tile, (x, y))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)
    print(f"Wrote {out_path}")
