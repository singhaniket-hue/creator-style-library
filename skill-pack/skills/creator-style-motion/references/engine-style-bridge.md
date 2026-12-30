# Engine Style Bridge: Applying Creator Colors to `video-shotcraft` & `Vintage Dossier PRO`

This guide maps any creator's palette and visual grammar directly onto the two
Remotion code engines so you never fall back to dull grey `LOOKS.graphite` or
dark-crushed `THEMES.noirSteel`.

---

## 1. Typography Bundling (Zero System-Font Fallback)

Install `@fontsource` fonts locally inside your Remotion project root (e.g., `./engine` or `./VintageDossier-PRO-Pack/00-setup/engine`) and import them once in your video's theme file:

```tsx
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/montserrat/900.css";
import "@fontsource/inter/500.css";
import "@fontsource/inter/600.css";
import "@fontsource/inter/700.css";
import "@fontsource/playfair-display/700.css";
import "@fontsource/oswald/600.css";
import "@fontsource/oswald/700.css";
import "@fontsource/courier-prime/400.css";
import "@fontsource/courier-prime/700.css";
```

---

## 2. Theming `video-shotcraft` (`Look.tsx` + `Stage`)

Never hardcode `LOOKS.graphite` across an entire edit. Define **paired dark + light
creator `Look` objects** matching the chosen creator (or fusion) and alternate
between them at narrative pivots!

### Example: Indian Investigative Fusion (Dhruv Rathee × Nitish Rajput × Vox/Johnny Harris)

```tsx
import type { Look } from "./shotcraft/Look";

export const CREATOR_LOOKS = {
  // Primary Investigative Broadcast Canvas (Dhruv Rathee)
  dhruvNavy: {
    name: "midnight",
    dark: true,
    bg: ["#132038", "#0F172A", "#090F1E"],   // Rich deep slate navy, NOT muddy black
    light: "#2563EB",                        // Subtle sapphire top rim light
    surface: "#162036",                      // Elevated container (+ΔL over #0F172A)
    surface2: "#1E2C48",                     // Nested row/pill
    line: "rgba(248,250,252,0.14)",
    ink: "#F8FAFC",                          // Crisp document white (17:1)
    ink2: "#CBD5E1",                         // High-legibility secondary
    ink3: "#94A3B8",                         // Muted slate metadata (6.8:1)
    accent: "#FFD700",                       // Investigative Gold (13.4:1 — facts, stats, headers)
    accent2: "#E63946",                      // Crimson Alert (discrepancies & danger ONLY)
    onAccent: "#0F172A",
    shadow: "#040814",
  } satisfies Look,

  // Bright Editorial Data / Thesis Canvas (Vox × Johnny Harris — visual breathing!)
  voxNewsprint: {
    name: "paper",
    dark: false,
    bg: ["#F6F3EC", "#F2EFE9", "#EAE4D8"],   // Warm archival newsprint
    light: "#FFFDF8",
    surface: "#FAF8F3",                      // Crisp editorial card
    surface2: "#EFEAE0",
    line: "rgba(27,27,27,0.14)",
    ink: "#161922",                          // Deep editorial charcoal (15:1)
    ink2: "#475569",                         // Slate ink (6.5:1)
    ink3: "#64748B",
    accent: "#FFF200",                       // Canary highlighter (ALWAYS UNDER INK)
    accent2: "#D90429",                      // Editorial crimson alert
    onAccent: "#161922",
    shadow: "#2A241A",
  } satisfies Look,
};
```

### Mandatory Reusable Editorial Primitives (Replaces Generic HUD Slop)

1. **`SourcePill`** (Dhruv Rathee / Vox / Johnny Harris requirement — replaces `SYS //` junk):
   - Rounded capsule (`borderRadius: 999`), clean dot in `#FFD700` (dark) or `#D90429` (light), `Inter 600`, `20–22px`, strictly inside EBU R95 90% safe margins (`left/right >= 196`, `top/bottom >= 108`).
2. **`UnderInkHighlighter`** (Vox / Johnny Harris / Nitish Rajput law):
   - Renders a chisel-tip `#FFE169` / `#FFF200` / `#FACC15` bar **behind** dark ink (`zIndex: 0` bar, `zIndex: 1` text), sweeping left-to-right on the spoken word with cubic ease-out (`EASE.snappy`).
3. **`HalftonePaperGrid`** (Vox light editorial canvas):
   - Subtle SVG dot pattern (`rgba(27,27,27,0.065)`, spacing `18px`, radius `1.1px`) behind warm newsprint `#F2EFE9` so light frames feel tactile, never flat PowerPoint slides.

---

## 3. Theming `Vintage Dossier PRO` (`DossierScenes.tsx` + `variety.tsx`)

Vintage Dossier PRO's default `classicSepia` / `noirSteel` + `LightGrade(v=0.76)` + `FilmLayer(vignette=0.32)` often **over-darkens paper cards and dulls map colors**. Apply these creator upgrades while preserving every physical 3D camera/paper/string animation:

1. **Brighter Desk & Gentle Grade:**
   - Replace dark grey `NoirDesk` with a rich **Geopolitical Navy / Deep Slate Desk** (`#10192B` base + radial tungsten key pool `#243A5E` + subtle archival desk grain) so the physical tabletop harmonizes seamlessly with Dhruv Rathee / Johnny Harris / Nitish Rajput dark-navy beats!
   - Keep `LightGrade` gentle (`v={0.38}` instead of `0.76`) and `FilmLayer` subtle (`vignette={0.18}`, `grain={0.045}`) so `#EAE2D6` / `#F4EFEA` paper cards stay crisp and bright!
   - Define a custom `CREATOR_DOSSIER_THEME`:
     ```tsx
     const INVESTIGATIVE_THEME: Theme = {
       name: "Investigative Navy Archive",
       deskDark: "12,19,34",
       deskLight: "32,48,74",
       grade: "#1B3A6B",
       gradeMode: "soft-light",
       gradeOp: 0.10,          // Subtle unify — never crushes whites or yellows!
       accent: "#D90429",
       mood: "Dhruv Rathee x Nitish Rajput x Johnny Harris investigative documentary",
     };
     ```
2. **High-Chroma Maps (`ReliefChart` & National Cartography Map):**
   - Pass explicit creator colors into `ReliefChart`:
     - `sea="#1B263B"` (Johnny Harris Geopolitical Ocean Navy)
     - `land="#E8DFCE"` (bright warm archival map parchment)
     - `side="#52627A"` (crisp cool slate relief wall)
   - Fill the focus territory (e.g., West Bengal) in **luminous Investigative Gold (`#FACC15` / `#FFD700`, `fillOpacity={0.84}`)** with a crisp **`#D90429` crimson border (`strokeWidth={4}`)** — matching Nitish Rajput's Strait of Malacca / Singapore maps!
   - Replace `WarTable`'s muddy olive green (`#1d2a22`) with a custom **Geopolitical Cartography Table** (`#162238` ocean + faint latitude/longitude graticules + `#E6DDD0` sovereign India landmass + `#FACC15` West Bengal focus + `#D90429` warning trajectories with `#FFD700` gold waypoint hubs!).
3. **Court-Gazette Paper Cards with Real Under-Ink Yellow Highlighters:**
   - Use bright `#F3ECE0` / `#EAE2D6` paper surface (`bg="#f3ece0"` on `PaperCard`), deep `#161922` serif/mono ink, **animated `#FFE169` / `#FACC15` chisel-tip highlighter bars rendered underneath key clauses**, and reserve `#D90429` strictly for the hand-drawn `PenPath` discrepancy circle, red strings, and `SUSPECT` rubber `Stamp`!
4. **Screen-Space Investigative Tape / Chapter Banners:**
   - Upgrade plain dark/red tapes to **Dhruv Rathee × Johnny Harris Investigative Banners**: `#0F172A` (96% opacity) slate container with a **6px `#FFD700` Investigative Gold left bar** (or `#D90429` crimson left bar on alert beats), crisp `Montserrat ExtraBold` `#F8FAFC` text, and optional `#FFD700` kicker!

---

## 4. Beat-to-Beat Light/Dark Alternation Blueprint (Anti-Fatigue Pacing)

When planning a 10–15 graphic beat sequence (e.g., a 2–3 minute documentary intro), never stack more than **3 dark beats in a row** without inserting a **bright warm newsprint or high-key parchment beat**:

```text
Beat 01 (Host) -> Beat 02 (Dark Navy UI) -> Beat 03 (Ocean Navy + Bright Parchment/Gold Map)
-> Beat 04 (Dark Navy + Gold/Crimson Scale) -> Beat 05 (Host)
-> Beats 06-07 (Bright Daylight Archival Ridge -> Bright Court Parchment Gazette + Yellow Highlighter)
-> Beat 08 (Host) -> Beat 09 (BRIGHT VOX NEWSPRINT Data Comparison — visual reset!)
-> Beat 10 (Host) -> Beat 11 (Warm Archival Sky -> Investigative Navy Erasure)
-> Beat 12 (Host) -> Beat 13 (High-Contrast Broadcast Navy/Crimson/Gold Tri-Split)
-> Beat 14 (Host) -> Beat 15 (BRIGHT VOX NEWSPRINT Magazine Thesis + Yellow Highlighter — visual reset!)
-> Beat 16 (Forensic Navy Pinboard + 4 Bright Court Parchment Exhibits + Red Yarn)
-> Beat 17 (Host) -> Beat 18 (Strategy Navy 3-Color Roadmap -> Gold Hub)
-> Beat 19 (Host) -> Beat 20 (Geopolitical Ocean + Bright Parchment India + Gold Bengal + Crimson Arcs)
-> Beat 21 (Host + Clean Dhruv Rathee Gold-Bar Lower-Third)
```
