# 从 Prompt 到视频：完整执行管线（v4.0）

> 当所有 prompt 文件已写完、图片尚未生成时，按本文档顺序操作。

---

## 硬伤预检（必须先做）

**Seedance 2.0 含人脸输入直接罢工**（不是质量差，是无法生成）。

- 分镜中有人脸 → 换 **即梦 Multi-Phase** 跑视频
- 分镜中全程背影/侧影/剪影 → 可以走 **Seedance 2.0**

在动手生成任何图片之前，先检查 `concept.md` / `shot-list.md` 中的人脸策略。发现冲突就现在改方案，不要等生成完故事板才发现。

---

## 阶段 1：生成参考图（严格按依赖顺序）

### Step 1 — 产品多视图（~30min）

| 项 | 内容 |
|----|------|
| 工具 | Nano Banana Pro，**edit 模式** |
| 输入 | 模特穿着产品的实物照片 |
| Prompt | `assets/prompts/01-product-multiview.md` |
| 输出 | 白底多角度产品图（3/4 + 正 + 侧 + 背 + 细节微距） |
| 后续引用名 | **图2**（或按项目具体命名） |

### Step 2 — 角色图（依赖 Step 1）

| 项 | 内容 |
|----|------|
| 工具 | Nano Banana Pro，**edit 模式** |
| 输入 | 图1 = 模特脸部照片，图2 = Step 1 产物 |
| Prompt | `assets/prompts/02-character-sheet.md`（或 `01-character-styling.md`） |
| 后续引用名 | **图1** |

### Step 3-4 — 场景图（无依赖，可与 Step 1 并行）

| 项 | 内容 |
|----|------|
| 工具 | Nano Banana Pro，**文生图模式** |
| 输入 | 无 |
| Prompt | `assets/prompts/03-scene-*.md` / `04-scene-*.md` |

---

## 阶段 2：确认 shot-list（无需 AI 生成）

| 项 | 内容 |
|----|------|
| 文件 | `shot-list.md` —— tvc-director Phase 5.2 产出，纯结构化表格 |
| 操作 | 人类审阅镜位、时长、Seedance 片段归属，确认无修改后进入阶段 3 |

> **注意**：v4.0 不再生成多宫格关键帧图片。shot-list.md 是纯文字表格——运镜、景别、光源等信息在列中，将在阶段 3 由 storyboard-builder 嵌入故事板图片的标注栏。

---

## 阶段 3：生成故事板（依赖阶段 1 全部产物 + shot-list.md）

### Step 5 — 故事板（GPT Image 2）

| 项 | 内容 |
|----|------|
| 工具 | **GPT Image 2**（必须——中文文字渲染精准。Nano Banana Pro 中文易乱码，不能用于故事板） |
| 输入 | 图1 = 角色图（Step 2），图2 = 产品多视图（Step 1） |
| Prompt | `storyboard-prompt.md` 中「故事板 prompt」部分——由 storyboard-builder 基于 shot-list.md + concept.md 生成 |
| 输出 | **一张带标注栏的 N 镜故事板图片**——每格含镜号/时长/景别/运镜/光源/音效。这就是视频模型的首帧锚定图 |
| 注意 | 如果某镜风格差异过大（如纯黑微距 vs 暖调场景），单独生成后拼入 |

---

## 阶段 4：生成视频

### Step 6 — 跑视频

| 项 | 内容 |
|----|------|
| 工具 | 即梦 Multi-Phase（正脸）或 Seedance 2.0（无脸） |
| 双图输入 | ① 首帧锚定图 = 故事板（Step 5）② 产品锚定图 = 产品多视图（Step 1） |
| Prompt | `storyboard-prompt.md` 中「兜底视频 prompt」部分 |
| 关键 | 风格声明从 concept.md 视觉风格/色彩弧线提取（Seedance 画面调性依赖此字段） |

---

## 阶段 5：后期（脱离 skill 范围）

| 步 | 做什么 |
|:--:|------|
| 7 | 剪辑 —— Seedance 片段内拆分镜头（当故事板镜头数 > 片段数时），微调节奏，删不连贯帧 |
| 8 | 配音 —— 呼吸/摩擦/环境音（按 concept.md 声音基调） |
| 9 | 叠加 Logo + Slogan —— End Frame 留白区域（concept.md 已定义） |
| 10 | 最终调色 + 导出 |

---

## 依赖关系图

```
实物照片 ──→ [Step 1] 产品多视图 ╌╌╌╌╌╮
              ↓                      │
模特脸部 ──→ [Step 2] 角色图 ╌╌╌╌╌╌╌┤
                                     │
             [Step 3-4] 场景图 ╌╮    │  (色调参考)
                                │    │
                                │    │
  shot-list.md (纯文字) ╌╌╌╌╌╌╌┤    │
                                │    │
                                ↓    ↓
                       [Step 5] 故事板 (GPT Image 2)
                                ↓
                       [Step 6] 生成视频
                                ↓
                       [Step 7-10] 后期
```

**总计：5 次 AI 生成操作 + 1 次人类审阅 + 4 步后期 = 一条完整 TVC。**
（v3.x 需要 6 次 AI 生成——多宫格关键帧图片已废弃，省去一次 Nano Banana Pro 调用。）

---

## 参考阅读

- 故事板 AI 视频生成完整方法论：`E:\00_work\hermes\notes\research\storyboard-to-ai-video-methodology.md`
