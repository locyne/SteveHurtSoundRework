<p align="center">
  <img src="https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/pack.png" width="180" alt="Steve Hurt Sound Rework icon">
</p>

<h1 align="center">Steve Hurt Sound Rework</h1>

<p align="center">
  经典史蒂夫受伤音 + PUBG / 和平精英风格死亡音<br>
  一个包，Minecraft Java 1.7.10 – 26.3，无模组依赖。
</p>

## 直接试听 / Listen here

不用下载，点播放器就能听。音频来自本仓库的原始文件，Modrinth 会直接内嵌播放。

**普通受击 / Normal hurt**

<audio controls preload="metadata" src="https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/hurt1.ogg"></audio>

**死亡 1 / Death 1**

<audio controls preload="metadata" src="https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death1.ogg"></audio>

**死亡 2 / Death 2**

<audio controls preload="metadata" src="https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death2.ogg"></audio>

**死亡 3 / Death 3**

<audio controls preload="metadata" src="https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death3.ogg"></audio>

> 死亡 3 是死亡 2 的低音变体（-6% 音高，时长不变）。原包里 death2 与 death3 字节完全相同，这样做是为了让“3 种随机死亡音”真的听起来有 3 种。

## 它做什么

- 把**玩家**的普通受击音换成经典史蒂夫“oof”。
- 把**玩家**的死亡音换成 3 个 PUBG / 和平精英风格随机死亡音。
- 覆盖溺水、着火、冻伤、甜浆果丛刺伤等特殊受伤语音。
- **只改玩家**：僵尸、骷髅、牛、猪等生物保留原版受击音。
- 纯资源包，不需要 Fabric / Forge / NeoForge / Quilt。

## 兼容性

| Minecraft Java | 状态 |
| --- | --- |
| 1.7.10 – 1.8.9 | 支持；通常直接加载 |
| 1.9 – 1.19.4 | 支持；首次启用可能提示“较新版本资源包”，确认即可 |
| 1.20 – 1.20.1 | 支持，格式 15 完全匹配 |
| 1.20.2 – 1.21.8 | 支持，无提示 |
| 1.21.9 – 1.21.11 | 支持，无提示 |
| 26.1 – 26.3 | 支持，无提示 |
| 26.4 快照 | 格式范围已覆盖，以实际快照为准 |

> **1.9 – 1.19.4 的提示不是功能不兼容。**<br>
> 这些客户端只认识单个 pack_format。为了同时满足 1.21.9+ / 26.3 的硬性要求（多版本包的 pack_format 不能低于 15），本包使用 pack_format 15；1.9 – 1.19.4 会把它标成“较新版本”。确认启用后一切正常。1.7.10 / 1.8.9 通常直接加载；1.20 – 1.20.1 正好是 15；1.20.2+ 与 1.21.9+ 使用新的格式字段，不会提示。

## 安装

1. 下载本页的 zip。
2. 放进 .minecraft/resourcepacks/。
3. 游戏内：选项 → 资源包 → 把包移到右侧。
4. 完成。

## 技术说明

**为什么一个包能跨版本？**  
sounds.json 同时包含各代事件名：1.7.10 – 1.8.9 用 game.player.hurt / game.player.die，1.9+ 用 entity.player.hurt / entity.player.death，1.12+ 增加溺水与着火，1.14+ 增加甜浆果，1.17+ 增加冻伤。旧客户端会忽略不认识的键，新客户端会忽略旧键。

**为什么不再替换 damage/hit*.ogg？**  
原版把所有生物的受击音都指向 damage/hit1~3.ogg。直接替换文件会让全部生物一起变成史蒂夫的声音。本版改为在 sounds.json 里只覆盖玩家事件，其他生物不受影响。

**摔落伤害**  
entity.player.big_fall / small_fall 保留原版落地声，以保留物理感；本包替换的是受伤人声与死亡声。

## 制作与校验

- 源文件、构建脚本、版本矩阵都在 GitHub 仓库。
- python tools/build.py --check 会校验事件表、音频引用、Ogg 头、图标尺寸与 pack.mcmeta 的三代格式字段。
- 构建产物带 SHA256SUMS.txt。

## 致谢

- 作者：Xaeka（locyne）
- 受伤音：经典史蒂夫受伤音，版权归 Mojang Studios / Microsoft。
- 死亡音：PUBG / 和平精英风格死亡音，版权归 Krafton / Tencent 及原权利人。
- 构建脚本、JSON 配置与文档：MIT；音频不在 MIT 范围内。

本资源包是非官方粉丝作品，与 Mojang、Krafton、Tencent 无关联。若权利方希望下架音频，请通过 GitHub Issue 联系。

## Links

- GitHub: https://github.com/locyne/SteveHurtSoundRework
- 问题反馈: https://github.com/locyne/SteveHurtSoundRework/issues
- 更新日志: https://github.com/locyne/SteveHurtSoundRework/blob/master/CHANGELOG.md

---

## English

A universal Minecraft Java resource pack that replaces **player** hurt sounds with the classic Steve “oof” and player death sounds with three PUBG-style variants.

- Minecraft Java 1.7.10 – 26.3 (26.4 snapshot formats covered).
- One zip, no mods.
- Only player events are overridden; other mobs keep their vanilla hurt sounds.
- Covers normal hurt, drowning, fire, freezing, sweet berry bush, and death.
- On 1.9 – 1.19.4 the pack list may show a harmless “made for a newer version” notice. Confirm and enable; it works. 1.7.10/1.8.9 usually load directly; 1.20–1.20.1 match 15 exactly; 1.20.2+ and 1.21.9+ show no notice.
- Fall damage sounds are intentionally left vanilla.

Audio previews are the players above. The full source, build script, and version matrix are on GitHub.
