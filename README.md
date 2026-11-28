<p align="center">
  <img src="pack/pack.png" width="160" alt="Steve Hurt Sound Rework pack icon">
</p>

<h1 align="center">Steve Hurt Sound Rework</h1>

<p align="center">
  把史蒂夫的受伤音效换回经典风格，把死亡音效换成 PUBG / 和平精英风格的随机死亡音。<br>
  A universal Minecraft Java resource pack: classic Steve hurt sounds + PUBG-style death sounds.
</p>

<p align="center">
  <b>v1.0.0</b> · Minecraft Java 1.7.10 – 26.3（含 26.4 快照格式） · 无模组依赖
</p>

---

## 试听 / Preview

> GitHub 的 README 不能内嵌音频，下面用原始文件链接。<br>
> **Modrinth 项目描述页使用同样的文件，但会直接显示播放器，无需下载。**

| 音效 | 试听 |
| --- | --- |
| 普通受击 / Hurt | [hurt1.ogg](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/hurt1.ogg) |
| 死亡 1 / Death 1 | [death1.ogg](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death1.ogg) |
| 死亡 2 / Death 2 | [death2.ogg](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death2.ogg) |
| 死亡 3 / Death 3 | [death3.ogg](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death3.ogg) |

Modrinth 描述页的播放器代码见 [docs/modrinth-description.md](docs/modrinth-description.md)。

## 这个版本做了什么 / What changed

- **一个包覆盖 1.7.10 – 26.3（并预留 26.4 快照格式）**。不再出现“1.16.5 之后就不兼容”的情况。
- **只改玩家，不再误伤其他生物**。旧版直接替换 <code>damage/hit1~3.ogg</code>，而原版把所有生物的受击音都指向这三个文件；现在改为用 <code>sounds.json</code> 只覆盖玩家事件。
- **覆盖玩家的全部受伤语音场景**：普通受击、溺水、着火、冻伤、甜浆果丛刺伤，以及死亡。
- **死亡音效保留 3 个随机变体**。原包里 <code>death2.ogg</code> 与 <code>death3.ogg</code> 完全相同；本版把 <code>death3.ogg</code> 做成 <code>death2.ogg</code> 的低音变体（-6% 音高，时长不变），让“3 种随机”名副其实。
- **合并重复文件**。旧包 20 多个受伤文件其实是同一个音频；现在只保留 1 个 <code>hurt1.ogg</code>，用 <code>pitch</code> 做轻微随机变化。
- **修复 pack.mcmeta**。同时写入旧版 <code>pack_format</code> 和新版 <code>supported_formats</code> / <code>min_format</code> / <code>max_format</code>，让不同世代客户端都能识别。
- **加入构建与校验脚本**。<code>python tools/build.py</code> 会检查事件表、音频引用、Ogg 头、图标尺寸并生成确定性 zip。

## 兼容性 / Compatibility

| Minecraft Java | 资源包格式 | 说明 |
| --- | ---: | --- |
| 1.7.10 – 1.8.9 | 1 | 可直接加载；若出现提示，确认即可 |
| 1.9 – 1.10.2 | 2 | 可能提示“较新版本资源包”，确认后加载 |
| 1.11 – 1.12.2 | 3 | 同上；1.12+ 开始有溺水/着火独立事件 |
| 1.13 – 1.14.4 | 4 | 同上；1.14+ 开始有甜浆果事件 |
| 1.15 – 1.16.1 | 5 | 同上 |
| 1.16.2 – 1.16.5 | 6 | 同上 |
| 1.17 – 1.17.1 | 7 | 同上；1.17+ 开始有冻伤事件 |
| 1.18 – 1.18.2 | 8 | 同上 |
| 1.19 – 1.19.2 | 9 | 同上 |
| 1.19.3 | 12 | 同上 |
| 1.19.4 | 13 | 同上 |
| 1.20 – 1.20.1 | 15 | 格式 15 完全匹配，无提示 |
| 1.20.2 | 18 | 使用 <code>supported_formats</code>，无提示 |
| 1.20.3 – 1.20.4 | 22 | 无提示 |
| 1.20.5 – 1.20.6 | 32 | 无提示 |
| 1.21 – 1.21.1 | 34 | 无提示 |
| 1.21.2 – 1.21.3 | 42 | 无提示 |
| 1.21.4 | 46 | 无提示 |
| 1.21.5 | 55 | 无提示 |
| 1.21.6 | 63 | 无提示 |
| 1.21.7 – 1.21.8 | 64 | 无提示 |
| 1.21.9 – 1.21.10 | 69 | 使用 <code>min_format</code> / <code>max_format</code>，无提示 |
| 1.21.11 | 75 | 无提示 |
| 26.1 – 26.1.2 | 84 | 无提示 |
| 26.2 | 88 | 无提示 |
| 26.3 | 97 | 无提示 |
| 26.4 快照 | 98 – 104 | 格式范围覆盖；以实际快照为准 |

> **关于 1.9 – 1.19.4 的提示**<br>
> 这些版本只认识单个 <code>pack_format</code>。为了同时满足 1.21.9+ / 26.3 的硬性要求（多版本包的 <code>pack_format</code> 不能低于 15），本包使用 <code>pack_format: 15</code>；1.9 – 1.19.4 会把它标成“较新版本”。这只是版本标签提示，不是功能不兼容；确认启用即可。1.7.10 / 1.8.9 通常直接加载；1.20 – 1.20.1 正好是 15；1.20.2+ 与 1.21.9+ 使用新字段，均不会提示。

> **未替换摔落伤害**：<code>entity.player.big_fall</code> / <code>small_fall</code> 仍使用原版落地声，以保留“摔到地上”的物理感。本包替换的是玩家受伤时的人声与死亡声。如果你希望摔落也播“oof”，可以在 <code>sounds.json</code> 里加这两个事件。

## 安装 / Install

1. 下载仓库里的 <code>dist/SteveHurtSoundRework-v1.0.0.zip</code>。
2. 放进 <code>.minecraft/resourcepacks/</code>。
3. 游戏内 **选项 → 资源包**，把包移到右侧启用。
4. 不需要 Fabric / Forge / NeoForge / Quilt。

## 技术说明 / Technical notes

### 为什么一个包能跨这么多版本

<code>sounds.json</code> 里同时写了各世代的玩家音效事件名：

- 1.7.10 – 1.8.9：<code>game.player.hurt</code>、<code>game.player.die</code>
- 1.9+：<code>entity.player.hurt</code>、<code>entity.player.death</code>
- 1.12+：<code>entity.player.hurt_drown</code>、<code>entity.player.hurt_on_fire</code>
- 1.14+：<code>entity.player.hurt_sweet_berry_bush</code>
- 1.17+：<code>entity.player.hurt_freeze</code>

旧客户端会忽略不认识的键，新客户端会忽略旧键，所以同一份 <code>sounds.json</code> 可以通用。每个事件都带 <code>"replace": true</code>，确保只播放本包的声音，而不是和原版随机混播。

<code>pack.mcmeta</code> 同时包含：

    {
      "pack": {
        "pack_format": 15,
        "supported_formats": [15, 999],
        "min_format": 15,
        "max_format": 999
      }
    }

- 1.7.10 – 1.8.9：不校验或只做提示，可直接加载。
- 1.9 – 1.19.4：读取 <code>pack_format</code>，会提示“较新版本”（因为值是 15）。
- 1.20 – 1.20.1：<code>pack_format</code> 正好是 15，无提示。
- 1.20.2 – 1.21.8：读取 <code>supported_formats</code>。
- 1.21.9+：读取 <code>min_format</code> / <code>max_format</code>。

### 为什么不再替换 damage/hit*.ogg

原版 <code>entity.player.hurt</code> 和 <code>entity.generic.hurt</code> 都指向 <code>damage/hit1~3.ogg</code>。直接替换文件会让僵尸、骷髅、牛、猪等所有生物一起变成史蒂夫的声音。现在改为：

- 不携带 <code>assets/minecraft/sounds/damage/hit*.ogg</code>；
- 在 <code>sounds.json</code> 中只覆盖 <code>entity.player.hurt</code> 等玩家事件；
- 原版 <code>entity.generic.hurt</code> 不受影响。

### 死亡音效 3 的说明

原仓库的 <code>death2.ogg</code> 与 <code>death3.ogg</code> 字节完全相同。为了保留“3 种随机死亡音”的设计，本版用 Rubber Band 把 <code>death2.ogg</code> 移调 -6% 生成 <code>death3.ogg</code>，时长保持 1.509 秒不变。若你更喜欢原样的重复，用 <code>death2.ogg</code> 覆盖 <code>death3.ogg</code> 即可。

## 构建 / Build

需要 Python 3.9+，无第三方依赖。

    python tools/build.py --check   # 只校验
    python tools/build.py           # 生成 dist/SteveHurtSoundRework-v1.0.0.zip

构建脚本会：

- 校验 <code>pack.mcmeta</code> 的三代格式字段；
- 校验 <code>sounds.json</code> 中每个事件、每个音频引用；
- 校验 Ogg Vorbis 文件头；
- 拒绝携带 <code>damage/hit*.ogg</code>（防止误改全体生物）；
- 拒绝未被引用的音频文件；
- 生成固定时间戳的确定性 zip 和 <code>SHA256SUMS.txt</code>。

版本号在 [VERSION](VERSION)，兼容矩阵在 [tools/version_matrix.json](tools/version_matrix.json)。

## 目录结构 / Layout

    pack/                         # 资源包源文件（zip 的根目录）
      pack.mcmeta
      pack.png
      assets/minecraft/sounds.json
      assets/minecraft/sounds/steve_hurt/*.ogg
    tools/build.py                # 校验 + 打包
    tools/version_matrix.json     # 版本 ↔ 格式 ↔ 事件矩阵
    docs/modrinth-description.md  # 可直接粘贴到 Modrinth 的描述
    docs/modrinth-upload.md       # 上传步骤与检查清单
    docs/pack-icon-prompt.md      # 让 ChatGPT 生成 pack.png 的提示词指南
    dist/                         # 构建产物：v1.0.0 zip + SHA256SUMS.txt 已提交


## 图标 / Icon

当前 <code>pack/pack.png</code> 仍是旧版 3D 渲染图。仓库里附了一张本地像素风草案：

- <code>docs/pack-icon-draft.png</code>（512×512）
- <code>docs/pack-icon-draft-128.png</code>（128×128）

它不是 ChatGPT 生成的，只是构图参考：Steve 方块头 + 左脸淤青 + 右侧三道声波。你可以直接用它，也可以按 [docs/pack-icon-prompt.md](docs/pack-icon-prompt.md) 让 ChatGPT 生成更好的版本，然后覆盖 <code>pack/pack.png</code> 并重新运行 <code>python tools/build.py</code>。

## 致谢与版权 / Credits

- **作者 / Author**：Xaeka（locyne）
- **受伤音效**：经典史蒂夫受伤音，版权归 Mojang Studios / Microsoft 所有。
- **死亡音效**：PUBG / 和平精英风格死亡音，版权归 Krafton / Tencent 及原权利人所有。
- **构建脚本、JSON 配置与文档**：MIT，见 [LICENSE](LICENSE)；该许可不覆盖 <code>.ogg</code> 音频与 <code>pack.png</code>。
- 本资源包是非官方粉丝作品，与 Mojang、Krafton、Tencent 无关联。

如果权利方希望下架某个音频，请通过仓库 Issue 联系。

## 更新日志 / Changelog

见 [CHANGELOG.md](CHANGELOG.md)。

---

## English summary

A universal Minecraft Java resource pack that replaces **player** hurt sounds with the classic Steve “oof” and player death sounds with three PUBG-style variants.

- Minecraft Java **1.7.10 – 26.3** (26.4 snapshot formats covered).
- One zip, no mods, works on vanilla clients.
- Only player events are overridden; other mobs keep their vanilla hurt sounds.
- Covers normal hurt, drowning, fire, freezing, sweet berry bush, and death.
- On 1.9 – 1.19.4 the pack list may show a harmless “made for a newer version” notice because those clients only understand <code>pack_format</code> and the pack uses 15. Confirm and enable; it works. 1.7.10/1.8.9 usually load directly; 1.20–1.20.1 match 15 exactly; 1.20.2+ and 1.21.9+ use the newer format fields and show no notice.
- Fall damage sounds are intentionally left vanilla.

Build with <code>python tools/build.py</code>; the output is <code>dist/SteveHurtSoundRework-v1.0.0.zip</code>.
