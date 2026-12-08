# 故事板方法论（v4.0）

## 术语区分

| 术语 | 来源 | 定义 | 产出物 | 给谁用 |
|------|------|------|--------|--------|
| **结构化镜头列表** | tvc-director Phase 5.2 | 纯表格：镜号/时长/场景/景别/运镜/画面描述/Seedance 片段映射 | `shot-list.md` | tvc-director（导演确认镜位）+ storyboard-builder（读取生成故事板） |
| **故事板 (Storyboard)** | storyboard-builder | 带标注栏的导演分镜板：每格含镜号/时长/景别/运镜/光源/音效 | GPT Image 2 生成图片 | 视频模型读取（Seedance / 即梦） |

## 为什么 shot-list 不能直接喂视频模型

shot-list.md 是结构化表格——运镜、光源、景别等信息在文字列中，视频模型读的是输入图片而非 md 文件。直接把表格喂给视频模型 = 模型读不到运镜和光源信息。

故事板上每个格子都有标注栏（镜号·时长·景别·运镜 / 光源·视觉提示·声音），视频模型逐格读取图片上的标注文字。

## 故事板生成流程（Phase 5.3）

### 前置条件
- 角色三视图（图1）和产品多视图（图2）已生成（Phase 4）
- shot-list.md 已产出（Phase 5.2）
- concept.md 已产出（Phase 2）

### 交接逻辑

tvc-director 在 Phase 5.3 加载 storyboard-builder skill，传入：

| tvc-director 交付 | storyboard-builder 读取 | 写入故事板何处 |
|-------------------|------------------------|--------------|
| shot-list.md · 画面描述 | 直接填入 | 每格「画面」字段 |
| shot-list.md · 时长 | 直接填入 | 每格「镜号 · X-Ys」 |
| shot-list.md · 景别 + 运镜 | 直接填入 | 每格「运镜」字段 |
| concept.md · 情绪弧线底部标注 | 提取映射 | 每格「音效」字段 |
| concept.md · 色彩弧线 | 提取 | 底部技术规范栏「色板」 |
| concept.md · 声音基调 | 提取 | 底部栏「全程无BGM」 |
| concept.md · 一致性锚点 | 提取 | 底部栏角色/产品一致声明 |
| concept.md · 全局设定（总时长/视觉风格/主色调） | 提取 | 顶部总览栏 |
| concept.md · 视觉风格声明 | 提取 | 兜底视频 prompt 风格声明（**必须保留**——Seedance 画面调性依赖此字段） |
| — | 内置 | 兜底视频 prompt 产品引用 + 无BGM 声明 |

### 简化要点

storyboard-builder v2.0 不再需要：
- 从图片 prompt 格式中解析运镜（shot-list.md 的运镜字段直接可读）
- 「优化镜数」合并规则（shot-list.md 已经是最终镜数）
- 9→7 的固定映射逻辑（每个项目镜数由 tvc-director 自行决定）

storyboard-builder 现只有 3 步：
1. 读 shot-list.md（镜头表）+ concept.md（叙事结构/情绪弧线/色彩弧线/声音基调）
2. 提取音效（从 concept.md 情绪弧线映射到每镜）
3. 组装 GPT Image 2 故事板 prompt + 兜底视频 prompt

### 工具选择
- **GPT Image 2**（必须）——中文文字渲染精准。Nano Banana Pro 中文易乱码，不能用于故事板生成。
- 如果用户没有 GPT Image 2 额度，退而求其次用 Nano Banana Pro，但需告知中文标注可能乱码。

### 输出文件命名
`storyboard-prompt.md`（v4.0 不再放在 `keyframes/prompts/` 下，直接在项目根目录）

## 兜底视频 prompt 格式

故事板生成后，storyboard-builder 产出兜底视频 prompt：

```
{N}s, 16:9。风格：[从 concept.md 视觉风格/色彩弧线提取的风格声明] / 无背景音乐。
按照参考故事板的{N}镜序列生成完整视频，严格遵循每镜标注的运镜方向和时长分配。
产品@产品多视图图片 的广告。
```

> **风格声明是 Seedance 画面调性的关键锚定**，不能丢失。核心约束词（无背景音乐、产品引用）保持不变，色彩/光线/氛围从 concept.md 色彩弧线和情绪弧线提取。

## 完整执行管线

参见 `references/prompt-to-video-pipeline.md`，关键步骤：

```
产品多视图 → 角色三视图 → 场景图
                              ↓
                    shot-list.md (tvc-director)
                              ↓
                    [人类确认镜位]
                              ↓
                    故事板 (storyboard-builder → GPT Image 2)
                              ↓
             视频模型输入：故事板图片 + 产品多视图
                              ↓
                    Seedance 2.0 / 即梦生成视频
```

## 工具决策

| 决策条件 | 视频模型 | 原因 |
|---------|---------|------|
| 全程有正脸 | 即梦 Multi-Phase | Seedance 含人脸输入直接罢工 |
| 全程背影/侧影/剪影 | Seedance 2.0 或即梦均可 | Seedance 无人脸约束 |
