# Image to Editable PPT Skill Documentation

<video controls playsinline preload="none" width="100%" poster="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/image-to-editable-ppt-promo-poster.png" aria-label="Demo video">
  <source src="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9" type="video/mp4">
  <a href="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9">Demo video</a>
</video>

Image to Editable PPT is a skill that converts images, PDFs, and image-based PowerPoint files into **object-level editable PowerPoint presentations** (`.pptx`). It first normalizes the input into page-level tasks, then rebuilds each page as a `.pptx`: readable text is restored as native text boxes whenever possible, simple geometry is recreated as PowerPoint shapes, and complex visual elements are preserved as separate image assets with source records.

![Image to Editable PPT overview](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/image-to-editable-ppt-overview.png)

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

If you just want to get started, see [Quick Start](/en/quickstart.md).

To understand why the skill is designed this way and why it consumes substantial tokens, see [Design Principles](/en/design.md).

For installation, updates, or third-party image API configuration, see [Installation and Configuration](/en/installation.md).

To understand the complete conversion process and output structure, see [Standard Workflow](/en/workflow.md).

If you are already using the skill and run into problems, see [FAQ](/en/faq.md).

## Pages

- [Quick Start](/en/quickstart.md): the shortest path for first-time users, example commands, and output files.
- [Design Principles](/en/design.md): object-level reconstruction, the rebuild–self-check–revision loop, and how this skill works alongside codex-ppt.
- [Installation and Configuration](/en/installation.md): installation and update options, recommended permissions, image backends, and third-party API fallback.
- [Standard Workflow](/en/workflow.md): the complete flow from input normalization and page dispatch through page reconstruction, final assembly, validation, and the output directory structure.
- [FAQ](/en/faq.md): common questions about token usage, permission modes, reconstruction accuracy, and agent support.
- [Example Prompts](/en/prompts.md): reusable prompts for converting a single image, multiple images, a PDF, or an image-based PowerPoint file.

## Conversion Examples

| Original | Editable result |
| --- | --- |
| ![Original market overview](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-market-snapshot.png) | ![Editable market overview](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-editable-ppt-result-market-snapshot.png) |
| ![Original project status report](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-status-report.png) | ![Editable project status report](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-editable-ppt-result-status-report.png) |
| ![Original kidney cancer MDT infographic](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-mdt-kidney-cancer.jpg) | ![Editable kidney cancer MDT infographic](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-editable-ppt-result-mdt-kidney-cancer.png) |

## Key Features

- Multiple input formats: convert a single image, multiple images, a multi-page PDF, or an image-based PowerPoint file into an editable `.pptx`.
- Object-level reconstruction: text becomes native text boxes, simple geometry becomes PowerPoint shapes, and complex visual elements remain separate image assets, so all three object types can be adjusted independently.
- Supports complete native curve paths, dash styles, and endpoint arrows for editing a whole line’s shape and style; curve paths are not data-linked charts. In PowerPoint, right-click a curve, choose **Edit Points**, select an endpoint or vertex, and drag its white control handle to adjust curvature.
- Text measurements run locally without an OCR key. Legacy settings do not trigger remote OCR. The built-in detector examines overlapping regions to estimate line positions, glyph heights and font-size groups. The AI reads the text from the original image. Small, rotated or low-contrast labels can be missed or merged. Check decimals, units and chart values carefully. Model calls and image generation or editing may still use the network.
- Parallel multi-page reconstruction: the main agent dispatches multi-page inputs to page workers/subagents in parallel; single-page inputs use the same reconstruction flow locally in the main agent.
- Image generation and editing prefer the current agent's built-in `image_gen.imagegen` tool. Only defined fallback conditions invoke `editppt image`, whose CLI selects between Codex OAuth and an OpenAI-compatible API.
- Speaker notes from `.pptx` inputs are copied unchanged to the matching output pages without translation, summarization, or rewriting.
- Stable page order: multiple images follow the order provided, while PDFs and `.pptx` files preserve their original page order.

## Important Notes

**This is not a lightweight converter.** The skill uses a multi-agent reconstruction workflow in which AI performs a rebuild → self-check → page-level revision loop, potentially over multiple iterations. It can consume substantial tokens: reconstructing a 10-slide deck may use an entire five-hour ChatGPT allowance, and a single slide may take more than 10 minutes. **ChatGPT Pro is recommended; Plus users should proceed with caution.**

**Do not use this skill unless you have a strong need for editability.** A lighter alternative is to use `gpt-image-2.5-sunburst` directly: send it the slide image you want to change and ask it to make the targeted edits.

**We recommend running this skill in Codex with Full Access enabled.** Otherwise, approval prompts may repeatedly interrupt image generation and subagent dispatch. See [Installation and Configuration](/en/installation.md).

This skill does not create a new presentation from an article, report, outline, or idea. If your goal is to generate a presentation, use [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill).

## Related Links

- GitHub repository: https://github.com/ningzimu/image-to-editable-ppt-skill
- Project website: https://ppt-skill.ningzimu.vip
- Presentation-generation skill (sister project): https://github.com/ningzimu/codex-ppt-skill
- Design and optimization experience: [What 2,000 GitHub Stars Taught Me: Great AI Skills Are Tuned, Not Written](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)
