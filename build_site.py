"""
Generate the complete, self-contained, zero-dependency HTML Creator Style Library
& 3-Creator Studio Mixer (zanehoyer.com-inspired dark velvet UI) with:
  - All 32 creators (18 Long-Form 16:9 + 14 Short-Form 9:16)
  - 6 live animated visual samples per creator x 2 engines (video-shotcraft & Vintage Dossier PRO) = 384 live visual previews
  - Full 3-Creator Studio Mixer (pick Engine + Format + Color Creator A + Font Creator B + Visual Creator C)
  - One-click Copy AI Agent Style Lock Prompt, JSON, and Remotion TypeScript tokens
  - Live Search ('/'), Saved Bookmarks (localStorage), Engine Comparison Modal, PNG Snapshot Export, and Public Install Guide
"""
import json
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent
CATALOG = json.loads((BASE / "catalog_public.json").read_text(encoding="utf-8"))

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Creator Style Library — Open Video Style System & 3-Creator Mixer</title>
<meta name="description" content="Browse 32 top YouTube creator color, font, and visual systems. Choose video-shotcraft or Vintage Dossier PRO, mix Colors + Fonts + Visuals from up to 3 creators, and copy a single-video style lock straight to your AI video editing agent." />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bebas+Neue&family=Cinzel:wght@700&family=Cormorant+Garamond:ital,wght@0,600;0,700;1,700&family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&family=Libre+Baskerville:wght@700&family=Luckiest+Guy&family=Montserrat:wght@500;600;700;800;900&family=Oswald:wght@600;700&family=Playfair+Display:ital,wght@0,700;1,700&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Poppins:wght@500;600;700;800;900&family=Space+Grotesk:wght@500;700&family=Syne:wght@700;800&display=swap" rel="stylesheet" />
<style>
  :root {
    color-scheme: dark;
    --bg: #0c0813;
    --header: #0d0816eb;
    --surface: #151020;
    --surface-2: #1d162c;
    --thumb-bg: #221633;
    --ink: #faf9ff;
    --body: #ccc5d5;
    --dim: #9e95b0;
    --line: rgba(255,255,255,0.11);
    --line-strong: rgba(255,255,255,0.20);
    --lav: #c59bff;
    --lav-bright: #d8beff;
    --lav-bar: #b078ff;
    --cta-bg: linear-gradient(110deg, #be95ff, #a771ff);
    --cta-hover: linear-gradient(110deg, #d6baff, #ba91ff);
    --cta-ink: #160923;
    --g: clamp(20px, 3.6vw, 76px);
    --gap: clamp(13px, 1.25vw, 24px);
    --radius-thumb: clamp(11px, 0.95vw, 16px);
    --font-ui: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", Arial, sans-serif;
  }

  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    min-height: 100%;
    background-color: var(--bg);
    background-image: radial-gradient(ellipse 80% 420px at 50% 0%, rgba(72, 34, 128, 0.36), transparent 72%);
    background-repeat: no-repeat;
    color: var(--ink);
    font-family: var(--font-ui);
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }

  a { color: inherit; text-decoration: none; }
  button { font-family: inherit; cursor: pointer; border: none; background: none; color: inherit; }

  .wrap {
    width: min(calc(100% - var(--g) * 2), 1740px);
    margin: 0 auto;
  }

  /* ===== HEADER (Zane Hoyer 3-column grid) ===== */
  header.bar {
    position: sticky;
    top: 0;
    z-index: 60;
    height: clamp(64px, 7.2vh, 78px);
    background: var(--header);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-bottom: 1px solid rgba(255,255,255,0.07);
  }
  .bar-inner {
    height: 100%;
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 16px;
  }
  .brand {
    display: inline-flex;
    align-items: center;
    gap: 11px;
    font-weight: 760;
    font-size: 16px;
    letter-spacing: -0.025em;
    justify-self: start;
  }
  .brand-mark {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #c59bff 0%, #6d28d9 55%, #1e1b4b 100%);
    display: grid;
    place-items: center;
    font-weight: 900;
    font-size: 14px;
    color: #fff;
    box-shadow: 0 0 0 1px rgba(255,255,255,0.22), 0 4px 16px rgba(167,113,255,0.34);
    flex-shrink: 0;
  }
  .brand-sub {
    display: block;
    font-size: 11px;
    font-weight: 600;
    color: var(--dim);
    letter-spacing: 0.02em;
    margin-top: 1px;
  }
  nav.tabs {
    height: 100%;
    display: flex;
    align-items: stretch;
    gap: clamp(14px, 2vw, 30px);
  }
  nav.tabs a {
    position: relative;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 14.5px;
    font-weight: 620;
    color: var(--dim);
    padding: 0 4px;
    transition: color 0.18s ease;
    white-space: nowrap;
  }
  nav.tabs a:hover { color: var(--ink); }
  nav.tabs a.active { color: var(--ink); }
  nav.tabs a.active::after {
    content: "";
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 2.5px;
    border-radius: 3px 3px 0 0;
    background: var(--lav-bar);
    box-shadow: 0 -3px 16px rgba(163, 99, 255, 0.65);
  }
  .badge-count {
    font-size: 11px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 999px;
    background: rgba(197, 155, 255, 0.18);
    color: var(--lav-bright);
    font-variant-numeric: tabular-nums;
  }

  .search-wrap {
    justify-self: end;
    position: relative;
    width: min(290px, 100%);
  }
  .search-wrap input {
    width: 100%;
    height: 38px;
    padding: 0 38px 0 36px;
    border-radius: 10px;
    background: rgba(255,255,255,0.05);
    border: 1px solid var(--line);
    color: var(--ink);
    font-size: 13.5px;
    outline: none;
    transition: border-color 0.2s, background 0.2s;
  }
  .search-wrap input::placeholder { color: var(--dim); }
  .search-wrap input:focus {
    border-color: rgba(197,155,255,0.65);
    background: rgba(255,255,255,0.08);
  }
  .search-icon {
    position: absolute;
    left: 11px;
    top: 50%;
    transform: translateY(-50%);
    color: var(--dim);
    pointer-events: none;
  }
  .search-kbd {
    position: absolute;
    right: 9px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 11px;
    font-weight: 700;
    color: var(--dim);
    background: rgba(255,255,255,0.06);
    border: 1px solid var(--line);
    border-radius: 5px;
    padding: 2px 6px;
    pointer-events: none;
  }

  /* ===== HERO ===== */
  .hero {
    padding: clamp(28px, 3.8vw, 52px) 0 clamp(22px, 2.8vw, 38px);
    display: grid;
    grid-template-columns: minmax(0, 1.2fr) minmax(300px, 0.8fr);
    align-items: center;
    gap: clamp(20px, 3vw, 48px);
  }
  .eyebrow {
    font-size: clamp(11px, 0.85vw, 13px);
    font-weight: 730;
    letter-spacing: 0.20em;
    text-transform: uppercase;
    color: var(--lav);
    margin: 0 0 10px;
  }
  .hero h1 {
    margin: 0;
    font-size: clamp(34px, 3.7vw, 64px);
    font-weight: 780;
    line-height: 1.07;
    letter-spacing: -0.048em;
  }
  .hero p.lead {
    margin: 14px 0 22px;
    max-width: 660px;
    font-size: clamp(14.5px, 1.05vw, 16.5px);
    line-height: 1.55;
    color: var(--body);
  }
  .cta-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 11px;
  }
  .btn-primary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 11px 20px;
    border-radius: 999px;
    background: var(--cta-bg);
    color: var(--cta-ink);
    font-weight: 740;
    font-size: 14px;
    letter-spacing: -0.01em;
    box-shadow: 0 6px 24px rgba(167,113,255,0.28);
    transition: transform 0.18s ease, background 0.18s ease, box-shadow 0.18s ease;
  }
  .btn-primary:hover {
    background: var(--cta-hover);
    transform: translateY(-1px);
    box-shadow: 0 8px 28px rgba(186,145,255,0.40);
  }
  .btn-outline {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 10px 18px;
    border-radius: 999px;
    background: rgba(255,255,255,0.04);
    border: 1px solid var(--line-strong);
    color: var(--ink);
    font-weight: 620;
    font-size: 13.5px;
    transition: border-color 0.18s, background 0.18s;
  }
  .btn-outline:hover {
    border-color: var(--lav);
    background: rgba(197,155,255,0.10);
  }
  .btn-ghost {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 9px 13px;
    border-radius: 999px;
    color: var(--lav);
    font-weight: 620;
    font-size: 13.5px;
    transition: color 0.15s, background 0.15s;
  }
  .btn-ghost:hover {
    color: var(--lav-bright);
    background: rgba(197,155,255,0.10);
  }

  /* Hero visual collage strip */
  .hero-art {
    position: relative;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    padding: 14px;
    border-radius: 18px;
    background: linear-gradient(145deg, rgba(167,113,255,0.11), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.10);
  }
  .hero-mini {
    border-radius: 11px;
    overflow: hidden;
    aspect-ratio: 16 / 9;
    box-shadow: 0 8px 22px rgba(0,0,0,0.45), inset 0 0 0 1px rgba(255,255,255,0.12);
    cursor: pointer;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .hero-mini:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 10px 26px rgba(0,0,0,0.5), 0 0 0 2px rgba(182,133,255,0.7);
  }

  /* ===== BROWSE BAR & 5-COLUMN GRID (Zane Hoyer style) ===== */
  .section-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin: 8px 0 16px;
  }
  .section-bar h2 {
    margin: 0;
    font-size: clamp(22px, 1.9vw, 32px);
    font-weight: 760;
    letter-spacing: -0.036em;
  }
  .meta-muted {
    font-size: 13.5px;
    color: var(--dim);
    font-weight: 500;
  }
  .filters {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 22px;
  }
  .pill {
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 600;
    color: var(--body);
    background: rgba(255,255,255,0.045);
    border: 1px solid var(--line);
    transition: all 0.16s ease;
  }
  .pill:hover { border-color: rgba(197,155,255,0.45); color: var(--ink); }
  .pill.active {
    background: rgba(197,155,255,0.18);
    border-color: var(--lav);
    color: var(--lav-bright);
  }

  .grid-5 {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: var(--gap) var(--gap);
    padding-bottom: 64px;
  }
  @media (max-width: 1260px) { .grid-5 { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
  @media (max-width: 960px)  { .grid-5 { grid-template-columns: repeat(3, minmax(0, 1fr)); } .hero { grid-template-columns: 1fr; } }
  @media (max-width: 680px)  { .grid-5 { grid-template-columns: repeat(2, minmax(0, 1fr)); } .bar-inner { grid-template-columns: auto 1fr; } .search-wrap { display: none; } }

  .tile {
    display: block;
    text-align: left;
    cursor: pointer;
    animation: rise 0.28s ease both;
  }
  @keyframes rise {
    from { opacity: 0.4; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .tile .thumb {
    position: relative;
    aspect-ratio: 16 / 9;
    border-radius: var(--radius-thumb);
    background: var(--thumb-bg);
    overflow: hidden;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.12);
    transition: transform 0.30s cubic-bezier(.2,.72,.25,1), box-shadow 0.30s ease;
  }
  .tile:hover .thumb {
    transform: translateY(-3px) scale(1.018);
    box-shadow: 0 12px 26px rgba(0,0,0,0.48), 0 0 0 2px rgba(182, 133, 255, 0.72);
  }
  .tile h3 {
    margin: 10px 2px 0;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--ink);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    transition: color 0.18s;
  }
  .tile:hover h3 { color: var(--lav-bright); }
  .tile .sub {
    margin: 3px 2px 0;
    font-size: 12px;
    color: var(--dim);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .tile-swatches {
    display: inline-flex;
    align-items: center;
    gap: 3px;
    flex-shrink: 0;
  }
  .tile-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    box-shadow: 0 0 0 1px rgba(255,255,255,0.28);
  }
  .sub-tag {
    display: inline-block;
    padding: 1px 6px;
    margin-right: 5px;
    border-radius: 4px;
    background: rgba(197, 155, 255, 0.13);
    border: 1px solid rgba(197, 155, 255, 0.24);
    color: var(--lav-bright);
    font-size: 10.5px;
    font-weight: 680;
    vertical-align: 1px;
  }

  /* Proportional canonical stage scaling (zero text clipping from 96px to 1400px) */
  .scaled-host {
    position: relative;
    width: 100%;
    height: 100%;
    overflow: hidden;
  }
  .scaled-inner {
    position: absolute;
    left: 0;
    top: 0;
    transform-origin: 0 0;
    will-change: transform;
  }

  /* ===== MASTER-DETAIL VIEW (Zane Hoyer 2.1fr / 1fr split) ===== */
  .detail-head {
    padding: 24px 0 18px;
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: 16px;
  }
  .crumb {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 13.5px;
    font-weight: 620;
    color: var(--lav);
    margin-bottom: 8px;
  }
  .crumb:hover { color: var(--lav-bright); }
  .detail-head h1 {
    margin: 0;
    font-size: clamp(30px, 3.2vw, 54px);
    font-weight: 780;
    letter-spacing: -0.042em;
    line-height: 1.06;
  }
  .engine-switch {
    display: inline-flex;
    padding: 4px;
    border-radius: 999px;
    background: var(--surface);
    border: 1px solid var(--line-strong);
    gap: 4px;
  }
  .engine-switch button {
    padding: 8px 16px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 680;
    color: var(--dim);
    transition: all 0.18s ease;
    white-space: nowrap;
  }
  .engine-switch button.active {
    background: var(--cta-bg);
    color: var(--cta-ink);
    box-shadow: 0 3px 12px rgba(167,113,255,0.34);
  }
  .engine-switch button:not(.active):hover { color: var(--ink); }

  .detail-grid {
    display: grid;
    grid-template-columns: minmax(0, 2.15fr) minmax(320px, 1fr);
    gap: clamp(18px, 2.2vw, 34px);
    align-items: start;
    padding-bottom: 70px;
  }
  @media (max-width: 1020px) { .detail-grid { grid-template-columns: 1fr; } }

  /* ===== LIVE VISUAL SAMPLE STAGE ===== */
  .stage-shell {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 9;
    border-radius: 18px;
    overflow: hidden;
    background: #09060f;
    border: 1px solid rgba(255,255,255,0.16);
    box-shadow: 0 18px 46px rgba(0,0,0,0.55);
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .stage-canvas {
    position: relative;
    width: 100%;
    height: 100%;
    overflow: hidden;
  }
  .stage-canvas.portrait-frame {
    width: auto;
    height: 92%;
    aspect-ratio: 9 / 16;
    border-radius: 22px;
    box-shadow: 0 16px 40px rgba(0,0,0,0.65), 0 0 0 2px rgba(255,255,255,0.18);
  }

  .infobar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin: 14px 0 8px;
  }
  .infobar-tag {
    font-size: 11.5px;
    font-weight: 750;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--lav);
  }
  .infobar-actions {
    display: inline-flex;
    align-items: center;
    gap: 14px;
    font-size: 13px;
    color: var(--body);
  }
  .infobar-actions button:hover { color: var(--lav-bright); }

  .title-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .title-row h2 {
    margin: 0;
    font-size: clamp(22px, 1.8vw, 30px);
    font-weight: 760;
    letter-spacing: -0.03em;
  }
  .bookmark-btn {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    border: 1px solid var(--line-strong);
    background: rgba(255,255,255,0.04);
    color: var(--body);
    transition: all 0.16s ease;
    flex-shrink: 0;
  }
  .bookmark-btn:hover { border-color: var(--lav); color: var(--lav); }
  .bookmark-btn[aria-pressed="true"] {
    background: rgba(197,155,255,0.22);
    border-color: var(--lav);
    color: var(--lav-bright);
  }

  .summary-copy {
    margin: 8px 0 16px;
    color: var(--body);
    font-size: 14.5px;
    line-height: 1.52;
  }

  /* Spec token bar */
  .spec-strip {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    padding: 12px 14px;
    border-radius: 13px;
    background: var(--surface);
    border: 1px solid var(--line);
    margin-bottom: 16px;
  }
  .swatch-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 10px;
    border-radius: 8px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    font-size: 12px;
    font-family: "JetBrains Mono", monospace;
    color: var(--body);
    transition: border-color 0.15s;
  }
  .swatch-chip:hover { border-color: var(--lav); color: var(--ink); }
  .swatch-box {
    width: 14px;
    height: 14px;
    border-radius: 4px;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.25);
  }
  .lock-chip {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 5px 10px;
    border-radius: 8px;
    background: rgba(34, 197, 94, 0.12);
    border: 1px solid rgba(34, 197, 94, 0.30);
    color: #86efac;
    font-size: 12px;
    font-weight: 650;
  }

  /* Playlist Sidebar (Right Column) */
  .playlist-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 12px;
  }
  .playlist-head h3 {
    margin: 0;
    font-size: 18px;
    font-weight: 740;
    letter-spacing: -0.025em;
  }
  .playlist {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .pl-row {
    display: grid;
    grid-template-columns: 26px 96px minmax(0, 1fr) 22px;
    align-items: center;
    gap: 11px;
    padding: 8px 10px;
    border-radius: 12px;
    background: rgba(255,255,255,0.02);
    border: 1px solid transparent;
    text-align: left;
    transition: background 0.16s, border-color 0.16s;
  }
  .pl-row:hover {
    background: rgba(255,255,255,0.055);
    border-color: var(--line);
  }
  .pl-row.active {
    background: linear-gradient(135deg, rgba(167, 98, 255, 0.22), rgba(121, 62, 215, 0.16));
    border-color: rgba(186, 138, 255, 0.68);
  }
  .pl-num {
    font-size: 12.5px;
    font-weight: 700;
    color: var(--dim);
    font-variant-numeric: tabular-nums;
    text-align: center;
  }
  .pl-row.active .pl-num { color: var(--lav-bright); }
  .pl-mini {
    aspect-ratio: 16 / 9;
    border-radius: 7px;
    overflow: hidden;
    background: var(--thumb-bg);
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.14);
  }
  .pl-title {
    font-size: 13.5px;
    font-weight: 660;
    color: var(--ink);
    line-height: 1.25;
  }
  .pl-sub {
    font-size: 11.5px;
    color: var(--dim);
    margin-top: 2px;
  }
  .pl-icon {
    color: var(--lav);
    font-size: 12px;
    text-align: right;
  }

  /* Expandable Prompt Accordion */
  details.prompt-box {
    margin-top: 18px;
    border-radius: 14px;
    background: var(--surface);
    border: 1px solid var(--line);
    overflow: hidden;
  }
  details.prompt-box summary {
    padding: 14px 18px;
    font-size: 14.5px;
    font-weight: 700;
    cursor: pointer;
    list-style: none;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  details.prompt-box summary::-webkit-details-marker { display: none; }
  .prompt-tabs {
    display: flex;
    gap: 6px;
    padding: 0 18px 10px;
    border-bottom: 1px solid var(--line);
  }
  .prompt-tabs button {
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 650;
    color: var(--dim);
    background: rgba(255,255,255,0.03);
    border: 1px solid transparent;
  }
  .prompt-tabs button.active {
    color: var(--lav-bright);
    background: rgba(197,155,255,0.14);
    border-color: rgba(197,155,255,0.45);
  }
  .prompt-pre {
    margin: 0;
    padding: 16px 18px;
    max-height: 360px;
    overflow: auto;
    font-family: "JetBrains Mono", Consolas, monospace;
    font-size: 12px;
    line-height: 1.55;
    color: #e4ddf2;
    background: #0a0710;
    white-space: pre-wrap;
    word-break: break-word;
  }
  .prompt-foot {
    padding: 10px 18px;
    border-top: 1px solid var(--line);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    font-size: 12.5px;
  }

  /* ===== 3-CREATOR STUDIO MIXER ===== */
  .mixer-panel {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    margin-bottom: 20px;
  }
  @media (max-width: 960px) { .mixer-panel { grid-template-columns: 1fr; } }
  .slot-card {
    padding: 16px;
    border-radius: 15px;
    background: var(--surface);
    border: 1px solid var(--line);
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .slot-card:focus-within { border-color: rgba(197,155,255,0.65); }
  .slot-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: nowrap;
  }
  .slot-label {
    font-size: 11px;
    font-weight: 760;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--lav);
    white-space: nowrap;
  }
  .slot-card select {
    width: 100%;
    min-height: 40px;
    padding: 8px 12px;
    border-radius: 10px;
    background: #0b0712;
    border: 1px solid var(--line-strong);
    color: var(--ink);
    font-family: inherit;
    font-size: 13.5px;
    font-weight: 650;
    line-height: 1.3;
    outline: none;
  }
  .slot-card select:focus { border-color: var(--lav); }
  .slot-meta {
    font-size: 12.5px;
    color: var(--body);
    line-height: 1.45;
  }
  .mixer-top-controls {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 14px 16px;
    border-radius: 15px;
    background: linear-gradient(135deg, rgba(167,113,255,0.12), rgba(255,255,255,0.02));
    border: 1px solid rgba(197,155,255,0.28);
    margin-bottom: 16px;
  }
  .control-group {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px;
  }
  .control-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--dim);
  }
  .preset-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    margin-bottom: 18px;
  }

  /* ===== INSTALL GUIDE PAGE ===== */
  .install-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    padding-bottom: 64px;
  }
  @media (max-width: 900px) { .install-grid { grid-template-columns: 1fr; } }
  .info-card {
    padding: 22px;
    border-radius: 16px;
    background: var(--surface);
    border: 1px solid var(--line);
  }
  .info-card h3 {
    margin: 0 0 10px;
    font-size: 18px;
    font-weight: 750;
    letter-spacing: -0.02em;
  }
  .info-card p, .info-card li {
    font-size: 14px;
    line-height: 1.58;
    color: var(--body);
  }
  .code-block {
    margin: 12px 0;
    padding: 13px 15px;
    border-radius: 10px;
    background: #0a0710;
    border: 1px solid var(--line);
    font-family: "JetBrains Mono", monospace;
    font-size: 12px;
    color: #e4ddf2;
    overflow-x: auto;
    white-space: pre;
  }

  /* ===== DIALOG (Engine Comparison Theater) ===== */
  dialog#theater {
    width: min(1160px, calc(100vw - 32px));
    max-height: 90vh;
    padding: 0;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.18);
    background: #120c1d;
    color: var(--ink);
    box-shadow: 0 24px 80px rgba(0,0,0,0.75);
    overflow: hidden;
  }
  dialog#theater::backdrop {
    background: rgba(8, 5, 14, 0.78);
    backdrop-filter: blur(14px);
  }
  .dlg-head {
    padding: 15px 20px;
    border-bottom: 1px solid var(--line);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .dlg-body {
    padding: 20px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
  }
  @media (max-width: 820px) { .dlg-body { grid-template-columns: 1fr; } }
  .dlg-col h4 {
    margin: 0 0 8px;
    font-size: 14px;
    font-weight: 740;
    color: var(--lav-bright);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .dlg-foot {
    padding: 14px 20px;
    border-top: 1px solid var(--line);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    background: rgba(0,0,0,0.22);
  }

  /* ===== TOAST ===== */
  #notice {
    position: fixed;
    left: 50%;
    bottom: 26px;
    transform: translateX(-50%) translateY(20px);
    opacity: 0;
    pointer-events: none;
    z-index: 200;
    padding: 10px 18px;
    border-radius: 999px;
    background: #f5efff;
    color: #231337;
    font-size: 13.5px;
    font-weight: 720;
    box-shadow: 0 12px 32px rgba(0,0,0,0.55);
    transition: opacity 0.2s ease, transform 0.2s ease;
  }
  #notice.show {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }

  /* ===== LIVE SAMPLE ANIMATIONS (Fast-Out / Slow-In Inertia) ===== */
  @keyframes grFadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes grSlideLeft {
    from { opacity: 0; transform: translateX(-22px); }
    to { opacity: 1; transform: translateX(0); }
  }
  @keyframes grBarGrow {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
  }
  @keyframes grStamp {
    0% { opacity: 0; transform: translate(-50%,-50%) rotate(-8deg) scale(1.42); }
    75% { opacity: 0.95; transform: translate(-50%,-50%) rotate(-8deg) scale(0.97); }
    100% { opacity: 0.92; transform: translate(-50%,-50%) rotate(-8deg) scale(1); }
  }
  @keyframes grHighlight {
    from { transform: scaleX(0) skewX(-2deg); }
    to { transform: scaleX(1) skewX(-2deg); }
  }
  @keyframes grDrawPath {
    from { stroke-dashoffset: 320; }
    to { stroke-dashoffset: 0; }
  }
  .anim-up { animation: grFadeUp 0.48s cubic-bezier(0.16, 1, 0.3, 1) both; }
  .anim-left { animation: grSlideLeft 0.48s cubic-bezier(0.16, 1, 0.3, 1) both; }
  .anim-bar { transform-origin: 0 50%; animation: grBarGrow 0.65s cubic-bezier(0.16, 1, 0.3, 1) both; }
  .anim-hl { transform-origin: 0 50%; animation: grHighlight 0.55s cubic-bezier(0.16, 1, 0.3, 1) both; }
  .anim-stamp { animation: grStamp 0.40s cubic-bezier(0.22, 1.18, 0.36, 1) both; }
  .anim-path { stroke-dasharray: 320; animation: grDrawPath 0.85s cubic-bezier(0.16, 1, 0.3, 1) both; }
</style>
</head>
<body>

<header class="bar">
  <div class="wrap bar-inner">
    <a class="brand" href="#/">
      <span class="brand-mark">CS</span>
      <span>
        Creator Style Library
        <span class="brand-sub">Single-System Video Style Studio</span>
      </span>
    </a>

    <nav class="tabs" aria-label="Main navigation">
      <a href="#/" id="nav-library">Library</a>
      <a href="#/mixer" id="nav-mixer">3-Creator Mixer</a>
      <a href="#/saved" id="nav-saved">Saved <span class="badge-count" id="saved-count">0</span></a>
      <a href="#/install" id="nav-install">Install Skill</a>
    </nav>

    <div class="search-wrap">
      <svg class="search-icon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
      <input id="search-input" type="search" placeholder="Search 32 creators, fonts..." autocomplete="off" />
      <kbd class="search-kbd">/</kbd>
    </div>
  </div>
</header>

<main id="app" class="wrap"></main>

<dialog id="theater">
  <div class="dlg-head">
    <div>
      <strong style="font-size:15.5px;">Engine Comparison — Same Locked Color &amp; Font System</strong>
      <div style="font-size:12px;color:var(--dim);margin-top:2px;">Compare pure motion graphics (video-shotcraft) vs tactile archival tabletop (Vintage Dossier PRO) side-by-side</div>
    </div>
    <button class="btn-outline" id="close-theater" style="padding:6px 12px;">✕ Close</button>
  </div>
  <div class="dlg-body" id="theater-body"></div>
  <div class="dlg-foot">
    <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;">
      <span class="control-label">Preview Creator:</span>
      <select id="theater-creator" style="min-height:36px;border-radius:8px;background:#0b0712;color:#fff;border:1px solid var(--line-strong);padding:6px 10px;font-size:13px;line-height:1.3;"></select>
      <span class="control-label">Scene:</span>
      <select id="theater-scene" style="min-height:36px;border-radius:8px;background:#0b0712;color:#fff;border:1px solid var(--line-strong);padding:6px 10px;font-size:13px;line-height:1.3;">
        <option value="0">01 · Chapter Opener</option>
        <option value="1">02 · Hero Metric</option>
        <option value="2">03 · Comparison Chart</option>
        <option value="3">04 · Document Highlight</option>
        <option value="4">05 · Map / Process Flow</option>
        <option value="5">06 · Host &amp; Lower-Third</option>
      </select>
    </div>
    <button class="btn-primary" id="theater-open-mixer">Open in 3-Creator Mixer →</button>
  </div>
</dialog>

<div id="notice" role="status" aria-live="polite"></div>

<script id="catalog-data" type="application/json">__CATALOG_JSON__</script>
<script>
(() => {
  const DATA = JSON.parse(document.getElementById("catalog-data").textContent);
  const CREATORS = DATA.creators;
  const BY_ID = Object.fromEntries(CREATORS.map(c => [c.id, c]));

  const SAMPLE_META = [
    { idx: 0, code: "01", name: "Hook & Chapter Opener", role: "Opens every act with locked 4-corner grid & display hierarchy" },
    { idx: 1, code: "02", name: "Hero Metric / KPI Reveal", role: "Big tabular counter + contextual comparison card" },
    { idx: 2, code: "03", name: "Data Comparison Chart", role: "Dual-channel semantic contrast (Primary vs Alert accent)" },
    { idx: 3, code: "04", name: "Document / Quote Highlight", role: "Under-ink highlighter sweep + verdict stamp in locked font" },
    { idx: 4, code: "05", name: "Map / Process Flow", role: "Cartographic pin-board (Dossier) or tapered Bezier flow (Shotcraft)" },
    { idx: 5, code: "06", name: "Host Frame & Lower-Third", role: "Talking-head eyeline lock + harmonized lower-third / caption rule" },
  ];

  // App state
  const STORAGE_KEY = "csl_saved_v2";
  const MIXER_KEY = "csl_mixer_v2";
  const state = {
    filter: "all",
    search: "",
    detailEngine: null, // overrides creator default on detail page
    detailAspect: null,
    promptTab: "prompt",
    animKey: 0,
    saved: JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"),
    mixer: Object.assign({
      engine: "video-shotcraft",
      aspect: "16:9",
      polarity: "default", // default | dark | light
      colorId: "dhruv-rathee-long",
      fontId: "dhruv-rathee-long",
      visualId: "dhruv-rathee-long",
      sampleIdx: 0,
    }, JSON.parse(localStorage.getItem(MIXER_KEY) || "{}")),
  };

  function persistSaved() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state.saved));
    document.getElementById("saved-count").textContent = String(state.saved.length);
  }
  function persistMixer() {
    localStorage.setItem(MIXER_KEY, JSON.stringify(state.mixer));
  }
  document.getElementById("saved-count").textContent = String(state.saved.length);

  // Toast helper
  let toastTimer = null;
  function toast(msg) {
    const el = document.getElementById("notice");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2200);
  }

  function esc(s) {
    return String(s ?? "").replace(/[&<>"']/g, m => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[m]));
  }

  // Color & WCAG utilities
  function hexToRgb(hex) {
    const h = String(hex || "#111827").replace("#", "");
    const f = h.length === 3 ? h.split("").map(x => x + x).join("") : h.slice(0, 6);
    return [parseInt(f.slice(0,2),16)||16, parseInt(f.slice(2,4),16)||20, parseInt(f.slice(4,6),16)||32];
  }
  function relLum(hex) {
    const [r,g,b] = hexToRgb(hex).map(v => {
      const c = v / 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }
  function wcag(h1, h2) {
    const l1 = relLum(h1), l2 = relLum(h2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }
  function bestInk(bgHex, darkInk = "#12151E", lightInk = "#F4F6FA") {
    return wcag(bgHex, darkInk) >= wcag(bgHex, lightInk) ? darkInk : lightInk;
  }
  function rgba(hex, a) {
    const [r,g,b] = hexToRgb(hex);
    return `rgba(${r},${g},${b},${a})`;
  }

  // Resolve a unified single-system recipe from Color Creator + Font Creator + Visual Creator + Engine + Polarity
  function buildRecipe({ engine, aspect, polarity, colorId, fontId, visualId }) {
    const cColor = BY_ID[colorId] || CREATORS[0];
    const cFont = BY_ID[fontId] || cColor;
    const cVisual = BY_ID[visualId] || cColor;

    const pol = polarity === "default" ? cColor.polarity : polarity;
    const isLight = pol === "light";
    const t = cColor.tokens;

    const canvas = isLight ? t.canvas_light : t.canvas_dark;
    const surface = isLight ? "#FAF8F3" : t.surface_dark;
    const ink = isLight ? t.ink_dark : t.ink_light;
    const muted = isLight ? "#4B5563" : (wcag(canvas, t.muted) >= 4.5 ? t.muted : "#CBD5E1");
    const primary = t.accent_primary;
    const alert = t.accent_alert;
    const secondary = t.accent_secondary;
    const highlighter = t.highlighter;

    // Guarantee primary accent text contrast against canvas (use ink-safe fallback if light-on-light)
    const primaryTextOnCanvas = wcag(canvas, primary) >= 3.2 ? primary : (isLight ? "#1D4ED8" : "#FFD700");
    const alertTextOnCanvas = wcag(canvas, alert) >= 3.8 ? alert : (isLight ? "#991B1B" : "#FF7582");
    const onPrimary = bestInk(primary, t.ink_dark, t.ink_light);
    const onAlert = bestInk(alert, t.ink_dark, t.ink_light);
    const deskBg = isLight ? "#222936" : canvas;
    const paperBg = "#F2ECE0";
    const paperInk = "#161922";

    return {
      engine: engine || cVisual.default_engine || "video-shotcraft",
      aspect: aspect || cVisual.aspect || "16:9",
      polarity: pol,
      isLight,
      cColor,
      cFont,
      cVisual,
      isSingleCreator: cColor.id === cFont.id && cFont.id === cVisual.id,
      palette: {
        canvas, surface, ink, muted,
        primary, alert, secondary, highlighter,
        primaryTextOnCanvas, alertTextOnCanvas, onPrimary, onAlert,
        deskBg, paperBg, paperInk,
        canvasContrast: wcag(canvas, ink).toFixed(1),
      },
      font: cFont.typography,
      visual: cVisual.visuals,
      samples: cVisual.samples,
    };
  }

  // ===== BACKGROUND MOTIF LAYER =====
  function bgMotifHtml(motif, pal, isDossier) {
    if (isDossier) {
      return `
        <div style="position:absolute;inset:0;background:radial-gradient(ellipse 72% 72% at 50% 48%, ${rgba(pal.surface, 0.92)} 0%, ${pal.deskBg} 100%);"></div>
        <div style="position:absolute;inset:0;opacity:0.18;background-image:linear-gradient(${rgba(pal.primary,0.16)} 1px,transparent 1px),linear-gradient(90deg,${rgba(pal.primary,0.16)} 1px,transparent 1px);background-size:44px 44px;"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(circle 420px at 36% 24%, rgba(255,244,214,0.09), transparent 70%);pointer-events:none;"></div>
      `;
    }
    const lineCol = pal.isLight ? "rgba(20,24,34,0.09)" : "rgba(241,245,249,0.09)";
    const dotCol = pal.isLight ? "rgba(20,24,34,0.13)" : rgba(pal.primary, 0.22);
    let pat = "";
    if (motif === "coord_grid" || motif === "tech_grid" || motif === "map_grat" || motif === "wireframe") {
      pat = `background-image:linear-gradient(${lineCol} 1px,transparent 1px),linear-gradient(90deg,${lineCol} 1px,transparent 1px);background-size:${motif==="tech_grid"?28:40}px ${motif==="tech_grid"?28:40}px;`;
    } else if (motif === "halftone" || motif === "dots" || motif === "paper_dots") {
      pat = `background-image:radial-gradient(circle,${dotCol} 1.2px,transparent 1.4px);background-size:16px 16px;`;
    } else if (motif === "starfield") {
      pat = `background-image:radial-gradient(circle,${rgba(pal.primary,0.55)} 1.2px,transparent 1.8px),radial-gradient(circle,${rgba(pal.secondary,0.45)} 1px,transparent 1.6px);background-size:56px 56px, 84px 84px;background-position:0 0, 24px 32px;`;
    }
    return `
      <div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 75% at 35% 22%, ${rgba(pal.surface, 0.92)} 0%, ${pal.canvas} 78%);"></div>
      <div style="position:absolute;inset:0;${pat}mask-image:radial-gradient(ellipse 78% 76% at 50% 50%,black 45%,transparent 100%);-webkit-mask-image:radial-gradient(ellipse 78% 76% at 50% 50%,black 45%,transparent 100%);"></div>
      <div style="position:absolute;inset:0;background:radial-gradient(circle 340px at 76% 45%, ${rgba(pal.primary, pal.isLight ? 0.08 : 0.14)}, transparent 70%);pointer-events:none;"></div>
    `;
  }

  // ===== LIVE VISUAL SAMPLE RENDERER (CANONICAL 960x540 / 405x720 PROPORTIONAL STAGE) =====
  function renderVisualSample(recipe, sampleIdx, opts = {}) {
    const mini = !!opts.mini;
    const animate = opts.animate !== false && !mini;
    const isDossier = recipe.engine === "Vintage Dossier PRO";
    const pal = recipe.palette;
    const f = recipe.font;
    const v = recipe.visual;
    const sp = recipe.samples[sampleIdx] || recipe.samples[0];
    const portrait = !mini && recipe.aspect === "9:16";
    const bw = portrait ? 405 : 960;
    const bh = portrait ? 720 : 540;
    const rad = Math.min(isDossier ? 4 : v.card_radius, 20);
    const sc = portrait ? 0.78 : 1.0;
    const px = n => `${Math.max(9, Math.round(n * sc))}px`;
    const pad = portrait ? "62px 26px 56px" : (mini ? "36px 48px" : "66px 76px 60px");

    const cornerTL = !mini ? `
      <div class="${animate?"anim-up":""}" style="position:absolute;left:${portrait?"24px":"52px"};top:${portrait?"24px":"26px"};z-index:8;display:inline-flex;align-items:center;gap:8px;padding:${portrait?"5px 11px":"7px 15px"};border-radius:3px 7px 7px 3px;background:${isDossier||!pal.isLight?rgba(pal.surface,0.95):rgba(pal.ink,0.94)};border-left:4px solid ${pal.primary};font-family:${f.display_css};font-size:${portrait?"11px":"13.5px"};font-weight:700;color:${isDossier||!pal.isLight?pal.ink:pal.canvas};box-shadow:0 4px 14px rgba(0,0,0,0.32);">
        ${esc(sp.kicker)}
      </div>` : "";
    const cornerBR = !mini ? `
      <div class="${animate?"anim-up":""}" style="position:absolute;right:${portrait?"24px":"52px"};bottom:${portrait?"22px":"22px"};z-index:8;display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;background:${isDossier||!pal.isLight?rgba(pal.surface,0.92):rgba(pal.surface,0.96)};border:1px solid ${rgba(pal.ink,0.18)};font-family:${f.body_css};font-size:${portrait?"10.5px":"12px"};font-weight:600;color:${isDossier?pal.ink:pal.muted};">
        <span style="width:7px;height:7px;border-radius:50%;background:${pal.primary};"></span>
        ${esc(recipe.cColor.creator)} Colors · ${esc(recipe.engine)}
      </div>` : "";

    // Dossier physical PaperCard wrapper
    function dossierCard(innerHtml, extraStyle = "") {
      const tape = `
        <div style="position:absolute;left:-14px;top:-10px;width:62px;height:19px;background:rgba(232,222,198,0.72);transform:rotate(-32deg);box-shadow:0 1px 4px rgba(0,0,0,0.25);z-index:5;"></div>
        <div style="position:absolute;right:-14px;top:-10px;width:62px;height:19px;background:rgba(232,222,198,0.72);transform:rotate(32deg);box-shadow:0 1px 4px rgba(0,0,0,0.25);z-index:5;"></div>`;
      return `
        <div class="${animate?"anim-up":""}" style="position:relative;width:${mini?"90%":(portrait?"94%":"88%")};background:${pal.paperBg};color:${pal.paperInk};border-radius:3px;border:1.5px solid rgba(22,25,34,0.24);box-shadow:0 16px 40px rgba(0,0,0,0.52);padding:${portrait?"22px 20px":"30px 36px"};transform:rotate(-0.45deg);${extraStyle}">
          ${tape}
          <div style="position:absolute;left:0;right:0;top:0;height:6px;background:${pal.primary};"></div>
          ${innerHtml}
        </div>`;
    }

    let bodyHtml = "";

    // ===== SAMPLE 01: HOOK & CHAPTER OPENER =====
    if (sampleIdx === 0) {
      const innerLeftLabel = mini ? sp.kicker : `${recipe.cVisual.creator.toUpperCase()} · CHAPTER OPENER`;
      if (isDossier) {
        bodyHtml = dossierCard(`
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:${px(16)};border-bottom:2px solid ${pal.paperInk};padding-bottom:${px(10)};">
            <span style="font-family:${f.body_css};font-size:${px(13)};font-weight:700;letter-spacing:0.08em;color:${pal.alert};">${esc(innerLeftLabel)}</span>
            <span style="padding:5px 12px;border-radius:3px;background:${pal.alert};color:${pal.onAlert};font-family:${f.display_css};font-size:${px(12)};font-weight:800;letter-spacing:0.08em;white-space:nowrap;">${esc(sp.tag)}</span>
          </div>
          <div style="font-family:${f.display_css};font-size:${px(mini?46:44)};font-weight:${f.weight};letter-spacing:${f.tracking};line-height:1.08;color:${pal.paperInk};">
            ${esc(sp.title)}
          </div>
          <div style="margin-top:${px(14)};font-family:${f.body_css};font-size:${px(18)};font-weight:500;color:#374151;line-height:1.42;">
            ${esc(sp.sub)}
          </div>
          <div style="margin-top:${px(20)};height:6px;width:44%;border-radius:3px;background:${pal.primary};"></div>
        `);
      } else {
        bodyHtml = `
          <div class="${animate?"anim-up":""}" style="width:${mini?"90%":(portrait?"94%":"86%")};padding:${portrait?"24px 22px":"34px 40px"};border-radius:${rad}px;background:${rgba(pal.surface, pal.isLight ? 0.96 : 0.92)};border:1.5px solid ${rgba(pal.primary, 0.38)};border-left:7px solid ${pal.primary};box-shadow:0 16px 40px rgba(0,0,0,${pal.isLight?0.12:0.48});">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:${px(14)};">
              <span style="font-family:${f.body_css};font-size:${px(13)};font-weight:700;letter-spacing:0.08em;color:${pal.primaryTextOnCanvas};">${esc(innerLeftLabel)}</span>
              <span style="padding:5px 13px;border-radius:999px;background:${pal.alert};color:${pal.onAlert};font-family:${f.display_css};font-size:${px(12)};font-weight:800;letter-spacing:0.06em;white-space:nowrap;">${esc(sp.tag)}</span>
            </div>
            <div style="font-family:${f.display_css};font-size:${px(mini?48:46)};font-weight:${f.weight};letter-spacing:${f.tracking};line-height:1.06;color:${pal.ink};">
              ${esc(sp.title)}
            </div>
            <div style="margin-top:${px(14)};font-family:${f.body_css};font-size:${px(18)};font-weight:500;color:${pal.muted};line-height:1.42;">
              ${esc(sp.sub)}
            </div>
          </div>`;
      }
    }

    // ===== SAMPLE 02: HERO METRIC / KPI REVEAL =====
    else if (sampleIdx === 1) {
      if (isDossier) {
        bodyHtml = dossierCard(`
          <div style="display:flex;${portrait?"flex-direction:column;align-items:flex-start;":"justify-content:space-between;align-items:flex-end;"}gap:16px;">
            <div>
              <div style="font-family:${f.body_css};font-size:${px(13)};font-weight:700;letter-spacing:0.06em;color:#475569;">PRIMARY AUDIT METRIC</div>
              <div style="font-family:${f.display_css};font-size:${px(66)};font-weight:${f.weight};letter-spacing:-0.02em;line-height:1.02;color:${pal.paperInk};margin-top:6px;font-variant-numeric:tabular-nums;">
                <span style="position:relative;display:inline-block;padding:0 8px;">
                  <span class="${animate?"anim-hl":""}" style="position:absolute;inset:12% 0 6% 0;background:${pal.highlighter};z-index:0;border-radius:4px;"></span>
                  <span style="position:relative;z-index:1;">${esc(sp.metric)}</span>
                </span>
              </div>
              <div style="font-family:${f.body_css};font-size:${px(18)};font-weight:600;color:#334155;margin-top:${px(10)};">${esc(sp.unit)}</div>
            </div>
            <div style="padding:12px 18px;border:2px solid ${pal.paperInk};border-radius:4px;text-align:${portrait?"left":"right"};background:#faf7f0;flex-shrink:0;">
              <div style="font-family:${f.body_css};font-size:${px(11.5)};font-weight:700;color:#64748b;white-space:nowrap;">${esc(sp.ctx_label)}</div>
              <div style="font-family:${f.display_css};font-size:${px(24)};font-weight:800;color:${pal.paperInk};white-space:nowrap;">${esc(sp.ctx_val)}</div>
            </div>
          </div>
          <div style="margin-top:${px(22)};display:grid;grid-template-columns:repeat(12,1fr);gap:7px;">
            ${Array.from({length:12},(_,i)=>`<div style="height:14px;border-radius:2px;background:${i<3?pal.alert:"rgba(22,25,34,0.18)"};"></div>`).join("")}
          </div>
        `);
      } else {
        bodyHtml = `
          <div class="${animate?"anim-up":""}" style="width:${mini?"90%":(portrait?"94%":"86%")};display:flex;flex-direction:column;gap:${px(20)};">
            <div style="display:flex;${portrait?"flex-direction:column;align-items:flex-start;":"justify-content:space-between;align-items:flex-end;"}gap:16px;">
              <div>
                <div style="font-family:${f.display_css};font-size:${px(72)};font-weight:${f.weight};letter-spacing:-0.02em;line-height:1;color:${pal.primaryTextOnCanvas};font-variant-numeric:tabular-nums;">
                  ${esc(sp.metric)}
                </div>
                <div style="font-family:${f.body_css};font-size:${px(20)};font-weight:600;color:${pal.ink};margin-top:${px(10)};">
                  ${esc(sp.unit)}
                </div>
              </div>
              <div style="padding:12px 20px;border-radius:${rad}px;background:${pal.surface};border:1.5px solid ${rgba(pal.primary,0.40)};text-align:${portrait?"left":"right"};flex-shrink:0;">
                <div style="font-family:${f.body_css};font-size:${px(12.5)};font-weight:600;color:${pal.muted};white-space:nowrap;">${esc(sp.ctx_label)}</div>
                <div style="font-family:${f.display_css};font-size:${px(26)};font-weight:800;color:${pal.ink};margin-top:3px;white-space:nowrap;">${esc(sp.ctx_val)}</div>
              </div>
            </div>
            <div style="display:grid;grid-template-columns:repeat(16,1fr);gap:8px;padding:16px;border-radius:${rad}px;background:${rgba(pal.surface,0.82)};border:1px solid ${rgba(pal.ink,0.12)};">
              ${Array.from({length:16},(_,i)=>`<div style="aspect-ratio:1;border-radius:50%;background:${i<4?pal.alert:rgba(pal.muted,0.35)};"></div>`).join("")}
            </div>
          </div>`;
      }
    }

    // ===== SAMPLE 03: DATA COMPARISON CHART =====
    else if (sampleIdx === 2) {
      const barsInner = (darkText) => `
        <div style="font-family:${f.display_css};font-size:${px(30)};font-weight:${f.weight};color:${darkText?pal.paperInk:pal.ink};margin-bottom:${px(18)};line-height:1.15;">
          ${esc(sp.headline)}
        </div>
        <div style="display:flex;flex-direction:column;gap:${px(16)};">
          <div class="${animate?"anim-left":""}" style="padding:15px 20px;border-radius:${rad}px;background:${darkText?"#faf7f0":pal.surface};border:1.5px solid ${darkText?"rgba(22,25,34,0.22)":rgba(pal.ink,0.14)};">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:9px;gap:10px;">
              <span style="font-family:${f.body_css};font-size:${px(16)};font-weight:700;color:${darkText?pal.paperInk:pal.ink};">${esc(sp.a_label)}</span>
              <span style="padding:4px 11px;border-radius:5px;background:${rgba(pal.secondary,0.22)};color:${darkText?pal.paperInk:pal.ink};font-family:${f.display_css};font-size:${px(12.5)};font-weight:800;white-space:nowrap;">${esc(sp.a_tag)}</span>
            </div>
            <div style="height:18px;border-radius:6px;background:${darkText?"#e2ddd2":rgba(pal.ink,0.10)};overflow:hidden;">
              <div class="${animate?"anim-bar":""}" style="width:${sp.a_val}%;height:100%;background:${pal.secondary};border-radius:6px;animation-delay:0.1s;"></div>
            </div>
          </div>
          <div class="${animate?"anim-left":""}" style="padding:15px 20px;border-radius:${rad}px;background:${darkText?"#faf7f0":pal.surface};border:2px solid ${pal.alert};animation-delay:0.14s;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:9px;gap:10px;">
              <span style="font-family:${f.body_css};font-size:${px(17)};font-weight:800;color:${darkText?pal.paperInk:pal.ink};">${esc(sp.b_label)}</span>
              <span style="padding:4px 11px;border-radius:5px;background:${pal.alert};color:${pal.onAlert};font-family:${f.display_css};font-size:${px(12.5)};font-weight:800;white-space:nowrap;">${esc(sp.b_tag)}</span>
            </div>
            <div style="height:18px;border-radius:6px;background:${darkText?"#e2ddd2":rgba(pal.ink,0.10)};overflow:hidden;">
              <div class="${animate?"anim-bar":""}" style="width:${sp.b_val}%;height:100%;background:${pal.alert};border-radius:6px;animation-delay:0.24s;"></div>
            </div>
          </div>
        </div>`;
      bodyHtml = isDossier ? dossierCard(barsInner(true)) : `<div style="width:${mini?"90%":(portrait?"94%":"86%")};">${barsInner(false)}</div>`;
    }

    // ===== SAMPLE 04: DOCUMENT / QUOTE HIGHLIGHT =====
    else if (sampleIdx === 3) {
      const hlInk = bestInk(pal.highlighter, "#111827", "#FFFFFF");
      const docInner = (isPaper) => `
        <div style="font-family:${f.body_css};font-size:${px(13.5)};font-weight:700;letter-spacing:0.06em;color:${isPaper?pal.alert:pal.primaryTextOnCanvas};border-bottom:2px solid ${isPaper?"#1e293b":rgba(pal.ink,0.15)};padding-bottom:8px;margin-bottom:16px;">
          ${esc(sp.doc_title)}
        </div>
        <div style="font-family:${f.display_css};font-size:${px(portrait?22:25)};font-weight:700;letter-spacing:0.01em;line-height:1.45;color:${isPaper?pal.paperInk:pal.ink};padding-right:12px;">
          ${esc(sp.body)}
          <span style="position:relative;display:inline-block;padding:0 6px;margin:0 1px;color:${hlInk};">
            <span class="${animate?"anim-hl":""}" style="position:absolute;inset:8% -2px 4% -2px;background:${pal.highlighter};border-radius:3px;z-index:0;animation-delay:0.18s;"></span>
            <span style="position:relative;z-index:1;font-weight:800;">${esc(sp.hl)}</span>
          </span>
          ${esc(sp.tail)}
        </div>
        <div class="${animate?"anim-stamp":""}" style="position:absolute;right:30px;bottom:20px;transform:translate(0,0) rotate(-6deg);border:4px solid ${pal.alert};border-radius:4px;padding:6px 16px;font-family:${f.display_css};font-size:${px(20)};font-weight:900;letter-spacing:0.12em;color:${pal.alert};background:${rgba(pal.alert,0.06)};animation-delay:0.32s;white-space:nowrap;">
          ${esc(sp.stamp)}
        </div>`;
      bodyHtml = isDossier
        ? dossierCard(docInner(true), `padding-bottom:88px;`)
        : `<div class="${animate?"anim-up":""}" style="position:relative;width:${mini?"90%":(portrait?"94%":"84%")};padding:${portrait?"24px 22px 84px":"32px 38px 88px"};border-radius:${rad}px;background:${pal.surface};border:1.5px solid ${rgba(pal.primary,0.34)};box-shadow:0 16px 40px rgba(0,0,0,${pal.isLight?0.10:0.46});">${docInner(false)}</div>`;
    }

    // ===== SAMPLE 05: MAP (DOSSIER) OR BEZIER FLOW (SHOTCRAFT) =====
    else if (sampleIdx === 4) {
      if (isDossier) {
        const regW = Math.min(220, Math.max(134, Math.round(sp.region.length * 8.4 + 28)));
        const regX = 584 - regW;
        const n0W = Math.min(188, Math.max(142, Math.round(sp.nodes[0].length * 8.0 + 28)));
        const n2W = Math.min(188, Math.max(142, Math.round(sp.nodes[2].length * 8.0 + 28)));
        bodyHtml = dossierCard(`
          <svg viewBox="0 0 600 280" style="width:100%;height:auto;display:block;border-radius:4px;background:${pal.deskBg};">
            <defs>
              <pattern id="mg-${sampleIdx}" width="32" height="32" patternUnits="userSpaceOnUse">
                <path d="M 32 0 L 0 0 0 32" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
              </pattern>
            </defs>
            <rect width="600" height="280" fill="url(#mg-${sampleIdx})"/>
            <path d="M 120,62 L 240,42 L 350,74 L 445,56 L 490,130 L 420,210 L 300,242 L 195,212 L 118,145 Z" fill="${pal.paperBg}" stroke="#0f172a" stroke-width="2.5"/>
            <path d="M 350,74 L 432,82 L 452,148 L 380,174 L 336,132 Z" fill="${pal.primary}" fill-opacity="0.92" stroke="${pal.alert}" stroke-width="3"/>
            <path class="${animate?"anim-path":""}" d="M 392,124 Q 305,72 212,102" fill="none" stroke="${pal.alert}" stroke-width="3" stroke-linecap="round"/>
            <path class="${animate?"anim-path":""}" d="M 392,124 Q 290,185 224,186" fill="none" stroke="${pal.alert}" stroke-width="3" stroke-linecap="round"/>
            <circle cx="392" cy="124" r="9" fill="${pal.alert}" stroke="${pal.paperBg}" stroke-width="2.5"/>
            <circle cx="212" cy="102" r="7" fill="${pal.primary}" stroke="#0f172a" stroke-width="2"/>
            <circle cx="224" cy="186" r="7" fill="${pal.primary}" stroke="#0f172a" stroke-width="2"/>
            <rect x="${regX}" y="108" width="${regW}" height="32" rx="4" fill="${pal.alert}"/>
            <text x="${regX + regW/2}" y="129" text-anchor="middle" font-family="${f.display_css.replace(/'/g,"")}" font-size="12.5" font-weight="800" fill="${pal.onAlert}">${esc(sp.region)}</text>
            <rect x="20" y="88" width="${n0W}" height="28" rx="4" fill="${pal.deskBg}" stroke="${pal.primary}" stroke-width="1.5"/>
            <text x="${20 + n0W/2}" y="107" text-anchor="middle" font-family="${f.display_css.replace(/'/g,"")}" font-size="12" font-weight="700" fill="#f8fafc">${esc(sp.nodes[0])}</text>
            <rect x="24" y="172" width="${n2W}" height="28" rx="4" fill="${pal.deskBg}" stroke="${pal.primary}" stroke-width="1.5"/>
            <text x="${24 + n2W/2}" y="191" text-anchor="middle" font-family="${f.display_css.replace(/'/g,"")}" font-size="12" font-weight="700" fill="#f8fafc">${esc(sp.nodes[2])}</text>
          </svg>
        `, `padding:16px;`);
      } else {
        const ys = [56, 140, 224];
        const cols = [pal.primary, pal.secondary, pal.alert];
        const hubSize = sp.hub.length > 10 ? 13.5 : 16;
        bodyHtml = `
          <div style="width:${mini?"92%":"88%"};">
            <svg viewBox="0 0 640 280" style="width:100%;height:auto;display:block;overflow:visible;">
              ${ys.map((y,i)=>`
                <path class="${animate?"anim-path":""}" d="M 232,${y} C 335,${y} 355,140 454,140" fill="none" stroke="${cols[i]}" stroke-width="3.5" stroke-linecap="round" style="animation-delay:${i*0.12}s"/>
                <rect x="10" y="${y-24}" width="222" height="48" rx="${Math.min(rad,12)}" fill="${pal.surface}" stroke="${cols[i]}" stroke-width="2"/>
                <rect x="10" y="${y-24}" width="6" height="48" rx="2" fill="${cols[i]}"/>
                <text x="28" y="${y+5}" font-family="${f.display_css.replace(/'/g,"")}" font-size="14.5" font-weight="800" fill="${pal.ink}">0${i+1} · ${esc(sp.nodes[i])}</text>
              `).join("")}
              <circle cx="526" cy="140" r="70" fill="${pal.surface}" stroke="${pal.primary}" stroke-width="3.5"/>
              <text x="526" y="131" text-anchor="middle" font-family="${f.body_css.replace(/'/g,"")}" font-size="10.5" font-weight="700" letter-spacing="0.08em" fill="${pal.primaryTextOnCanvas}">UNIFIED CORE</text>
              <text x="526" y="156" text-anchor="middle" font-family="${f.display_css.replace(/'/g,"")}" font-size="${hubSize}" font-weight="900" fill="${pal.ink}">${esc(sp.hub)}</text>
            </svg>
          </div>`;
      }
    }

    // ===== SAMPLE 06: HOST FRAME & LOWER-THIRD =====
    else {
      bodyHtml = `
        <div style="position:absolute;inset:0;background:radial-gradient(ellipse 68% 68% at 50% 34%, ${rgba(pal.surface, 0.92)} 0%, ${pal.deskBg} 100%);display:flex;align-items:center;justify-content:center;">
          <svg viewBox="0 0 640 360" style="width:100%;height:100%;opacity:0.92;">
            <defs>
              <radialGradient id="rim" cx="50%" cy="32%" r="48%">
                <stop offset="0%" stop-color="${pal.primary}" stop-opacity="0.24"/>
                <stop offset="100%" stop-color="transparent"/>
              </radialGradient>
            </defs>
            <rect width="640" height="360" fill="url(#rim)"/>
            <line x1="0" y1="112" x2="640" y2="112" stroke="${rgba(pal.primary,0.22)}" stroke-dasharray="5 5" stroke-width="1"/>
            <circle cx="312" cy="116" r="46" fill="#232a3b" stroke="${rgba(pal.primary,0.40)}" stroke-width="2"/>
            <path d="M 206,305 C 216,208 256,178 312,178 C 368,178 408,208 418,305 Z" fill="#1a2030" stroke="${rgba(pal.primary,0.28)}" stroke-width="2"/>
            <rect x="301" y="218" width="22" height="42" rx="11" fill="#111622" stroke="${pal.primary}" stroke-width="1.8"/>
          </svg>
          <div class="${animate?"anim-up":""}" style="position:absolute;left:7%;right:7%;bottom:${portrait?"14%":"12%"};display:flex;justify-content:center;">
            <div style="display:inline-flex;align-items:center;gap:${px(22)};padding:${portrait?"14px 16px":"16px 26px"};border-radius:${isDossier?"3px":`4px ${rad}px ${rad}px 4px`};background:${isDossier?pal.paperBg:rgba(pal.surface,0.96)};border-left:7px solid ${pal.primary};border-top:1px solid ${rgba(pal.primary,0.32)};box-shadow:0 14px 34px rgba(0,0,0,0.58);max-width:100%;">
              <div>
                <div style="font-family:${f.body_css};font-size:${px(13.5)};font-weight:700;color:${isDossier?pal.alert:pal.primaryTextOnCanvas};">${esc(sp.l3_top)}</div>
                <div style="font-family:${f.display_css};font-size:${px(25)};font-weight:${f.weight};color:${isDossier?pal.paperInk:pal.ink};margin-top:3px;">${esc(sp.l3_main)}</div>
              </div>
              <span style="padding:8px 16px;border-radius:${isDossier?3:7}px;background:${pal.alert};color:${pal.onAlert};font-family:${f.display_css};font-size:${px(13)};font-weight:800;letter-spacing:0.06em;white-space:nowrap;">${esc(sp.l3_pill)}</span>
            </div>
          </div>
        </div>`;
    }

    return `
      <div class="scaled-host" data-bw="${bw}" data-bh="${bh}">
        <div class="scaled-inner" style="width:${bw}px;height:${bh}px;position:absolute;left:0;top:0;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:${pad};background:${isDossier?pal.deskBg:pal.canvas};">
          ${bgMotifHtml(v.bg_motif, pal, isDossier)}
          ${cornerTL}
          <div style="position:relative;z-index:4;width:100%;height:100%;display:flex;align-items:center;justify-content:center;">
            ${bodyHtml}
          </div>
          ${cornerBR}
        </div>
      </div>
    `;
  }

  function syncScales() {
    document.querySelectorAll(".scaled-host[data-bw]").forEach(host => {
      const inner = host.firstElementChild;
      if (!inner) return;
      const w = host.clientWidth;
      const h = host.clientHeight;
      if (!w || !h) return;
      const bw = Number(host.dataset.bw);
      const bh = Number(host.dataset.bh);
      const s = Math.min(w / bw, h / bh);
      const ox = (w - bw * s) / 2;
      const oy = (h - bh * s) / 2;
      inner.style.transform = `translate(${ox.toFixed(2)}px, ${oy.toFixed(2)}px) scale(${s.toFixed(5)})`;
    });
  }

  // ===== EXPORT GENERATORS (AI AGENT PROMPT / JSON / REMOTION TS) =====
  function generatePrompt(recipe) {
    const p = recipe.palette;
    const f = recipe.font;
    const v = recipe.visual;
    const modeLabel = recipe.isSingleCreator
      ? `Single Creator Pure Lock (${recipe.cColor.creator})`
      : `3-Creator Custom Lock (Colors: ${recipe.cColor.creator} + Fonts: ${recipe.cFont.creator} + Visuals: ${recipe.cVisual.creator})`;

    return `=== CREATOR-STYLE-LOCK (Paste to AI Video Editing Agent) ===
Skills Required: creator-style-motion + editing-ground-rules

[NON-NEGOTIABLE SINGLE-VIDEO LOCK]
- Mode: ${modeLabel}
- Visual Engine: ${recipe.engine}  (STRICT: use ONLY this engine across 100% of graphics — do NOT mix engines mid-video)
- Aspect / Format: ${recipe.aspect} (${recipe.aspect === "16:9" ? "1920x1080 Long-Form" : "1080x1920 Vertical Shorts/Reels"})
- Single-System Rule: Hold THIS exact 1 Color Palette, THIS exact 1 Typography System, and THIS exact 1 Visual Language uniformly from frame 0 to the final frame. ZERO mid-video palette switches or extra font families.

[1. LOCKED COLOR PALETTE — Source: ${recipe.cColor.creator} (${recipe.polarity.toUpperCase()} Polarity)]
- 60% World Canvas     : ${p.canvas}
- 30% Elevated Surface : ${p.surface}
- Primary Ink          : ${p.ink}  (Canvas Contrast: ${p.canvasContrast}:1 WCAG)
- Muted / Metadata Ink : ${p.muted}
- 10% Primary Accent   : ${p.primary}  (verified facts, chapter bars, hero metrics, focus regions)
- 10% Alert Accent     : ${p.alert}  (discrepancies, verdicts, redactions, warnings ONLY)
- Secondary Data Color : ${p.secondary}
- Under-Ink Highlighter: ${p.highlighter}  (ALWAYS render behind ink, zIndex: 0)

[2. LOCKED TYPOGRAPHY — Source: ${recipe.cFont.creator}]
- Primary Font System  : ${f.label}
- Display CSS Stack    : ${f.display_css} (weight ${f.weight}, tracking ${f.tracking})
- Body / UI CSS Stack  : ${f.body_css}
- Capitalization Rule  : ${f.caps_rule}
- Captions Policy      : ${f.captions}
- Font Cap             : Strictly 1 font family per frame (max 2 ONLY if display + body above are paired); ZERO Drop Shadow + Outer Glow stacking.

[3. LOCKED VISUALS & MOTION — Source: ${recipe.cVisual.creator}]
- Visual Archetype     : ${v.archetype}
- Background Motif     : ${v.bg_motif} (${v.texture})
- Card Corner Radius   : ${v.card_radius}px (${v.border_style})
- Motion & Easing      : ${v.motion_feel} — enforce Fast-Out/Slow-In inertia + hierarchical staggering (Title -> Cards -> Subcopy)
- Pacing Cadence       : ${v.pacing}
- 4-Corner Safe Grid   : TL=Chapter/Phase, TR=Optional Status, BL=Location/Date, BR=Source Citation (strictly inside ${recipe.aspect === "16:9" ? "EBU R95 90%" : "9:16 Shorts/Reels UI safe zones"}).

[4. GROUND RULES & AUDIO GUARDRAILS]
- Speech-first continuity cut, locked speaker eyeline across jump cuts, punch-ins <= 115%.
- Highlight-Law SFX (zero consecutive identical hits), -14.0 LUFS / <= -2.0 dBTP pre-AAC, 1–4 kHz SBR >= 11 dB.
- Respect project audio overrides (e.g., pure Python DSP Coded-PRO SFX if Vintage Dossier PRO).
=== END CREATOR-STYLE-LOCK ===`;
  }

  function generateJson(recipe) {
    return JSON.stringify({
      schema: "creator-style-lock/v2",
      single_video_lock: true,
      engine: recipe.engine,
      aspect: recipe.aspect,
      polarity: recipe.polarity,
      sources: {
        colors: { id: recipe.cColor.id, creator: recipe.cColor.creator },
        fonts: { id: recipe.cFont.id, creator: recipe.cFont.creator },
        visuals: { id: recipe.cVisual.id, creator: recipe.cVisual.creator },
      },
      tokens: {
        canvas: recipe.palette.canvas,
        surface: recipe.palette.surface,
        ink: recipe.palette.ink,
        muted: recipe.palette.muted,
        accent_primary: recipe.palette.primary,
        accent_alert: recipe.palette.alert,
        accent_secondary: recipe.palette.secondary,
        highlighter: recipe.palette.highlighter,
      },
      typography: recipe.font,
      visuals: recipe.visual,
    }, null, 2);
  }

  function generateRemotionTs(recipe) {
    const p = recipe.palette;
    const f = recipe.font;
    const v = recipe.visual;
    return `// Generated by Creator Style Library (Single-Video Lock)
// Engine : ${recipe.engine} (${recipe.aspect})
// Colors : ${recipe.cColor.creator} (${recipe.polarity})
// Fonts  : ${recipe.cFont.creator}
// Visuals: ${recipe.cVisual.creator}

export const LOCKED_STYLE = {
  engine: ${JSON.stringify(recipe.engine)},
  aspect: ${JSON.stringify(recipe.aspect)},
  polarity: ${JSON.stringify(recipe.polarity)},
  colors: {
    canvas: ${JSON.stringify(p.canvas)},
    surface: ${JSON.stringify(p.surface)},
    ink: ${JSON.stringify(p.ink)},
    muted: ${JSON.stringify(p.muted)},
    primary: ${JSON.stringify(p.primary)},
    alert: ${JSON.stringify(p.alert)},
    secondary: ${JSON.stringify(p.secondary)},
    highlighter: ${JSON.stringify(p.highlighter)},
  },
  fonts: {
    display: ${JSON.stringify(f.display_css)},
    body: ${JSON.stringify(f.body_css)},
    weight: ${f.weight},
    tracking: ${JSON.stringify(f.tracking)},
  },
  visuals: {
    archetype: ${JSON.stringify(v.archetype)},
    bgMotif: ${JSON.stringify(v.bg_motif)},
    cardRadius: ${v.card_radius},
    borderStyle: ${JSON.stringify(v.border_style)},
  },
} as const;
`;
  }

  async function copyText(text, okMsg) {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    toast(okMsg);
  }

  function downloadFile(filename, content, mime = "text/plain;charset=utf-8") {
    const blob = new Blob([content], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  // Export crisp PNG snapshot of the current rendered stage via Canvas
  function downloadStagePng(recipe, sampleIdx) {
    const W = recipe.aspect === "9:16" ? 720 : 1280;
    const H = recipe.aspect === "9:16" ? 1280 : 720;
    const p = recipe.palette;
    const sp = recipe.samples[sampleIdx] || recipe.samples[0];
    const isDossier = recipe.engine === "Vintage Dossier PRO";
    const cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    const ctx = cv.getContext("2d");

    // Canvas backdrop
    ctx.fillStyle = isDossier ? p.deskBg : p.canvas;
    ctx.fillRect(0, 0, W, H);
    // Subtle grid
    ctx.strokeStyle = p.isLight && !isDossier ? "rgba(20,24,34,0.08)" : "rgba(255,255,255,0.07)";
    ctx.lineWidth = 1;
    for (let x = 0; x < W; x += 48) { ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x,H); ctx.stroke(); }
    for (let y = 0; y < H; y += 48) { ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(W,y); ctx.stroke(); }

    // Main Card
    const mx = W * 0.1, my = H * 0.16, cw = W * 0.8, ch = H * 0.64;
    ctx.fillStyle = isDossier ? p.paperBg : p.surface;
    ctx.beginPath();
    ctx.roundRect(mx, my, cw, ch, isDossier ? 4 : recipe.visual.card_radius);
    ctx.fill();
    ctx.fillStyle = p.primary;
    ctx.fillRect(mx, my, isDossier ? cw : 8, isDossier ? 8 : ch);

    // Kicker + Headline
    const ink = isDossier ? p.paperInk : p.ink;
    ctx.fillStyle = isDossier ? p.alert : p.primaryTextOnCanvas;
    ctx.font = `700 ${Math.round(W*0.018)}px Montserrat, Inter, sans-serif`;
    ctx.fillText(sp.kicker || "", mx + 44, my + 68);

    ctx.fillStyle = ink;
    ctx.font = `800 ${Math.round(W*0.042)}px Montserrat, Georgia, sans-serif`;
    const mainTxt = sp.title || sp.metric || sp.headline || sp.doc_title || sp.hub || sp.l3_main || recipe.cColor.creator;
    ctx.fillText(String(mainTxt).slice(0, 34), mx + 44, my + 148);

    ctx.fillStyle = isDossier ? "#475569" : p.muted;
    ctx.font = `500 ${Math.round(W*0.02)}px Inter, sans-serif`;
    const subTxt = sp.sub || sp.unit || sp.body || sp.region || sp.l3_top || "";
    ctx.fillText(String(subTxt).slice(0, 56), mx + 44, my + 206);

    // Palette bar at bottom
    const swatches = [p.canvas, p.surface, p.primary, p.alert, p.secondary, p.highlighter];
    swatches.forEach((hx, i) => {
      ctx.fillStyle = hx;
      ctx.fillRect(mx + 44 + i * 74, my + ch - 76, 60, 32);
      ctx.strokeStyle = "rgba(255,255,255,0.28)";
      ctx.strokeRect(mx + 44 + i * 74, my + ch - 76, 60, 32);
    });

    ctx.fillStyle = p.muted;
    ctx.font = `600 16px Inter, sans-serif`;
    ctx.fillText(`${recipe.engine} · Colors: ${recipe.cColor.creator} · Fonts: ${recipe.cFont.creator} · Visuals: ${recipe.cVisual.creator}`, mx, H - 42);

    cv.toBlob(blob => {
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `style-sample-${recipe.cColor.slug}-${SAMPLE_META[sampleIdx].code}.png`;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      toast("Downloaded sample PNG");
    });
  }

  // ===== BOOKMARKS =====
  function isSavedKey(key) { return state.saved.some(s => s.key === key); }
  function toggleSave(item) {
    const idx = state.saved.findIndex(s => s.key === item.key);
    if (idx >= 0) {
      state.saved.splice(idx, 1);
      toast("Removed from Saved");
    } else {
      state.saved.unshift(item);
      toast("Saved to your library");
    }
    persistSaved();
    render();
  }

  // ===== ROUTER =====
  function parseRoute() {
    const h = (location.hash || "#/").replace(/^#/, "");
    if (state.search.trim()) return { view: "search" };
    if (h === "/" || h === "") return { view: "library" };
    if (h.startsWith("/mixer")) return { view: "mixer" };
    if (h.startsWith("/saved")) return { view: "saved" };
    if (h.startsWith("/install")) return { view: "install" };
    const m = h.match(/^\/creator\/([^/]+)(?:\/(\d+))?/);
    if (m && BY_ID[m[1]]) {
      const idx = Math.max(0, Math.min(5, (parseInt(m[2] || "1", 10) || 1) - 1));
      return { view: "detail", id: m[1], sampleIdx: idx };
    }
    return { view: "library" };
  }

  function updateNavActive(view) {
    ["library","mixer","saved","install"].forEach(k => {
      const el = document.getElementById("nav-" + k);
      if (el) el.classList.toggle("active", view === k || (view === "detail" && k === "library"));
    });
  }

  // ===== VIEW 1: LIBRARY HOMEPAGE =====
  function renderLibrary(app) {
    const filtered = CREATORS.filter(c => {
      if (state.filter === "long") return c.format === "long-form";
      if (state.filter === "short") return c.format === "short-form";
      if (state.filter === "dark") return c.polarity === "dark";
      if (state.filter === "light") return c.polarity === "light";
      if (state.filter === "shotcraft") return c.default_engine === "video-shotcraft";
      if (state.filter === "dossier") return c.default_engine === "Vintage Dossier PRO";
      return true;
    });

    const heroCreators = ["dhruv-rathee-long", "johnny-harris-long", "vox-long", "cleo-abram-long"]
      .map(id => BY_ID[id]).filter(Boolean);

    app.innerHTML = `
      <section class="hero">
        <div>
          <div class="eyebrow">OPEN VIDEO STYLE SYSTEM · 32 CREATORS · 384 ENGINE SAMPLES</div>
          <h1>Library of Creator Styles</h1>
          <p class="lead">
            Never mix conflicting fonts or colors inside one video. Pick <strong>1 engine</strong> (<code>video-shotcraft</code> or <code>Vintage Dossier PRO</code>), inspect <strong>6 live visual samples</strong> for every creator, or mix <strong>Colors + Fonts + Visuals</strong> from 3 different creators — then copy one locked style prompt straight to your AI editing agent.
          </p>
          <div class="cta-row">
            <a class="btn-primary" href="#/mixer">✦ Open 3-Creator Style Mixer</a>
            <button class="btn-outline" id="open-theater">▶ Compare Shotcraft vs Dossier</button>
            <a class="btn-ghost" href="#/install">Share &amp; Install Skill →</a>
          </div>
        </div>
        <div class="hero-art">
          ${heroCreators.map((c, i) => {
            const rec = buildRecipe({ engine: c.default_engine, aspect: "16:9", polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id });
            return `<a class="hero-mini" href="#/creator/${c.id}/${i+1}" title="Preview ${esc(c.creator)}">${renderVisualSample(rec, i, { mini: true, animate: false })}</a>`;
          }).join("")}
        </div>
      </section>

      <div class="section-bar">
        <h2>Browse by creator style</h2>
        <span class="meta-muted">${filtered.length} creators shown · 6 visual samples each · No sign-in required</span>
      </div>

      <div class="filters" id="filter-pills">
        ${[
          ["all", `All (${CREATORS.length})`],
          ["long", `Long-Form 16:9 (${DATA.long_form_count})`],
          ["short", `Short-Form 9:16 (${DATA.short_form_count})`],
          ["dark", "Dark Canvas"],
          ["light", "Light Editorial"],
          ["shotcraft", "video-shotcraft"],
          ["dossier", "Vintage Dossier PRO"],
        ].map(([k, lbl]) => `<button class="pill ${state.filter===k?"active":""}" data-filter="${k}">${lbl}</button>`).join("")}
      </div>

      <div class="grid-5">
        ${filtered.map(c => {
          const rec = buildRecipe({ engine: c.default_engine, aspect: "16:9", polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id });
          const dots = [rec.palette.canvas, rec.palette.primary, rec.palette.alert];
          return `
            <a class="tile" href="#/creator/${c.id}/1">
              <div class="thumb">
                ${renderVisualSample(rec, 0, { mini: true, animate: false })}
              </div>
              <h3>
                <span>${esc(c.creator)}</span>
                <span class="tile-swatches">${dots.map(d => `<span class="tile-dot" style="background:${d}"></span>`).join("")}</span>
              </h3>
              <div class="sub"><span class="sub-tag">${c.aspect} · ${c.default_engine === "Vintage Dossier PRO" ? "Dossier" : "Shotcraft"}</span>${esc(c.niche)}</div>
            </a>`;
        }).join("")}
      </div>
    `;

    app.querySelectorAll("#filter-pills button").forEach(btn => {
      btn.addEventListener("click", () => {
        state.filter = btn.dataset.filter;
        render();
      });
    });
    document.getElementById("open-theater")?.addEventListener("click", openTheater);
  }

  // ===== VIEW 2: CREATOR MASTER-DETAIL (Zane Hoyer 2.15fr / 1fr + 6-Sample Playlist) =====
  function renderDetail(app, id, sampleIdx) {
    const c = BY_ID[id];
    const engine = state.detailEngine || c.default_engine;
    const aspect = state.detailAspect || c.aspect;
    const rec = buildRecipe({ engine, aspect, polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id });
    const meta = SAMPLE_META[sampleIdx];
    const saveKey = `creator:${c.id}:${engine}`;
    const saved = isSavedKey(saveKey);
    const promptText = state.promptTab === "json" ? generateJson(rec) : state.promptTab === "ts" ? generateRemotionTs(rec) : generatePrompt(rec);

    app.innerHTML = `
      <div class="detail-head">
        <div>
          <a class="crumb" href="#/">← All 32 styles</a>
          <h1>${esc(c.creator)} <span style="font-size:0.42em;font-weight:650;color:var(--lav);vertical-align:middle;">${c.aspect}</span></h1>
          <div class="meta-muted" style="margin-top:6px;">${esc(c.niche)} · ${esc(c.color_family)}</div>
        </div>
        <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;">
          <div class="engine-switch" role="group" aria-label="Choose visual engine">
            <button class="${engine==="video-shotcraft"?"active":""}" data-eng="video-shotcraft">video-shotcraft</button>
            <button class="${engine==="Vintage Dossier PRO"?"active":""}" data-eng="Vintage Dossier PRO">Vintage Dossier PRO</button>
          </div>
          <div class="engine-switch" role="group" aria-label="Choose aspect ratio">
            <button class="${aspect==="16:9"?"active":""}" data-asp="16:9">16:9</button>
            <button class="${aspect==="9:16"?"active":""}" data-asp="9:16">9:16</button>
          </div>
        </div>
      </div>

      <div class="detail-grid">
        <div>
          <div class="stage-shell">
            <div class="stage-canvas ${aspect==="9:16"?"portrait-frame":""}" id="live-stage" data-k="${state.animKey}">
              ${renderVisualSample(rec, sampleIdx, { mini: false, animate: true })}
            </div>
          </div>

          <div class="infobar">
            <span class="infobar-tag">VISUAL SAMPLE ${meta.code} OF 06 · ${esc(engine)} · SINGLE-VIDEO LOCK</span>
            <span class="infobar-actions">
              <button id="btn-replay">↻ Replay motion</button>
              <button id="btn-png">↓ Save PNG</button>
            </span>
          </div>

          <div class="title-row">
            <h2>${esc(meta.name)}</h2>
            <button class="bookmark-btn" id="btn-bookmark" aria-pressed="${saved}" title="Save to library">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="${saved?"currentColor":"none"}" stroke="currentColor" stroke-width="2"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>
            </button>
          </div>
          <p class="summary-copy">${esc(meta.role)} — rendered strictly with <strong>${esc(c.creator)}'s 1 color palette</strong> and <strong>1 font system (${esc(rec.font.label)})</strong> so every frame across the video stays unmistakably cohesive.</p>

          <div class="spec-strip">
            <span class="lock-chip">✓ 1 Palette · ${rec.palette.canvasContrast}:1 WCAG</span>
            ${[
              ["60% Canvas", rec.palette.canvas],
              ["30% Surface", rec.palette.surface],
              ["Primary", rec.palette.primary],
              ["Alert", rec.palette.alert],
              ["Highlight", rec.palette.highlighter],
            ].map(([lbl, hx]) => `
              <button class="swatch-chip" data-hex="${hx}" title="Click to copy ${hx}">
                <span class="swatch-box" style="background:${hx};"></span>
                <span>${lbl} ${hx}</span>
              </button>`).join("")}
          </div>

          <div class="cta-row">
            <button class="btn-primary" id="btn-copy-agent">📋 Copy Style for AI Agent</button>
            <button class="btn-outline" id="btn-open-mixer">✦ Customize in 3-Creator Mixer</button>
            <button class="btn-ghost" id="btn-send-color">Use Colors</button>
            <button class="btn-ghost" id="btn-send-font">Use Fonts</button>
            <button class="btn-ghost" id="btn-send-visual">Use Visuals</button>
          </div>

          <details class="prompt-box" open>
            <summary>
              <span>AI Agent Style Lock Prompt &amp; Tokens</span>
              <span class="meta-muted">Paste straight to any agent with the skill installed ▾</span>
            </summary>
            <div class="prompt-tabs">
              <button class="${state.promptTab==="prompt"?"active":""}" data-ptab="prompt">AI Agent Prompt (.md)</button>
              <button class="${state.promptTab==="json"?"active":""}" data-ptab="json">JSON (style-lock.json)</button>
              <button class="${state.promptTab==="ts"?"active":""}" data-ptab="ts">Remotion TS</button>
            </div>
            <pre class="prompt-pre" id="prompt-code">${esc(promptText)}</pre>
            <div class="prompt-foot">
              <span class="meta-muted">Enforces 1 engine · 1 palette · 1 font system across 100% of scenes</span>
              <div style="display:flex;gap:12px;">
                <button class="btn-ghost" id="btn-copy-code">Copy active tab</button>
                <button class="btn-ghost" id="btn-dl-code">↓ Download file</button>
              </div>
            </div>
          </details>
        </div>

        <aside>
          <div class="playlist-head">
            <h3>Visual Samples</h3>
            <span class="meta-muted">${sampleIdx + 1} of 6</span>
          </div>
          <div class="playlist">
            ${SAMPLE_META.map(m => `
              <a class="pl-row ${m.idx===sampleIdx?"active":""}" href="#/creator/${c.id}/${m.idx+1}">
                <span class="pl-num">${m.code}</span>
                <div class="pl-mini">${renderVisualSample(rec, m.idx, { mini: true, animate: false })}</div>
                <div>
                  <div class="pl-title">${esc(m.name)}</div>
                  <div class="pl-sub">${esc(engine)}</div>
                </div>
                <span class="pl-icon">${m.idx===sampleIdx?"▶":"•"}</span>
              </a>`).join("")}
          </div>
        </aside>
      </div>
    `;

    app.querySelectorAll("[data-eng]").forEach(b => b.addEventListener("click", () => { state.detailEngine = b.dataset.eng; render(); }));
    app.querySelectorAll("[data-asp]").forEach(b => b.addEventListener("click", () => { state.detailAspect = b.dataset.asp; render(); }));
    app.querySelectorAll("[data-hex]").forEach(b => b.addEventListener("click", () => copyText(b.dataset.hex, `Copied ${b.dataset.hex}`)));
    app.querySelectorAll("[data-ptab]").forEach(b => b.addEventListener("click", () => { state.promptTab = b.dataset.ptab; render(); }));

    document.getElementById("btn-replay")?.addEventListener("click", () => { state.animKey++; render(); });
    document.getElementById("btn-png")?.addEventListener("click", () => downloadStagePng(rec, sampleIdx));
    document.getElementById("btn-bookmark")?.addEventListener("click", () => toggleSave({
      key: saveKey, kind: "creator", title: `${c.creator} (${engine})`,
      sub: `${c.aspect} · ${c.color_family}`,
      recipe: { engine, aspect, polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id },
      href: `#/creator/${c.id}/1`,
    }));
    document.getElementById("btn-copy-agent")?.addEventListener("click", () => copyText(generatePrompt(rec), "Copied Single-Video Style Lock for AI Agent!"));
    document.getElementById("btn-copy-code")?.addEventListener("click", () => copyText(promptText, "Copied to clipboard"));
    document.getElementById("btn-dl-code")?.addEventListener("click", () => {
      const ext = state.promptTab === "json" ? "json" : state.promptTab === "ts" ? "ts" : "txt";
      downloadFile(`style-lock-${c.slug}.${ext}`, promptText);
      toast(`Downloaded style-lock-${c.slug}.${ext}`);
    });
    document.getElementById("btn-open-mixer")?.addEventListener("click", () => {
      Object.assign(state.mixer, { engine, aspect, polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id, sampleIdx });
      persistMixer();
      location.hash = "#/mixer";
    });
    document.getElementById("btn-send-color")?.addEventListener("click", () => { state.mixer.colorId = c.id; persistMixer(); toast(`Set Mixer Colors → ${c.creator}`); });
    document.getElementById("btn-send-font")?.addEventListener("click", () => { state.mixer.fontId = c.id; persistMixer(); toast(`Set Mixer Fonts → ${c.creator}`); });
    document.getElementById("btn-send-visual")?.addEventListener("click", () => { state.mixer.visualId = c.id; persistMixer(); toast(`Set Mixer Visuals → ${c.creator}`); });
  }

  // ===== VIEW 3: 3-CREATOR STUDIO MIXER =====
  function renderMixer(app) {
    const m = state.mixer;
    const rec = buildRecipe(m);
    const meta = SAMPLE_META[m.sampleIdx] || SAMPLE_META[0];
    const promptText = state.promptTab === "json" ? generateJson(rec) : state.promptTab === "ts" ? generateRemotionTs(rec) : generatePrompt(rec);
    const comboKey = `mix:${m.engine}:${m.aspect}:${m.polarity}:${m.colorId}:${m.fontId}:${m.visualId}`;
    const saved = isSavedKey(comboKey);

    const optHtml = selectedId => CREATORS.map(c =>
      `<option value="${c.id}" ${c.id===selectedId?"selected":""}>${esc(c.creator)} (${c.aspect} · ${c.polarity})</option>`
    ).join("");

    const presets = [
      { name: "Dhruv Pure Shotcraft", engine:"video-shotcraft", aspect:"16:9", polarity:"dark", colorId:"dhruv-rathee-long", fontId:"dhruv-rathee-long", visualId:"dhruv-rathee-long" },
      { name: "Johnny Harris Pure Dossier", engine:"Vintage Dossier PRO", aspect:"16:9", polarity:"light", colorId:"johnny-harris-long", fontId:"johnny-harris-long", visualId:"johnny-harris-long" },
      { name: "Dhruv Colors + Lemmino Font + Nitish Dossier", engine:"Vintage Dossier PRO", aspect:"16:9", polarity:"dark", colorId:"dhruv-rathee-long", fontId:"lemmino-long", visualId:"nitish-rajput-long" },
      { name: "Vox Colors + Montserrat Font + Think School Shotcraft", engine:"video-shotcraft", aspect:"16:9", polarity:"light", colorId:"vox-long", fontId:"dhruv-rathee-long", visualId:"think-school-long" },
      { name: "Magnates Noir + Cinzel Font + Johnny Dossier", engine:"Vintage Dossier PRO", aspect:"16:9", polarity:"dark", colorId:"magnatesmedia-long", fontId:"lemmino-long", visualId:"johnny-harris-long" },
      { name: "Varun Mayya Colors + Space Grotesk + Cleo Shorts", engine:"video-shotcraft", aspect:"9:16", polarity:"dark", colorId:"varun-mayya-short", fontId:"cleo-abram-long", visualId:"cleo-abram-short" },
    ];

    app.innerHTML = `
      <div class="detail-head" style="padding-bottom:14px;">
        <div>
          <div class="eyebrow" style="margin-bottom:6px;">SINGLE-VIDEO STYLE COMPOSER</div>
          <h1>3-Creator Style Mixer</h1>
          <div class="meta-muted" style="margin-top:6px;">Choose <strong>1 engine</strong> plus independent <strong>Colors (Creator A)</strong>, <strong>Fonts (Creator B)</strong>, and <strong>Visuals (Creator C)</strong> — locked uniformly across 100% of your video so every frame stays cohesive.</div>
        </div>
        <div class="cta-row">
          <button class="btn-primary" id="mix-copy-top">📋 Copy Style for AI Agent</button>
          <button class="btn-outline" id="mix-save">${saved?"★ Saved Combo":"☆ Save Custom Combo"}</button>
        </div>
      </div>

      <div class="mixer-top-controls">
        <div class="control-group">
          <span class="control-label">1. Visual Engine</span>
          <div class="engine-switch">
            <button class="${m.engine==="video-shotcraft"?"active":""}" data-meng="video-shotcraft">video-shotcraft (Motion Graphics)</button>
            <button class="${m.engine==="Vintage Dossier PRO"?"active":""}" data-meng="Vintage Dossier PRO">Vintage Dossier PRO (Archival &amp; Maps)</button>
          </div>
        </div>
        <div class="control-group">
          <span class="control-label">Format</span>
          <div class="engine-switch">
            <button class="${m.aspect==="16:9"?"active":""}" data-masp="16:9">16:9 Long-Form</button>
            <button class="${m.aspect==="9:16"?"active":""}" data-masp="9:16">9:16 Shorts</button>
          </div>
          <span class="control-label">Canvas</span>
          <div class="engine-switch">
            <button class="${m.polarity==="default"?"active":""}" data-mpol="default">Default</button>
            <button class="${m.polarity==="dark"?"active":""}" data-mpol="dark">Dark</button>
            <button class="${m.polarity==="light"?"active":""}" data-mpol="light">Light</button>
          </div>
        </div>
      </div>

      <div class="mixer-panel">
        <div class="slot-card">
          <div class="slot-head">
            <span class="slot-label">Slot A · Colors (60-30-10)</span>
            <button class="btn-ghost" id="sync-all-a" style="padding:3px 8px;font-size:11.5px;white-space:nowrap;">Sync All</button>
          </div>
          <select id="sel-color">${optHtml(m.colorId)}</select>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            ${[rec.palette.canvas, rec.palette.surface, rec.palette.primary, rec.palette.alert, rec.palette.highlighter].map(hx =>
              `<span class="swatch-chip" style="padding:3px 7px;font-size:11px;"><span class="swatch-box" style="background:${hx};width:12px;height:12px;"></span>${hx}</span>`
            ).join("")}
          </div>
          <div class="slot-meta">${esc(rec.cColor.color_family)}</div>
        </div>

        <div class="slot-card">
          <div class="slot-head">
            <span class="slot-label">Slot B · Fonts &amp; Type</span>
            <span class="meta-muted" style="font-size:11.5px;white-space:nowrap;">WCAG ${rec.palette.canvasContrast}:1</span>
          </div>
          <select id="sel-font">${optHtml(m.fontId)}</select>
          <div style="padding:8px 11px;border-radius:8px;background:#0b0712;border:1px solid var(--line);font-family:${rec.font.display_css};font-size:18px;font-weight:${rec.font.weight};letter-spacing:${rec.font.tracking};color:var(--ink);">
            Aa Bb · 91,00,000
          </div>
          <div class="slot-meta">${esc(rec.font.label)} · ${esc(rec.font.caps_rule)}</div>
        </div>

        <div class="slot-card">
          <div class="slot-head">
            <span class="slot-label">Slot C · Visuals &amp; Motion</span>
            <span class="meta-muted" style="font-size:11.5px;white-space:nowrap;">r=${rec.visual.card_radius}px</span>
          </div>
          <select id="sel-visual">${optHtml(m.visualId)}</select>
          <div class="slot-meta"><strong>${esc(rec.visual.archetype)}</strong><br/>${esc(rec.visual.motion_feel)}</div>
        </div>
      </div>

      <div class="preset-bar">
        <span class="control-label">Quick Combos:</span>
        ${presets.map((pr, i) => `<button class="pill" data-preset="${i}">${esc(pr.name)}</button>`).join("")}
      </div>

      <div class="detail-grid">
        <div>
          <div class="stage-shell">
            <div class="stage-canvas ${m.aspect==="9:16"?"portrait-frame":""}" data-k="${state.animKey}">
              ${renderVisualSample(rec, m.sampleIdx, { mini: false, animate: true })}
            </div>
          </div>

          <div class="infobar">
            <span class="infobar-tag">LIVE COMPOSITE · SAMPLE ${meta.code} OF 06 · ${esc(m.engine)}</span>
            <span class="infobar-actions">
              <button id="mix-replay">↻ Replay motion</button>
              <button id="mix-png">↓ Save PNG</button>
            </span>
          </div>

          <div class="spec-strip">
            <span class="lock-chip">✓ 1 Engine: ${esc(m.engine)}</span>
            <span class="lock-chip">✓ 1 Palette: ${esc(rec.cColor.creator)}</span>
            <span class="lock-chip">✓ 1 Font: ${esc(rec.cFont.creator)}</span>
            <span class="lock-chip">✓ 1 Visual System: ${esc(rec.cVisual.creator)}</span>
          </div>

          <details class="prompt-box" open>
            <summary>
              <span>Generated AI Agent Style Lock Prompt</span>
              <span class="meta-muted">Copy &amp; paste directly into your AI agent ▾</span>
            </summary>
            <div class="prompt-tabs">
              <button class="${state.promptTab==="prompt"?"active":""}" data-mptab="prompt">AI Agent Prompt (.md)</button>
              <button class="${state.promptTab==="json"?"active":""}" data-mptab="json">JSON (style-lock.json)</button>
              <button class="${state.promptTab==="ts"?"active":""}" data-mptab="ts">Remotion TS</button>
            </div>
            <pre class="prompt-pre">${esc(promptText)}</pre>
            <div class="prompt-foot">
              <span class="meta-muted">Single-Video Enforcement active — agent will never mix other creators' fonts or colors</span>
              <div style="display:flex;gap:12px;">
                <button class="btn-primary" id="mix-copy-btn" style="padding:7px 14px;font-size:12.5px;">Copy active tab</button>
                <button class="btn-outline" id="mix-dl-btn" style="padding:6px 12px;font-size:12.5px;">↓ Download</button>
              </div>
            </div>
          </details>
        </div>

        <aside>
          <div class="playlist-head">
            <h3>All 6 Video Visuals</h3>
            <span class="meta-muted">${m.sampleIdx + 1} of 6</span>
          </div>
          <div class="playlist">
            ${SAMPLE_META.map(sm => `
              <button class="pl-row ${sm.idx===m.sampleIdx?"active":""}" data-msample="${sm.idx}">
                <span class="pl-num">${sm.code}</span>
                <div class="pl-mini">${renderVisualSample(rec, sm.idx, { mini: true, animate: false })}</div>
                <div>
                  <div class="pl-title">${esc(sm.name)}</div>
                  <div class="pl-sub">${esc(rec.cColor.creator)} × ${esc(rec.cFont.creator)}</div>
                </div>
                <span class="pl-icon">${sm.idx===m.sampleIdx?"▶":"•"}</span>
              </button>`).join("")}
          </div>
        </aside>
      </div>
    `;

    app.querySelectorAll("[data-meng]").forEach(b => b.addEventListener("click", () => { m.engine = b.dataset.meng; persistMixer(); render(); }));
    app.querySelectorAll("[data-masp]").forEach(b => b.addEventListener("click", () => { m.aspect = b.dataset.masp; persistMixer(); render(); }));
    app.querySelectorAll("[data-mpol]").forEach(b => b.addEventListener("click", () => { m.polarity = b.dataset.mpol; persistMixer(); render(); }));
    app.querySelectorAll("[data-msample]").forEach(b => b.addEventListener("click", () => { m.sampleIdx = Number(b.dataset.msample); persistMixer(); render(); }));
    app.querySelectorAll("[data-mptab]").forEach(b => b.addEventListener("click", () => { state.promptTab = b.dataset.mptab; render(); }));
    app.querySelectorAll("[data-preset]").forEach(b => b.addEventListener("click", () => {
      const pr = presets[Number(b.dataset.preset)];
      Object.assign(m, { engine: pr.engine, aspect: pr.aspect, polarity: pr.polarity, colorId: pr.colorId, fontId: pr.fontId, visualId: pr.visualId });
      persistMixer();
      toast(`Loaded preset: ${pr.name}`);
      render();
    }));

    document.getElementById("sel-color")?.addEventListener("change", e => { m.colorId = e.target.value; persistMixer(); render(); });
    document.getElementById("sel-font")?.addEventListener("change", e => { m.fontId = e.target.value; persistMixer(); render(); });
    document.getElementById("sel-visual")?.addEventListener("change", e => { m.visualId = e.target.value; persistMixer(); render(); });
    document.getElementById("sync-all-a")?.addEventListener("click", () => { m.fontId = m.colorId; m.visualId = m.colorId; persistMixer(); toast("Locked Colors, Fonts & Visuals to 1 Creator"); render(); });
    document.getElementById("mix-replay")?.addEventListener("click", () => { state.animKey++; render(); });
    document.getElementById("mix-png")?.addEventListener("click", () => downloadStagePng(rec, m.sampleIdx));
    document.getElementById("mix-copy-top")?.addEventListener("click", () => copyText(generatePrompt(rec), "Copied Style Lock Prompt for AI Agent!"));
    document.getElementById("mix-copy-btn")?.addEventListener("click", () => copyText(promptText, "Copied to clipboard"));
    document.getElementById("mix-dl-btn")?.addEventListener("click", () => {
      const ext = state.promptTab === "json" ? "json" : state.promptTab === "ts" ? "ts" : "txt";
      downloadFile(`custom-style-lock.${ext}`, promptText);
    });
    document.getElementById("mix-save")?.addEventListener("click", () => toggleSave({
      key: comboKey,
      kind: "mix",
      title: rec.isSingleCreator ? `${rec.cColor.creator} (${m.engine})` : `${rec.cColor.creator} + ${rec.cFont.creator} + ${rec.cVisual.creator}`,
      sub: `${m.engine} · ${m.aspect} · ${rec.polarity}`,
      recipe: { ...m },
      href: "#/mixer",
    }));
  }

  // ===== VIEW 4: SAVED BOOKMARKS =====
  function renderSaved(app) {
    app.innerHTML = `
      <div class="detail-head">
        <div>
          <div class="eyebrow">YOUR BOOKMARKS</div>
          <h1>Saved Styles &amp; Combos</h1>
          <div class="meta-muted" style="margin-top:6px;">${state.saved.length} saved style${state.saved.length===1?"":"s"} stored locally in your browser</div>
        </div>
        <a class="btn-primary" href="#/mixer">✦ Create New 3-Creator Combo</a>
      </div>
      ${state.saved.length === 0 ? `
        <div class="info-card" style="text-align:center;padding:48px 24px;">
          <h3>No saved styles yet</h3>
          <p>Click the bookmark icon on any creator page or click <strong>Save Custom Combo</strong> inside the 3-Creator Mixer to keep your favorite video locks here.</p>
          <a class="btn-primary" href="#/" style="margin-top:10px;">Browse 32 Creators →</a>
        </div>
      ` : `
        <div class="grid-5">
          ${state.saved.map((item, i) => {
            const rec = buildRecipe(item.recipe);
            return `
              <div class="tile" data-saved-open="${i}">
                <div class="thumb">
                  ${renderVisualSample(rec, 0, { mini: true, animate: false })}
                </div>
                <h3>
                  <span>${esc(item.title)}</span>
                  <button class="btn-ghost" data-saved-copy="${i}" style="padding:2px 7px;font-size:11px;">Copy</button>
                </h3>
                <div class="sub"><span class="sub-tag">${esc(item.recipe.engine === "Vintage Dossier PRO" ? "Dossier" : "Shotcraft")}</span>${esc(item.sub)}</div>
              </div>`;
          }).join("")}
        </div>
      `}
    `;
    app.querySelectorAll("[data-saved-open]").forEach(card => {
      card.addEventListener("click", e => {
        if (e.target.closest("[data-saved-copy]")) return;
        const item = state.saved[Number(card.dataset.savedOpen)];
        if (item.kind === "mix") {
          Object.assign(state.mixer, item.recipe);
          persistMixer();
          location.hash = "#/mixer";
        } else {
          state.detailEngine = item.recipe.engine;
          location.hash = item.href;
        }
      });
    });
    app.querySelectorAll("[data-saved-copy]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const item = state.saved[Number(btn.dataset.savedCopy)];
        copyText(generatePrompt(buildRecipe(item.recipe)), "Copied Style Lock Prompt for AI Agent!");
      });
    });
  }

  // ===== VIEW 5: LIVE SEARCH =====
  function renderSearch(app) {
    const q = state.search.trim().toLowerCase();
    const hits = CREATORS.filter(c =>
      [c.creator, c.niche, c.color_family, c.typography.label, c.visuals.archetype, c.format, c.default_engine]
        .join(" ").toLowerCase().includes(q)
    );
    app.innerHTML = `
      <div class="section-bar" style="margin-top:26px;">
        <h2>Search results for “${esc(state.search)}”</h2>
        <span class="meta-muted">${hits.length} matching creator${hits.length===1?"":"s"} · Press Esc to clear</span>
      </div>
      ${hits.length === 0 ? `<div class="info-card"><p>No creator matched “${esc(state.search)}”. Try searching <strong>navy</strong>, <strong>newsprint</strong>, <strong>Montserrat</strong>, <strong>Playfair</strong>, <strong>9:16</strong>, or <strong>Dossier</strong>.</p></div>` : `
        <div class="grid-5">
          ${hits.map(c => {
            const rec = buildRecipe({ engine: c.default_engine, aspect: "16:9", polarity: "default", colorId: c.id, fontId: c.id, visualId: c.id });
            return `
              <a class="tile" href="#/creator/${c.id}/1" data-clear-search="1">
                <div class="thumb">
                  ${renderVisualSample(rec, 0, { mini: true, animate: false })}
                </div>
                <h3>${esc(c.creator)}</h3>
                <div class="sub"><span class="sub-tag">${c.aspect} · ${c.default_engine === "Vintage Dossier PRO" ? "Dossier" : "Shotcraft"}</span>${esc(c.niche)} · ${esc(c.typography.label)}</div>
              </a>`;
          }).join("")}
        </div>`}
    `;
    app.querySelectorAll("[data-clear-search]").forEach(a => a.addEventListener("click", () => {
      state.search = "";
      document.getElementById("search-input").value = "";
    }));
  }

  // ===== VIEW 6: PUBLIC INSTALL & SHARE SKILL GUIDE =====
  function renderInstall(app) {
    app.innerHTML = `
      <div class="detail-head">
        <div>
          <div class="eyebrow">OPEN &amp; SHAREABLE FOR EVERYONE</div>
          <h1>Install the AI Video Editing Skills</h1>
          <div class="meta-muted" style="margin-top:6px;">Anyone can install <code>creator-style-motion</code> + <code>editing-ground-rules</code> into their AI coding/editing agent, then paste any copied Style Lock from this library.</div>
        </div>
        <a class="btn-primary" href="#/mixer">✦ Pick &amp; Copy a Style Now</a>
      </div>

      <div class="install-grid">
        <div class="info-card">
          <h3>1. Install the Skill Pack (Antigravity / Claude Code / Cursor / Codex)</h3>
          <p>Copy the portable <code>skill-pack/skills/</code> folders into your agent's global skills directory — zero private local paths or paid API keys required:</p>
          <div class="code-block"># Antigravity (Windows / macOS / Linux)
cp -r skill-pack/skills/creator-style-motion   ~/.gemini/config/skills/
cp -r skill-pack/skills/editing-ground-rules   ~/.gemini/config/skills/

# Claude Code / Codex / Cursor
cp -r skill-pack/skills/creator-style-motion   ~/.claude/skills/
cp -r skill-pack/skills/editing-ground-rules   ~/.claude/skills/</div>
        </div>

        <div class="info-card">
          <h3>2. Paste Any Copied Style Straight to Your AI Agent</h3>
          <p>Browse the <strong>Library</strong> or build a custom 3-creator recipe in the <strong>3-Creator Mixer</strong>, click <strong>Copy Style for AI Agent</strong>, and send it with your footage path:</p>
          <div class="code-block">Edit my talking-head video at ./footage/intro/ using the
CREATOR-STYLE-LOCK below. Follow editing-ground-rules strictly:
1 engine, 1 color palette, 1 font system across 100% of scenes.

[Paste copied CREATOR-STYLE-LOCK block here]</div>
        </div>

        <div class="info-card">
          <h3>3. Host Your Own Public Library Webpage (60 Seconds)</h3>
          <p>This entire library is a <strong>single zero-dependency <code>index.html</code> file</strong>. Publish it publicly for free on GitHub Pages, Vercel, or Cloudflare Pages:</p>
          <div class="code-block"># Option A: GitHub Pages
git init &amp;&amp; git add index.html catalog_public.json skill-pack/ README.md
git commit -m "Publish Creator Style Library"
git push origin main   # Enable Settings -> Pages -> main / root

# Option B: Preview locally on any machine
python -m http.server 8080   # Open http://localhost:8080</div>
        </div>

        <div class="info-card">
          <h3>4. Why Single-System Lock Beats Mixing Styles</h3>
          <ul>
            <li><strong>1 Visual Engine:</strong> Choose <code>video-shotcraft</code> (clean modern motion graphics, Bento grids, charts) <em>or</em> <code>Vintage Dossier PRO</code> (tactile tabletop, maps, archival paper cards).</li>
            <li><strong>1 Color Palette (60-30-10):</strong> Hold one dominant polarity &amp; semantic accent pair from start to finish so viewers never feel visual whiplash.</li>
            <li><strong>1 Font System:</strong> Even if you borrow Colors from Creator A, Fonts from Creator B, and Visuals from Creator C, that unified recipe stays locked across every single frame.</li>
          </ul>
        </div>
      </div>
    `;
  }

  // ===== ENGINE COMPARISON THEATER DIALOG =====
  function openTheater() {
    const dlg = document.getElementById("theater");
    const selC = document.getElementById("theater-creator");
    if (!selC.options.length) {
      selC.innerHTML = CREATORS.map(c => `<option value="${c.id}">${esc(c.creator)} (${c.aspect})</option>`).join("");
      selC.value = "dhruv-rathee-long";
    }
    const drawTheater = () => {
      const cid = selC.value;
      const sidx = Number(document.getElementById("theater-scene").value);
      const rShot = buildRecipe({ engine: "video-shotcraft", aspect: "16:9", polarity: "default", colorId: cid, fontId: cid, visualId: cid });
      const rDoss = buildRecipe({ engine: "Vintage Dossier PRO", aspect: "16:9", polarity: "default", colorId: cid, fontId: cid, visualId: cid });
      document.getElementById("theater-body").innerHTML = `
        <div class="dlg-col">
          <h4><span>video-shotcraft</span><span class="meta-muted">Pure Motion Graphics</span></h4>
          <div class="stage-shell">${renderVisualSample(rShot, sidx, { mini: false, animate: true })}</div>
        </div>
        <div class="dlg-col">
          <h4><span>Vintage Dossier PRO</span><span class="meta-muted">Tactile Archival &amp; Cartography</span></h4>
          <div class="stage-shell">${renderVisualSample(rDoss, sidx, { mini: false, animate: true })}</div>
        </div>
      `;
      requestAnimationFrame(syncScales);
    };
    selC.onchange = drawTheater;
    document.getElementById("theater-scene").onchange = drawTheater;
    document.getElementById("theater-open-mixer").onclick = () => {
      const cid = selC.value;
      Object.assign(state.mixer, { colorId: cid, fontId: cid, visualId: cid, sampleIdx: Number(document.getElementById("theater-scene").value) });
      persistMixer();
      dlg.close();
      location.hash = "#/mixer";
    };
    dlg.showModal();
    drawTheater();
  }
  document.getElementById("close-theater").addEventListener("click", () => document.getElementById("theater").close());
  document.getElementById("theater").addEventListener("click", e => { if (e.target.id === "theater") e.target.close(); });

  // ===== MAIN RENDER LOOP =====
  function render() {
    const app = document.getElementById("app");
    const r = parseRoute();
    updateNavActive(r.view);
    if (r.view === "search") renderSearch(app);
    else if (r.view === "library") renderLibrary(app);
    else if (r.view === "detail") renderDetail(app, r.id, r.sampleIdx);
    else if (r.view === "mixer") renderMixer(app);
    else if (r.view === "saved") renderSaved(app);
    else if (r.view === "install") renderInstall(app);
    requestAnimationFrame(syncScales);
  }
  window.addEventListener("resize", syncScales);

  // Events & keyboard shortcuts
  window.addEventListener("hashchange", () => {
    state.detailEngine = null;
    state.detailAspect = null;
    render();
    window.scrollTo({ top: 0, behavior: "instant" });
  });

  const searchEl = document.getElementById("search-input");
  searchEl.addEventListener("input", e => { state.search = e.target.value; render(); });

  window.addEventListener("keydown", e => {
    if (e.key === "/" && document.activeElement !== searchEl && document.activeElement?.tagName !== "SELECT") {
      e.preventDefault();
      searchEl.focus();
    } else if (e.key === "Escape" && state.search) {
      state.search = "";
      searchEl.value = "";
      searchEl.blur();
      render();
    } else if ((e.key === "ArrowRight" || e.key === "ArrowLeft") && document.activeElement?.tagName !== "INPUT" && document.activeElement?.tagName !== "SELECT") {
      const r = parseRoute();
      const delta = e.key === "ArrowRight" ? 1 : -1;
      if (r.view === "detail") {
        const next = (r.sampleIdx + delta + 6) % 6;
        location.hash = `#/creator/${r.id}/${next + 1}`;
      } else if (r.view === "mixer") {
        state.mixer.sampleIdx = (state.mixer.sampleIdx + delta + 6) % 6;
        persistMixer();
        render();
      }
    }
  });

  render();
})();
</script>
</body>
</html>
"""

catalog_str = json.dumps(CATALOG, ensure_ascii=False).replace("</script>", "<\\/script>")
html_out = HTML_TEMPLATE.replace("__CATALOG_JSON__", catalog_str)

out_index = BASE / "index.html"
out_index.write_text(html_out, encoding="utf-8")

# Always update the bundled skill-pack copy inside this repository
pack_lib_dir = BASE / "skill-pack" / "skills" / "creator-style-motion" / "library"
pack_lib_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(out_index, pack_lib_dir / "index.html")
shutil.copy2(BASE / "catalog_public.json", pack_lib_dir / "catalog_public.json")

# Also mirror into the user's installed Antigravity skill if present
skill_lib_dir = Path.home() / ".gemini" / "config" / "skills" / "creator-style-motion" / "library"
if skill_lib_dir.parent.exists():
    skill_lib_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(out_index, skill_lib_dir / "index.html")
    shutil.copy2(BASE / "catalog_public.json", skill_lib_dir / "catalog_public.json")
    print(f"BUILT {out_index} ({len(html_out)/1024:.1f} KB) + synced to {pack_lib_dir} & {skill_lib_dir}")
else:
    print(f"BUILT {out_index} ({len(html_out)/1024:.1f} KB) + synced to {pack_lib_dir}")
