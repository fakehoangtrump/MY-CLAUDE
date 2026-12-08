# 故事板字段收敛（v2.0）

> 整理自 Jack Vs. AI 教程、GPT Image 2 + Seedance 社区 prompt、Oimi 中世纪案例。
> v2.0 变更：镜数由 tvc-director shot-list.md 决定，不再内置 9→7 合并逻辑。

## 每格必有（5 字段）

| # | 字段 | 来源 | 作用 |
|:--:|------|------|------|
| 1 | 画面 | shot-list.md · 画面描述 | 关键帧图像，含 (图1)(图2) 引用 |
| 2 | 镜号 | shot-list.md · # | Seedance prompt 引用 |
| 3 | 时长 | shot-list.md · 时长 | 每镜秒数，直接填入「镜号 · X-Ys」 |
| 4 | 运镜 | shot-list.md · 运镜 | 每镜单一运镜词 |
| 5 | 音效 | concept.md · 情绪弧线 | 环境音+拟音，无 BGM |

## 全局栏（从 concept.md 提取）

- **顶部总览栏**：场景、总时长、镜数、风格参考
- **底部技术规范栏**：视觉风格、色板（色彩弧线）、摄影参数、一致性声明（角色/产品不变）

## 镜数约束

shot-list.md 已由 tvc-director 产出最终镜数。storyboard-builder 只做合理性校验：

| 视频时长 | 镜数合理范围 | 校验规则 |
|:--:|:--:|------|
| 15s | 3-4 镜 | 每镜 ≥ 4s，每镜一个运镜词，Seedance 每片段 = 每镜 |
| 16s | 4 镜 | 同上 |
| 30s | 7-8 镜 | 同上 |
| 60s | 15 镜 | 同上 |

> **核心约束**：Seedance 2.0 每个片段只能执行一种连续运镜。shot-list 中同一 Seedance 片段的所有镜头必须共享同一个运镜词，否则 Seedance 无法处理。如果 tvc-director 产出多个不同运镜的镜头放在同一片段 → 标记警告，推荐拆分为独立片段或合并运镜。

## 不放在图上的

- 兜底视频 prompt（storyboard-prompt.md 末尾）
- 上传说明（首帧锚定图 + 产品锚定图）
- 工具选择（GPT Image 2 非 Nano Banana Pro）
