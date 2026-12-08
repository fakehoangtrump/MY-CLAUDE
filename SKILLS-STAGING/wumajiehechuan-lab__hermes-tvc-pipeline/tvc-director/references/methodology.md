# tvc-director v4.0 — 导航索引

> **给 Agent 的导航手册。** 不知道该加载哪个 reference 时，先读本文件。
> 本文件约 2,800 chars，加载成本极低。

---

## 一、完整目录地图（14 个 references）

```
references/
├── methodology.md                    ← 本文件（导航索引）
│
├── creative-strategy/
│   └── brand-world-design.md         （4,183 chars）品牌世界思维 + 创意方向 + 分镜脚本格式
│
├── visual-language/
│   ├── prompt-structure.md           （2,640 chars）提示词 6 层结构 + 长度控制
│   ├── art-style-vocabulary.md       （1,809 chars）画风 A-E 锚定词库
│   └── scene-templates.md            （6,957 chars）TVC 场景类型 + 构图范式 + 视觉设计清单
│
├── pre-production/
│   └── asset-standards.md            （6,263 chars）资产规划 + 三种资产定义 + 一致性维护
│
├── storyboard/
│   ├── shot-list-structure.md        （6,474 chars）结构化镜头列表格式 + Seedance 片段映射 + 运镜词表
│   ├── storyboard-methodology.md     （更新中）故事板生成流程：读取 shot-list + concept → 交接 storyboard-builder
│   ├── product-breakdown.md          （5,975 chars）产品电影化拆解（机制 + 3 示例）
│   ├── transition-design.md          （1,410 chars）品牌世界穿梭切换技法
│   └── seedance-optimization.md      Seedance 2.0 特化格式：@参考图、时间节点、首尾帧
│
└── delivery/
    ├── output-formats.md             （更新中）输出格式模板
    ├── iteration-guide.md            （5,933 chars）11 种失败模式 + 调试策略
    └── video-review-checklist.md     8 维视频分镜审片清单
```

> **v4.0 清理说明**：以下 reference 因工作流变更不再使用——`storyboard/multi-grid.md`（多宫格关键帧废弃）、`storyboard/grid-tvc-special.md`（同上）、`storyboard/video-prompt-structure.md`（视频提示词移交 storyboard-builder）、`storyboard/video-prompt-types.md`（同上）。这些文件保留在旧版 v3.2.0 仓库中，v4.0 不再包含。

---

## 二、Phase → Reference 加载映射

| Phase | 任务 | 应加载的 references | 数量 |
|-------|------|-------------------|------|
| **Phase 0** | 启动检测（Mode A/B/C/D） | 无 | 0 |
| **Phase 1** | 创意简报 | 无 | 0 |
| **Phase 2** | 创意提案 | `creative-strategy/brand-world-design.md` | 1 |
| **Phase 3** | 视觉定调 | `visual-language/art-style-vocabulary.md` | 1 |
| **Phase 4** | 前期筹备 | `pre-production/asset-standards.md` + `visual-language/prompt-structure.md` + `visual-language/scene-templates.md` | 3 |
| **Phase 5** | 分镜与拍摄 | `storyboard/shot-list-structure.md` + `storyboard/product-breakdown.md`（按需）+ `storyboard/transition-design.md`（按需）+ `storyboard/storyboard-methodology.md` + `delivery/output-formats.md` | 2-5 |
| **Phase 6** | 审片 | `delivery/iteration-guide.md` + `delivery/video-review-checklist.md`（按需） | 1-2 |
| **Phase 7** | 交付 | 无 | 0 |

> **加载原则**：按需加载，不预加载。Phase 5 先加载 `shot-list-structure.md`（必读），再根据品牌世界类型按需加载 `product-breakdown.md`（产品拆解）或 `transition-design.md`（世界切换）。Step 5.3 交接 storyboard-builder 前加载 `storyboard-methodology.md`。

---

## 三、模式加载量表（Mode 加载预算）

| Mode | 触发信号 | 涉及 Phase | 需加载 references 数 | 总 chars 预算 |
|------|---------|-----------|-------------------|-------------|
| **A：完整 TVC 创意流** | 产品 brief、品牌需求 | Phase 0→1→2→3→4→5→6→7 | 0+0+1+1+3+2→5+1→2+0 = 8→12 | ~48,000 |
| **B：快速资产/提示词** | 单帧/单图需求 | Phase 0→3→4 | 0+1+3 = 4 | ~18,000 |
| **C：分镜转化** | 已有分镜脚本 | Phase 0→3→4→5 | 0+1+3+2→5 = 6→9 | ~39,000 |
| **D：迭代修正** | 修改已有产出 | Phase 0→6 | 0+1→2 = 1→2 | ~6,000→12,000 |

---

## 四、文件加载顺序建议

### Phase 5 内部加载顺序（2-5 个文件，按需分步）

```
1. shot-list-structure.md        → 必读：镜头列表格式 + 运镜词表 + Seedance 片段映射
2. product-breakdown.md          → 按需：产品电影化拆解运镜设计（产品世界类型时加载）
3. transition-design.md          → 按需：品牌世界穿梭切换技法（品牌世界穿梭类型时加载）
4. storyboard-methodology.md     → Step 5.3 前加载：了解 storyboard-builder 交接流程
5. output-formats.md             → 最后看：输出目录结构和文件命名
```

> **不要同时加载所有文件。** 按上述顺序，当前任务需要哪个就加载哪个。大多数 TVC 只需要 #1 + #4。

### Phase 4 内部加载顺序（3 个文件）

```
1. asset-standards.md        → 资产规划 + 定义 + 一致性
2. prompt-structure.md       → 提示词 6 层结构
3. scene-templates.md        → 场景模板（按需，不是每次都需要）
```
