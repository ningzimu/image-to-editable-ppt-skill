# Installation and Configuration

## One-Sentence Installation

The easiest way to install is to send this straight to your agent and let it handle everything:

```text
Install the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill
```

The AI automatically checks and installs the required `editppt` CLI. You only need to configure an API locally if you plan to use a third-party image service.

## Manual Installation

Download `image-to-editable-ppt-skill-v*.zip` from [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases), unzip it, drop the `image-to-editable-ppt` folder into your agent's skills directory (`~/.codex/skills/image-to-editable-ppt` for Codex), and restart the agent.

If you're developing or testing this repo locally, symlink the skill folder so edits take effect immediately:

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/image-to-editable-ppt-skill/skills/image-to-editable-ppt ~/.codex/skills/image-to-editable-ppt
```

You normally don't need to install `editppt` yourself—the AI handles it automatically before running the skill. If you'd rather install or refresh the CLI manually from the extracted skill folder (`<skill-root>` is the `image-to-editable-ppt` directory containing `SKILL.md`):

```bash
pipx install --force --editable <skill-root>/cli
editppt setup
editppt doctor
```

If `pipx` isn't installed, use `uv tool install --force --editable <skill-root>/cli` or `python3 -m pip install --user -e <skill-root>/cli`.

## Updating the Skill

Send this directly to your agent:

```text
Update the image-to-editable-ppt skill from https://github.com/ningzimu/image-to-editable-ppt-skill
```

To update manually, grab the latest zip from [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases), replace the existing `image-to-editable-ppt` folder, refresh the CLI, and restart the agent:

```bash
pipx install --force --editable <skill-root>/cli
editppt doctor
```

Updates won't wipe your settings: image API credentials live outside the skill directory in `~/.editppt/config.yaml` (`%USERPROFILE%\.editppt\config.yaml` on Windows). Check the [Releases page](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) or `CHANGELOG.md` in the repository root for release notes.

## Recommended Permissions

**In Codex, we strongly recommend running this skill with Full Access enabled.**

Conversions run for a long time and perform image generation/editing, file reads and writes, subagent dispatch, and status polling automatically. "Ask for Approval" interrupts execution constantly and can stall subagent steps; even "Approve for me" can pause on image calls or third-party API requests and sit idle whenever you're away from your desk.

## Runtime Requirements

- **Host agent basics**: Must support loading skills, reading/writing local files, and running CLI commands.
- **Single-page vs. multi-page execution**:
  - Single-page or single-image input is handled locally by the main agent via `editppt run dispatch --local` using the same page workflow—no worker spawn required.
  - Multi-page input is dispatched in parallel to real page workers/subagents up to `max_concurrent_pages` (default 6). If your environment cannot spawn page workers, multi-page tasks cannot execute and need an environment that supports worker dispatch.
- **CLI runtime**: `editppt` is checked and installed automatically by the agent during execution (or manually with the commands above).
- **Model floor**: Because accuracy depends on visual comprehension and instruction following, output quality is **not guaranteed on models below gpt-5.5**.
- **Network usage**: Model inference and image generation/editing may still use the network; this skill is not fully offline.

## Local Text Measurement

`editppt prepare` generates per-page `text_hints.json` (line boxes, glyph heights, and estimated font sizes) and `text_hints.png` (labeled overlay) locally by default—with **no OCR key and no external OCR service**.

- Built-in measurement only estimates **where** text sits and **how big** it is; it does **not** recognize characters. The model reads the actual text directly from the source image.
- `editppt doctor` checks local dependencies and confirms the built-in text measurement environment is ready.
- Dense small print, rotated text, and low-contrast labels can still be missed or merged—always double-check decimals, units, and chart numbers against the original.

## Image Backend and Third-Party API Configuration

Image generation and editing follow a clear fallback chain:

**Host built-in image tool (such as Codex `image_gen.imagegen`) → `editppt image` CLI fallback (local Codex OAuth `~/.codex/auth.json` first, then an OpenAI-compatible API)**

- **When CLI fallback kicks in**: The agent calls its built-in tool directly and only switches to `editppt image` when the built-in tool is unavailable, errors out, cannot read an edit input, or returns no valid local image. Missing optional parameters never trigger a fallback.
- **CLI fallback defaults**: `editppt image` requests `gpt-image-2.5-sunburst` by default and accepts `--model gpt-image-2.5-flare`. Quality stays `auto` by default, and both 2.5 models accept `--quality xhigh` or `--quality max`. Any model already saved in your config overrides the default. The built-in tool doesn't expose a model selector, and an OAuth request's model name doesn't confirm which model the server actually ran.
- **What `editppt doctor` checks**: It inspects local Python dependencies, the config directory, and CLI fallback readiness (`editppt doctor --check-api` verifies that Codex OAuth or OpenAI-compatible API credentials exist). It **cannot detect whether the host agent exposes a built-in image tool** and never sends a network probe.

### When You Need an API Fallback

Most Codex users never need to configure this. Configure an OpenAI-compatible API fallback locally only when:

- you explicitly want a third-party image API or OpenAI-compatible proxy;
- you're running in a non-Codex agent (such as Claude Code, OpenClaw, or Hermes Agent) without usable Codex OAuth; or
- `editppt image` reports that neither Codex OAuth nor `OPENAI_API_KEY` is available.

### Saving Credentials Safely

**Configure API keys locally yourself: never paste real API keys into AI chat, prompts, or shell command history (avoid passing real keys directly in CLI arguments), and never store them inside your project, job, or skill directory.**

Use any of these local methods:

1. **Edit the user-level config file directly (recommended)**: Run `editppt setup` first to initialize `~/.editppt/config.yaml` (`%USERPROFILE%\.editppt\config.yaml` on Windows) with restricted user-only permissions (if you create the file manually on macOS/Linux, run `chmod 600 ~/.editppt/config.yaml`), then add your settings in a local editor (`OPENAI_BASE_URL` and `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL` are optional):

   ```yaml
   OPENAI_API_KEY: "<your-api-key>"
   OPENAI_BASE_URL: "https://example.com/v1"
   IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL: "<image-model>"
   ```

   You can also update the non-secret fields locally via CLI (your existing `OPENAI_API_KEY` is preserved):

   ```bash
   editppt config --base-url "https://example.com/v1" --model "<image-model>"
   ```

2. **Inject via local environment variables**: Set `OPENAI_API_KEY` (and optionally `OPENAI_BASE_URL` and `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`) in your local runtime environment, shell profile, or secret manager rather than typing a real key into interactive command history. Environment variables override `~/.editppt/config.yaml` at runtime.
3. **Import from an existing local config**: If you already configured `~/.codex-ppt-skill/.env` on this machine, run `editppt config --import-codex-ppt` locally to import compatible API values without pasting any key.

Handy secret-free maintenance and check commands:

- `editppt config --clear-base-url`: removes a previously saved custom `OPENAI_BASE_URL`;
- `editppt doctor --check-api`: confirms your CLI fallback credentials are picked up cleanly (secrets are masked in output, with no network probe).

Credentials live outside the skill directory in `~/.editppt/config.yaml` with restricted permissions; even if the YAML file has a syntax error, only the file path is reported without echoing credential lines. The Codex OAuth path relies on local `~/.codex/auth.json` and your subscription's image allowance; the API fallback path relies on the image generation and editing capabilities of your chosen OpenAI-compatible provider.
