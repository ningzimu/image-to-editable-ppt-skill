# Image to Editable PPT Skill 说明文档

<video controls playsinline preload="none" width="100%" poster="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/image-to-editable-ppt-promo-poster.png" aria-label="演示视频">
  <source src="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9" type="video/mp4">
  <a href="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9">演示视频</a>
</video>

Image to Editable PPT 能把图片、PDF 和图片版 PPT 重新变成**对象级可编辑的 PowerPoint（`.pptx`）**：可读文字恢复成原生文本框，简单图形、曲线和普通表格重建为原生对象，照片、图标等复杂视觉元素拆成带来源记录的独立图片，数学公式则经 LaTeX 渲染为独立公式图片。

## 赞助

<table>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>批量图片转 PPT 的高效选择。</strong>大量图片或 PDF 需要转成可编辑 PPT？Codia NoteSlide 提供快速、价格亲民的在线转换服务，适合批量处理。已经订阅 ChatGPT，希望通过 Codex 逐页重建、反复调整文字与布局的用户，可以继续使用本项目。 <a href="https://codia.ai/noteslide/r/12daee802"><strong>体验 Codia NoteSlide →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>把生成的可编辑 PPT 进一步自动化处理。</strong>通过 Python 以编程方式编辑、转换并生成 PowerPoint 文件，支持 AI Agent 借助代码直接完成后续文档操作。 <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>体验 Spire.Presentation for Python →</strong></a></td>
</tr>
</table>

## 这套文档怎么读

按你当下想做的事，直接翻到对应页面即可：

| 页面 | 适合什么时候看 | 核心内容 |
| --- | --- | --- |
| [快速开始](quickstart.md) | 第一次上手，想先跑通 1 页 | 准备事项、最短上手步骤、验收重点与成品说明 |
| [安装与配置](installation.md) | 安装、更新、调权限或配第三方生图 API | 一句话/手动安装更新、Codex 完全访问权限、运行条件与图片 API 配置 |
| [示例提示词](prompts.md) | 想直接复制现成话术发给 agent | 单图、多图、PDF、图片版 PPT 转换，以及质检、续跑和单页修复 |
| [标准工作流](workflow.md) | 想看清每一步在干什么、会产出什么文件 | 完整转换步骤、可编辑对象范围、输出目录结构与能力边界 |
| [设计理念](design.md) | 好奇为什么这样设计、为什么费 token | 对象级三步重建、本机测量与模型读图分工、自检闭环及与 `codex-ppt` 的分工 |
| [常见问题](faq.md) | 遇到额度、权限、还原精度、卡住或报错 | 高频问答、能力边界说明与中断/失败排查步骤 |

## 转换效果示例

### 案例 1：萌羊游园大厅（1 张原图 → 41 个独立对象）

| 原图 | 转换后可编辑 PPT |
| :---: | :---: |
| ![萌羊游园大厅原图](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-mengyang-garden-hall.jpg) | ![萌羊游园大厅转换后可编辑 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-mengyang-garden-hall.webp) |

![萌羊游园大厅元素爆炸图（背景 ×1、前景 ×16、文字 ×16、形状 ×8）](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-mengyang-garden-hall.webp)

### 案例 2：想象展开·夜的美丽神奇（1 张原图 → 32 个独立对象）

| 原图 | 转换后可编辑 PPT |
| :---: | :---: |
| ![想象展开·夜的美丽神奇原图](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-night-wonder.webp) | ![想象展开·夜的美丽神奇转换后可编辑 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-night-wonder.webp) |

![想象展开·夜的美丽神奇元素爆炸图（背景 ×1、前景 ×8、文字 ×19、形状 ×4）](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-night-wonder.webp)

### 案例 3：投资主线信息图（1 张原图 → 152 个独立对象）

| 原图 | 转换后可编辑 PPT |
| :---: | :---: |
| ![投资主线信息图原图](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-investment-platform.webp) | ![投资主线信息图转换后可编辑 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-investment-platform.webp) |

![投资主线信息图元素爆炸图（背景 ×1、前景 ×28、文字 ×73、形状 ×50）](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-investment-platform.webp)

## 特色功能

- **多格式输入，页序稳定**：支持单张图片、多张图片、多页 PDF 和图片版 PPT / PPTX，统一输出可编辑 `.pptx`。多张图按提供顺序排页，PDF 和 `.pptx` 保留原页码；`.pptx` 原有的演讲者备注会按页原样保留，不翻译、不删改。
- **按对象类型重建，各司其职**：
  - **原生文本框**：可读文字恢复为原生文本框，同级文字自动统一字号；
  - **原生形状与曲线**：简单图形和完整原生曲线路径，支持虚线样式和端点箭头。在 PowerPoint 中右键曲线选择“编辑顶点”，拖动白色控制手柄即可调整曲度（曲线只支持形状编辑，并非数据驱动图表）；
  - **原生表格**：普通行列表格重建为 PowerPoint 原生表格，保留可编辑单元格、行列比例、矩形合并和基础样式（目前不支持斜线表头和单元格内嵌图片）；
  - **独立图片与公式**：照片、插画、图标、徽章、手绘装饰及被遮挡的复杂背景，拆成带来源记录的独立图片，可整体移动和缩放，但不保证内部元素可编辑；数学公式由模型转写成 LaTeX，再通过 `editppt formula render-latex` 渲染为独立公式图片（优先 SVG，兼容性不稳定时用 PNG），而非 PowerPoint 原生公式对象。
- **本机测量字号，模型直接读图**：`editppt prepare` 默认在本地生成 `text_hints.json` 和 `text_hints.png`，不需要任何 OCR 密钥。内置检测只估计文字位置、字高和字号分组，不识别文字内容；具体写的是什么字由模型对照原图读取，密集小字、旋转文字、低对比度标签以及小数点、单位和图表数值仍建议人工复核。
- **单页本地跑，多页并行拆**：只转 1 页时，主 agent 用 `editppt run dispatch --local` 在本地走完同一套重建流程；多页任务按并发上限（默认 6 页）真正分派给多个 page worker/subagent 并行处理，状态和文件哈希全程可查，中断后可以续跑。
- **图片工具自动回退，联网边界透明**：图片生成和编辑优先调用宿主内置图片工具（如 Codex 的 `image_gen.imagegen`），只有在内置工具不可用、报错、无法读取输入或没拿到有效本地图片时，才会降级到 `editppt image` CLI（先用本机 Codex OAuth `~/.codex/auth.json`，不可用再走 OpenAI 兼容 API）。`editppt doctor` 无法探测宿主内置工具；模型推理与图片处理仍可能联网，本 skill 不是完全离线的。

## 关键提醒

- **开启 Codex 完全访问权限**：转换耗时较长且会自动执行图片调用、文件读写和子 agent 分派；未开启完全访问权限时容易被审批频繁打断，设置方法见[安装与配置](installation.md)。
- **模型要求**：效果高度依赖看图能力和规则遵循度，**不保证 `gpt-5.5` 以下模型的效果**。
- **适用分工**：本 skill 只负责把已有页面还原成可编辑 PPT；如需从文章、大纲或想法从零生成新 PPT，请使用姊妹项目 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。
- **对复刻精度保持合理预期**：不保证 100% 像素级复刻，也不保证所有对象都能无损编辑；验收时建议结合 PPTX 对象结构、可编辑文字覆盖情况、素材来源记录和预览对比一起判断。

## 相关链接

- GitHub 仓库：https://github.com/ningzimu/image-to-editable-ppt-skill
- 项目主页：https://ppt-skill.ningzimu.vip
- 社区交流（Telegram）：https://t.me/CodexPPT
- PPT 生成 skill（姊妹项目）：https://github.com/ningzimu/codex-ppt-skill
- 双 skill 对比介绍：[skill_duo_intro.pdf](https://github.com/ningzimu/image-to-editable-ppt-skill/blob/main/assets/skill_duo_intro.pdf)
- 设计与调优经验分享：[2000 个 GitHub Star 换来的经验：好的 AI Skill 是调出来的，不是写出来的](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)
- 开源许可证：MIT
