# AEGIS Flight Data & Reference CLI (`v0.36.0`)

Verified structured datasets and a zero-dependency Python CLI covering **AEGIS** (the open-source Three.js / WebGL 2 powered-armor 3D flight sandbox by **Mnilax**, compiled as an `18.86 MiB` single-file browser build).

- **Play online (zero download)**: [AEGIS Iron Man Game Flight Deck](https://aegisgame.fun)
- **3D Hangar & Suit Stats**: [All 27 Unlocked Suits Guide](https://aegisgame.fun/suits)
- **90-Second Daily Challenge**: [AEGIS Daily Flight Sortie](https://aegisgame.fun/daily)
- **Source-Audited Flight Manual**: [How to Play & Controls Guide](https://aegisgame.fun/how-to-play)
- **Mobile Touch & PWA Setup**: [Play AEGIS on Android & iPhone](https://aegisgame.fun/mobile)
- **APK & Offline HTML Verification**: [AEGIS Download & APK Facts](https://aegisgame.fun/download)
- **Genre Comparison**: [Best Free Browser Games Like AEGIS](https://aegisgame.fun/games-like-aegis)

## What Is Included

- `data/suits.json` — Verified performance specs (top boost `km/h`, unboosted cruise `km/h`, demolition multiplier, and boost duration) for standout armors from the 27-suit hangar (`#1 Titan`, `#21 Comet` at `626 km/h`, `#19 Kestrel` at `176 km/h` cruise, `#13 Atlas` at `1.55x` damage, `#15 Fathom` at `12.3 s` boost, `#17 Citadel`, `#26 Seraph`, `#27 Barrage`).
- `data/controls-and-sorties.json` — Audited spatial/timing thresholds (`176 m` AEGIS Tower deck, `73 m` launch spire, `140 km/h` Air Brake threshold, `559 m` flight ceiling, `400 m` Meridian sky carrier, `535 m` Invasion Rift), official tricks (`Vertical loop`, `Barrel roll`, `Corkscrew`, `Flux Tether`), mobile browser presets, and 90-second Daily Flight Sortie objectives.
- `bin/aegis_lookup.py` — Standard-library Python 3 lookup CLI with JSON output.

## Quick Usage

```bash
# Query fastest suit stats
python3 bin/aegis_lookup.py --suit Comet

# Inspect a 90s Daily Flight Sortie preset
python3 bin/aegis_lookup.py --sortie SORTIE-01

# Print verified Android/iOS WebGL 2 presets
python3 bin/aegis_lookup.py --mobile
```

## License & Attribution

- Game data, mechanics, and terminology belong to **AEGIS by Mnilax** (`Mnilax/aegis`), licensed under **AEGIS Attribution License 1.0**.
- Independent fan/reference dataset; **not affiliated with Marvel, Disney, or EA**.
- Lookup CLI (`bin/aegis_lookup.py`) is provided under the MIT License.
