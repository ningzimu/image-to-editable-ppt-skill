# 安装与配置

## 一句话安装

最省事的方式是把下面这句话直接发给你的 agent，让它自己搞定：

```text
安装 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

AI 会自动检查并安装所需的 `editppt` 命令行工具。只有打算使用第三方生图服务时，才需要在本机额外配置 API。

## 手动安装

从 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 下载 `image-to-editable-ppt-skill-v*.zip`，解压后把里面的 `image-to-editable-ppt` 文件夹放进 agent 的 skills 目录（Codex 为 `~/.codex/skills/image-to-editable-ppt`），然后重启 agent。

如果你在本地开发或调试本仓库，也可以直接建一条软链接，改动立刻生效：

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/image-to-editable-ppt-skill/skills/image-to-editable-ppt ~/.codex/skills/image-to-editable-ppt
```

平时不用自己手工装 `editppt`——AI 执行 skill 时会自动检查并安装。如果你想手动安装或刷新 CLI，可以在解压后的 skill 目录中运行（`<skill-root>` 指包含 `SKILL.md` 的 `image-to-editable-ppt` 目录）：

```bash
pipx install --force --editable <skill-root>/cli
editppt setup
editppt doctor
```

本机没有 `pipx` 时，可以改用 `uv tool install --force --editable <skill-root>/cli` 或 `python3 -m pip install --user -e <skill-root>/cli`。

## 更新 skill

同样直接把下面这句话发给 agent 就行：

```text
更新 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

如果想手动更新，从 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 下载最新 zip 覆盖原有的 `image-to-editable-ppt` 目录，刷新 CLI 后重启 agent 即可：

```bash
pipx install --force --editable <skill-root>/cli
editppt doctor
```

放心更新，已有配置不会丢：用户级图片 API 凭据保存在 `~/.editppt/config.yaml`（Windows 为 `%USERPROFILE%\.editppt\config.yaml`），放在 skill 安装目录之外。各版本变动记录见 [Releases 页面](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 或仓库根目录的 `CHANGELOG.md`。

## 运行权限建议

**在 Codex 中运行时，强烈建议开启「完全访问权限」。**

整个转换通常耗时较长，中途会自动做图片生成/编辑、文件读写、分派子 agent 和等待轮询。「请求批准」模式会频繁弹确认框，在多页子 agent 场景下很容易把流程卡死；即便是「替我审批」模式，遇到图片生成/编辑或第三方 API 调用时仍可能停下来等你点确认，人离开电脑任务就会停住。

## 运行要求

- **Agent 基础能力**：支持加载 skill、读写本地文件和运行 CLI 命令。
- **单页与多页的区别**：
  - 只转 1 页时，主 agent 会用 `editppt run dispatch --local` 在本地直接完成重建，不需要起 page worker。
  - 转多页时，会按并发上限（`max_concurrent_pages`，默认 6）真正分派给多个 page worker/subagent 并行处理。如果当前环境不支持创建子 agent，无法跑多页任务，需要换到支持多页分派的环境。
- **CLI 工具**：依赖的 `editppt` 会在运行前由 AI 自动检查并安装，一般不用手工操作。
- **模型要求**：受限于视觉理解与规则遵循能力，**不保证 gpt-5.5 以下模型的效果**。
- **联网说明**：模型推理与图片生成/编辑仍可能联网，本 skill 并非完全离线运行。

## 本地文字测量

`editppt prepare` 默认在本机为每页生成 `text_hints.json`（文字行框、字高与推算字号）和 `text_hints.png`（标注图），**不需要任何 OCR 密钥，也不会调用外部 OCR 服务**。

- 内置检测只测“文字在哪、有多大”，**不识别文字内容**；具体文字由模型直接对照原图读取。
- `editppt doctor` 会检查本地依赖与内置文字测量环境是否正常。
- 密集小字、旋转文字和低对比度标签仍可能漏检或被合并，拿到成品后记得重点复核小数点、单位和图表数值。

## 图片 Backend 与第三方 API 配置

图片生成与编辑按固定顺序选择后端：

**优先宿主内置图片工具（如 Codex 的 `image_gen.imagegen`）→ 降级到 `editppt image` CLI（先试本机 Codex OAuth `~/.codex/auth.json`，不可用再走 OpenAI 兼容 API）**

- **什么时候会降级到 CLI**：agent 默认直接调宿主内置图片工具；只有在内置工具不可用、调用报错、无法读取编辑输入或没返回有效本地图片时，才会切到 `editppt image`。不会仅仅因为某个可选参数缺失就降级。
- **CLI 回退的模型与画质选项**：`editppt image` 默认请求 `gpt-image-2.5-sunburst`，也可以通过 `--model gpt-image-2.5-flare` 切换；画质默认 `auto`，两款 2.5 模型都支持 `--quality xhigh` 或 `--quality max`。如果你已经在配置里指定了模型，会优先用你配的模型。宿主内置工具本身不提供模型选择参数；通过 OAuth 发送的模型名也不代表服务端已确认实际执行模型。
- **`editppt doctor` 能查什么、不能查什么**：它只检查本地 Python 依赖、配置目录和 CLI 回退配置（加 `--check-api` 可确认 Codex OAuth 或 OpenAI 兼容 API 凭据是否存在），**无法探测宿主 agent 本身有没有内置图片工具**，也不会主动发网络探测请求。

### 什么时候需要配置 API 回退

绝大多数 Codex 用户根本不用配。只有在下面几种情况，才需要在本机配置 OpenAI 兼容 API 回退：

- 你明确想用第三方生图 API 或 OpenAI 兼容中转站；
- 你在 Claude Code、OpenClaw、Hermes Agent 等非 Codex 环境里使用，且本机没有可用的 Codex OAuth；
- `editppt image` 提示 Codex OAuth 和 `OPENAI_API_KEY` 都不可用。

### 怎么配置与保存密钥

**请由你本人在本机完成密钥配置：切勿把真实 API key 发到 AI 聊天窗口、写进提示词或直接带进终端命令历史（不要把真实密钥直接拼在命令行参数里），也不要写进项目目录、任务目录或 skill 目录。**

推荐采用以下任一本地方式：

1. **直接编辑用户级配置文件（推荐）**：先运行 `editppt setup` 初始化 `~/.editppt/config.yaml`（Windows 为 `%USERPROFILE%\.editppt\config.yaml`，默认收紧为仅当前用户可读写；如果手动新建该文件，在 macOS/Linux 上请执行 `chmod 600 ~/.editppt/config.yaml`），再用本地编辑器写入所需字段（`OPENAI_BASE_URL` 和 `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL` 可按需省略）：

   ```yaml
   OPENAI_API_KEY: "<your-api-key>"
   OPENAI_BASE_URL: "https://example.com/v1"
   IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL: "<image-model>"
   ```

   非密钥项也可以随时用本地命令更新（会保留已有 `OPENAI_API_KEY`）：

   ```bash
   editppt config --base-url "https://example.com/v1" --model "<image-model>"
   ```

2. **通过本机环境变量注入**：在你的系统/运行环境、本地 shell 配置文件或凭据管理工具中设置 `OPENAI_API_KEY`（以及可选的 `OPENAI_BASE_URL`、`IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`），避免在交互式命令行中明文输入真实密钥。运行时环境变量的优先级高于 `~/.editppt/config.yaml`。
3. **从已有本地配置导入**：如果本机已经配过 `~/.codex-ppt-skill/.env`，可直接在本地终端运行 `editppt config --import-codex-ppt` 导入兼容的 API 项，无需手动粘贴密钥。

常用不含密钥的维护与检查命令：

- `editppt config --clear-base-url`：清掉之前保存的自定义 `OPENAI_BASE_URL`；
- `editppt doctor --check-api`：确认 CLI 回退凭据已经生效（命令输出会自动打码隐藏密钥，不会主动发网络探测）。

凭据保存在 skill 目录之外的 `~/.editppt/config.yaml`，默认收紧文件权限；即使配置文件格式出错，也只会提示文件路径而不会回显凭据内容。Codex OAuth 回退路径依赖本机 `~/.codex/auth.json` 和订阅侧图片额度；API 回退路径则依赖你所选 OpenAI 兼容服务的生图与修图能力。
