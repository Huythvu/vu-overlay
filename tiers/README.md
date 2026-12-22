# Vu Overlay Abyss data

The game version labels the target patch. Tiers are inferred per base profile by ranking distinct required levels within a modifier family, pool and affix side. They have not been verified against every in-game reveal.

Revision 1 uses [PoENavi v5.6.0](https://github.com/buri34/poenavi/tree/v5.6.0) and [Path of Building Community PoE2 v0.27.0](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/tree/v0.27.0). See both MIT licenses here. All 1,722 tier mappings agreed with the PoENavi snapshot. Two sword modifiers changed from increased to reduced movement speed penalty while Readied. The English overlay excludes 13 records with missing or overridden ranges.

## Rebuild or check a patch

Use Python 3.11+ with a clean Path of Building PoE2 checkout at the intended commit. From this directory run

```sh
git clone --branch v0.27.0 --depth 1 https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2.git pob
curl -fsSL https://raw.githubusercontent.com/buri34/poenavi/v5.6.0/data/poetore/poe2/stat_index.json -o pob/stats.json
python generate.py pob fe64d19f40608af7595d4a737441c7651aa33e2f 1 candidate.json 1.0 v1.json
cmp candidate.json v1.json
```

For later patches change the tag, expected commit, data revision, game version and baseline file. Inspect the printed changes and pob/derived.json diagnostics, including new or skipped stats. Check affected rolls in game. Publish the reviewed vN.json with a matching latest.json containing the revision, game, PoB version and SHA-256. Keep past revisions available. The app fetches only data files and keeps the previous database if validation fails.
