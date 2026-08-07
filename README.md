# EtherFantasy — Patterns

Open pattern kit for EtherFantasy: the **17 element/type symbols** (cleanly cut
out) and the **royal hexagon wallpaper** (the TCG card-back pattern) rendered at
three zoom levels.

![zoom comparison](_hex_zoom_compare.png)

## Contents

### `type-icons/`
The 17 EF element symbols, extracted as their own transparent assets — the reusable
primitive for building any EF pattern. Tint the white version to any colour.
- `symbol-white/` (128px), `symbol-white-512/` (512px, smoothed) — white on transparent
- `symbol-black/` — dark on transparent
- `disc-color/` — original colour disc badges (source of truth)
- `extract.py` — regenerates all of the above (pure-white lift + gap-fill + edge-smooth; Rock @232)

Types: Combat · Dragon · Earth · Fire · Flyer · Ice · Insect · Iron · Leaf ·
Lightning · Mystic · Neutral · Phantom · Rock · Telepath · Toxin · Water

### `hex-wallpaper/`
The royal hex grid with element symbols in every cell — the TCG card back — at 3 zooms:

| Zoom | Folder | Hex size | For |
|---|---|---|---|
| 1 | `card/`       | large (R95) | TCG card back / portrait |
| 2 | `wallpaper/`  | medium (R70)| phone & desktop wallpaper |
| 3 | `website-bg/` | small (R46) | subtle background behind web content |

Sizes included: card 1050×1432 + phone 1440×3120; wallpaper desktop 2560×1440 +
phone 1170×2532; website-bg 1920×1080 + 2560×1440.

- `generate_hex.py` — regenerates every wallpaper from `type-icons/`. Tweak `JOBS`
  for new zooms/resolutions.

## License
See `LICENSE`. © Mons Studio / EtherFantasy.
