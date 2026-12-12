# 快速开始

## 适合谁

这页给第一次用 Image to Editable PPT 的朋友看。只要准备好一张或多张幻灯片图片、一份多页 PDF，或者一个图片版 `.pptx`，就能让 agent 用 `image-to-editable-ppt` skill 把它们重新变成对象级可编辑的 PowerPoint（`.pptx`）。

如果你想从文章、报告、大纲或想法从零创作一套新 PPT，请改用姊妹项目 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。

## 开始前请确认

- **模型要求**：效果高度依赖看图能力与规则遵循度，**不保证 `gpt-5.5` 以下模型的效果**。第一次使用建议先拿 1 页试水，熟悉效果和节奏后再跑多页。
- **权限模式**：在 Codex 中建议开启「完全访问权限」，否则图片调用、文件读写或子 agent 分派会频繁停下来等你点批准，详见[安装与配置](installation.md)。
- **运行条件与联网**：文字位置和字号测量在本机完成，不需要 OCR 密钥；但模型推理和图片生成/编辑仍可能联网，**不是完全离线的**。单页任务由主 agent 在本地直接完成，多页任务则需要当前环境支持创建 page worker/subagent。

## 最短使用方式

1. 先按[安装与配置](installation.md)装好 skill（最省事的方法是在对话框直接发：`安装 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill`）。
2. 在 Codex 里用 `$image-to-editable-ppt` 发起转换。图片、PDF 和 `.pptx` 可以直接粘贴或附在对话框里，也可以填本地路径：

```text
$image-to-editable-ppt 把这张图片转成可编辑 PPT。
```

多页文件用法一样：

```text
$image-to-editable-ppt 把 <path-to-deck.pdf> 转成可编辑 PPT。
```

如果你用的是其他支持选择 skill 的 agent，换成对应的调用语法就行。更多现成话术（多图按序排页、保留 `.pptx` 备注、中断续跑、只修某一页）可以直接去[示例提示词](prompts.md)复制。

## 第一次使用建议

- **先拿 1 页练手**：挑一张有代表性的页面完整跑一遍，看看效果、耗时和额度消耗合不合预期，再上多页文件。只转 1 页时，主 agent 会用 `editppt run dispatch --local` 在本地直接跑完同一套流程，不需要额外起 worker。
- **没开完全访问权限时留意电脑**：转换途中如果弹出手动审批而人不在电脑旁，任务就会停在原地。
- **按对象类型检查成品**：用 PowerPoint 打开生成的 `.pptx`，确认可读文字（原生文本框）、简单图形与曲线（原生形状/曲线路径）、普通行列表格（原生表格）都能单独修改。照片、插画、图标、徽章等复杂视觉元素会保留为带来源记录的独立图片，可以移动和缩放，但不保证内部元素可编辑；数学公式会经 LaTeX 渲染成独立公式图片（优先 SVG，必要时 PNG），而不是 PowerPoint 原生公式对象。
- **重点核对数字和小字**：本机测量只管“文字在哪、有多大”，具体内容由模型直接看原图读出来。拿到文件后，建议对照原图重点复核密集小字、旋转文字、低对比度标签，以及小数点、单位和图表数值。

## 转换结果

任务跑完后，所有文件都会整齐收在独立目录 `output/image-to-editable-ppt/{job-id}/` 里：

- `final/{origin}_edited.pptx`：最终可编辑 PPT（如果原文件是 `.pptx`，原有演讲者备注会按页原样保留）
- `final/validation.json`：整份 PPT 的校验报告（确认结构、文本覆盖和素材哈希都通过）
- `final/run_summary.json`：本次转换的汇总信息
- `pages/page_NNN/`：每一页的独立工作区，里面留着 `source.png`、`text_hints.png`、`preview.png`、`split_assets_contact.png`、`manifest.json` 等中间文件，方便回看和局部修改

想看完整步骤和目录说明请点[标准工作流](workflow.md)；如果中途停住或校验报错，请看[常见问题](faq.md)。
