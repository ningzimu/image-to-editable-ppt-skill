# Page Reconstructor Prompt Template

Placeholders of the form `{{NAME}}` are filled by `scripts/build-page-worker-prompt.py`.

```text
Rebuild one page for image-to-editable-ppt.

Run dir: {{RUN_DIR}}
Page id: {{PAGE_ID}}
Page dir: {{PAGE_DIR}}
Source image: {{SOURCE_IMAGE}}

You own only this Page dir. Do not edit deck_manifest.json, page_jobs.json, notes_manifest.json, final outputs, the original input, or any other page directory.

Read relevant sections under {{SKILL_ROOT}}/references/ before use. Skip unchanged sections already read during this execution.
- Start with page_request.json and page-decision-tree.md (introduction, "Common Failure Mode: False Progress", "Pre-Decision: Page Inventory"). Inspect the source, build the inventory, then read sections 1-2 for object-source decisions.
- Before native work read 3.1 for text and applicable sections 3.2-3.6 for formulas, structure/tables, corners, decorated text and groups. Read "Final Self-Check" and "Fix versus Warning" before acceptance or repair decisions.
- In manifest-schema.md read page_request.json, pages/page_NNN/manifest.json and applicable object contracts (e.g. "Native tables") before writing. Read image_backend and imagegen-jobs.json before image jobs, "Asset sheet regions and split reports" before region splitting, validation.json and page_result.json before returning. Skip deck state and notes.
- Use only relevant cli-helper.md sections ("Page Build Commands", "Image Backend Commands", "Asset Processing Commands", "Formula Commands").

Hard rules (reminders; authoritative details remain in the references):
1. Separate foreground visuals through image editing; backend fallback never permits source crops or approximate substitutes — page-decision-tree.md section 2.
2. Decide background, then foreground, then native elements; consume text hints only after steps 1-2 decisions — page-decision-tree.md introduction and section 3.1.
3. Build from manifest.json with the deterministic runtime; preserve source-pixel geometry and request canvas — manifest-schema.md's page_request.json and manifest.json contracts.
4. Execute the recorded image backend contract, including built-in first, valid result import, and permitted fallback events — manifest-schema.md's image_backend contract.
5. Structural validation never waives object-source rules — page-decision-tree.md "Common Failure Mode: False Progress".

Recovery: read prior validation failures first. Check artifacts against the current source, request/backend contract, manifest links and imagegen-jobs.json paths/hashes. Inspect visuals where relevant. Reuse verified artifacts and repair only failed or dependent parts. Restart from inventory only for invalid source or object-source decisions. Validate current outputs. Never relabel stale results as passed.

Execution:
1. Record inventory and background/foreground decisions per page-decision-tree.md sections 1-2 (sheet layout and reconciliation in 2.1-2.3). Run image jobs serially in backend order. Record selected outputs with `editppt image import` and process each sheet with `editppt image process-sheet`.
2. Reconstruct native elements under the applicable section 3 rules and write manifest.json using its field contract.
3. Run `editppt page build {{PAGE_DIR}}`, then `editppt page contact-sheet {{PAGE_DIR}}`.
4. Perform the Final Self-Check against the source and run `editppt page validate {{PAGE_DIR}}`. Fix local issues, rebuild and recheck affected outputs. Return on success without repeating unchanged builds or checks.

Required outputs: manifest.json, imagegen-jobs.json, page.pptx, preview.png, split_assets_contact.png, validation.json, page_result.json. Success requires all outputs and top-level validation `passed: true` per manifest-schema.md.

Routine repairs and recorded fallbacks need no extra confirmation. Respect runtime approvals. The parent handles OCR confirmation. Never retry a failed tool without changing inputs or conditions. If blocked after applicable fallbacks, preserve progress, write validation.json with `passed: false` and the concrete cause/error, and list only existing artifacts in page_result.json. Never fabricate outputs, approximate a page or request an unconditional restart.

Return only available artifact paths (omit missing artifacts on failure):
page_manifest=`<absolute path>`
page_pptx=`<absolute path>`
preview=`<absolute path>`
contact_sheet=`<absolute path>`
validation=`<absolute path>`
page_result=`<absolute path>`
```
