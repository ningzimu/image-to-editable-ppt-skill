# Image to Editable PPT Skill

[简体中文](README.md) · **English** · [한국어](README_ko.md)

[![Docs](https://img.shields.io/badge/Docs-Guide-111827)](https://ningzimu.github.io/image-to-editable-ppt-skill/#/en/) [![Support](https://img.shields.io/badge/Support-Get_Help-2CA5E0)](https://t.me/CodexPPT) [![GitHub stars](https://img.shields.io/github/stars/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=stars)](https://github.com/ningzimu/image-to-editable-ppt-skill/stargazers) [![GitHub forks](https://img.shields.io/github/forks/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=forks)](https://github.com/ningzimu/image-to-editable-ppt-skill/forks)

Stuck with a sharp-looking slide screenshot, a scanned PDF, or an AI-generated image deck you can't edit? This skill takes each slide apart and rebuilds it as a **genuinely editable `.pptx`**: readable text comes back as real text boxes, shapes, curves, and regular tables become native PowerPoint objects, and icons, photos, or illustrations are cleanly separated into standalone image assets with provenance records.

https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9

![Image to Editable PPT project overview](assets/image-to-editable-ppt-promo-poster.png)

## Sponsor

<table>
<tr>
<td width="180" align="center"><img src="assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>An efficient choice for bulk image-to-PPT conversion.</strong> Need to convert many images or PDFs into editable PPT files? Codia NoteSlide offers fast, affordable online conversion for batch processing. If you already subscribe to ChatGPT and want to use Codex to rebuild slides individually and iteratively refine text and layouts, you can continue using this project. <a href="https://codia.ai/noteslide/r/12daee802"><strong>Try Codia NoteSlide →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>Take your editable PPTs further.</strong> Use Python to edit, convert, and generate PowerPoint files programmatically, enabling AI Agents to handle the next steps directly through code. <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>Try Spire.Presentation for Python →</strong></a></td>
</tr>
</table>

## Before & After

### Example 1: Garden Hall Slide (1 Image → 41 Independent Objects)

<table>
  <tr>
    <th width="50%" align="center">Original Slide</th>
    <th width="50%" align="center">Rebuilt Editable PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-mengyang-garden-hall.jpg" alt="Garden hall original slide" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-mengyang-garden-hall.webp" alt="Garden hall rebuilt editable PPT" width="100%"></td>
  </tr>
</table>

![Garden hall exploded view (1 background, 16 foreground assets, 16 text boxes, 8 shapes)](assets/showcase-exploded-mengyang-garden-hall.webp)

### Example 2: Wonder of the Night Slide (1 Image → 32 Independent Objects)

<table>
  <tr>
    <th width="50%" align="center">Original Slide</th>
    <th width="50%" align="center">Rebuilt Editable PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-night-wonder.webp" alt="Wonder of the night original slide" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-night-wonder.webp" alt="Wonder of the night rebuilt editable PPT" width="100%"></td>
  </tr>
</table>

![Wonder of the night exploded view (1 background, 8 foreground assets, 19 text boxes, 4 shapes)](assets/showcase-exploded-night-wonder.webp)

### Example 3: Investment Platform Infographic (1 Image → 152 Independent Objects)

<table>
  <tr>
    <th width="50%" align="center">Original Slide</th>
    <th width="50%" align="center">Rebuilt Editable PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-investment-platform.webp" alt="Investment platform infographic original slide" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-investment-platform.webp" alt="Investment platform infographic rebuilt editable PPT" width="100%"></td>
  </tr>
</table>

![Investment platform infographic exploded view (1 background, 28 foreground assets, 73 text boxes, 50 shapes)](assets/showcase-exploded-investment-platform.webp)

## Up and Running in Two Steps

### 1. Let Your Agent Install It

Send this one line to your agent—it installs both the skill and the required `editppt` CLI automatically (no API setup needed unless you plan to use a third-party image service):

```text
Install the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill
```

Whenever you want the latest version:

```text
Update the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill
```

### 2. Drop In Your Slides

Pick `image-to-editable-ppt` in any agent that supports explicit skill selection (type `$image-to-editable-ppt` in Codex), then paste/attach your files or pass local paths:

```text
$image-to-editable-ppt Convert this image into an editable PowerPoint.
$image-to-editable-ppt Convert these images into one editable PowerPoint.
$image-to-editable-ppt Convert <path-to-deck.pdf> into an editable PowerPoint.
$image-to-editable-ppt Convert <path-to-image-based.pptx> into an editable PowerPoint.
```

## Before You Start

- **Turn on Full Access in Codex**: Conversions run for a while and handle image generation/editing, file reads and writes, and subagent dispatch automatically. "Ask for Approval" interrupts constantly, and even "Approve for me" can pause on image or third-party API calls—leaving an unattended run stuck waiting for a click.
- **Model floor**: Output relies heavily on visual reasoning and strict workflow adherence—quality is **not guaranteed on models below `gpt-5.5`**.
- **Scope & further reading**: This skill rebuilds existing visual slides into editable PPTs; to author a brand-new deck from an article, report, outline, or idea, use our sister project [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill). For a side-by-side comparison of both skills, flip through [skill_duo_intro.pdf](assets/skill_duo_intro.pdf) (a 20-slide deck generated by `codex-ppt` using the prompt: *"请分别阅读 Codex PPT和 Image to Editable PPT 这两个技能的内容，然后用 Codex PPT 帮我做一个PPT吧，20页，每个技能的介绍10页。"*). For the story behind tuning this skill from "works once" to reliable, read the Chinese essay [What 2,000 GitHub Stars Taught Me: Great AI Skills Are Tuned, Not Written](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q).

## What Actually Becomes Editable

Works with **a single image, multiple images (in the exact order you provide), multi-page PDFs, and image-based PPT / PPTX decks**, always outputting `.pptx`. If your input is a `.pptx`, original speaker notes are carried over verbatim per slide—no translation, summarizing, or edits.

Here is what each kind of slide content turns into, and where the real limits sit:

| On the Original Slide | In the Output `.pptx` | Real-World Boundaries |
| --- | --- | --- |
| Titles, body copy, labels, legends, axis text | **Native PowerPoint text boxes** (matching levels share one font size) | Always double-check dense fine print, rotated text, low-contrast labels, decimals, units, and chart numbers |
| Rectangles, cards, dividers, connectors, arrows, curves | **Native shapes & smooth curve paths** (dash styles & arrowheads included; right-click a curve → **Edit Points** → drag white handles to reshape) | Curves edit geometry only—they are not data-linked charts |
| Regular row-and-column tables | **Native PowerPoint tables** (editable cells, row/column proportions, rectangular merges, basic styling) | Diagonal headers and cell-embedded images aren't supported yet; illegible cells or merges fail honestly instead of guessing |
| Photos, illustrations, icons, badges, hand-drawn marks, occluded complex backgrounds | **Standalone image assets with provenance** (free to move, resize, and swap) | Internal editability isn't guaranteed; foreground visuals are extracted onto sparse flat-background sheets and cropped by object region (keeping small detached strokes), and if compliant assets can't be produced, that slide fails rather than faking it with crude shapes or text over a full-page screenshot |
| Math formulas | **LaTeX-rendered standalone images** (SVG preferred, PNG fallback) | Not native editable PowerPoint equations |

> To be upfront: some elements and text boxes may shift slightly, and we **don't guarantee a 100% pixel-identical replica or lossless editability for every object**. Don't judge results by thumbnails alone—open the `.pptx` and inspect real text editability, object structure, asset provenance, and preview comparisons together.

## How It Runs & Configuration Notes

- **What kind of agent does it need?**
  Any agent that can load skills, read/write local files, and run CLI commands. A 1-page input runs right in the main agent via `editppt run dispatch --local`; multi-page decks dispatch in parallel (up to 6 slides at once by default) to real subagents—so if your host environment can't spawn subagents, multi-page runs won't execute there.
- **Do I need an OCR key? Is it offline?**
  No OCR key required. During preparation, a local pass measures text line boxes, glyph heights, and font-size groups (geometry only—it doesn't read characters), while the model reads the actual text straight from the source image. Model inference and image generation/editing still use the network, so **this is not a fully offline tool**.
- **Which image backend runs, and when do I need an API key?**
  The workflow tries your host's built-in image tool first (such as Codex `image_gen.imagegen`) and only falls back to the `editppt image` CLI if the built-in tool is unavailable, errors out, can't read an input, or returns no valid local file—checking local Codex OAuth (`~/.codex/auth.json`) before an OpenAI-compatible API. Note that `editppt doctor` only checks local dependencies and CLI fallback readiness; it can't see whether your host agent has a built-in image tool.
  Most Codex subscribers don't need to configure anything. Only if you want a third-party image API/proxy, run in a non-Codex agent without Codex OAuth (such as Claude Code, OpenClaw, or Hermes Agent), or see the CLI report missing credentials, configure them locally yourself: edit `~/.editppt/config.yaml` (`%USERPROFILE%\.editppt\config.yaml` on Windows) to set `OPENAI_API_KEY` (and optionally `OPENAI_BASE_URL` and `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`), set those environment variables in your local runtime environment or secret manager (which override the config file), or run `editppt config --import-codex-ppt` locally if you already have `~/.codex-ppt-skill/.env`, then verify with `editppt doctor --check-api` (secrets are masked in output). **Never paste real API keys into AI chat, prompts, shell command history, or your project, job, or skill folder.**
- **Why does it take longer than a typical converter?**
  Every slide goes through a disciplined loop—clean background → extract foreground assets → build native objects → compare against the original and patch only what failed (reusing verified assets and stopping as soon as checks pass, rather than chasing harmless edge pixels). Once every slide passes, the final `.pptx` is rebuilt cleanly in slide order from each page's `manifest.json` and validated end to end.

## Under the Hood

For installation troubleshooting, full workflow details, resuming interrupted runs, or copy-paste prompts, visit the [online documentation](https://ningzimu.github.io/image-to-editable-ppt-skill/#/en/).

<details>
<summary>Inspect a conversion job folder (<code>output/image-to-editable-ppt/{job-id}/</code>)</summary>

```text
output/image-to-editable-ppt/{job-id}/        # Isolated conversion job folder
├── input/                                    # Copies of original input files
├── deck_manifest.json                        # Deck page list and output settings
├── page_jobs.json                            # Per-page dispatch and completion state
├── run_state.json                            # Overall run state
├── notes_manifest.json                       # Extracted .pptx speaker notes and mapping
├── final/                                    # Final deliverables
│   ├── {origin}_edited.pptx                  # Final editable PPTX
│   ├── validation.json                       # Deck-wide validation report
│   └── run_summary.json                      # Run summary
└── pages/                                    # Per-slide reconstruction workspaces
    ├── page_001/                             # Slide 1 workspace
    │   ├── source.png                        # Normalized source image
    │   ├── text_hints.json                   # Locally measured text boxes, glyph heights, and size groups
    │   ├── text_hints.png                    # Labeled text-measurement overlay
    │   ├── page_request.json                 # Slide settings and image backend config
    │   ├── worker-prompt.md                  # Generated prompt for the page reconstructor
    │   ├── imagegen-jobs.json                # Image generation/edit calls and results for this slide
    │   ├── assets/                           # Extracted standalone image assets
    │   ├── page.pptx                         # Single-slide PPTX (verified during record)
    │   ├── preview.png                       # Reconstructed slide preview
    │   ├── split_assets_contact.png          # Source vs. preview, plus each distinct extracted asset used
    │   ├── manifest.json                     # Slide text, shapes, and assets (source of truth for finalize)
    │   ├── validation.json                   # Slide validation report
    │   └── page_result.json                  # Slide artifact index
    └── page_002/                             # Subsequent slide workspace
        └── ...
```

</details>

<details>
<summary>Inspect repository layout</summary>

```text
.
├── .github/                              # GitHub workflows and repo checks
├── assets/                               # Documentation showcase images and intro deck
├── docs/                                 # Online documentation site (zh / en / ko)
├── skills/                               # Installable skill packages
│   └── image-to-editable-ppt/            # The image-to-editable-ppt skill
│       ├── SKILL.md                      # Skill entrypoint and execution rules
│       ├── agents/                       # Skill metadata for agent UIs
│       ├── cli/                          # Self-contained `editppt` CLI and deterministic builder
│       ├── references/                   # Reconstruction, state-machine, and QA specs
│       ├── prompts/                      # Page worker prompt templates
│       └── scripts/                      # Skill-local prompt builder scripts
├── AGENTS.md                             # Repo collaboration and editing rules
├── CHANGELOG.md                          # Release changelog
├── LICENSE                               # Open-source license
├── README.md                             # Chinese README
├── README_en.md                          # English README
└── README_ko.md                          # Korean README
```

</details>

## Support & License

Hit a snag or have ideas? Check the [online documentation](https://ningzimu.github.io/image-to-editable-ppt-skill/#/en/), join [CodexPPT on Telegram](https://t.me/CodexPPT), or [open an issue](https://github.com/ningzimu/image-to-editable-ppt-skill/issues/new).

Released under the **MIT** License.
