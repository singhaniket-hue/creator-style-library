# Creator Style Library — 3D ScrollCraft Studio & Open Video Editing Skill Pack

**Live Interactive 3D Website:** [https://singhaniket-hue.github.io/creator-style-library/](https://singhaniket-hue.github.io/creator-style-library/)

An open, shareable **3D scroll-driven website** (powered by [`nateherkai/scroll-craft`](https://github.com/nateherkai/scroll-craft)) showcasing **99 unique, real-time 60fps procedural animations** built directly from **32 top YouTube creators' signature animation blueprints** (18 Long-Form `16:9` + 14 Short-Form `9:16`), engineered for **`video-shotcraft`** (motion graphics) and **`Vintage Dossier PRO`** (tactile archival tabletop & cartography).

## What Makes This Library Different

1. **Unique Per-YouTuber Animations (Zero Copy-Paste Templates):**
   - **3Blue1Brown:** Live Matrix Shear Grid Transform, Fourier Square-Wave Epicycles, Riemann Integral Convergence, Bayes Area Square Proof
   - **Veritasium:** Live Double-Slit Wave Interference, Brachistochrone Cycloid Bead Race, Bayesian Posterior Sweep, Inclined Plane Vectors, Gyroscope Torque Precession
   - **Dhruv Rathee:** Investigative Chapter Banner Wipe, Gazette Audit Red-Circle Reveal, Claim vs Fact Comparison, Multi-Year Budget Towers
   - **Johnny Harris:** Crimson Border Corridor Map Draw, Broadsheet Marker Sweep, Detective Red-String Timeline, Chokepoint Optical Loupe, FOIA Cable Stamp
   - **Kurzgesagt:** Cosmic Orbital Title, Kardashev Energy Monoliths, Neutron Star Concentric Cutaway
   - **Lemmino, MagnatesMedia, Vox, Cleo Abram, Ali Abdaal, Alex Hormozi, Gawx Art, Iman Gadzhi, Matt D'Avella, Mrwhosetheboss, Nerdwriter1, Nitish Rajput, Think School, Ankur Warikoo, Codie Sanchez, Doctor Mike, Jeff Nippard, Labour Law Advisor, Mark Rober, MrBeast, Varun Mayya, Zack D. Films** — all 32 creators have **3–4 bespoke 60fps live animations** derived directly from their reference animation craft!
2. **3D Scroll-Driven Website (`scroll-craft`):**
   - Embeds the untouched `engine/scrollcraft.js` + `engine/scrollcraft.css` runtime with a 3D perspective studio flight hero (`js/hero3d.js`), 4 orbiting 3D live-animated showcase screens, horizontal 3D filmstrip pan rail, scroll-wiped Engine Duel (`video-shotcraft` ↔ `Vintage Dossier PRO`), 3D pointer-tilting cards, magnetic CTAs, and `prefers-reduced-motion` support.
3. **Strict Single-Video System Lock + 3-Creator Studio Mixer:**
   - Choose **1 Engine** (`video-shotcraft` OR `Vintage Dossier PRO`), mix **Slot A Colors (Creator A) + Slot B Fonts (Creator B) + Slot C Unique Animations (Creator C)** live at 60fps, and click **Copy Style for AI Agent** (`CREATOR-STYLE-LOCK` prompt, `JSON`, or `Remotion TS`).

## Repository Structure

| Path | Description |
|---|---|
| `index.html` | 3D ScrollCraft landing experience + interactive Creator Studio & 3-Creator Mixer |
| `engine/` | Untouched `scrollcraft.js` + `scrollcraft.css` runtime from `nateherkai/scroll-craft` |
| `js/animations.js` | Zero-dependency 60fps Canvas engine implementing all **99 unique per-YouTuber animations** |
| `js/hero3d.js` | Scroll-driven 3D perspective flight world (`--sc-p` + pointer parallax) |
| `js/app.js` | Studio router, Engine Duel, 3-Creator Mixer, playback controls, PNG export & AI prompt export |
| `catalog_public.json` | Portable v3.0.0 JSON database of all 32 creators and 99 signature animations |
| `skill-pack/skills/` | Portable AI agent skills (`creator-style-motion` + `editing-ground-rules`) |
| `INSTALL.md` | 60-second setup guide for Antigravity, Claude Code, Cursor, Codex, and self-hosting |
