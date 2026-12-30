---
name: creator-style-motion
description: >-
  Portable, shareable director's color, typography, layout, and animation
  blueprint skill built from 32 top YouTube creator style systems (18 long-form
  + 14 short-form) paired with an interactive HTML Creator Style Library &
  3-Creator Mixer. Enforces a STRICT SINGLE-SYSTEM LOCK per video (1 engine:
  video-shotcraft OR Vintage Dossier PRO, 1 locked color palette, 1 locked font
  system, 1 locked visual archetype — either from 1 creator or composed cleanly
  across 3 creators via the library's Copy-for-AI-Agent prompt). Use whenever
  editing, theming, color-designing, or styling talking-head documentaries,
  explainers, business case studies, tech reviews, or vertical Shorts.
---

# Creator-Style Motion & Color Architecture

Never invent colors, typography, or animation layouts from a blank dark canvas —
and **NEVER combine multiple creators' conflicting palettes, fonts, or engines
mid-video**. Conflicting styles, fonts, and colors inside one video confuse the
viewer and break visual authority.

## Non-Negotiable Single-Video Lock Rule

Every video MUST lock **ONE cohesive visual identity** from frame 0 to the final
frame:

1. **ONE Visual Engine:** Choose **`video-shotcraft`** (pure modern motion
   graphics, kinetic type, charts, UI/Bento) **OR** **`Vintage Dossier PRO`**
   (tactile archival tabletop, cartography, paper cards, living illustrations).
   Do not switch engines randomly mid-video unless the user explicitly asks for
   a hybrid cut.
2. **ONE Color Palette (60-30-10):** Pick ONE creator's palette (and ONE
   dominant canvas polarity — dark OR light) and hold it end-to-end across every
   scene. Never jump from dark navy to bright white newsprint to sepia parchment
   unless that single chosen creator explicitly defines a controlled card accent.
3. **ONE Typography System:** Pick ONE creator's font system (`1` primary font
   family across UI/titles/body/numerals — max `2` only if that single chosen
   font system explicitly pairs a display + body font). Never mix 3–5 fonts or
   switch font families between beats.
4. **Optional 3-Creator Custom Recipe (Via the Interactive HTML Style Library):**
   Users can open the bundled **[Creator Style Library](./library/index.html)**
   to preview all 32 creators (6 live visual samples each in both engines),
   optionally mix **Color Palette (Creator A) + Fonts (Creator B) + Visual
   Archetypes (Creator C)** + **Engine (`video-shotcraft` OR `Vintage Dossier PRO`)**,
   and click **Copy Style for AI Agent**. When a user pastes a `CREATOR-STYLE-LOCK`
   block into chat, treat every locked field inside it as **strict, non-negotiable
   spec** across 100% of scenes!

---

## Quick Discovery & Interactive Library

- **Visual Library Webpage (Open in Any Browser):** [library/index.html](./library/index.html) — Browse all 32 creators, inspect 6 live animated visual samples per creator in `video-shotcraft` or `Vintage Dossier PRO`, mix Colors / Fonts / Visuals across up to 3 creators, and copy the exact AI Agent Style Lock block.
- **CLI Lookup (Optional):**
```powershell
python scripts/style_lookup.py list --format long
python scripts/style_lookup.py show dhruv-rathee
python scripts/style_lookup.py emit-ts dhruv-rathee --out ".\creatorTheme.ts"
```

---

## 5-Step Production Protocol

### Step 1 — Lock Engine + Single Style Spec (Before Coding)

1. **If the user pasted a `CREATOR-STYLE-LOCK` block from the HTML Style Library:**
   - Parse and honor `ENGINE`, `FORMAT`, `COLOR_CREATOR` (exact hex tokens + polarity), `FONT_CREATOR` (exact family/weights/caps/caption rules), and `VISUAL_CREATOR` (exact layout/motion/texture archetypes) verbatim across 100% of scenes.
2. **If no lock block was pasted yet:**
   - Ask the user to pick (or confirm) **1 Engine** (`video-shotcraft` OR `Vintage Dossier PRO`) and **1 Creator Style** (or direct them to open [library/index.html](./library/index.html) to pick 1 creator or mix Colors + Fonts + Visuals from 3 creators and paste the copied prompt!).
   - Consult [references/long-form-styles.md](./references/long-form-styles.md) (18 creators) or [references/short-form-styles.md](./references/short-form-styles.md) (14 creators) — **pick ONE primary palette + ONE font system + ONE visual language** and hold it uniformly from start to finish!

| Video Niche | Recommended Single Creator Lock | Default Engine Choice |
|---|---|---|
| **Indian Investigative / Policy (Hinglish/EN)** | **Dhruv Rathee** (`#0F172A` Navy + `#FFD700` Gold + `#E63946` Crimson · `Montserrat`) | `video-shotcraft` OR `Vintage Dossier PRO` |
| **Forensic / Statutory Court Audits** | **Nitish Rajput** (`#121316` Charcoal + `#EAE2D6` Parchment + `#FACC15` / `#D90429` · `Poppins`) | `Vintage Dossier PRO` |
| **Geopolitical Cartography / History** | **Johnny Harris** (`#1B263B` Ocean Navy + `#F4EFEA` Newsprint + `#FFE169` / `#D90429` · `Oswald` + `Georgia`) | `Vintage Dossier PRO` |
| **Data Journalism / Urbanism / Policy** | **Vox** (`#F2EFE9` Newsprint + `#FFF200` Canary + `#3B82F6` / `#E53935` · `Playfair Display` + `Inter`) | `video-shotcraft` |
| **Indian Business Strategy / Macro** | **Think School** (`#0B192C` Navy + `#FFB703` Gold + `#2EC4B6` Teal + `#E63946` · `Montserrat`) | `video-shotcraft` |
| **Dark Crime / Corporate Empire Bio** | **MagnatesMedia** (`#090A0F` Noir + `#D4AF37` Gold + `#C1121F` Blood Red · `Montserrat Black`) | `video-shotcraft` OR `Vintage Dossier PRO` |
| **Mystery / Cold Case Reconstruction** | **Lemmino** (`#0A0A0C` Void + `#D8DBE2` Silver + `#9E2A2B` Crimson · `Montserrat` wide-tracked) | `Vintage Dossier PRO` |
| **Tech Reviews / Gadgets / Shootouts** | **Mrwhosetheboss** (`#080A0F` Navy-Black + `#0066FF` / `#00F0FF` / `#FFE500` · `Montserrat`) | `video-shotcraft` |
| **Frontier Science / Physics / Math** | **Veritasium** / **Cleo Abram** / **3Blue1Brown** / **Kurzgesagt** | `video-shotcraft` |
| **Productivity / Essays / Minimalism** | **Ali Abdaal** (`#FDFBF7` Cream + `#FFE066`) or **Matt D'Avella** (`#F7F5F0` Alabaster + `#D97757`) | `video-shotcraft` |
| **Tactical Business Masterclass** | **Alex Hormozi** (`#111111` Matte Black + `#FFD700` + `#00E676` · `Montserrat Black`) | `video-shotcraft` |

### Step 2 — Lock the Color Architecture (Non-Negotiable Rules)

Read [references/color-mastery-guide.md](./references/color-mastery-guide.md) in full before styling any scene. Every edit MUST enforce these 6 big-creator color laws:

1. **Single-Video 60-30-10 Color Discipline:**
   - **60% World Canvas** — ONE locked chromatic base held across the entire video (never dead `#000000` or random palette switching mid-video).
   - **30% Structural Contrast Surface** — ONE locked elevated surface token with clear contrast step (`ΔL >= 10%`) from the 60% canvas.
   - **10% Dual-Channel Semantic Signal Accents:**
     - **Primary Accent** = verified facts, chapter structure, highlighted territories, hero metrics.
     - **Alert / Discrepancy Accent** = reserved **strictly** for anomalies, contradictions, redaction stamps, and negative variance.
2. **Consistent Polarity (Zero Confusing Mid-Video Flips):**
   - Keep every scene inside your ONE locked color system's polarity (Dark OR Light). Only use a bright paper/card surface *inside* a dark tabletop if the chosen engine is `Vintage Dossier PRO` (where physical documents rest on a consistent dark desk) — never randomly swap full-screen backgrounds between unrelated creator themes!
3. **Under-Ink Highlighter Law:**
   - Always render highlighter sweeps **underneath** dark ink (`zIndex` behind text or SVG rect drawn before text).
4. **High-Chroma Cartographic Pop (When Maps Appear):**
   - Drive map ocean, land, focus-territory highlight, and border accents strictly from your ONE locked color palette (no muddy desaturated grey-sepia).
5. **Zero Sci-Fi HUD Slop:**
   - Remove all `SYS //`, `// READ`, and fake telemetry counters unless the locked creator is explicitly a CAD/tech HUD style (`Mark Rober`, `Varun Mayya`, `Mrwhosetheboss`).
6. **Verified Readability & Contrast:**
   - Body and small metadata text `>= 4.5:1` WCAG on live rendered frames (target `>= 6.0:1` for mobile).

### Step 3 — Bridge Creator Tokens into Both Engines

Follow [references/engine-style-bridge.md](./references/engine-style-bridge.md) to translate your locked palette into code:
- **`video-shotcraft` (`ShotcraftScenes.tsx` / `Look.tsx`):** Replace default `LOOKS.graphite` with creator-specific `Look` presets (e.g., `dhruvNavy`, `voxNewsprint`, `nitishForensic`, `johnnyCartography`, `thinkStrategy`, `magnatesNoir`). Swap generic Arial/system sans for bundled `@fontsource` fonts (`Montserrat`, `Inter`, `Playfair Display`, `Oswald`, `Courier Prime`, `Libre Baskerville`).
- **`Vintage Dossier PRO` (`DossierScenes.tsx` / `variety.tsx`):** Never default blindly to dim `noirSteel` + muddy sepia. Pass explicit creator `sea`, `land`, `side`, `highlightFill`, and `borderColor` props into `ReliefChart` and custom geopolitical map components; brighten `PaperCard` surfaces (`#F4EFEA` / `#EAE2D6`) and reduce crushing `LightGrade`/`ThemeGrade` darkening; add under-ink `HighlighterBar` sweeps alongside wobbly `#D90429` `PenPath` circles and `Stamp`.

### Step 4 — Continuity, Typography, Pacing & Coded DSP Audio

- **Speech-first continuity:** Align camera + clean mic via FFT cross-correlation / `faster-whisper` word timestamps (`word_timestamps=True`, `condition_on_previous_text=False`), bridge seams with 30 ms equal-power crossfades, preserve intentional dramatic pauses per the creator's cadence (never strip pauses globally).
- **Caption policy follows the chosen creator strictly:**
  - *Zero continuous dialogue captions:* Dhruv Rathee (long-form), Johnny Harris, Vox, Lemmino, MagnatesMedia, Nerdwriter1, Veritasium, Cleo Abram, Kurzgesagt, 3Blue1Brown, Ali Abdaal, Matt D'Avella, Iman Gadzhi, Gawx Art.
  - *Selective hook bursts / structured lower-third pills:* Nitish Rajput, Think School, Alex Hormozi (hook only), Mrwhosetheboss (1–3 word impact pops), and Short-form styles (inside 9:16 Shorts UI safe zone).
- **Scroll rule:** Any live news article, gazette, or portal scroll MUST move starting on frame 0 (`t = 0.0s`, `hold_lead_s = 0.0`) with zero initial static freeze.
- **PiP eye-line rule:** When presenter A-roll moves to corner PiP over >30 s graphics, orient gaze inward toward the canvas and always restore unflipped `+100%` orientation on fullscreen return.
- **Strict Coded-SFX & Gain-Staging Rule:**
  - Generate ALL newly synthesized SFX in **100% pure Python DSP** (`make_sfx_coded_pro.py` + pitch/timbre/pan micro-variants; zero ElevenLabs or AI audio generators).
  - Normalize isolated dialogue FIRST to `-14.0 LUFS` (and keep pre-AAC master true-peak ceiling at `-2.0 dBTP` so AAC-192k share encodes stay `<= -1.5 dBTP`).
  - Maintain `1–4 kHz` speech-band ratio `p10 >= +11 dB` / `min >= +6 dB` (carve `-4 dB @ 2.2 kHz` + smooth speech-gated micro-duck on SFX stem); zero consecutive identical SFX hits.

### Step 5 — Gate 1 Deterministic QC + Independent Editorial Critic

Before shipping any creator-styled edit:
1. Render diagnostic **still frames across every beat** (`npx remotion still`) and visually inspect them with `read_file` to verify color balance, light-vs-dark alternation, under-ink highlighters, map pop, and zero overlaps BEFORE running the full render.
2. Render sequentially with a **single Remotion compositor** (`--concurrency=6`, chunked + `ffprobe` verified).
3. Run deterministic **Gate 1 QC** (BT.709 `1-1-1`, `-14.0 ± 0.5 LUFS`, `<= -1.5 dBTP` on both master & share, `1–4 kHz` SBR, seam acoustic RMS, EBU R95 90% title-safe overlay with explicit cyan/yellow legend, live WCAG contrast measurements).
4. Run an **independent clean-context `editorial-critic`** subagent (passing only brief, beat map, rendered contact sheet, safe-zone overlay, and QC report) and resolve all `FIX_REQUIRED` findings before delivery.

---

## Reference Library Index

- [Color Mastery Guide](./references/color-mastery-guide.md) — Big-creator color science, 60-30-10 rules, light-vs-dark rhythm, map color contrast, under-ink highlights, WCAG pairs.
- [All 18 Long-Form Creator Styles](./references/long-form-styles.md) — Exact hex palettes, fonts, captions, pacing, archetypes, and Shotcraft/Dossier mappings.
- [All 14 Short-Form Creator Styles](./references/short-form-styles.md) — Exact 9:16 palettes, Shorts safe zones, captions, and archetypes.
- [Engine Style Bridge (Shotcraft & Vintage Dossier PRO)](./references/engine-style-bridge.md) — Code patterns to theme both Remotion engines cleanly.
- [Machine-Readable 32-Creator Catalog](./resources/styles_catalog.json) & [Style Lookup CLI](./scripts/style_lookup.py).
