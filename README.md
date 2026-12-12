# Image to Editable PPT Skill

**简体中文** · [English](README_en.md) · [한국어](README_ko.md)

[![文档](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97-111827)](https://ningzimu.github.io/image-to-editable-ppt-skill/#/) [![支持](https://img.shields.io/badge/%E6%94%AF%E6%8C%81-%E8%8E%B7%E5%8F%96%E5%B8%AE%E5%8A%A9-2CA5E0)](https://t.me/CodexPPT) [![GitHub stars](https://img.shields.io/github/stars/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=stars)](https://github.com/ningzimu/image-to-editable-ppt-skill/stargazers) [![GitHub forks](https://img.shields.io/github/forks/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=forks)](https://github.com/ningzimu/image-to-editable-ppt-skill/forks)

拿到一张好看的 PPT 截图、扫描 PDF 或 AI 生成的图片版 PPT，却改不了里面的字和版式？这个 skill 能把页面拆开，还原成**真正能逐个对象修改的 `.pptx`**：文字变回原生文本框，图形、曲线和普通表格建成原生对象，图标、插画和照片拆成带来源记录的独立图片素材。

https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9

![Image to Editable PPT 项目概览](assets/image-to-editable-ppt-promo-poster.png)

## 赞助

<table>
<tr>
<td width="180" align="center"><img src="assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>批量图片转 PPT 的高效选择。</strong>大量图片或 PDF 需要转成可编辑 PPT？Codia NoteSlide 提供快速、价格亲民的在线转换服务，适合批量处理。已经订阅 ChatGPT，希望通过 Codex 逐页重建、反复调整文字与布局的用户，可以继续使用本项目。 <a href="https://codia.ai/noteslide/r/12daee802"><strong>体验 Codia NoteSlide →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>把生成的可编辑 PPT 进一步自动化处理。</strong>通过 Python 以编程方式编辑、转换并生成 PowerPoint 文件，支持 AI Agent 借助代码直接完成后续文档操作。 <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>体验 Spire.Presentation for Python →</strong></a></td>
</tr>
</table>

## 先看效果

### 案例 1：萌羊游园大厅（1 张原图 → 41 个独立对象）

<table>
  <tr>
    <th width="50%" align="center">原始页面</th>
    <th width="50%" align="center">转换后可编辑 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-mengyang-garden-hall.jpg" alt="萌羊游园大厅原图" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-mengyang-garden-hall.webp" alt="萌羊游园大厅转换后可编辑 PPT" width="100%"></td>
  </tr>
</table>

![萌羊游园大厅元素爆炸图（背景 ×1、前景 ×16、文字 ×16、形状 ×8）](assets/showcase-exploded-mengyang-garden-hall.webp)

### 案例 2：想象展开·夜的美丽神奇（1 张原图 → 32 个独立对象）

<table>
  <tr>
    <th width="50%" align="center">原始页面</th>
    <th width="50%" align="center">转换后可编辑 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-night-wonder.webp" alt="想象展开·夜的美丽神奇原图" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-night-wonder.webp" alt="想象展开·夜的美丽神奇转换后可编辑 PPT" width="100%"></td>
  </tr>
</table>

![想象展开·夜的美丽神奇元素爆炸图（背景 ×1、前景 ×8、文字 ×19、形状 ×4）](assets/showcase-exploded-night-wonder.webp)

### 案例 3：投资主线信息图（1 张原图 → 152 个独立对象）

<table>
  <tr>
    <th width="50%" align="center">原始页面</th>
    <th width="50%" align="center">转换后可编辑 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-investment-platform.webp" alt="投资主线信息图原图" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-investment-platform.webp" alt="投资主线信息图转换后可编辑 PPT" width="100%"></td>
  </tr>
</table>

![投资主线信息图元素爆炸图（背景 ×1、前景 ×28、文字 ×73、形状 ×50）](assets/showcase-exploded-investment-platform.webp)

## 两步上手

### 1. 让 Agent 自动装好

把下面这句话直接发给你的 agent，它会自动装好 skill 和所需的 `editppt` 命令行工具（除非要接第三方生图 API，否则不用额外配置）：

```text
安装 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

以后想升级到最新版本，发这一句就行：

```text
更新 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill
```

### 2. 把图或文件丢给它

在支持选择 skill 的 agent 中选中 `image-to-editable-ppt`（Codex 里打 `$image-to-editable-ppt`），直接粘贴/附上文件，或者写本地路径：

```text
$image-to-editable-ppt 把这张图片转成可编辑 PPT。
$image-to-editable-ppt 把这些图片转成一个可编辑 PPT。
$image-to-editable-ppt 把 <path-to-deck.pdf> 转成可编辑 PPT。
$image-to-editable-ppt 把 <path-to-image-based.pptx> 转成可编辑 PPT。
```

## 使用前须知

- **Codex 请开启「完全访问权限」**：转换流程耗时较长，中途会自动生图、改图、读写文件并拉起子 agent。开「请求批准」会一路弹窗打断；开「替我审批」遇到图片或第三方 API 调用时也仍会停下来等你点确认，人离开电脑任务就会卡住。
- **模型门槛**：效果高度依赖看图能力和规则遵循度，**不保证 `gpt-5.5` 以下模型的效果**。
- **适用边界与延伸阅读**：本 skill 只负责把已有页面还原成可编辑 PPT；如果是从文章、报告、大纲或想法从零创作新 PPT，请使用姊妹项目 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。想对比两个技能的定位，可以查看 [skill_duo_intro.pdf](assets/skill_duo_intro.pdf)（由 `codex-ppt` 生成，提示词：“请分别阅读 Codex PPT和 Image to Editable PPT 这两个技能的内容，然后用 Codex PPT 帮我做一个PPT吧，20页，每个技能的介绍10页。”）；关于本 skill 从能用到好用的调优实录，欢迎阅读：[2000 个 GitHub Star 换来的经验：好的 AI Skill 是调出来的，不是写出来的](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)。

## 能还原到什么程度？

支持 **单张图片、多张图片（按给定顺序排页）、多页 PDF、图片版 PPT / PPTX**，统一输出 `.pptx`；如果原文件是 `.pptx`，原有演讲者备注会按页原样带过去，不翻译、不删改。

不同元素拆完后能改到哪一步，一张表说清：

| 原页面里的元素 | 转换后的形态 | 真实边界 |
| --- | --- | --- |
| 标题、正文、标签、图例、坐标轴文字 | **PowerPoint 原生文本框**（同级字号自动对齐） | 密集小字、旋转字、低对比度标签，以及小数点、单位、图表数值建议人工复核 |
| 矩形、卡片、分割线、连接线、箭头、曲线 | **原生形状与完整曲线路径**（支持虚线、端点箭头；PowerPoint 右键曲线选「编辑顶点」拖白色手柄即可调曲度） | 曲线只能调几何形状，不是数据驱动图表 |
| 普通行列表格 | **PowerPoint 原生表格**（可改单元格、行列比例、矩形合并和基础样式） | 暂不支持斜线表头和单元格内嵌图片；原图看不清的字迹或合并关系会如实报错，不靠猜 |
| 照片、插画、图标、徽章、手绘装饰、被挡住的复杂背景 | **带来源记录的独立图片**（可整体移动、缩放、替换） | 不保证图片内部元素可编辑；前景素材先放纯色稀疏素材卡提取再按对象裁切（尽量保住独立小笔画），若拿不到合规素材该页直接失败，绝不用近似图形或“整页原图叠字”凑合 |
| 数学公式 | **LaTeX 渲染的独立公式图片**（优先 SVG，兼容不稳定时用 PNG） | 不是 PowerPoint 原生公式对象 |

> 坦白说，部分元素和文字位置可能会有轻微偏移，**不保证 100% 像素级复刻，也不保证所有对象都能无损编辑**。验货时别只看缩略图像不像，打开 `.pptx` 摸一下文字、对象结构、素材来源记录和预览对比才算数。

## 运行机制与配置须知

- **需要什么样的宿主环境？**
  能加载 skill、读写本地文件、跑命令行工具就行。只转 1 页时，主 agent 会用 `editppt run dispatch --local` 在本地走完同一套重建流程；转多页时，按并发上限（默认 6 页）真正分派给多个子 agent 并行处理——如果当前环境开不了子 agent，就跑不了多页任务。
- **要不要配 OCR？能完全离线吗？**
  不需要任何 OCR 密钥。准备阶段会在本机测出每页文字的行框、字高和字号分组（只测位置和大小，不认字），具体写的是什么字由模型直接看原图读出来。但模型推理和图片生成/编辑仍需要联网，**本 skill 不是全离线的**。
- **图片工具怎么选？什么时候要填 API Key？**
  优先调用宿主内置的图片工具（如 Codex 的 `image_gen.imagegen`）；只有内置工具不可用、报错、读不到编辑输入或没拿到有效本地图片时，才会退回到 `editppt image` 命令行（先用本机 Codex OAuth `~/.codex/auth.json`，不可用再走 OpenAI 兼容 API）。注意 `editppt doctor` 只能查本机依赖和 CLI 回退，探测不到宿主有没有内置图片工具。
  大多数 Codex 会员开箱即用；只有当你明确想用第三方 API / 中转站、在 Claude Code / OpenClaw / Hermes Agent 等没有 Codex OAuth 的环境里运行，或者命令行提示无可用凭据时，请由你本人在本机安全配置：直接编辑用户级 `~/.editppt/config.yaml`（Windows 为 `%USERPROFILE%\.editppt\config.yaml`）写入 `OPENAI_API_KEY`（及可选的 `OPENAI_BASE_URL`、`IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`），或在本地运行环境/凭据管理工具中设置同名环境变量（优先级高于配置文件）；若本机已有 `~/.codex-ppt-skill/.env`，也可在本地执行 `editppt config --import-codex-ppt` 导入；最后运行 `editppt doctor --check-api` 核验（输出会自动打码）。**切勿把真实 API key 发到 AI 聊天窗口、写进提示词或终端命令历史，也不要写进项目、任务或 skill 目录。**
- **为什么转换比普通脚本慢？**
  每一页都会走完「整理背景 → 提取前景素材 → 重建原生对象 → 对照原图自检并局部修补」的闭环（失败时优先复用已核验通过的素材、达标即停，不会因为无关紧要的小毛边反复重做），全部通过后再按每页的 `manifest.json` 组装出最终 `.pptx` 并做整份校验。

## 进阶参考与目录结构

想了解安装排障、完整工作流、中断续跑或现成提示词，请直接看[在线使用文档](https://ningzimu.github.io/image-to-editable-ppt-skill/#/)。

<details>
<summary>查看单次转换的任务目录（<code>output/image-to-editable-ppt/{job-id}/</code>）</summary>

```text
output/image-to-editable-ppt/{job-id}/        # 单次转换任务目录
├── input/                                    # 原始输入文件副本
├── deck_manifest.json                        # 整份 PPT 的页面清单与输出配置
├── page_jobs.json                            # 每页分派与完成状态
├── run_state.json                            # 任务整体运行状态
├── notes_manifest.json                       # PPTX 演讲者备注提取与映射记录
├── final/                                    # 最终交付目录
│   ├── {origin}_edited.pptx                  # 最终可编辑 PPTX
│   ├── validation.json                       # 整份 PPT 校验结果
│   └── run_summary.json                      # 本次转换摘要
└── pages/                                    # 按页拆分的工作区
    ├── page_001/                             # 第 1 页工作目录
    │   ├── source.png                        # 归一化后的本页原图
    │   ├── text_hints.json                   # 本地测量的文字位置、字高与字号分组
    │   ├── text_hints.png                    # 文字测量标注图
    │   ├── page_request.json                 # 本页任务配置与图片后端说明
    │   ├── worker-prompt.md                  # 生成给页面重建者的提示词
    │   ├── imagegen-jobs.json                # 本页图片生成/编辑记录
    │   ├── assets/                           # 本页拆出的独立图片素材
    │   ├── page.pptx                         # 本页单页 PPTX（供 record 阶段校验使用）
    │   ├── preview.png                       # 本页重建预览图
    │   ├── split_assets_contact.png          # 原图与预览对照，以及用到的去重分离素材一览
    │   ├── manifest.json                     # 本页文本、形状与素材清单（finalize 的组装依据）
    │   ├── validation.json                   # 本页校验结果
    │   └── page_result.json                  # 本页产物索引
    └── page_002/                             # 后续页面工作目录
        └── ...
```

</details>

<details>
<summary>查看仓库结构</summary>

```text
.
├── .github/                              # GitHub 工作流与仓库检查配置
├── assets/                               # 文档示例图与介绍材料
├── docs/                                 # 在线使用文档站点（中/英/韩）
├── skills/                               # Skill 安装包目录
│   └── image-to-editable-ppt/            # 可安装的 image-to-editable-ppt skill
│       ├── SKILL.md                      # skill 入口与执行规范
│       ├── agents/                       # Agent 展示用元数据
│       ├── cli/                          # 自包含 `editppt` CLI 与确定性构建模块
│       ├── references/                   # 页面重建、状态机与 QA 参考规范
│       ├── prompts/                      # 页面重建提示词模板
│       └── scripts/                      # skill 内提示词组装脚本
├── AGENTS.md                             # 仓库协作与编辑规范
├── CHANGELOG.md                          # 版本变更记录
├── LICENSE                               # 开源许可证
├── README.md                             # 中文说明文档
├── README_en.md                          # 英文说明文档
└── README_ko.md                          # 韩文说明文档
```

</details>

## 支持与许可

卡壳了或有想法？可以先逛[在线使用文档](https://ningzimu.github.io/image-to-editable-ppt-skill/#/)，加入 [CodexPPT 交流群](https://t.me/CodexPPT)，或者直接[提个 Issue](https://github.com/ningzimu/image-to-editable-ppt-skill/issues/new)。

本项目基于 **MIT** 许可证开源。
