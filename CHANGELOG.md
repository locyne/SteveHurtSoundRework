# Changelog

## v1.0.0 — 2026-11-28

### Added

- Universal single-zip resource pack for Minecraft Java 1.7.10 – 26.3, with 26.4 snapshot pack formats covered.
- <code>sounds.json</code> aliases for every player hurt/death event generation:
  - <code>game.player.hurt</code>, <code>game.player.die</code> (1.7.10 – 1.8.9)
  - <code>entity.player.hurt</code>, <code>entity.player.death</code> (1.9+)
  - <code>entity.player.hurt_drown</code>, <code>entity.player.hurt_on_fire</code> (1.12+)
  - <code>entity.player.hurt_sweet_berry_bush</code> (1.14+)
  - <code>entity.player.hurt_freeze</code> (1.17+)
- Modrinth-ready description with inline HTML5 audio players (<code>docs/modrinth-description.md</code>).
- Upload checklist and icon prompt guide (<code>docs/modrinth-upload.md</code>, <code>docs/pack-icon-prompt.md</code>).
- Deterministic build/validation script (<code>tools/build.py</code>) and version matrix (<code>tools/version_matrix.json</code>).
- GitHub Actions workflow for validation and artifact builds.

### Changed

- Repository layout: pack sources now live under <code>pack/</code>, build output under <code>dist/</code>.
- Player hurt sounds are now overridden through <code>sounds.json</code> instead of replacing <code>damage/hit*.ogg</code>.
- Duplicated hurt files consolidated into one <code>hurt1.ogg</code> with subtle pitch variation.
- <code>death3.ogg</code> is now a -6% pitch variant of <code>death2.ogg</code>; the original two files were byte-identical.
- <code>pack.mcmeta</code> now carries both the legacy <code>pack_format</code> and the modern <code>supported_formats</code> / <code>min_format</code> / <code>max_format</code> fields: <code>pack_format 15</code>, <code>supported_formats [15, 999]</code>, <code>min_format/max_format 15/999</code>. 1.21.9+/26.3 rejects multi-version packs with <code>pack_format</code> below 15; 1.7.10/1.8.9 ignore the field; 1.9–1.19.4 may show a one-time newer-version confirmation.

### Fixed

- Minecraft 1.16.5+ rejecting the pack because <code>pack_format</code> was 75 while newer format fields were not understood. The pack now loads on 1.9–1.19.4 (one-time newer-version confirmation) and on 1.20.2+/1.21.9+/26.3 without a notice.
- 1.21.9+/26.3 rejecting a multi-version <code>pack.mcmeta</code> whose <code>pack_format</code> was below 15; the metadata now uses 15 and matching ranges.
- All mobs (not just the player) losing their vanilla hurt sounds when <code>damage/hit*.ogg</code> was replaced.
- Unused and duplicate audio files bloating the archive.

### Removed

- <code>assets/minecraft/sounds/damage/hit1~3.ogg</code> (shared by every mob).
- The 20+ duplicate <code>drown</code>, <code>fire</code>, <code>freeze</code>, and <code>berrybush</code> files.
- The old <code>build/</code> output and ad-hoc README links to the outdated <code>Xaeka/SteveHurtSoundRemix</code> repository.
