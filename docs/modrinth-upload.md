# Modrinth 发布步骤

项目已经建好：

- 项目页：https://modrinth.com/project/steve-hurt-sound-rework
- 当前状态：Unlisted，未创建版本
- 目标：补描述、图标、许可证、版本，然后公开

## 1. 项目信息

| 字段 | 内容 |
| --- | --- |
| Name | Steve Hurt Sound Rework 史蒂夫受伤音效重置 |
| Summary | 经典史蒂夫受伤音 + 3 个 PUBG 风格死亡音。单包支持 Java 1.7.10–26.3，只改玩家，无模组依赖。 |
| Project type | Resource Pack |
| Environment | Client |
| Categories | Audio、Utility |
| License | All Rights Reserved（音频是第三方素材，不要选 MIT 覆盖音频） |
| Links | GitHub、Issues |

Summary 直接粘贴上面那一行，不用写长段。

## 2. 描述

把 [modrinth-description.md](modrinth-description.md) 全文粘贴到描述框，保存。

里面已经包含 4 个可以当场播放的音频播放器，引用的是 master 分支的 raw 文件。不要改成第三方图床，Modrinth 只放行 raw.githubusercontent.com、github.com、cdn.modrinth.com、*.github.io 等域名。

## 3. 图标

上传 [pack-icon-512.png](pack-icon-512.png)。

这是 128×128 源图的 4 倍最近邻放大，保持像素边缘，不会糊。游戏内用的还是 pack/pack.png（128×128）。

## 4. 创建版本

点“版本”→“Create version”，填：

| 字段 | 内容 |
| --- | --- |
| Name | v1.0.0 |
| Version number | 1.0.0 |
| Release channel | Release |
| Loaders | Minecraft |
| Game versions | 1.7.10 – 26.3 全选（26.4 快照可选） |
| File | dist/SteveHurtSoundRework-v1.0.0.zip |
| Dependencies | 无 |
| Changelog | 粘贴 [modrinth-changelog.md](modrinth-changelog.md) |

Game versions 至少覆盖：

1.7.10, 1.8.9, 1.9, 1.10.2, 1.11.2, 1.12.2,
1.13.2, 1.14.4, 1.15.2, 1.16.1, 1.16.5, 1.17.1,
1.18.2, 1.19.2, 1.19.3, 1.19.4, 1.20.1, 1.20.2,
1.20.4, 1.20.6, 1.21.1, 1.21.3, 1.21.4, 1.21.5,
1.21.6, 1.21.8, 1.21.9, 1.21.10, 1.21.11,
26.1, 26.1.1, 26.1.2, 26.2, 26.3

Modrinth 的版本选择器允许全选，不用一个个点。26.4 快照如果列表里有，也可以勾上。

## 5. 发布

1. 确认描述、图标、版本都保存。
2. 把 Visibility 从 Unlisted 改成 Public，或按页面的审核流程提交。
3. 等审核通过后，打开项目页检查：
   - 4 个播放器能直接播放，不需要下载。
   - 项目图标是新像素图。
   - 版本号、游戏版本、下载按钮正常。
4. 下载一次 zip，确认根目录是 pack.mcmeta、pack.png、assets/，没有多套一层文件夹。
5. 进游戏抽测 1.7.10、1.16.5、1.20.1、26.3。

## 6. 如果播放器不显示

- 检查 audio 的 src 是否还是 raw.githubusercontent.com；如果被改写成 wsrv.nl，说明域名不在白名单。
- 检查 URL 是否 200，Content-Type 是否 audio/ogg。
- 如果 raw.githubusercontent.com 在某些地区不可用，备用方案是 GitHub Pages（*.github.io 在白名单里）。
- 不要用 autoplay，浏览器会拦截。
