<p align="center">
  <img src="docs/pack-icon-512.png" width="140" alt="Steve Hurt Sound Rework">
</p>

# Steve Hurt Sound Rework

把史蒂夫的受伤声换回经典“oof”，死亡声换成 3 个 PUBG / 和平精英风格的随机音效。<br>
一个包，Java 1.7.10–26.3，不需要模组。

Modrinth：https://modrinth.com/project/steve-hurt-sound-rework

## 试听

GitHub 的 README 不能内嵌音频，点下面的链接试听。Modrinth 项目页会直接显示播放器。

- [普通受击](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/master/pack/assets/minecraft/sounds/steve_hurt/hurt1.ogg)
- [死亡 1](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/master/pack/assets/minecraft/sounds/steve_hurt/death1.ogg)
- [死亡 2](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/master/pack/assets/minecraft/sounds/steve_hurt/death2.ogg)
- [死亡 3](https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/master/pack/assets/minecraft/sounds/steve_hurt/death3.ogg)

死亡 3 是死亡 2 的低音变体（-6% 音高），让 3 个随机音听起来更有区别。

## 特点

- **只改玩家**：僵尸、骷髅、牛、猪等生物仍用原版受击音。
- **覆盖完整**：普通受击、溺水、着火、冻伤、甜浆果丛、死亡。
- **一个包通吃**：1.7.10 到 26.3，不用按版本换文件。
- **无模组依赖**：原版客户端直接能用。
- **摔落伤害保留原版落地声**，不会把“摔到地上”也变成 oof。
- **新图标**：像素风 Steve + 淤青 + 声波。

## 兼容性

| Minecraft Java | 说明 |
| --- | --- |
| 1.7.10 – 1.8.9 | 直接加载（1.8.9 可能确认一次） |
| 1.9 – 1.19.4 | 首次启用会提示“较新版本”，确认即可 |
| 1.20 – 1.20.1 | 完全匹配 |
| 1.20.2 – 26.3 | 无提示 |
| 26.4 快照 | 格式范围已覆盖 |

1.9–1.19.4 的提示只是旧客户端读不懂新格式字段，不是功能不兼容。点一下确认就能正常用。如果你希望这些版本也不弹提示，需要按格式段拆成多个包；单包做不到两边都零提示。

## 安装

1. 下载 [dist/SteveHurtSoundRework-v1.0.0.zip](dist/SteveHurtSoundRework-v1.0.0.zip)。
2. 放进 .minecraft/resourcepacks/。
3. 游戏里：选项 → 资源包 → 启用。

## 构建

需要 Python 3.9+。

    python tools/build.py --check
    python tools/build.py

版本号在 [VERSION](VERSION)，兼容矩阵在 [tools/version_matrix.json](tools/version_matrix.json)。

## 说明

- 实现上只覆盖玩家的 sound event，没有替换 damage/hit*.ogg；所以其他生物不会被误伤。
- 兼容字段同时写了旧版 pack_format 和 1.20.2+ / 1.21.9+ 的 supported_formats / min_format。
- 死亡音来自 PUBG / 和平精英，版权归 Krafton / Tencent 及原权利人。
- 资源包配置、构建脚本与文档由 locyne 维护。
- 问题反馈：[GitHub Issues](https://github.com/locyne/SteveHurtSoundRework/issues)。

## English

Classic Steve hurt sounds + three PUBG-style death sounds. One pack for Minecraft Java 1.7.10–26.3, no mods.

- Player-only: other mobs keep their vanilla hurt sounds.
- Covers normal hurt, drowning, fire, freezing, sweet berry bush, and death.
- On 1.9–1.19.4 the pack list may ask to confirm a newer-version pack once; that's only a label, not a functional issue.
- Fall damage sounds are intentionally left vanilla.

Source and build script: https://github.com/locyne/SteveHurtSoundRework
