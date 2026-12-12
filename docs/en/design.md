# Design Principles

Image to Editable PPT Skill solves one specific problem: turning slides you can see—but can't edit—back into PowerPoint decks (`.pptx`) where individual objects can actually be modified.

For the full story behind designing and tuning this skill, read the Chinese essay [What 2,000 GitHub Stars Taught Me: Great AI Skills Are Tuned, Not Written](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q).

## Object-Level Reconstruction, Not a Full-Slide Image

Not every element on a slide has the same editing value. This skill moves through three strict steps—**background cleanup → foreground asset separation → native element reconstruction**—deciding object boundaries first before converting anything to native PowerPoint elements:

- **Readable text** → native text boxes or native table cells, so you can edit wording, font size, and color directly while keeping matching text levels at one consistent size.
- **Simple geometry, curves, and regular tables** → native PowerPoint shapes, smooth native curve paths (with dash styles, endpoint arrows, and **Edit Points** for reshaping—not data-linked charts), and native tables (with editable cells, row/column proportions, and rectangular merges).
- **Complex visual elements** (photos, illustrations, icons, badges, hand-drawn marks, and occluded complex backgrounds) → extracted through image editing onto sparse flat-background asset sheets, cropped by whole-object regions after background removal (preserving small disconnected strokes), and placed as standalone image assets with provenance records. You can move and resize them freely, though internal editability isn't guaranteed.
- **Math formulas** → transcribed by the model into LaTeX and rendered via `editppt formula render-latex` into standalone formula images (SVG preferred, PNG fallback), preserving accurate math typography instead of cobbling formulas together out of loose text boxes.

Setting background and foreground boundaries before native reconstruction keeps decorative text inside logos or UI screenshots from turning into stray text boxes, and blocks shortcuts like slapping text boxes over a full-page screenshot or pasting a table as a flat image. Only genuinely non-reconstructible base regions—such as maps, heatmaps, or complex UI base imagery—stay as standalone image assets with explicit provenance.

## Measurement-Driven Text Restoration

Eyeballing font sizes alone often leaves text too small, headings inconsistent, or boxes overflowing—while wiring in an external OCR API brings extra API keys, network coupling, and character misreads.

Instead, `editppt prepare` runs local geometric text measurement on every slide, writing `text_hints.json` and `text_hints.png`:

- **Geometry and reading stay separate**: The built-in detector estimates only line boxes, glyph heights, and font-size groups locally with no OCR key and no text recognition; the model reads the actual text straight from `source.png`.
- **Advisory guide, not blind truth**: The model pairs measured geometry with its own reading of the slide, aligns same-level text via size groups, and double-checks dense small print, rotated text, low-contrast labels, decimals, units, and chart numbers.
- **Clear network boundary**: Local text measurement doesn't make the whole skill offline—model inference and image generation/editing may still use the network.

## Rebuild → Self-Check → Page-Level Revision

Looking similar doesn't prove a slide is editable, and a first pass rarely gets both layout and structure right. Each page reconstructor (the main agent in single-page local mode, or a page worker in multi-page mode) builds `page.pptx`, `preview.png`, and `split_assets_contact.png` deterministically from `manifest.json`, inspects them against `source.png`, runs `editppt page validate`, and fixes only what failed while reusing verified assets. Once checks pass, work stops—harmless minor edges don't trigger endless regeneration.

That closed loop is why this skill takes more time and tokens than a one-shot converter. When you genuinely need object-level editing, that trade-off pays off because an uneditable pixel clone misses the point.

## Parallel Multi-Page Processing with Inspectable State

- **Local claim for one slide, real workers for many**: A single slide is handled locally by the main agent via `editppt run dispatch --local` under the same rules; multi-page decks are dispatched in parallel to independent page workers up to `max_concurrent_pages` (default 6), each touching only its own `pages/page_NNN/` directory.
- **Inspectable, resumable progress**: Dispatch, validation recording, resets, and final assembly all run through `editppt` commands, recording state and asset hashes in `page_jobs.json` and `run_state.json` so interrupted jobs pick up cleanly where they stopped.
- **`manifest.json` as the assembly source**: `editppt run finalize` rebuilds the final `.pptx` in page order from recorded `manifest.json` files, copies `.pptx` speaker notes verbatim, and runs deck-wide structural checks.
- **Evaluate more than previews**: Don't judge quality from preview thumbnails alone—check PPTX object structure, editable text coverage, asset provenance, and `preview.png` / `split_assets_contact.png` comparisons together. See [Standard Workflow](/en/workflow.md) for the full details.

## Two Skills, Two Responsibilities

This skill handles reconstruction, not creation. Authoring a fresh presentation from an article, report, outline, or idea belongs to its sister project [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill):

- **codex-ppt**: content → image-based PowerPoint. Visually unified and predictable for most talks and reports.
- **image-to-editable-ppt**: existing visual slides → object-level editable PowerPoint. Bring it out only when individual objects genuinely need editing.

For a side-by-side comparison of both skills, browse [skill_duo_intro.pdf](https://github.com/ningzimu/image-to-editable-ppt-skill/blob/main/assets/skill_duo_intro.pdf)—a deck generated with `codex-ppt` itself.
