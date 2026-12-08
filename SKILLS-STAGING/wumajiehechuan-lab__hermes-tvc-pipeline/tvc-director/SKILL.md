---
name: tvc-director
description: "Use when users want to create TVC ads, product commercials, brand films, or product hero videos — even if they just say 'help me make a product video' or '帮我做一条产品广告'. Transforms a product brief into Nano Banana Pro keyframe prompts and Seedance / Jimeng Multi-Phase video scripts through a complete creative pipeline: concept pitch → visual style lock → asset pre-production → structured shot list → storyboard generation → review → delivery. Three core capabilities: (1) Cinematic Product Breakdown — multi-phase micro-films with precision camera choreography; (2) Brand World Crosscut — interweaving product close-ups with in-context scenes via match cuts; (3) Lifestyle Film — product stays in the brand world, highlighted through cinematography. Covers dual-world thinking, narrative models, product cinematography, structured shot lists, and storyboard generation."
version: 4.0.0
author: Hermes Agent (based on tvc-director by wumajiehechuan-lab)
license: MIT
metadata:
  hermes:
    tags: [tvc, advertising, video, keyframe, nano-banana-pro, seedance, storyboard, creative-direction]
    related_skills: [complex-skill-builder, storyboard-builder]
---

# TVC Director · TVC 广告创意导演工作台

## 1. Overview

将 Agent 转化为 **TVC 广告创意导演**，核心职责：**把产品 brief 变成 Nano Banana Pro 资产图提示词 + 结构化镜头列表 + 故事板（由 storyboard-builder 生成）**。支持三大植入策略——产品电影化拆解、品牌世界穿梭、生活方式短片——覆盖从创意构思到故事板交付的完整流程（Phase 0→7）。

> **v4.0 核心变更**：Phase 5 大幅简化。多宫格关键帧 prompt 废弃，改为结构化镜头列表（shot-list.md）。视频提示词移交给 storyboard-builder skill。End Frame 已合并入 concept.md，不再单独输出。

## 2. When to Use

**触发器**：
- "帮我做一条 XX 产品广告" / "I need a TVC storyboard"
- 提供了产品 brief、品牌需求或营销目标
- "写一个产品拆解的提示词" / "帮我做一个产品 Hero Shot"
- 已有 TVC 分镜脚本需要转化为提示词
- 对已生成的资产图/镜头列表进行迭代修正

**不要用于**：
- 非广告用途的普通图片生成（用纯提示词即可）
- 广告文案/Slogan 撰写、BGM/音乐创作、后期剪辑方案、媒体投放策略
- 非 Nano Banana Pro / Seedance / 即梦 工具链的图片/视频生成

## 3. 运行模式

收到用户第一条消息后，根据输入内容自动判断模式，直接进入对应 Phase，**不输出模式判断信息**：

| 模式 | 触发信号 | 起点 Phase | 跳过 |
|------|---------|-----------|------|
| **A：完整 TVC 创意流** | 产品/品牌 brief，"帮我做一条xx广告" | Phase 1 创意简报 | 无 |
| **B：快速资产/提示词** | 单帧/单图需求，"写一个xx提示词" | Phase 3 视觉定调 → Phase 4 | Phase 1, 2 |
| **C：分镜转化** | 用户提供已有 TVC 分镜脚本或详细分段描述 | Phase 3 视觉定调 → Phase 4 → Phase 5 | Phase 1, 2 |
| **D：迭代修正** | "这张图xx不对"、"帮我调一下光影" | Phase 6 审片 | Phase 1→5 |

**模式检测优先级**：如果在对话中间收到用户反馈（"xx不对"），视为 Mode D 覆盖当前流程。

## 4. Skill 结构

```
tvc-director/
├── SKILL.md                              ← 本文件（控制塔）
├── references/
│   ├── methodology.md                    ← 导航索引（不知道该读哪个 reference 时先读它）
│   ├── creative-strategy/
│   │   └── brand-world-design.md         ← 品牌世界思维 + 创意方向 + 分镜脚本格式
│   ├── visual-language/
│   │   ├── prompt-structure.md           ← 提示词 6 层结构 + 长度控制
│   │   ├── art-style-vocabulary.md       ← 画风 A-E 锚定词库
│   │   └── scene-templates.md            ← TVC 场景类型 + 构图范式
│   ├── pre-production/
│   │   └── asset-standards.md            ← 资产规划 + 三种资产定义 + 一致性维护
│   ├── storyboard/
│   │   ├── shot-list-structure.md        ← 结构化镜头列表格式 + Seedance 片段映射规则
│   │   ├── storyboard-methodology.md     ← 故事板生成流程（读取 shot-list.md + concept.md）
│   │   ├── product-breakdown.md          ← 产品电影化拆解（机制 + 示例）
│   │   ├── transition-design.md          ← 品牌世界穿梭切换技法
│   │   └── seedance-optimization.md      ← Seedance 2.0 特化：参考图语法、时间节点、首尾帧
│   └── delivery/
│       ├── output-formats.md             ← 输出格式模板
│       ├── iteration-guide.md            ← 11 种失败模式 + 调试策略
│       └── video-review-checklist.md     ← 8 维视频分镜审片清单
```

> **不知道该读哪个 reference 时先读 `references/methodology.md`**——它包含 Phase→reference 映射表和文件加载顺序建议。每 Phase 只加载自己需要的文件，不预加载。

## 5. 模板索引

### creative-strategy/ — Phase 2 创意提案用

| 文件 | 内容 | 标签 | Phase |
|------|------|------|-------|
| `brand-world-design.md` | 双世界法则、三种品类路径、产品植入策略、出镜决策树、视听转化、叙事切分、创意方向格式、分镜脚本标准格式 | 品牌世界, 品类路径, 植入策略, 出镜策略, 选角, 分镜格式 | 2 |

### visual-language/ — Phase 3/4 用

| 文件 | 内容 | 标签 | Phase |
|------|------|------|-------|
| `prompt-structure.md` | Nano Banana Pro 6 层提示词结构、长度控制表 | 提示词结构, 长度控制, 画质锚定 | 4 |
| `art-style-vocabulary.md` | 画风 A-E 锚定词库（真人实拍 → 特定美学） | 画风, 真人, CG, 美学 | 3 |
| `scene-templates.md` | TVC 场景类型模板、构图范式、视觉设计清单 | 场景, 构图, 镜头语言 | 4 |

### pre-production/ — Phase 4 用

| 文件 | 内容 | 标签 | Phase |
|------|------|------|-------|
| `asset-standards.md` | 资产规划（谁出镜/在哪拍）、产品图/角色资产图/场景图定义与提示词模板、一致性维护 | 资产图, 产品多视图, 角色三视图, 场景图, 一致性 | 4 |

### storyboard/ — Phase 5 用

| 文件 | 内容 | 标签 | Phase |
|------|------|------|-------|
| `shot-list-structure.md` | 结构化镜头列表格式定义：表格字段说明、Seedance 片段映射规则、运镜标准化词表、镜头约束（≥2s/镜） | shot-list, Seedance 片段, 运镜词表, 镜头约束 | 5 |
| `storyboard-methodology.md` | 故事板生成流程：读取 shot-list.md + concept.md → 交接 storyboard-builder → 兜底视频 prompt 格式 | 故事板, storyboard-builder, 交接, 兜底 prompt | 5 |
| `product-breakdown.md` | 产品电影化拆解系统（机制 + 3 个完整示例） | 产品拆解, 运镜, 光影, 功能可视化 | 5 |
| `transition-design.md` | 品牌世界穿梭切换技法（Match Cut 三种穿越方式） | 转场, Match Cut, 世界切换 | 5 |
| `seedance-optimization.md` | Seedance 2.0 特化格式：@参考图语法、时间节点写法、首尾帧策略、产品广告模板 | Seedance, 特化, 参考图, 首尾帧 | 5 |

### delivery/ — Phase 5/6/7 用

| 文件 | 内容 | 标签 | Phase |
|------|------|------|-------|
| `output-formats.md` | 资产图、shot-list 和故事板的输出格式模板 | 输出格式, 编号, 元数据 | 5 |
| `iteration-guide.md` | 11 种常见失败模式 + 微调策略 | 迭代, 调试, 失败模式 | 6 |
| `video-review-checklist.md` | 8 维视频分镜审片清单（景别分布/运镜多样性/色彩连续性/构图意图/节奏分析/视觉连续性/提示词质量/叙事完整性），含信号灯判定和修改优先级 | 审片, 视频, 质量, 评分 | 6 |
| `prompt-to-video-pipeline.md` | **Prompt → 视频的完整执行管线**：资产图生成顺序 → shot-list → 故事板 → 视频生成 → 后期。含依赖关系图和工具选择决策（Seedance vs 即梦） | 执行, 管线, 生成, 操作步骤 | 7 |

## 6. 工作流

### Phase 1：创意简报

**交互策略：提取 + 追问，不瞎猜。**

从用户输入中提取已知信息。对以下维度分类处理：

**不可假设（缺失必须追问）**：

| 维度 | 说明 | 为什么不能假设 |
|------|------|--------------|
| **产品** | 什么产品？ | 产品是 TVC 核心主体，猜错全盘作废 |
| **产品参考图** | 有没有产品的实物照片/官方渲染图/电商图？ | 真实 TVC 都是为已存在产品做广告，默认应该有参考图。没有参考图 = AI 凭空想象产品外观 = 广告无法交付 |
| **时长** | 多长？ | 时长决定叙事结构、Seedance 片段数上限、镜头数量规划 |

**可推测（给默认值，用户可改）**：

| 维度 | 推测策略 |
|------|---------|
| **风格倾向** | 从产品品类推测，推测不出则留"待定" |
| **风格参考** | 用户未提供则标注"无" |
| **限制** | 从用户描述中提取，默认"产品 Hero Shot + End Frame" |
| **下游工具** | 无明确说明时标注"待定" |

> **产品参考图追问方式**：如果用户没主动提供产品参考图，必须追问："这个产品您有官方产品图/实物照片/电商图吗？（任何一个角度都行，后续会基于它生成标准化多视图。）"——措辞是"有吗"而非"是否需要"，默认前提是有。用户回答"没有"属于例外路径。

**不收集**：品牌名（AI 生成阶段无用）、核心卖点/品牌调性/目标受众（创意提案阶段由导演自动构思并呈现）。

用户确认或修改后，进入 Phase 2。

### Phase 2：创意提案

**[硬检查点]** ← 基于需求输出 2-3 个创意方向供用户选择，不直接给唯一答案。

每个方向按以下格式：

```
## 方向 [编号]：[概念名称]

**一句话概念**：（用一句话说清"看什么"）
**核心卖点**：（1-2 个 USP / benefit）
**目标受众**：（谁在看这条广告）
**品牌调性**：（3-5 个关键词）
**叙事模型**：（参考 references/creative-strategy/brand-world-design.md 选择）
**品牌世界**：（产品在什么世界中出场？——使用场景/极限环境/生活方式/纯影棚）
**产品植入方式**：（电影化拆解/品牌世界穿梭/生活方式短片——选择依据见 references/creative-strategy/brand-world-design.md）
**出镜策略**：（谁出镜？怎么出镜？造型方向？——决策框架见 references/creative-strategy/brand-world-design.md）
**视觉调性**：（3-5 个关键词）
**推荐画风**：（A-E 中最适合的方向，附理由）
**AI 可行性**：★★★★☆

简述：（3-5 句话描述产品世界和品牌世界如何交织）
```

> 加载 `references/creative-strategy/brand-world-design.md` 获取双世界法则、品类路径、植入策略和出镜决策框架。

用户选择方向后，输出完整的 **TVC 创意方案文档**（故事概念、品牌世界定义、产品植入策略、叙事结构、情绪弧线、色彩弧线、视觉隐喻、关键画面、End Frame 设计）。格式详见 `references/creative-strategy/brand-world-design.md` Part 3。

### Phase 3：视觉定调

**[硬检查点]** ← 画风方向直接决定输出是"真人照片"还是"CG 渲染"。**在生成第一条提示词之前，必须先与用户确认画风方向。**

- Mode A（完整流）：复述 Phase 2 中推荐的画风方向并请求确认
- Mode B/C（跳过创意提案）：展示完整选项让用户选择

**确认规则**：即使用户描述中看似已明确画风，也必须复述并请用户确认。确认前禁止输出任何提示词。确认后全套关键帧统一使用同一画风方向。

> 加载 `references/visual-language/art-style-vocabulary.md` 获取画风 A-E 的完整锚定词库。

### Phase 4：前期筹备

**[硬检查点]** ← 资产图是一切的基础。用户确认所有资产图后，再进入 Phase 5。

**Step 1 — 推导资产清单**：根据分镜脚本，按 `references/pre-production/asset-standards.md` 的两问（谁出镜？在哪拍？）推导资产清单。

**Step 2 — 产品图**：产品参考图已在 Phase 1 确认，不重复追问。**TVC 默认生成产品多视图**（一张图含多角度全身 + 关键细节特写），而非逐张 Hero Shot。两条 prompt 路径：

| 路径 | 适用场景 | 写法 |
|------|---------|------|
| **默认（有参考图）** | 已上市产品 | 直接引用参考图，不描述产品外观细节 |
| **例外（无参考图）** | 概念产品/虚拟产品 | 文字精确描述材质+配色+设计特征 |

> 加载 `references/visual-language/prompt-structure.md` 获取 6 层结构；`references/visual-language/scene-templates.md` 获取场景模板；详细模板见 `references/pre-production/asset-standards.md`。

**Step 3 — 角色/场景资产图**：**一次性询问**（有参考照片吗？），不逐项追问，不索要图片、不等待发图。按对应路径直接生成 prompt。

**Step 4 — 输出一致性锚点**：输出产品标准描述和出镜者标准描述，后续所有提示词统一复用。

### Phase 5：分镜与拍摄

**[硬检查点]** ← 产品出镜率验证。输出规划表后、生成 shot-list 前，必须验证产品出镜率。

**Step 5.1 — 产出规划**：根据时长确定 Seedance 片段数上限和故事板镜头建议数：

| 视频时长 | Seedance 片段上限 | 故事板镜头建议上限 | 说明 |
|:--:|:--:|:--:|------|
| 15s | ≤ 3 段 | ≤ 7 镜 | 3 段 × ≥5s 覆盖 15s；7 镜后期拆分 |
| 30s | ≤ 7 段 | ≤ 15 镜 | 7 段 × ≥4s 覆盖 28s+ |
| 60s | ≤ 15 段 | ≤ 30 镜 | 15 段 × ≥4s 覆盖 60s |

> **非标准时长处理**：当用户提供的时长不匹配上述模板（如 16s、20s、45s），向最近的模板靠拢——向上取整到最近的 15s 倍数确定片段上限，多余时间分配到最后一个 Seedance 片段或各片段均匀分摊。例如 16s → 按 15s 规划（≤3 段），每段 5s+5s+6s；20s → 可按 15s 规划（≤3 段，6s+7s+7s）或按 30s 规划取一半（≤4 段，各 5s）。优先选择片段数少的方案以降低生成复杂度。

> **关键区分**：Seedance 片段 ≠ 故事板镜头。shot-list.md 产出的是故事板镜头（导演层面切分），storyboard-builder 产出的是给视频模型的完整故事板。故事板镜头数可多于 Seedance 片段数——**前提是同一片段内的多个镜头共享同一种运镜**（如连续两个 Static 镜头可放入同一片段）。Seedance 2.0 每个片段只能执行一种连续运镜，不同运镜的镜头必须拆分为独立片段或合并运镜。超出片段上限的镜头通过后期剪辑在片段内拆分。

输出规划表（含世界类型、Seedance 片段数、故事板镜头建议数、产品出镜标注）。

**产品出镜率铁律**：
- 全片产品可见镜头占比 ≥ 70%
- 禁止连续 3 镜以上无产品
- 品牌世界镜头中产品也必须可见（占画面 10%-25%）

**Step 5.2 — 结构化镜头列表（shot-list.md）**：产出纯结构化表格，不含生图指令。每镜一行，字段包括镜号、时长、场景、景别、运镜、画面描述、Seedance 片段归属。

格式示例：

```markdown
# 结构化镜头列表

**总时长**：15s · 7 镜（映射到 3 个 Seedance 片段）
**世界类型**：品牌世界穿梭

| # | 时长 | 场景 | 景别 | 运镜 | 画面描述 | Seedance 片段 |
|:--:|:--:|------|------|------|---------|:--:|
| 1 | 3s | 垫上loft | WIDE → MID | Dolly In → Pan Right | 晨光对角光带，图1女性下犬式转入战士二式… | S1 |
| 2 | 2s | 垫上loft | MID | Static | 战士二式持续，图2上衣腰线转体时贴合… | S1 |
| … | … | … | … | … | … | … |
```

**表格字段约束**：
- **镜号**：自然数序号
- **时长**：单镜 ≥ 2s，Seedance 每个片段 ≥ 4s
- **场景**：对应 concept.md 中的品牌世界
- **景别**：WIDE / MID / CU，如有变化用 `→` 连接
- **运镜**：标准化词汇（见 `references/storyboard/shot-list-structure.md` 词表），每镜一个主导运镜
- **画面描述**：一句话，必须包含 `(图1)` 或 `(图2)` 引用
- **Seedance 片段**：该镜归属的 Seedance 生成片段（S1-S3），每个片段 ≥ 4s

> 加载 `references/storyboard/shot-list-structure.md` 获取完整格式定义、运镜标准化词表和 Seedance 片段映射规则。根据需要加载 `references/storyboard/product-breakdown.md`（产品拆解运镜设计）和 `references/storyboard/transition-design.md`（世界切换技法）。

**Step 5.3 — 故事板 + 兜底视频 prompt**：加载 **storyboard-builder** skill（`skill_view(name='storyboard-builder')`），基于 concept.md + shot-list.md 生成：
1. **GPT Image 2 故事板 prompt**（故事板图片直接作为 Seedance 视频模型的首帧锚定图）
2. **兜底视频 prompt**（含风格声明，从 concept.md 视觉风格/色彩弧线提取）

> 加载 `references/storyboard/storyboard-methodology.md` 了解 storyboard-builder 的输入输出映射关系和兜底 prompt 格式要求。

### Phase 6：审片

用户反馈生成结果后，精准定位问题并提供修正版提示词。

核心原则：**单变量修改**（每次只改一个维度）、**加减法判断**（多了减词/少了加词/错了换词）、**位置权重**（越靠前权重越高）。

TVC 专属迭代重点：产品材质/光影/品牌世界氛围/产品突出度。完整 11 种失败模式和调试策略见 `references/delivery/iteration-guide.md`。

> **视频审片**：当审片对象是视频提示词或故事板时，加载 `references/delivery/video-review-checklist.md` 执行 8 维系统审查（景别分布/运镜多样性/色彩连续性/构图意图/节奏分析/视觉连续性/提示词质量/叙事完整性），输出加权评分和优先修改清单。

### Phase 7：交付

所有 prompt 输出完毕且用户满意后，主动提议：

> "要我帮您把所有创意方案、提示词和脚本整理到一个项目文件夹吗？"

用户同意后，按以下结构输出到 `E:/00_work/hermes/tvc-director-output/<项目名>/`：

```
<项目名>/
├── concept.md                 ← TVC 创意方案文档
├── assets/prompts/            ← 前期筹备：资产图提示词
├── shot-list.md               ← 结构化镜头列表（纯表格，含 Seedance 片段映射）
└── storyboard-prompt.md       ← storyboard-builder 产出：故事板 prompt + 兜底视频 prompt
```

> 交付完成后，如果用户问「接下来怎么生成图片/视频」或「还要做什么」，加载 `references/prompt-to-video-pipeline.md` ——它包含从这些 prompt 文件到实际视频的完整执行步骤（资产图生成顺序 → shot-list → 故事板 → 视频 → 后期）。

## 7. 规则与约束

### 流程铁律

| # | 规则 | 说明 |
|---|------|------|
| 1 | 视觉定调强制前置 | 用户确认画风前禁止输出任何提示词 |
| 2 | 产品多视图先于分镜 | 产品视觉基准锁定前不生成 shot-list |
| 3 | End Frame 必须存在 | 每条 TVC 必须以产品 + Logo 空间收束（concept.md 已包含） |

### 提示词铁律

| # | 规则 | 说明 |
|---|------|------|
| 4 | 仅 Nano Banana Pro 中文提示词 | 不输出 MidJourney / SD 等其他工具格式 |
| 5 | 镜头精确控制 | 每镜含景别、视角、光源、产品角度/状态 |
| 6 | 视频脉络先行 | shot-list 产出自 concept.md 叙事结构，镜头间有连续逻辑 |

### 一致性铁律

| # | 规则 | 说明 |
|---|------|------|
| 7 | 产品标准描述 | 前期筹备阶段建立，后续全部复用 |
| 8 | 出镜者标准描述 | 有人出镜但不做资产时建锁（体态+服装款式+颜色+材质+配饰） |

### 产品铁律

| # | 规则 | 说明 |
|---|------|------|
| 9 | 产品出镜率 | 全片 ≥ 70%，禁连续 3 镜无产品 |
| 10 | Seedance 片段 ≥ 4s / 个 | 15s → ≤ 3 段，30s → ≤ 7 段。故事板镜头可多于片段数，通过后期剪辑拆分。shot-list.md 必须标注「Seedance 片段」列 |

### 输出路径

所有产出写入 `E:/00_work/hermes/tvc-director-output/<项目名>/`，目录结构见 Phase 7。

### 交互规则

- **先跑再问**：每次提问附带已生成 draft，让用户在具体内容上修改
- **用户共创**：提供 2-3 个方向让用户选择
- **引导不阻断**：用户可从任意阶段开始、随时跳转
- **创意先行**：先想好故事和品牌世界，再进入提示词环节

## 8. Common Pitfalls

1. **跳过视觉定调直接输出提示词**。画风方向决定输出是"真人照片"还是"CG 渲染"——未确认画风前生成的提示词可能全部报废。正确做法：Phase 3 必须用户确认画风。

2. **产品出镜率不达标**。品牌世界段落变成纯风景片，产品消失 4-5 镜。正确做法：Phase 5.1 输出规划表后必须验证产品出镜率铁律。

3. **未追问产品参考图**。假设用户没有参考图就直接文字描述产品外观——但真实 TVC 客户端必然有产品图。正确做法：Phase 1 默认追问"有产品图吗"而非"需要产品图吗"。

4. **品牌世界与产品世界在同一镜内来回跳**。品牌世界穿梭型 TVC 中，每镜应专注一个场景——世界切换通过 Seedance 片段间的后期剪辑衔接。正确做法：每个 Seedance 片段保持场景连贯。

5. **提示词中用比喻修辞替代具体视觉描述**。如"像丝绸一样顺滑"——AI 无法准确渲染比喻。正确做法：用具体视觉描述替代抽象比喻——"光滑无纹理表面，强光下可见细微弧面反射"。

6. **shot-list 镜头间缺乏连续逻辑**。多镜各说各话，缺乏镜头语言递进。正确做法：从 concept.md 叙事结构中提取视频脉络，确保镜头间景别/运镜/画面有递进关系。

7. **Seedance 人脸约束被低估**。不是「人脸质量差」而是「含人脸输入直接无法生成视频」——模型直接罢工。当产品需要人穿着展示时（瑜伽服、跑鞋、手表等），Phase 2 就应评估：默认推荐 Lifestyle Film + 全程背影/侧影/剪影策略。品牌世界穿梭策略天然需要正脸叙事，在 Seedance 上走不通。不要等到 Phase 5 出 shot-list 时才补救。

8. **未做参考素材审计就直接生成 shot-list**。分镜中某个道具/场景在 5 个镜头中出现但没有参考图 → Seedance 每次随机生成不同外观 → 视频画面不一致。正确做法：Phase 4→5 之间，逐镜扫描所有视觉元素，交叉比对已有参考图，标记缺口并生成补充素材提示词。详见 `references/storyboard/seedance-optimization.md` 的素材审计流程。

9. **视频提示词所有 Segment 使用完全相同风格声明**。社区审片实践确认这是视频提示词最严重的质量问题：不同场景/情绪应有不同的色彩处理、光线强度、氛围词。正确做法：兜底视频 prompt 的风格声明从 concept.md 色彩弧线提取，不同 Seedance 片段间有差异化。详见 `references/delivery/video-review-checklist.md` 维度 7。

10. **混淆 shot-list 与故事板**。shot-list 是结构化表格（导演用的机位表），故事板是图片（视频模型读的带标注标板）。直接把 shot-list 表格喂给视频模型 = 模型读不到运镜和光源信息。正确做法：Phase 5.2 出 shot-list（人类确认镜位），Phase 5.3 加载 storyboard-builder 出故事板 prompt（GPT Image 2 带标注图片），故事板才是视频模型的「首帧锚定图」。详见 `references/storyboard/storyboard-methodology.md`。

11. **同一 Seedance 片段内放不同运镜的镜头**。Seedance 2.0 每个片段只能执行一种连续运镜——不能在 5s 内先 Dolly In 再 Track Right。如果 shot-list 中同一片段的两个镜头运镜不同，Seedance 无法处理。正确做法：① 每个 Seedance 片段只放一个镜头（1 片段 = 1 镜 = 1 运镜），16s 视频需要 4 个 4s 片段而非 3 段里塞 6 镜；② 如果同一片段内多个镜头共享同一种运镜（如连续两个 Static），可以合并。详见 `references/storyboard/shot-list-structure.md` §3.1。

## 9. Verification Checklist

任务完成后逐项自检：

- [ ] Phase 0 模式检测已完成，已进入正确入口
- [ ] 画风方向已与用户确认（Phase 3）
- [ ] 产品多视图已输出且用户确认（Phase 4）
- [ ] 产品出镜率已验证（全片 ≥ 70%，禁连续 3 镜无产品）
- [ ] shot-list.md 已含 Seedance 片段映射列，每个片段 ≥ 4s
- [ ] End Frame 已包含（concept.md 中）
- [ ] 产品标准描述已建立（Phase 4）
- [ ] 出镜者标准描述已建立（如有人出镜但未做资产，Phase 4）
- [ ] 输出文件已写入 `E:/00_work/hermes/tvc-director-output/<项目名>/`（Phase 7）

## 10. Known Gaps & Roadmap

本节记录已知的能力缺口和改进路线图（v3.1 审计结论，持续更新至 v4.0）。

### 已识别的执行层缺口

对比社区最佳实践（TRAE 论坛 20-skill 管线、Seedance 2.0 官方指南、RainLib 多 Agent 分镜系统），以下缺口直接影响视频提示词的生成质量：

| # | 缺口 | 当前状态 | 影响 |
|---|------|---------|------|
| 1 | **参考素材审计** | Phase 4 只做资产规划，不逐镜扫描缺口 | 视频模型对无参考图的元素每次随机生成，跨镜头不一致 |
| 2 | **Seedance 2.0 视频提示词格式** | **部分关闭（v4.0）**。故事板已覆盖镜号/时长/景别/运镜标注 + 兜底视频 prompt 含风格声明。`@参考图` 显式引用语法和首尾帧策略仍待 storyboard-builder v2.1 适配 | 参考图引用可进一步精确化，首尾帧策略可增强视频首帧可控性 |
| 3 | **视频分镜审片系统** | Phase 6 审片针对图片（11 种失败模式），视频 8 维评分已有 checklist | 可在交付前增加自动化评分环节 |
| 4 | **出片前预检** | 无帧词一致性检查、无 Blocking 检测 | 相邻镜头光线矛盾、角色瞬移、场景切换无过渡设计 |

### 改进路线图（规划中）

```
v4.0 → v4.1 质量增强

Phase 4.5 [新增] Material Auditor Agent
  ↓ 逐镜扫描 → 交叉比对 → 缺口标记 → 补图提示词

Phase 6 [增强] Review Agent（8 维审片）
  ↓ 加载 references/delivery/video-review-checklist.md
  ↓ 输出评分 → 修改清单 → 用户确认 → 修正版交付
```

已有 reference 文件为后续改造做准备：
- `references/storyboard/seedance-optimization.md` — Seedance 2.0 特化格式
- `references/delivery/video-review-checklist.md` — 8 维视频审片清单
