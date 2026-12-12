# 示例提示词

下面这些提示词以 Codex 的 `$` 语法为例；如果你用的是其他支持选择 skill 的 agent，换成对应的调用方式就行。图片、PDF 和 `.pptx` 可以直接粘贴或附在对话框里，也可以提供本地路径。

## 单张图片转可编辑 PPT

只转 1 页时，主 agent 会在本地直接完成重建，最适合第一次试水或快速处理单页：

```text
$image-to-editable-ppt 把这张图片转成可编辑 PPT。
```

## 多张图片转成一个 PPT

多页任务会分派给 page worker 并行处理，并严格按你给的顺序排页：

```text
$image-to-editable-ppt 把这些图片转成一个可编辑 PPT，按我提供的顺序排列页面。
```

## PDF 转可编辑 PPT

```text
$image-to-editable-ppt 把 <path-to-deck.pdf> 转成可编辑 PPT。
```

## 图片版 PPT 转可编辑 PPT

`.pptx` 原有的演讲者备注会按页原样保留，不翻译、不删改：

```text
$image-to-editable-ppt 把 <path-to-image-based.pptx> 转成可编辑 PPT，保留每页的演讲者备注。
```

## 本地文字测量

想重新生成本机行框与字号参考，或者专门对照原图核对小字和数字时可以用：

```text
请重新生成本地文字测量结果，并对照原图复核密集小字、小数点、单位和图表数值。
```

## 配置第三方图片 API fallback

只有想用第三方生图 API / OpenAI 兼容中转站，或在非 Codex 环境里没有 Codex OAuth 时才需要。**切勿把真实 API key 写进提示词、发到 AI 聊天窗口、带进终端命令历史或写进项目目录**——请先按[安装与配置](installation.md)在本机写入 `~/.editppt/config.yaml` 或设置本地环境变量（或本地运行 `editppt config --import-codex-ppt`），再让 agent 仅更新非密钥项并核验就绪状态：

```text
我已经在本机安全配置了第三方生图 API 密钥（不会在聊天中提供密钥）。请只帮我把 editppt 用户级配置的 base URL 设为 <https://xxx/v1>、默认生图模型设为 <model-name>（如果我已在本地配置好可跳过），再运行 editppt doctor --check-api 检查 CLI 回退是否就绪。
```

## 检查转换质量

同时核查对象结构、文字覆盖、素材来源和预览对比，别只看画面像不像：

```text
对照每页的 source.png、preview.png、split_assets_contact.png 和 final/validation.json，检查有没有缺字、数值偏差、错位或资产缺失，并汇总校验结果。
```

## 继续未完成的任务

进度都保存在 `page_jobs.json` 和 `run_state.json` 里，中断后可以直接从没跑完的页面接着来，不用重跑已经完成的页：

```text
刚才的转换中断了。请检查 output/image-to-editable-ppt/ 下最近任务的运行状态，保留已完成页面，继续完成剩余未处理的页面并输出最终 PPTX。
```

## 只修复指定页面

如果只有个别页面有错字、换行拥挤或素材裁切瑕疵，可以只修那一页并复用已核验通过的素材：

```text
请检查最近任务中的第 3 页（pages/page_003），修正标题换行和图表数值偏差，复用已核验通过的素材，重新构建校验并更新最终 PPTX。
```
