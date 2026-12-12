import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image


RUNTIME = Path(__file__).resolve().parents[1] / "skills/image-to-editable-ppt/cli/editppt/runtime"
sys.path.insert(0, str(RUNTIME))

from remove_chroma_key import _alpha_counts, _apply_alpha_to_image  # noqa: E402


class AssetProcessingTest(unittest.TestCase):
    def test_repeated_colors_keep_input_alpha_and_sheet_settings(self):
        pixels = [(0, 255, 0, 255), (50, 186, 28, 255), (50, 186, 28, 127),
                  (19, 10, 59, 8), (19, 10, 59, 9), (255, 255, 255, 255)]
        clear = (0, 0, 0, 0)
        for soft, despill, opaque, partial in [
            (False, False, pixels[1], pixels[2]),
            (True, False, (50, 186, 28, 47), (50, 186, 28, 23)),
            (True, True, (50, 49, 28, 47), (50, 49, 28, 23)),
        ]:
            with self.subTest(soft=soft, despill=despill):
                image = Image.new("RGBA", (6, 2))
                image.putdata(pixels * 2)
                count = _apply_alpha_to_image(
                    image, key=(0, 255, 0), tolerance=12, spill_cleanup=despill,
                    soft_matte=soft, transparent_threshold=12, opaque_threshold=220,
                )
                expected = [clear, opaque, partial, clear, pixels[4], pixels[5]]
                self.assertEqual(expected * 2, [image.getpixel((x, y)) for y in range(2) for x in range(6)])
                self.assertEqual(count, 4)
                self.assertEqual(_alpha_counts(image), (12, 4, 6 if soft else 4))

    def test_contact_sheet_keeps_comparison_and_isolates_only_placed_splits(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp)
            Image.new("RGB", (180, 80), "white").save(page / "source.png")
            Image.new("RGB", (180, 80), "black").save(page / "preview.png")
            cli = [sys.executable, RUNTIME / "make_page_contact_sheet.py", page]
            subprocess.run(cli, check=True, capture_output=True)
            output = page / "split_assets_contact.png"
            with Image.open(output) as sheet:
                original = sheet.copy()
            self.assertEqual(original.size, (378, 112))
            red = (255, 0, 0)
            blue = (0, 0, 255)
            for name, color in (("a.png", red), ("b.png", blue)):
                icon = Image.new("RGBA", (7, 7))
                icon.putpixel((3, 3), (*color, 255))
                icon.save(page / name)
            manifest = {
                "images": [{"path": p} for p in ("./b.png", "a.png", "b.png", "formula.svg")],
                "asset_provenance": [
                    {"path": p, "source_type": "asset-sheet-separated"}
                    for p in ("a.png", "b.png", "unused.png")
                ] + [{"path": "formula.svg", "source_type": "latex-rendered-formula"}],
            }
            (page / "manifest.json").write_text(json.dumps(manifest))
            result = subprocess.run(cli, check=True, capture_output=True)
            self.assertEqual(result.stderr, b"")
            with Image.open(output) as sheet:
                self.assertEqual(sheet.crop((0, 0, *original.size)).tobytes(), original.tobytes())
                self.assertGreater(sheet.height, original.height)
                strip = sheet.crop((0, original.height, sheet.width, sheet.height))
                colors = {rgb: n for n, rgb in strip.getcolors(65536)}
                self.assertEqual((colors[red], colors[blue]), (1, 1))
                left = strip.crop((0, 0, strip.width // 2, strip.height))
                self.assertIn((1, blue), left.getcolors(65536))
                self.assertNotIn((1, red), left.getcolors(65536))


if __name__ == "__main__":
    unittest.main()
