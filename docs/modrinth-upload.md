# Modrinth 上传清单

本文按 2026-11 的 Modrinth 资源包上传流程编写。界面可能微调，字段含义不变。

## 1. 先确认仓库状态

- GitHub 仓库：https://github.com/locyne/SteveHurtSoundRework
- 默认分支：master
- 开发分支：dev
- 版本 tag：v1.0.0
- 构建产物：dist/SteveHurtSoundRework-v1.0.0.zip

Modrinth 描述页的音频播放器直接引用：

    https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/hurt1.ogg
    https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death1.ogg
    https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death2.ogg
    https://raw.githubusercontent.com/locyne/SteveHurtSoundRework/v1.0.0/pack/assets/minecraft/sounds/steve_hurt/death3.ogg

所以必须先 push master 并创建/移动 v1.0.0 tag，否则播放器会 404。

## 2. 创建项目

| 字段 | 建议值 |
| --- | --- |
| Project type | Resource Pack |
| Name | Steve Hurt Sound Rework |
| Slug | steve-hurt-sound-rework |
| Summary | Classic Steve hurt sounds + 3 PUBG-style death sounds. One universal pack for Minecraft Java 1.7.10–26.3. |
| Environment | Client |
| Categories | Audio, Utility（可选：Vanilla-like） |
| License | All Rights Reserved（音频为第三方素材；不要选 MIT 覆盖音频） |
| Links | GitHub、Issues |
| Icon | pack/pack.png（建议换成新的像素风图标，见 pack-icon-prompt.md） |
| Gallery | pack.png + 1–3 张游戏内截图（可选） |

描述正文：直接粘贴 docs/modrinth-description.md 的全部内容。

## 3. 创建版本 v1.0.0

| 字段 | 建议值 |
| --- | --- |
| Name | v1.0.0 |
| Version number | 1.0.0 |
| Release channel | Release |
| Loaders | Minecraft |
| Game versions | 见下方完整列表 |
| File | dist/SteveHurtSoundRework-v1.0.0.zip |
| Dependencies | 无 |
| Changelog | 粘贴 CHANGELOG.md 的 v1.0.0 段落 |

### Game versions（全选）

1.7.10, 1.8, 1.8.1, 1.8.2, 1.8.3, 1.8.4, 1.8.5, 1.8.6, 1.8.7, 1.8.8, 1.8.9,
1.9, 1.9.1, 1.9.2, 1.9.3, 1.9.4, 1.10, 1.10.1, 1.10.2,
1.11, 1.11.1, 1.11.2, 1.12, 1.12.1, 1.12.2,
1.13, 1.13.1, 1.13.2, 1.14, 1.14.1, 1.14.2, 1.14.3, 1.14.4,
1.15, 1.15.1, 1.15.2, 1.16, 1.16.1, 1.16.2, 1.16.3, 1.16.4, 1.16.5,
1.17, 1.17.1, 1.18, 1.18.1, 1.18.2,
1.19, 1.19.1, 1.19.2, 1.19.3, 1.19.4,
1.20, 1.20.1, 1.20.2, 1.20.3, 1.20.4, 1.20.5, 1.20.6,
1.21, 1.21.1, 1.21.2, 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.7, 1.21.8, 1.21.9, 1.21.10, 1.21.11,
26.1, 26.1.1, 26.1.2, 26.2, 26.3

如果 Modrinth 已列出 26.4 快照，可额外勾选 26.4 Snapshot 1–10；资源包的格式范围覆盖到 104，但快照行为仍以实际测试为准。

## 4. 上传后检查

1. 打开项目页，确认描述里的 4 个播放器都能直接播放，不需要点进版本或下载。
2. 如果播放器消失：检查是否被 Modrinth 的 HTML 清洗器改写。可用浏览器开发者工具看 audio 的 src 是否仍是 raw.githubusercontent.com。
3. 如果播放器显示但无法播放：检查 raw URL 是否 200，Content-Type 是否为 audio/ogg，tag 是否存在。
4. 下载 zip，确认根目录只有 pack.mcmeta、pack.png、assets/，没有多套一层文件夹。
5. 在 1.7.10、1.12.2、1.16.5、1.20.1、1.21.8、26.3 各进一次游戏，确认资源包能启用、玩家受伤/死亡音正确、其他生物音效未被改。
6. 检查 Modrinth 的“兼容版本”是否覆盖完整；如果只勾了部分版本，用户会以为不兼容。

## 5. 音频播放器为什么能直接播

Modrinth 的描述使用 GitHub Flavored Markdown + HTML 清洗器：

- 默认 XSS 白名单包含 audio 标签，允许 controls、preload、src 等属性。
- 图片/音频/视频的 src 只允许特定域名，其中包括 raw.githubusercontent.com、github.com、cdn.modrinth.com、*.github.io。
- 其他域名会被改写成 wsrv.nl 图片代理，音频会失效。

因此本仓库把音频放在 raw.githubusercontent.com，并在描述里使用绝对 URL。不要把音频放到任意的第三方图床或未列出的 CDN。

## 6. 备选方案

如果 raw.githubusercontent.com 在某些地区被墙，或 Content-Disposition 导致个别浏览器只下载不播放：

- 启用 GitHub Pages，把音频放到 docs/preview/，用 https://locyne.github.io/SteveHurtSoundRework/...（*.github.io 在白名单里）。
- 或把音频作为额外版本文件上传到 Modrinth CDN，用 cdn.modrinth.com 的 URL；缺点是版本文件列表会多出音频文件。

当前方案在 Chrome/Edge 已用 headless 浏览器验证 canplaythrough 成功。
