# Example Prompts

The prompts below use Codex's `$` syntax. If you're using another agent with explicit skill selection, swap in that agent's syntax. You can paste or attach images, PDFs, and `.pptx` files right in the chat, or give local file paths.

## Convert One Image into an Editable PowerPoint

Single-page inputs are handled locally by the main agent—great for a first test or a quick one-slide rebuild:

```text
$image-to-editable-ppt Convert this image into an editable PowerPoint.
```

## Convert Multiple Images into One PowerPoint

Multi-page inputs are dispatched to page workers in parallel and keep the exact order you provide:

```text
$image-to-editable-ppt Convert these images into one editable PowerPoint, keeping the slides in the order provided.
```

## Convert a PDF into an Editable PowerPoint

```text
$image-to-editable-ppt Convert <path-to-deck.pdf> into an editable PowerPoint.
```

## Convert an Image-Based PowerPoint into an Editable PowerPoint

Original `.pptx` speaker notes are copied verbatim per slide without translation, summarization, or edits:

```text
$image-to-editable-ppt Convert <path-to-image-based.pptx> into an editable PowerPoint and keep the speaker notes on every slide.
```

## Local Text Measurement

Handy when you want to regenerate local line-box and font-size hints or double-check fine print and chart numbers against the original:

```text
Regenerate the local text measurements and double-check dense small print, decimals, units, and chart numbers against the original image.
```

## Configure a Third-Party Image API Fallback

Only needed when using a third-party image API / OpenAI-compatible proxy or running in a non-Codex agent without Codex OAuth. **Never put real API keys into prompts, AI chat, shell command history, or project folders**—configure `OPENAI_API_KEY` locally first following [Installation and Configuration](/en/installation.md) (edit `~/.editppt/config.yaml`, set local environment variables, or run `editppt config --import-codex-ppt`), then ask your agent to set only the non-secret fields and verify readiness:

```text
I have already configured my third-party image API key locally (I will not paste the key in chat). Please update only the non-secret settings in editppt's user-level config—set the base URL to <https://xxx/v1> and the default image model to <model-name> (skip if already configured)—and run editppt doctor --check-api to verify that CLI fallback is ready.
```

## Check Conversion Quality

Inspect object structure, editable text coverage, asset provenance, and previews together rather than judging by thumbnails alone:

```text
Compare each page's source.png, preview.png, split_assets_contact.png, and final/validation.json. Check for missing text, numeric discrepancies, misalignment, or missing assets, and summarize the validation results.
```

## Continue an Unfinished Task

Run progress is saved in `page_jobs.json` and `run_state.json`, so interrupted jobs can pick up where they left off without redoing finished slides:

```text
The conversion stopped partway through. Please check the latest run under output/image-to-editable-ppt/, keep all already recorded slides, finish the remaining ones, and assemble the final PPTX.
```

## Repair Specific Pages Only

If only one slide has a wrapping glitch, wrong number, or asset trim flaw, fix just that slide while reusing verified assets:

```text
Inspect slide 3 (pages/page_003) in the latest run, fix the title wrapping and chart number mismatch while reusing verified assets, rebuild and validate that slide, and update the final PPTX.
```
