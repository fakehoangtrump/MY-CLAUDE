---
name: storyboard-builder
description: 基于 tvc-director skill 的交付物（concept.md + shot-list.md），生成适配 GPT Image 2 的故事板 prompt。故事板直接作为 Seedance 2.0 视频模型的首帧锚定图输入。v2.0 简化：不再解析图片 prompt、不再做镜数合并——直接读取 tvc-director 产出的结构化 shot-list.md。
version: 2.0.0
author: Hermes Agent
metadata:
  hermes:
    tags: [storyboard, tvc, seedance, gpt-image-2, video-prompting]
---

# Storyboard Builder · 故事板生成器

## 1. 定位

输入：tvc-director skill 交付物（concept.md + shot-list.md）。输出：一份 GPT Image 2 故事板 prompt + 兜底视频 prompt。不参与创意构思、不生成资产图 prompt。

> **v2.0 简化**：不再从图片 prompt 中解析运镜/画面（shot-list.md 字段直接可读），不再做镜数优化合并（shot-list.md 已是最终镜数），不再有 9→7 固定映射。

## 2. 触发条件

- tvc-director 完成 Phase 5.2（shot-list.md）后，由 tvc-director 在 Phase 5.3 加载本 skill
- 用户说「生成故事板」「把 shot-list 转成故事板」
- 用户提供已有的 concept.md + shot-list.md

## 3. 工作流（3 步）

### Step 1：读输入

| 文件 | 提取内容 |
|------|---------|
| `shot-list.md` | 镜号、时长、场景、景别、运镜、画面描述（含图1/图2引用）、Seedance 片段归属。**校验：同一 Seedance 片段内所有镜头运镜是否统一？** |
| `concept.md` | 叙事结构表、情绪弧线（含底部标注）、色彩弧线、声音基调、一致性锚点、全局设定（总时长/视觉风格/主色调）、视觉风格声明 |

**不需要解析的内容**（v1.0 需要，v2.0 已废弃）：
- ~~从图片 prompt 格式中解析运镜~~ — shot-list.md 运镜字段直接可读
- ~~多宫格 9 格布局~~ — shot-list.md 按镜号排列
- ~~(图1)(图2) 从多宫格 prompt 中提取~~ — shot-list.md 画面描述已含引用

### Step 2：提取音效

从 concept.md 情绪弧线的底部标注映射到每镜：

- 情绪高峰镜头（回眸、定格、释放）→「……声 + 静默0.5s」
- 动作镜头（运动、推近）→「呼吸声 / 摩擦声」
- 场景建立镜头 →「环境音」
- 全程无 BGM（concept.md 声音基调已声明）
- 最后 0.5s 固定「静默」

### Step 3：组装故事板 prompt + 兜底视频 prompt

输出到 `<项目名>/storyboard-prompt.md`。包含两部分：

#### A. GPT Image 2 故事板 prompt

格式：顶部总览栏 → N 镜分镜表 → 底部技术规范栏。每格字段：镜号·时长、画面（引用图1/图2）、运镜、音效。

格式模板见 `references/storyboard-template.md`，字段定义见 `references/storyboard-fields.md`。

#### B. 兜底视频 prompt

```markdown
## 视频生成（Seedance 2.0 / 即梦）

将此故事板图作为「首帧锚定图」上传。
同时上传 (图2) 产品多视图作为「产品锚定图」。
文字 prompt：

{N}s, 16:9。风格：[从 concept.md 视觉风格/色彩弧线提取的风格声明] / 无背景音乐。
按照参考故事板的{N}镜序列生成完整视频，严格遵循每镜标注的运镜方向和时长分配。
产品@产品多视图图片 的广告。
```

> **风格声明是 Seedance 画面调性的关键锚定**，必须从 concept.md 视觉风格/色彩弧线提取并保留。核心约束词（无背景音乐、产品引用）内置。

## 4. 输出规范

| 项目 | 内容 |
|------|------|
| 文件名 | `storyboard-prompt.md` |
| 路径 | `<项目名>/`（项目根目录，不再放在 `keyframes/prompts/` 下） |
| 工具 | GPT Image 2（不用 Nano Banana Pro） |
| 引用资产 | (图1) 角色三视图、(图2) 产品多视图 |

## 5. 常见陷阱

1. **风格声明丢失**：兜底视频 prompt 中忘记从 concept.md 提取风格声明 → Seedance 画面调性无锚定。正确做法：Step 3 组装时从 concept.md 视觉风格字段复制。
2. **镜数不校验 Seedance 运镜约束**：直接接受 shot-list.md 的镜数，不检查同一 Seedance 片段内是否有多运镜冲突。正确做法：Step 1 读入后校验 — 每个 Seedance 片段只能有一种运镜；每个片段 ≥ 4s；16s 视频总片段数 ≤ 4。发现同一片段内运镜不统一 → 标记警告并推荐拆分/合并方案。
3. **音效写成音乐**：全程无 BGM。音效字段写「BGM：轻快钢琴」是错的。
4. **图1/图2 引用不一致**：每镜画面描述中必须重复引用 (图1) 或 (图2)。
5. **用 Nano Banana Pro 生成**：中文文字渲染容易乱码，必须用 GPT Image 2。

## 6. 验证清单

- [ ] 镜数合理（16s ≤ 4 镜 / 15s ≤ 3 镜 / 30s ≤ 7 镜，每镜 ≥ 4s 且每镜一个运镜词）
- [ ] 每镜只有一个运镜词
- [ ] 每镜画面描述引用了 (图1) 或 (图2)
- [ ] 音效字段无 BGM
- [ ] 底部栏有「全程无BGM」
- [ ] 色板从 concept.md 色彩弧线提取
- [ ] 兜底视频 prompt 含风格声明（从 concept.md 提取）
- [ ] 兜底视频 prompt 含产品引用 + 无BGM
