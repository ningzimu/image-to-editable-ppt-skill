# Quick Start

## Who This Is For

This page is for anyone trying Image to Editable PPT for the first time. Bring one or more slide images, a multi-page PDF, or an image-based `.pptx`, and ask your agent to use `image-to-editable-ppt` to rebuild it into an object-level editable PowerPoint (`.pptx`).

If you want to create a brand-new presentation from an article, report, outline, or idea, use its sister project [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) instead.

## Before You Begin

- **Model floor**: Output relies heavily on visual reasoning and workflow adherence—quality is **not guaranteed on models below `gpt-5.5`**. For your first run, start with a single representative slide before moving to a full deck.
- **Permissions**: In Codex, we strongly recommend enabling **Full Access** so image calls, file reads/writes, and subagent dispatch don't stall waiting for manual clicks. See [Installation and Configuration](/en/installation.md).
- **Runtime and network**: Text position and size measurement run locally without any OCR key, but model inference and image generation/editing may still use the network—**this is not a fully offline tool**. Single-page inputs run locally in the main agent, while multi-page inputs require an environment that can spawn page workers/subagents.

## Fastest Way to Use It

1. Install the skill using [Installation and Configuration](/en/installation.md) (the quickest way is sending: `Install the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill`).
2. Start a conversion in Codex with `$image-to-editable-ppt`. Paste or attach images, PDFs, or `.pptx` files right in the chat, or provide local file paths:

```text
$image-to-editable-ppt Convert this image into an editable PowerPoint.
```

Multi-page files work the same way:

```text
$image-to-editable-ppt Convert <path-to-deck.pdf> into an editable PowerPoint.
```

In other agents with explicit skill selection, swap in that agent's syntax. For ready-to-copy prompts (ordered multi-image decks, `.pptx` speaker notes, resuming interrupted runs, or fixing a single slide), head to [Example Prompts](/en/prompts.md).

## First-Use Recommendations

- **Start with one slide**: Run the full flow on one representative image to check quality, speed, and token usage before committing to a multi-page deck. Single-page inputs are claimed locally by the main agent via `editppt run dispatch --local` using the same workflow—no extra worker needed.
- **Stay nearby if approvals are enabled**: Without Full Access, a paused approval prompt will leave the run sitting idle until you click confirm.
- **Review by object type**: Open the output `.pptx` in PowerPoint and verify that readable text (native text boxes), simple geometry and curves (native shapes/paths), and regular row-and-column tables (native tables) can be edited separately. Photos, illustrations, icons, and badges become standalone image assets with provenance records—you can move and resize them, though internal editability isn't guaranteed. Math formulas are rendered via LaTeX into standalone formula images (SVG preferred, PNG fallback), not native PowerPoint equations.
- **Double-check fine print and numbers**: Local measurement only estimates where text sits and how large it is; the model reads the actual words from the source image. Always review dense small print, rotated text, low-contrast labels, decimals, units, and chart values against the original.

## Conversion Output

When the run finishes, everything is saved inside an isolated folder at `output/image-to-editable-ppt/{job-id}/`:

- `final/{origin}_edited.pptx`: Your final editable PowerPoint file (original `.pptx` speaker notes are copied verbatim per slide)
- `final/validation.json`: Deck-wide validation report (confirming structure, text coverage, and asset hashes passed)
- `final/run_summary.json`: High-level summary of the run
- `pages/page_NNN/`: Per-slide workspaces holding `source.png`, `text_hints.png`, `preview.png`, `split_assets_contact.png`, `manifest.json`, and related artifacts for inspection or targeted fixes

See [Standard Workflow](/en/workflow.md) for the full stage breakdown and folder tree, and [FAQ](/en/faq.md) if a run stalls or fails validation.
