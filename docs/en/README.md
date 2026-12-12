# Image to Editable PPT Skill Documentation

<video controls playsinline preload="none" width="100%" poster="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/image-to-editable-ppt-promo-poster.png" aria-label="Demo video">
  <source src="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9" type="video/mp4">
  <a href="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9">Demo video</a>
</video>

Image to Editable PPT turns slide images, PDFs, and image-based PowerPoint decks back into **object-level editable PowerPoint (`.pptx`) files**: readable text becomes native text boxes, simple shapes, curves, and regular tables become native PowerPoint objects, complex visuals such as photos and icons become standalone image assets with clear provenance, and math formulas are rendered via LaTeX into standalone formula images.

## Sponsor

<table>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>An efficient choice for bulk image-to-PPT conversion.</strong> Need to convert many images or PDFs into editable PPT files? Codia NoteSlide offers fast, affordable online conversion for batch processing. If you already subscribe to ChatGPT and want to use Codex to rebuild slides individually and iteratively refine text and layouts, you can continue using this project. <a href="https://codia.ai/noteslide/r/12daee802"><strong>Try Codia NoteSlide →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>Take your editable PPTs further.</strong> Use Python to edit, convert, and generate PowerPoint files programmatically, enabling AI Agents to handle the next steps directly through code. <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>Try Spire.Presentation for Python →</strong></a></td>
</tr>
</table>

## How to Read These Docs

Jump straight to the page that matches what you need right now:

| Page | Best When You Want To | What's Inside |
| --- | --- | --- |
| [Quick Start](/en/quickstart.md) | Try your first slide as quickly as possible | Pre-flight checklist, shortest path to run, what to inspect, and output overview |
| [Installation and Configuration](/en/installation.md) | Install, update, adjust permissions, or set up a third-party image API | One-sentence/manual install & update, Codex Full Access, runtime requirements, and image API setup |
| [Example Prompts](/en/prompts.md) | Copy ready-to-send prompts into your agent | Single/multi-image, PDF, image-based PPTX, quality checks, resuming runs, and single-slide repairs |
| [Standard Workflow](/en/workflow.md) | See what happens at each step and where files go | Full conversion stages, editable object scope, output folder layout, and real limits |
| [Design Principles](/en/design.md) | Understand the architecture and why it uses substantial tokens | Three-step object reconstruction, local hints vs. model reading, self-check loop, and split with `codex-ppt` |
| [FAQ](/en/faq.md) | Sort out quotas, permissions, fidelity, stalls, or errors | Common questions, capability limits, and step-by-step troubleshooting |

## Conversion Examples

### Example 1: Garden Hall Slide (1 Image → 41 Independent Objects)

| Original | Rebuilt Editable PPT |
| :---: | :---: |
| ![Garden hall original slide](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-mengyang-garden-hall.jpg) | ![Garden hall rebuilt editable PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-mengyang-garden-hall.webp) |

![Garden hall exploded view (1 background, 16 foreground assets, 16 text boxes, 8 shapes)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-mengyang-garden-hall.webp)

### Example 2: Wonder of the Night Slide (1 Image → 32 Independent Objects)

| Original | Rebuilt Editable PPT |
| :---: | :---: |
| ![Wonder of the night original slide](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-night-wonder.webp) | ![Wonder of the night rebuilt editable PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-night-wonder.webp) |

![Wonder of the night exploded view (1 background, 8 foreground assets, 19 text boxes, 4 shapes)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-night-wonder.webp)

### Example 3: Investment Platform Infographic (1 Image → 152 Independent Objects)

| Original | Rebuilt Editable PPT |
| :---: | :---: |
| ![Investment platform infographic original slide](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-investment-platform.webp) | ![Investment platform infographic rebuilt editable PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-investment-platform.webp) |

![Investment platform infographic exploded view (1 background, 28 foreground assets, 73 text boxes, 50 shapes)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-investment-platform.webp)

## Key Features

- **Flexible inputs, predictable slide order**: Handles a single image, multiple images, a multi-page PDF, or an image-based PPT / PPTX and always outputs an editable `.pptx`. Multiple images follow the exact order you provide; PDFs and `.pptx` files keep original page numbers. Original `.pptx` speaker notes are copied verbatim per slide without translation, summarization, or edits.
- **Right object type for each element**:
  - **Native text boxes**: Readable text comes back as native PowerPoint text boxes, with matching text levels kept at one consistent font size;
  - **Native shapes and curves**: Simple geometry and smooth native curve paths with dash styles and endpoint arrows. In PowerPoint, right-click a curve, choose **Edit Points**, and drag its white control handles to adjust curvature (curve paths edit geometry only and are not data-linked charts);
  - **Native tables**: Regular row-and-column tables become native PowerPoint tables with editable cells, row/column proportions, rectangular merges, and basic styling (diagonal headers and cell-embedded images are not yet supported);
  - **Independent image assets and formulas**: Photos, illustrations, icons, badges, hand-drawn marks, and occluded complex backgrounds become standalone image assets with provenance records (movable and resizable, without guaranteeing internal editability); math formulas are transcribed into LaTeX and rendered with `editppt formula render-latex` as standalone images (SVG preferred, PNG fallback) rather than native PowerPoint equations.
- **Local text measurement + direct model reading**: `editppt prepare` generates `text_hints.json` and `text_hints.png` locally with no OCR key. Built-in measurement only estimates where text sits and how big it is without recognizing characters; the model reads the actual text from the source image. Dense small print, rotated text, low-contrast labels, decimals, units, and chart numbers still deserve a quick human check.
- **Local execution for one slide, parallel workers for decks**: Single-page inputs run locally in the main agent via `editppt run dispatch --local`; multi-page decks are dispatched in parallel batches (default `max_concurrent_pages`: 6) to real page workers/subagents, with inspectable state and resumable progress.
- **Automatic image-tool fallback and clear network boundaries**: Image generation and editing prefer the host built-in image tool (such as Codex `image_gen.imagegen`) and only fall back to the `editppt image` CLI when the built-in tool is unavailable, errors out, cannot read an input, or returns no valid local file (trying local Codex OAuth `~/.codex/auth.json` before an OpenAI-compatible API). `editppt doctor` cannot detect the host built-in tool. Model inference and image processing may still use the network—this skill is not fully offline.

## Important Notes

- **Enable Full Access in Codex**: Conversions run for a while and handle image calls, file I/O, and subagent dispatch automatically; running without Full Access can pause repeatedly for manual approval. See [Installation and Configuration](/en/installation.md).
- **Model floor**: Output relies heavily on visual reasoning and strict workflow adherence—quality is **not guaranteed on models below `gpt-5.5`**.
- **Scope**: This skill rebuilds existing visual slides into editable PPTs; to create a brand-new deck from an article, report, outline, or idea, use [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill).
- **Keep realistic fidelity expectations**: Neither a 100% pixel-identical replica nor lossless internal editability for every object is guaranteed. Judge deliverables by PPTX structure, editable text coverage, asset provenance, and preview comparisons together.

## Related Links

- GitHub repository: https://github.com/ningzimu/image-to-editable-ppt-skill
- Project website: https://ppt-skill.ningzimu.vip
- Community support (Telegram): https://t.me/CodexPPT
- Presentation-generation skill (sister project): https://github.com/ningzimu/codex-ppt-skill
- Two-skill comparison deck: [skill_duo_intro.pdf](https://github.com/ningzimu/image-to-editable-ppt-skill/blob/main/assets/skill_duo_intro.pdf)
- Design and tuning story (Chinese): [What 2,000 GitHub Stars Taught Me: Great AI Skills Are Tuned, Not Written](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)
- License: MIT
