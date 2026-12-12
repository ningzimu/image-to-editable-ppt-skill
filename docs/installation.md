# 安装与配置

## 一句话安装

推荐直接把下面这句话发给你的 agent，让它帮你安装：

```text
安装 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

AI 会自动检查并安装所需的 `editppt` 命令行工具。只有启用第三方生图服务时才需要提供相应的 API 信息。

## 手动安装

从 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 下载 `image-to-editable-ppt-skill-v*.zip`，解压后把其中的 `image-to-editable-ppt` 文件夹放到 agent 的 skills 目录（Codex 为 `~/.codex/skills/image-to-editable-ppt`），然后重启 agent。

如果你在本地开发这个仓库，可以把 skill 目录软链接到 skills 目录，方便实时调试修改：

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/image-to-editable-ppt-skill/skills/image-to-editable-ppt ~/.codex/skills/image-to-editable-ppt
```

## 更新 skill

推荐直接把下面这句话发给你的 agent：

```text
更新 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

手动更新时，从 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 下载最新 zip，解压后替换原来的 `image-to-editable-ppt` 目录。更新完成后重启 agent 生效。

更新是安全的：图片 API 凭据保存在 `~/.editppt/config.yaml`（Windows 下为 `%USERPROFILE%\.editppt\config.yaml`），在 skill 安装目录之外，更新或重装不会丢失。每个版本的变更内容可以查看 [Releases 页面](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)或仓库的 `CHANGELOG.md`。

## 运行权限建议

**建议在 Codex 中使用「完全访问权限」执行本 skill。**

本 skill 运行时间较长，并且会自动执行图片生成/编辑、文件读写、子 agent 分派和长时间轮询等步骤。「请求批准」模式会频繁打断执行，可能阻塞部分步骤，尤其是在子 agent 环境里。「替我审批」模式已知仍可能在图片生成/编辑阶段或第三方 API 调用阶段拦截请求，要求你手动审批；如果你不在电脑旁，转换流程会停住。

![Codex 完全访问权限设置示意](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/codex-full-access-permission.png)

## 运行要求

- 单页/单图输入不需要创建 page worker，由主 agent 本地执行同一页面重建流程。
- 多页输入需要 agent 能分派 page worker/subagent；如果当前环境不能创建 page worker，应换到支持 page worker 的环境执行。
- 本 skill 依赖的 `editppt` 命令行工具是 AI 在执行 skill 的过程中自动安装的，不需要你手动执行任何命令。
- 受限于模型基础理解能力和对 skill 的遵循能力，不保证 gpt-5.5 以下模型的使用效果。

## 本地文字测量

文字测量在本机完成，无需 OCR 密钥。旧配置不会触发远程 OCR。

内置检测器用重叠区域分析每页的文字位置、字高和字号分组。它不识别文字内容，AI 需要对照原图读字。密集小字、旋转文字、低对比度标签可能漏检或合并，尤其要复核小数点、单位和图表数值。图片生成、编辑和模型调用仍可能联网。

## 图片 Backend 与第三方 API 配置

图片生成和编辑优先调用当前 agent 的内置 `image_gen.imagegen`。只有满足约定的降级条件时才进入 `editppt image` CLI；CLI 会优先使用本机 Codex OAuth（`~/.codex/auth.json`），如果不可用，再读取 `~/.editppt/config.yaml` 或环境变量里的 OpenAI-compatible API 配置。

CLI 默认请求模型为 `gpt-image-2.5-sunburst`，可用 `--model gpt-image-2.5-flare` 切换；质量默认保持 `auto`，两款 2.5 模型均可使用 `--quality xhigh` 或 `--quality max`。已有模型配置优先于默认值。内置工具不提供模型选择参数；OAuth 请求中的模型名不代表服务端已确认实际模型。

通常不需要你自己配置。只有这些情况才需要让 AI 帮你配置 API fallback：

- 你明确要求使用第三方 API 或 OpenAI 兼容中转站。
- 在 Claude Code、OpenClaw、Hermes Agent 等非 Codex 环境中使用，并且没有可用的 Codex OAuth auth。
- `editppt image` 报告 Codex OAuth 和 `OPENAI_API_KEY` 都不可用。

如果需要第三方 API fallback，告诉 AI 你要使用的服务、base URL、模型名和 API key 即可。AI 会在执行过程中完成环境检查和配置写入，把凭据保存在用户级配置 `~/.editppt/config.yaml`，并在输出里遮蔽敏感值。不要把 API key 写进项目目录、run 目录或 skill 目录。

Codex OAuth 路径依赖本机 Codex auth 和订阅侧图片额度；API fallback 依赖所选 OpenAI-compatible 服务的图片生成/编辑能力。
