# Creator Style Library & Open Video Editing Skill Pack

**Live Interactive Style Library:** [https://singhaniket-hue.github.io/creator-style-library/](https://singhaniket-hue.github.io/creator-style-library/)

An open, shareable video style system & interactive studio webpage built for **`video-shotcraft`** (pure motion graphics) and **`Vintage Dossier PRO`** (tactile archival cartography & documents), paired with **32 top YouTube creator color, font, and visual systems** (18 Long-Form `16:9` + 14 Short-Form `9:16`) and **evidence-backed editing ground rules**.

## Core Principle: Strict Single-Video System Lock

Conflicting fonts, palettes, and visual languages inside a single video confuse viewers. Every video locks **ONE cohesive visual system** from frame 0 to the end:
- **1 Visual Engine:** `video-shotcraft` **OR** `Vintage Dossier PRO`
- **1 Color Palette (60-30-10):** 1 dominant canvas polarity + 1 surface + 1 primary accent + 1 alert accent
- **1 Typography System:** 1 font family per frame (max 2 only when display + body are explicitly paired)
- **Optional 3-Creator Custom Mix:** Pick **Colors (Creator A) + Fonts (Creator B) + Visuals (Creator C)** inside the interactive HTML Mixer, then lock **that single unified recipe** across 100% of scenes.

## What's Included

| Path | Description |
|---|---|
| `index.html` | Self-contained interactive **Creator Style Library & 3-Creator Mixer** webpage (32 creators × 6 live visual samples × 2 engines = **384 live visual previews**, `/` search, bookmarks, PNG export, Engine Comparison modal, one-click Copy for AI Agent / JSON / Remotion TS) |
| `catalog_public.json` | 100% portable, zero-private-path JSON database of all 32 creator styles |
| `skill-pack/skills/creator-style-motion/` | Portable `creator-style-motion` AI agent skill (includes `SKILL.md`, `references/`, `library/index.html`, `resources/catalog_public.json`, `scripts/style_lookup.py`) |
| `skill-pack/skills/editing-ground-rules/` | Portable `editing-ground-rules` AI agent skill (Core Editing Craft 55 rules, standalone Sound Design & Music 42 rules, Visual DO/DON'T Playbook + 8 annotated contact sheets + 74 verified screenshots) |
| `build_site.py` | Zero-dependency Python builder that regenerates `index.html` from `catalog_public.json` |
| `INSTALL.md` | 60-second setup guide for Antigravity, Claude Code, Cursor, Codex, and self-hosting |

## Quick Start

1. **Open the live library** at [https://singhaniket-hue.github.io/creator-style-library/](https://singhaniket-hue.github.io/creator-style-library/) (or open `index.html` locally in Chrome/Edge/Safari).
2. Browse all **32 creator styles** (click any creator to inspect all **6 live visual samples** in `video-shotcraft` or `Vintage Dossier PRO`) **OR** open **3-Creator Mixer** to mix Colors + Fonts + Visuals across 3 different creators.
3. Click **Copy Style for AI Agent** and paste the `CREATOR-STYLE-LOCK` block straight into any AI agent with the skills from `skill-pack/skills/` installed (see [`INSTALL.md`](INSTALL.md)).
