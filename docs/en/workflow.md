# Standard Workflow

This page walks through a conversion from start to finish: what the AI does at each stage, which objects become editable, where every file lands, and where the real boundaries sit.

> When a slide fails validation, the workflow repairs only what broke while reusing verified assets, and stops as soon as checks pass rather than regenerating over harmless minor edges. Even so, complex slides can still consume substantial tokens.

## End-to-End Process

1. **Create a job folder and normalize input (`editppt prepare`)**: Creates an isolated task folder, converts images, PDFs, or image-based `.pptx` decks into per-slide `pages/page_NNN/source.png`, extracts `.pptx` speaker notes into `notes_manifest.json`, checks whether built-in `image_gen.imagegen` is available to record the image backend setup, and generates local `text_hints.json` and `text_hints.png` for every slide.
2. **Measure text geometry locally, read text from the image**: The built-in local detector estimates only text line boxes, glyph heights, and font-size groups—it doesn't recognize characters and needs no OCR key. Each page reconstructor reads the actual words straight from `source.png`, keeps matching text levels at the same font size, and double-checks dense small print, rotated text, low-contrast labels, decimals, units, and chart numbers.
3. **Run one slide locally or dispatch multi-slide decks (`editppt run next` / `dispatch`)**:
   - **Single-page input**: The main agent claims the page with `editppt run dispatch --local` and rebuilds it locally using the exact same prompt and validation flow.
   - **Multi-page input**: The main agent dispatches slides in parallel batches (up to `max_concurrent_pages`, default 6) to real page workers/subagents. If the environment cannot spawn subagents, multi-page runs stop and report the blocker instead of quietly falling back to sequential main-agent reconstruction.
4. **Rebuild and self-check each slide in three steps**: Each reconstructor works strictly inside its own `pages/page_NNN/` folder in order—**background cleanup → foreground asset separation → native element reconstruction**:
   - Solid or regular backgrounds are built natively; image editing is reserved for occluded complex backgrounds that need text or icons removed and filled in cleanly.
   - Foreground icons, illustrations, photos, and decorative marks are grouped onto sparse flat-background asset sheets, cropped by whole-object regions after background removal (keeping disconnected small strokes intact), and checked individually against `source.png`.
   - After writing `manifest.json`, the reconstructor runs `editppt page build`, `editppt page contact-sheet`, and `editppt page validate` to produce `page.pptx`, `preview.png`, `split_assets_contact.png`, and `validation.json`, fixing only affected objects and stopping once checks pass.
5. **Verify and record each slide (`editppt run record`)**: The main agent confirms that `page.pptx` matches `manifest.json`, all required files exist, and validation passed, then logs output and asset hashes in `page_jobs.json` (`pending` → `dispatched` → `recorded` → `accepted`/`complete`).
6. **Assemble and validate the final deck (`editppt run finalize`)**: The main agent reads each recorded `manifest.json` in slide order to rebuild the final `.pptx` (`page.pptx` is only used for per-slide verification, not stitched directly), copies `.pptx` speaker notes verbatim, and runs deck-wide structure, text-coverage, asset-hash, and notes-hash checks.

### Editable Object Scope

- **Native text boxes**: Titles, body copy, labels, legends, and axis labels come back as native PowerPoint text boxes with consistent same-level font sizes.
- **Native shapes and curves**: Simple rectangles, rounded cards, dividers, connectors, arrows, and smooth native curve paths with dash styles and endpoint arrows. In PowerPoint, right-click a curve, choose **Edit Points**, and drag its white control handles to adjust curvature (curve paths edit geometry only and are not data-linked charts).
- **Native tables**: Regular row-and-column tables become native PowerPoint tables with editable cells, row/column proportions, rectangular merges, and basic styling.
- **Independent image assets**: Photos, illustrations, icons, badges, hand-drawn marks, and occluded complex backgrounds become standalone image assets with provenance records—easy to move and resize, without guaranteeing internal editability.
- **Math formulas**: Transcribed by the model into LaTeX and rendered with `editppt formula render-latex` into standalone formula images (SVG preferred, PNG fallback when compatibility is unstable), rather than native editable PowerPoint equations.

## Input-to-Output Mapping

Every input format produces an editable PowerPoint `.pptx`:

| Input | Output |
| --- | --- |
| 1 image | 1-slide `.pptx` |
| Multiple images | Multi-slide `.pptx`, one slide per image in the exact order provided |
| Multi-page PDF | Multi-slide `.pptx`, mapping PDF page N to output slide N |
| Image-based PPT / PPTX | `.pptx` with the same slide count and page order |

Speaker notes are handled only for `.pptx` inputs. The main agent extracts them during `prepare` and copies them verbatim to matching slides during `finalize`—never translated, summarized, rewritten, or handed to page workers.

## Output Directory Structure

Every conversion stays neatly contained inside one isolated job folder:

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

## Limitations

- **Reconstruction only**: This skill rebuilds existing visual slides into editable objects; to author a new deck from scratch, use [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill).
- **Not fully offline**: Local text measurement needs no external OCR service, but model inference and image generation/editing may still use the network.
- **No 100% lossless guarantee**: Some elements and text positions may shift slightly. Photos, illustrations, icons, and hand-drawn marks remain standalone image assets without guaranteed internal editability, and math formulas are delivered as standalone images rather than native PowerPoint equations.
- **Table and curve limits**: Native tables don't yet support diagonal headers or images embedded in cells. When text, rows, columns, or merges are unclear, the workflow rechecks the source at full resolution and reports unresolved gaps honestly instead of guessing or substituting a table screenshot. Native curve paths edit geometry, not underlying chart data.
- **No quiet shortcuts on missing assets**: If neither the host built-in image tool nor CLI fallback can produce a compliant foreground asset, that slide fails validation or stays blocked—never downgraded to a warning or faked with crude shapes or text boxes laid over a full-page screenshot.
- **Don't judge by thumbnails alone**: Visual similarity doesn't prove editability. Review PPTX object structure, editable text coverage, asset provenance, and `preview.png` / `split_assets_contact.png` comparisons together.
