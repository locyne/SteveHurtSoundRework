# pack.png 提示词指南：怎么和 ChatGPT 说

## 先说结论：现在这张为什么“不协调”

当前 pack.png 是 512×512 的 3D 平滑渲染：

- **风格冲突**：Minecraft 资源包列表是像素风，这张是 3D 卡通渲染，缩到 64×64 后细节糊成一团。
- **信息不明确**：只有一个吐舌头的 Steve 头，能看出“搞笑”，但看不出“这是声音资源包”。
- **水印**：右下角 @Xaeka 缩小后变成脏点，而且 Modrinth/资源包图标不适合带签名。
- **构图太满**：主体几乎顶满画布，没有留给声波/符号的空间。
- **背景太亮**：灰白渐变在深色资源包 UI 里很跳，和 Minecraft 的块状审美不搭。

目标不是“再生成一张更酷的 Steve”，而是：**64×64 下仍能一眼读出“Steve + 声音 + 受伤/死亡”**。

## 推荐构图

### A. Steve 头 + 声波（最稳，推荐）

- 正面 Steve 方块头，占画面 70%。
- 左脸颊一小块紫色淤青，嘴巴微张（像“oof”）。
- 右侧三道由小到大的白色/金色声波弧线。
- 深蓝黑纯色背景，1px 深色描边。
- 一眼读懂：Steve 在出声，而且受伤了。

### B. Steve 头 + 破裂红心

- Steve 头 + 右下角一颗裂开的红心。
- 更偏“死亡/受伤”，但“声音”信息弱。
- 适合作为第二方案。

### C. 像素音箱 + Steve 脸

- 一个像素音箱/磁带机，正面是 Steve 脸，旁边声波。
- 声音信息最强，但“Steve 受伤”信息弱，且容易做得像普通音乐包。

**建议先用 A。** 如果 ChatGPT 生成的头不像 Steve，再用 C 兜底。

## 直接粘给 ChatGPT 的中文提示词

> 你是一名 Minecraft 资源包图标设计师。请生成一个 1:1 正方形、1024×1024 的图标，用于一个“替换史蒂夫受伤/死亡音效”的资源包。
>
> 画面主体：经典的 Minecraft 史蒂夫（Steve）方块头，正面朝前，占画面约 75%。左脸颊有一小块紫色淤青，眉毛一高一低，嘴巴微张，像在喊“oof”。
>
> 声音符号：头的右侧有三道由内到外逐渐变大的白色/金色声波弧线，线条要粗、要像像素块，不要细线。
>
> 风格：严格像素艺术（pixel art），硬边缘像素，无抗锯齿，无渐变，无 3D 渲染，无光影，无景深。颜色限制在 16 色以内，主体有 1 像素深色描边。缩到 64×64 仍能辨认。
>
> 背景：深蓝黑色纯色（#151A24），不要渐变，不要纹理，不要边框。
>
> 禁止：任何文字、字母、数字、水印、签名、logo、额外人物、写实皮肤、复杂背景、投影、镜头光晕。
>
> 请给我 4 个不同构图的变体，只要图标本身，不要 mockup，不要展示在手机/电脑上的效果图。

## English prompt

> You are a Minecraft resource pack icon designer. Create a 1:1 square 1024×1024 icon for a resource pack that replaces Steve's hurt and death sounds.
>
> Subject: a classic Minecraft Steve block head, facing forward, filling about 75% of the frame. A small purple bruise on one cheek, eyebrows slightly asymmetrical, mouth slightly open as if saying "oof".
>
> Sound cue: three bold white/gold sound-wave arcs radiating from the right side of the head. The arcs must be thick and blocky, not thin lines.
>
> Style: strict pixel art, hard-edged pixels, no anti-aliasing, no gradients, no 3D render, no lighting, no depth of field. Limit the palette to 16 colors. Add a 1-pixel dark outline. The icon must still read at 64×64.
>
> Background: solid dark navy (#151A24), no gradient, no texture, no border.
>
> Do not include: any text, letters, numbers, watermark, signature, logo, extra characters, realistic skin, complex background, drop shadow, lens flare.
>
> Give me 4 composition variants. Icon only — no mockups, no phone/laptop presentation.

## 负面提示词（如果工具支持）

    text, letters, numbers, watermark, signature, logo, 3D render, smooth shading,
    gradient, blur, anti-aliasing, photorealistic, extra fingers, extra limbs,
    complex background, drop shadow, lens flare, mockup, presentation, frame

## 迭代话术：一次只改一件事

ChatGPT 第一张通常不会完美。不要笼统说“再好看一点”，而是：

- “保留构图，去掉所有文字、字母和水印。”
- “现在太 3D 了，改成平面像素画，去掉光影和渐变。”
- “细节太多，缩到 64×64 会糊；减少到 12 色，五官只保留眼睛、眉毛、嘴。”
- “主体再放大 10%，声波再粗一倍。”
- “背景改成纯黑/深蓝/深红，给我 3 个版本对比。”
- “给我 4 个只有图标的变体，不要场景，不要 mockup。”
- “把 Steve 的脸改成更接近 Minecraft 经典 8×8 像素脸，不要写实皮肤。”
- “声波不要用细弧线，改成由 3–5 个方块组成的粗弧线。”

## 生成后的像素化处理

ChatGPT 很难一次输出真正的 128×128 像素图。建议：

1. 保存 1024×1024 原图。
2. 在 Aseprite / Photoshop / GIMP 里用 **Nearest Neighbor** 缩到 128×128。
3. 量化到 16–24 色；删掉半透明抗锯齿边缘。
4. 检查 64×64、32×32 是否还能读出 Steve 头和声波。
5. 需要更大图标时，再用 Nearest Neighbor 放大到 512×512，不要用双线性。
6. 存 PNG，文件名 pack.png，放进 pack/ 覆盖旧图。
7. 运行 python tools/build.py --check，构建脚本会检查图标是否为正方形。

## 验收清单

- [ ] 1:1 正方形，512×512 或 128×128。
- [ ] 64×64 下能看出 Steve 头。
- [ ] 能看出“声音”（声波/音箱/音符）和“受伤/死亡”（淤青/裂心/张嘴）。
- [ ] 无文字、无水印、无签名。
- [ ] 颜色不超过 24 色，边缘硬，无渐变。
- [ ] 背景与 Minecraft 深色 UI 不冲突。
- [ ] 和同类型资源包图标放在一起，不显得像 3D 渲染或 AI 插画。


## 仓库里的本地草案

<code>docs/pack-icon-draft.png</code> 和 <code>docs/pack-icon-draft-128.png</code> 是一张本地生成的像素风构图草案（Steve 方块头 + 左脸淤青 + 右侧声波），用于给 ChatGPT 的输出做对照。它没有替换 <code>pack/pack.png</code>；如果你觉得方向对，可以直接使用，或让 ChatGPT 在此基础上生成更精致的版本。

## 一句话总结

对 ChatGPT 不要只说“画一个 Steve 受伤的图标”，而要同时给：**主体（Steve 头）+ 声音符号（声波）+ 受伤符号（淤青/张嘴）+ 像素风限制（16 色、硬边、无抗锯齿）+ 负面清单（无文字/水印/3D）+ 尺寸与可读性要求（64×64 仍可辨认）**。
