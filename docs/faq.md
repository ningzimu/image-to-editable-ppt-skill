# 常见问题

## Q：为什么这么费 token？

因为每一页都要走“重建 → 对照原图自检 → 页内局部修正”的闭环，复杂页面往往得核对好几轮。单页校验没通过时，流程会优先复用已核验的素材做局部修复，达标即停，不会因为无关紧要的小毛边反复重做；即便如此，复杂页面依然会消耗不少 token。初次使用建议先拿 1 页典型图片试跑。

## Q：什么情况下不该用这个 skill？

本 skill 只负责把已有页面重建成对象级可编辑 PPT，不负责从文章、报告、大纲或想法从零生成新 PPT——从零创作请使用姊妹项目 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)。另外，如果你并不需要对页面里的文字、图形或表格做二次编辑，也没必要运行整套对象级重建流程。

## Q：为什么建议使用「完全访问权限」？

因为转换耗时长，期间会自动做图片生成/编辑、文件读写、子 agent 分派和等待轮询。「请求批准」模式会不断弹确认框打断执行；「替我审批」模式遇到图片调用或第三方 API 请求时仍可能停下来等你手动确认，人不在电脑旁任务就会卡住。设置方法见[安装与配置](installation.md)。

## Q：需要配置 OCR 吗？

不需要。`editppt prepare` 默认在本机完成文字测量，**不需要任何 OCR 密钥，也不会调用外部 OCR 服务**。

只需要记住两点：

- **本地只测位置和字号，不认字**：内置检测器只估计文字行框、字高和字号分组；具体写的是什么字由模型直接看原图读出来。密集小字、旋转文字和低对比度标签可能漏检或被合并，小数点、单位和图表数值一定要复核。
- **不是完全离线的**：文字测量在本机跑、不联网，但模型推理和图片生成/编辑仍可能联网。

## Q：支持哪些输入？

单张图片、多张图片、多页 PDF 和图片版 PPT / PPTX 都支持，最终统一输出可编辑 `.pptx`。多张图按提供顺序排页，PDF 和 `.pptx` 保留原页码；`.pptx` 原有的演讲者备注会按页原样复制，不翻译、不删改。

## Q：转换结果能 100% 还原原图吗？

不能保证 100% 像素级复刻，也不保证所有对象都能无损编辑：

- **原生可编辑对象**：可读文字恢复为原生文本框；简单图形和完整曲线路径恢复为原生形状/路径（曲线可右键“编辑顶点”调曲度，但不是数据驱动图表）；普通行列表格恢复为 PowerPoint 原生表格（暂不支持斜线表头和单元格内嵌图片）。
- **独立图片资产**：照片、插画、图标、徽章、手绘装饰及被遮挡复杂背景拆成带来源记录的独立图片，可整体移动和缩放，但不保证内部元素可编辑。
- **数学公式**：由模型转写成 LaTeX，再通过 `editppt formula render-latex` 渲染为独立公式图片（优先 SVG，兼容性不稳定时用 PNG），而不是原生可编辑公式对象。
- **位置偏差与验收**：部分图片元素和文字位置可能会有轻微偏移。验收时请把 PPTX 对象结构、可编辑文字覆盖情况、素材来源记录和预览对比结合起来看，详见[标准工作流](workflow.md)的能力边界一节。

## Q：支持 Codex 以外的 agent 吗？

有条件支持。宿主 agent 至少要支持加载 skill、读写本地文件和运行 CLI：

- **单页任务**：由主 agent 通过 `editppt run dispatch --local` 在本地完成，不需要起 page worker。
- **多页任务**：必须能分派 page worker/subagent；如果当前环境不支持创建子 agent，就无法跑多页任务，得换到支持多页分派的环境。
- **图片后端**：Claude Code、OpenClaw、Hermes Agent 等非 Codex 环境通常没有 Codex OAuth，需要配 OpenAI 兼容图片 API 回退，见[安装与配置](installation.md)。
- **模型要求**：受限于视觉理解与规则执行能力，**不保证 gpt-5.5 以下模型的效果**。

## Q：图片生成用的是什么？需要配 API key 吗？

按固定顺序走：**优先宿主内置图片工具（如 Codex 的 `image_gen.imagegen`）→ 回退到 `editppt image` CLI（先试本机 Codex OAuth `~/.codex/auth.json`，不可用再读 `~/.editppt/config.yaml` 或环境变量里的 OpenAI 兼容 API）**。

- 只有在内置工具不可用、报错、无法读取输入或没返回有效本地图片时，才会回退到 `editppt image`。
- Codex 会员通常不用自己配 API key。
- 如果需要第三方 API 回退，请由你本人在本机配置：直接编辑用户级 `~/.editppt/config.yaml`（Windows 为 `%USERPROFILE%\.editppt\config.yaml`）、在本地运行环境中设置环境变量（如 `OPENAI_API_KEY`），或用 `editppt config --import-codex-ppt` 从已有本地 `~/.codex-ppt-skill/.env` 导入，再通过 `editppt doctor --check-api` 核验（输出会自动打码）。**切勿把真实 API key 发到 AI 聊天窗口、写进提示词、终端命令历史或项目目录**，具体步骤见[安装与配置](installation.md)。
- 注意：`editppt doctor` 只检查本机依赖和 CLI 回退配置，**无法探测宿主 agent 本身有没有内置图片工具**。

## Q：如何更新 skill 到最新版本？

最简单的办法是直接发给 agent：`更新 image-to-editable-ppt 这个 skill，地址是 https://github.com/ningzimu/image-to-editable-ppt-skill`。也可以从 Releases 下载最新 zip 覆盖原目录、刷新 CLI（`pipx install --force --editable <skill-root>/cli`），然后重启 agent。API 凭据保存在 skill 目录之外的 `~/.editppt/config.yaml`，更新不会丢。详见[安装与配置](installation.md)。

## Q：转换到一半停住了怎么办？

按下面几步排查最省时间：

1. **先看是不是在等你点批准**：如果没开「完全访问权限」，检查对话框或终端是不是停在图片调用、联网或子 agent 审批上。
2. **确认页面是不是还在正常跑**：复杂单页跑 10 分钟以上很常见，别光因为慢就把还在工作的 page worker 停掉或重置。
3. **查状态文件和校验报告**：进度记在 `output/image-to-editable-ppt/{job-id}/` 下的 `page_jobs.json` 和 `run_state.json` 里；如果某页报错或卡住，打开对应的 `pages/page_NNN/validation.json` 看具体原因（比如缺少图片 API 凭据，或者本机缺 TeX 工具导致公式渲染警告）。
4. **修好问题后直接续跑**：把具体阻碍解决后，让 AI 检查最近任务的运行状态、只接着跑未完成的页面就行，已经通过校验的页面会自动保留。续跑话术可直接去[示例提示词](prompts.md)复制。
