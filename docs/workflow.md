# 标准工作流

这页带你从头到尾看一遍转换过程：AI 在每一步做了什么、哪些对象会变成可编辑元素、文件都放在哪，以及这套流程的真实边界。

> 单页校验没通过时，流程会优先复用已核验的素材做局部修复，达标就停，不会因为无关紧要的小毛边反复重做；即便如此，复杂页面依然可能消耗较多 token。

## 整体流程

1. **建目录并整理输入（`editppt prepare`）**：创建独立任务目录，把图片、PDF 或图片版 `.pptx` 统一整理成逐页 `pages/page_NNN/source.png`；如果输入是 `.pptx`，把演讲者备注提取到 `notes_manifest.json`；检查宿主是否可用内置 `image_gen.imagegen` 并记录图片后端配置；同时在本机为每页生成 `text_hints.json` 和 `text_hints.png`。
2. **本机测字号，模型看原图读字**：本机内置检测器只估计文字行框、字高和字号分组，不识别文字内容，也不需要任何 OCR 密钥。页面重建者直接看 `source.png` 读字，再对照测量结果定字号、统一同级字号，并重点核对密集小字、旋转文字、低对比度标签以及小数点、单位和图表数值。
3. **单页本地跑，多页并行分派（`editppt run next` / `dispatch`）**：
   - **单页输入**：主 agent 通过 `editppt run dispatch --local` 认领这一页，自己在本地按同一套页面提示词和校验标准完成重建。
   - **多页输入**：主 agent 按并发上限（`max_concurrent_pages`，默认 6）真正分派给多个独立的 page worker/subagent 并行重建。如果当前环境不支持创建子 agent，多页任务会直接停下报错，不会偷偷退化成主 agent 一页页串行硬跑。
4. **逐页三步重建与页内自检**：每个页面重建者只动自己那页的 `pages/page_NNN/` 目录，严格按“背景处理 → 前景素材分离 → 原生元素重建”推进：
   - 纯色或规则背景直接用原生对象搭出来，只有被文字或图标挡住的复杂背景，才调图片编辑做去字补全；
   - 前景图标、插画、照片等视觉元素先合并放在纯色背景的稀疏素材卡上提取，去背后按对象区域裁切（尽量保留分离的小笔画），拆完再逐项对照原图检查；
   - 写好 `manifest.json` 后，用 `editppt page build`、`editppt page contact-sheet`、`editppt page validate` 生成 `page.pptx`、`preview.png`、`split_assets_contact.png` 和 `validation.json`；发现问题只改受影响的对象和布局，通过检查就收工。
5. **逐页核验与记录（`editppt run record`）**：主 agent 确认每页的 `page.pptx` 与 `manifest.json` 一致、所有必备产物齐全且校验通过，再把产物和素材哈希记进 `page_jobs.json`（状态依次流转：`pending` → `dispatched` → `recorded` → `accepted`/`complete`）。
6. **整份组装与最终校验（`editppt run finalize`）**：主 agent 按页序读取各页已记录的 `manifest.json` 重新拼出最终 `.pptx`（`page.pptx` 只用来做单页校验，不直接拿来拼接），把 `.pptx` 原有的演讲者备注按页原样复制进去，再做一遍整份文件的结构、文本覆盖与哈希校验。

### 可编辑对象范围

- **原生文本框**：标题、正文、标签、图例、坐标轴文字等可读内容都会恢复为原生文本框，同级文字字号自动保持一致。
- **原生形状与曲线**：简单矩形、圆角卡片、分割线、连接线、箭头和完整原生曲线路径，支持虚线样式和端点箭头。在 PowerPoint 中右键曲线选择“编辑顶点”，拖动白色控制手柄就能调整曲度（曲线只支持形状编辑，并非数据驱动图表）。
- **原生表格**：普通行列表格会重建为 PowerPoint 原生表格，保留可编辑单元格、行列比例、矩形合并和基础样式。
- **独立图片资产**：照片、插画、图标、徽章、手绘装饰及被遮挡的复杂背景，拆成带来源记录的独立图片，可移动和缩放，但不保证图片内部元素可编辑。
- **数学公式**：由模型转写成 LaTeX，再通过 `editppt formula render-latex` 渲染为独立公式图片（优先 SVG，兼容性不稳定时用 PNG），而不是 PowerPoint 原生公式对象。

## 输入与输出对应

无论输入哪种格式，最终产物都是可编辑的 PowerPoint `.pptx`：

| 输入 | 输出 |
| --- | --- |
| 1 张图片 | 1 页 `.pptx` |
| 多张图片 | 多页 `.pptx`，每张图一页，严格按提供顺序排列 |
| 多页 PDF | 多页 `.pptx`，原 PDF 第 N 页对应输出第 N 页 |
| 图片版 PPT / PPTX | 页数不变的 `.pptx`，按原页码一一对应 |

只有 `.pptx` 输入会处理演讲者备注。备注由主 agent 在 `prepare` 阶段提取，在 `finalize` 阶段原样复制回对应页，不翻译、不摘要、不改写，也不会交给 page worker。

## 输出目录结构

每次转换都会建立一个独立任务目录，把过程文件和最终成品收在一起：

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

## 能力边界

- **只做重建，不做创作**：本 skill 负责把已有页面翻新成可编辑 PPT；想从文章、报告、大纲从零生成全新 PPT，请用 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。
- **不是完全离线的**：文字尺寸测量在本机完成、不依赖外部 OCR 接口，但模型推理和图片生成/编辑仍可能联网。
- **不保证 100% 无损复刻**：部分元素和文字位置可能会有轻微偏移；照片、插画、图标、手绘装饰等以独立图片呈现，不保证内部元素可编辑；数学公式以独立图片交付，不是原生可编辑公式对象。
- **表格与曲线的边界**：原生表格暂不支持斜线表头和单元格内嵌图片；遇到字迹、行列或合并关系看不清的情况，会先放大复核原图，实在辨认不清就如实报错，不猜测，也不拿整表截图顶替。原生曲线支持调整几何形状，但不等同于数据驱动图表。
- **素材提取不搞糊弄降级**：如果宿主内置图片工具和 CLI 回退都产不出合规的前景素材，该页会直接校验失败或停在阻塞状态，不会把缺失素材当成无关紧要的 warning，也不会用近似图形或“整页原图叠文字”糊弄交付。
- **验收不能只看缩略图**：画面看着像不代表真能改。验收时请结合 PPTX 对象结构、可编辑文本覆盖情况、素材来源记录，以及 `preview.png` / `split_assets_contact.png` 对照结果一起看。
