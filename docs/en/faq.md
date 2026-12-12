# FAQ

## Why Does It Consume Substantial Tokens?

Every slide goes through a **rebuild → source comparison → local-repair** loop, and complex slides can take several rounds to get right. When a check fails, the workflow reuses verified assets for targeted fixes and stops as soon as checks pass rather than regenerating over harmless edges; even so, complex slides can still consume substantial tokens. For your first run, test one representative slide first.

## When Should I Not Use This Skill?

This skill rebuilds existing visual slides into object-level editable PPTs—it does not author a brand-new deck from an article, report, outline, or idea (use [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) for deck creation). Likewise, if you don't need to edit individual text boxes, shapes, or tables afterward, there's no need to run full object-level reconstruction.

## Why Is Full Access Recommended?

Conversions can run for a long time and perform image generation/editing, file reads and writes, subagent dispatch, and polling automatically. "Ask for Approval" interrupts the run constantly, and even "Approve for me" can pause on image calls or third-party API requests—stalling unattended runs. See [Installation and Configuration](/en/installation.md).

## Do I Need to Configure OCR?

No. `editppt prepare` measures text locally by default with **no OCR key and no external OCR service**.

Two quick things to keep in mind:

- **Geometry only, no character recognition**: The local detector estimates where text sits and how big it is without reading characters; the model reads the actual text straight from the source image. Dense small print, rotated text, and low-contrast labels can be missed or merged—always double-check decimals, units, and chart numbers.
- **Not fully offline**: Local text measurement uses no network, but model inference and image generation/editing may still require network access.

## Which Input Formats Are Supported?

A single image, multiple images, a multi-page PDF, or an image-based PPT / PPTX—always outputting an editable `.pptx`. Multiple images follow the order you provide, while PDFs and `.pptx` files keep their original page order. Original `.pptx` speaker notes are copied verbatim per slide without translation, summarization, or edits.

## Can the Conversion Reproduce the Source Image Exactly?

Neither a 100% pixel-identical replica nor lossless editability for every object is guaranteed:

- **Natively editable objects**: Readable text becomes native text boxes; simple shapes and smooth curve paths become native objects (curves support **Edit Points** for geometry, not data-linked charts); regular row-and-column tables become native PowerPoint tables (diagonal headers and cell-embedded images aren't supported yet).
- **Independent image assets**: Photos, illustrations, icons, badges, hand-drawn marks, and occluded complex backgrounds remain standalone image assets with provenance records—you can move and resize them, though internal editability isn't guaranteed.
- **Math formulas**: Transcribed into LaTeX and rendered with `editppt formula render-latex` into standalone formula images (SVG preferred, PNG fallback), not native editable PowerPoint equations.
- **Positioning and review**: Some elements and text boxes may shift slightly. Judge deliverables by PPTX object structure, editable text coverage, asset provenance, and preview comparisons together—see the Limitations section in [Standard Workflow](/en/workflow.md).

## Does It Support Agents Other Than Codex?

Yes, with a few requirements. Your host agent needs skill loading, local file read/write access, and CLI execution:

- **Single-page runs**: Handled locally by the main agent via `editppt run dispatch --local`—no page worker needed.
- **Multi-page runs**: Require page worker/subagent dispatch. If your environment cannot spawn subagents, multi-page tasks cannot run there and need an environment that supports worker dispatch.
- **Image backend**: Non-Codex agents (such as Claude Code, OpenClaw, or Hermes Agent) usually lack Codex OAuth and need an OpenAI-compatible image API fallback. See [Installation and Configuration](/en/installation.md).
- **Model floor**: Output quality is **not guaranteed on models below gpt-5.5**.

## Which Image Generator Does It Use? Do I Need an API Key?

It follows a fixed fallback chain: **host built-in image tool (such as Codex `image_gen.imagegen`) first → `editppt image` CLI fallback second (trying local Codex OAuth `~/.codex/auth.json` before an OpenAI-compatible API in `~/.editppt/config.yaml` or environment variables)**.

- CLI fallback kicks in only when the built-in tool is unavailable, errors out, cannot read an edit input, or returns no valid local image.
- Codex subscribers usually don't need an API key.
- If you do need a third-party fallback, configure it locally yourself: edit `~/.editppt/config.yaml` (`%USERPROFILE%\.editppt\config.yaml` on Windows), set local environment variables (such as `OPENAI_API_KEY`) in your runtime environment, or import from an existing local `~/.codex-ppt-skill/.env` with `editppt config --import-codex-ppt`, then verify with `editppt doctor --check-api` (secrets are masked in output). **Never paste real API keys into AI chat, prompts, shell command history, or project folders**—see [Installation and Configuration](/en/installation.md).
- Note: `editppt doctor` checks only local dependencies and CLI fallback readiness—it **cannot detect whether the host agent provides a built-in image tool**.

## How Do I Update the Skill?

Tell your agent `Update the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill`, or download the latest zip from Releases, replace the existing folder, refresh the CLI (`pipx install --force --editable <skill-root>/cli`), and restart the agent. User-level API credentials live outside the skill directory in `~/.editppt/config.yaml`, so updates leave them untouched. See [Installation and Configuration](/en/installation.md).

## What Should I Do If a Conversion Stops Partway Through?

Run through this quick checklist to get back on track:

1. **Check for a waiting approval prompt**: If Full Access is off, look for a paused image-call, network, or subagent approval in your chat or terminal.
2. **Make sure a slow slide isn't still actively running**: Complex slides can legitimately take over 10 minutes—don't kill or reset an active page worker just because it's slow.
3. **Check run state and validation reports**: Progress lives in `page_jobs.json` and `run_state.json` inside `output/image-to-editable-ppt/{job-id}/`. If a slide failed or blocked, open `pages/page_NNN/validation.json` for the exact reason (such as missing image credentials or missing local TeX tooling for a formula warning).
4. **Fix the blocker and resume**: Once you resolve the issue, ask the AI to inspect the latest run and finish only the remaining slides—already recorded slides are preserved automatically. Grab a ready-made resume prompt from [Example Prompts](/en/prompts.md).
