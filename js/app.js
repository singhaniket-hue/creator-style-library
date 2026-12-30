/* ============================================================================
   Creator Style Library — 3D ScrollCraft Interactive Studio App
   Wires untouched ScrollCraft engine + 3D Hero World + 99 Unique 60fps
   Per-YouTuber Animations + 3-Creator Mixer + AI Agent Style Lock Export
   ========================================================================== */
(() => {
  'use strict';

  const DATA = window.CREATOR_STYLE_CATALOG;
  const CREATORS = DATA.creators;
  const BY_ID = Object.fromEntries(CREATORS.map(c => [c.id, c]));

  const STORAGE_KEY = 'csl_saved_v3';
  const MIXER_KEY = 'csl_mixer_v3';

  const state = {
    filter: 'all',
    search: '',
    detailEngine: null,
    detailAspect: null,
    promptTab: 'prompt',
    paused: false,
    speed: 1,
    duelCreatorId: 'dhruv-rathee-long',
    saved: JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]'),
    mixer: Object.assign({
      engine: 'video-shotcraft',
      aspect: '16:9',
      polarity: 'default',
      colorId: 'dhruv-rathee-long',
      fontId: 'dhruv-rathee-long',
      visualId: 'dhruv-rathee-long',
      animIdx: 0,
    }, JSON.parse(localStorage.getItem(MIXER_KEY) || '{}')),
  };

  let scInstance = null;
  let hero3dTeardown = null;

  function persistSaved() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state.saved));
    document.getElementById('saved-count').textContent = String(state.saved.length);
  }
  function persistMixer() {
    localStorage.setItem(MIXER_KEY, JSON.stringify(state.mixer));
  }
  document.getElementById('saved-count').textContent = String(state.saved.length);

  let toastTimer = null;
  function toast(msg) {
    const el = document.getElementById('notice');
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  function esc(s) {
    return String(s ?? '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
  }

  function hexToRgb(hex) {
    const h = String(hex || '#111827').replace('#', '');
    const f = h.length === 3 ? h.split('').map(x => x + x).join('') : h.slice(0, 6);
    return [parseInt(f.slice(0, 2), 16) || 16, parseInt(f.slice(2, 4), 16) || 20, parseInt(f.slice(4, 6), 16) || 32];
  }
  function relLum(hex) {
    const [r, g, b] = hexToRgb(hex).map(v => {
      const c = v / 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }
  function wcag(h1, h2) {
    const l1 = relLum(h1), l2 = relLum(h2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }
  function bestInk(bgHex, darkInk = '#12151E', lightInk = '#F4F6FA') {
    return wcag(bgHex, darkInk) >= wcag(bgHex, lightInk) ? darkInk : lightInk;
  }

  function buildRecipe({ engine, aspect, polarity, colorId, fontId, visualId }) {
    const cColor = BY_ID[colorId] || CREATORS[0];
    const cFont = BY_ID[fontId] || cColor;
    const cVisual = BY_ID[visualId] || cColor;
    const pol = polarity === 'default' ? cColor.polarity : polarity;
    const isLight = pol === 'light';
    const t = cColor.tokens;

    const canvas = isLight ? t.canvas_light : t.canvas_dark;
    const surface = isLight ? '#FAF8F3' : t.surface_dark;
    const ink = isLight ? t.ink_dark : t.ink_light;
    const muted = isLight ? '#4B5563' : (wcag(canvas, t.muted) >= 4.5 ? t.muted : '#CBD5E1');
    const primary = t.accent_primary;
    const alert = t.accent_alert;
    const secondary = t.accent_secondary;
    const highlighter = t.highlighter;

    return {
      engine: engine || cVisual.default_engine || 'video-shotcraft',
      aspect: aspect || cVisual.aspect || '16:9',
      polarity: pol,
      isLight,
      cColor, cFont, cVisual,
      isSingleCreator: cColor.id === cFont.id && cFont.id === cVisual.id,
      palette: {
        canvas, surface, ink, muted, primary, alert, secondary, highlighter,
        primaryTextOnCanvas: wcag(canvas, primary) >= 3.2 ? primary : (isLight ? '#1D4ED8' : '#FFD700'),
        alertTextOnCanvas: wcag(canvas, alert) >= 3.8 ? alert : (isLight ? '#991B1B' : '#FF7582'),
        onPrimary: bestInk(primary, t.ink_dark, t.ink_light),
        onAlert: bestInk(alert, t.ink_dark, t.ink_light),
        deskBg: isLight ? '#1E2532' : canvas,
        paperBg: '#F2ECE0',
        paperInk: '#161922',
        canvasContrast: wcag(canvas, ink).toFixed(1),
      },
      font: cFont.typography,
      visual: cVisual.visuals,
      animations: cVisual.animations || [],
    };
  }

  // ===== EXPORT GENERATORS (Includes Creator C's Unique Signature Animations!) =====
  function generatePrompt(recipe) {
    const p = recipe.palette, f = recipe.font, v = recipe.visual;
    const animLines = recipe.animations.map((a, i) =>
      `  ${i + 1}. ${a.title} (${a.id}) — ${a.easing} (${a.duration_s}s): ${a.desc}`
    ).join('\n');
    const modeLabel = recipe.isSingleCreator
      ? `Single Creator Pure Lock (${recipe.cColor.creator})`
      : `3-Creator Custom Lock (Colors: ${recipe.cColor.creator} + Fonts: ${recipe.cFont.creator} + Animations/Visuals: ${recipe.cVisual.creator})`;

    return `=== CREATOR-STYLE-LOCK (Paste to AI Video Editing Agent) ===
Skills Required: creator-style-motion + editing-ground-rules

[NON-NEGOTIABLE SINGLE-VIDEO LOCK]
- Mode: ${modeLabel}
- Visual Engine: ${recipe.engine}  (STRICT: use ONLY this engine across 100% of graphics — do NOT mix engines mid-video)
- Aspect / Format: ${recipe.aspect} (${recipe.aspect === '16:9' ? '1920x1080 Long-Form' : '1080x1920 Vertical Shorts/Reels'})
- Single-System Rule: Hold THIS exact 1 Color Palette, THIS exact 1 Typography System, and THIS exact 1 Animation Language uniformly from frame 0 to the final frame.

[1. LOCKED COLOR PALETTE — Source: ${recipe.cColor.creator} (${recipe.polarity.toUpperCase()} Polarity)]
- 60% World Canvas     : ${p.canvas}
- 30% Elevated Surface : ${p.surface}
- Primary Ink          : ${p.ink}  (Canvas Contrast: ${p.canvasContrast}:1 WCAG)
- Muted / Metadata Ink : ${p.muted}
- 10% Primary Accent   : ${p.primary}
- 10% Alert Accent     : ${p.alert}
- Secondary Data Color : ${p.secondary}
- Under-Ink Highlighter: ${p.highlighter}  (ALWAYS render behind ink, zIndex: 0)

[2. LOCKED TYPOGRAPHY — Source: ${recipe.cFont.creator}]
- Primary Font System  : ${f.label}
- Display CSS Stack    : ${f.display_css} (weight ${f.weight}, tracking ${f.tracking})
- Body / UI CSS Stack  : ${f.body_css}
- Capitalization Rule  : ${f.caps_rule}
- Captions Policy      : ${f.captions}

[3. LOCKED VISUALS & SIGNATURE ANIMATIONS — Source: ${recipe.cVisual.creator}]
- Visual Archetype     : ${v.archetype}
- Background Motif     : ${v.bg_motif} (${v.texture})
- Card Corner Radius   : ${v.card_radius}px (${v.border_style})
- Motion & Easing      : ${v.motion_feel}
- Pacing Cadence       : ${v.pacing}
- Signature Animations to Build for This Video:
${animLines}

[4. GROUND RULES & AUDIO GUARDRAILS]
- Speech-first continuity cut, locked speaker eyeline across jump cuts, punch-ins <= 115%.
- Highlight-Law SFX (zero consecutive identical hits), -14.0 LUFS / <= -2.0 dBTP pre-AAC.
=== END CREATOR-STYLE-LOCK ===`;
  }

  function generateJson(recipe) {
    return JSON.stringify({
      schema: 'creator-style-lock/v3',
      single_video_lock: true,
      engine: recipe.engine,
      aspect: recipe.aspect,
      polarity: recipe.polarity,
      sources: {
        colors: { id: recipe.cColor.id, creator: recipe.cColor.creator },
        fonts: { id: recipe.cFont.id, creator: recipe.cFont.creator },
        visuals_and_animations: { id: recipe.cVisual.id, creator: recipe.cVisual.creator },
      },
      tokens: {
        canvas: recipe.palette.canvas, surface: recipe.palette.surface,
        ink: recipe.palette.ink, muted: recipe.palette.muted,
        accent_primary: recipe.palette.primary, accent_alert: recipe.palette.alert,
        accent_secondary: recipe.palette.secondary, highlighter: recipe.palette.highlighter,
      },
      typography: recipe.font,
      visuals: recipe.visual,
      signature_animations: recipe.animations.map(a => ({ id: a.id, title: a.title, duration_s: a.duration_s, easing: a.easing, desc: a.desc })),
    }, null, 2);
  }

  function generateRemotionTs(recipe) {
    const p = recipe.palette, f = recipe.font, v = recipe.visual;
    return `// Generated by Creator Style Library v3 (Single-Video Lock)
// Engine     : ${recipe.engine} (${recipe.aspect})
// Colors     : ${recipe.cColor.creator} (${recipe.polarity})
// Fonts      : ${recipe.cFont.creator}
// Animations : ${recipe.cVisual.creator}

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
  },
  signatureAnimations: ${JSON.stringify(recipe.animations.map(a => a.id))},
} as const;
`;
  }

  async function copyText(text, okMsg) {
    try { await navigator.clipboard.writeText(text); } catch {
      const ta = document.createElement('textarea');
      ta.value = text; document.body.appendChild(ta); ta.select();
      document.execCommand('copy'); ta.remove();
    }
    toast(okMsg);
  }

  function downloadFile(filename, content) {
    const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url; a.download = filename; a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function saveCanvasPng(recipe, anim) {
    const cv = document.createElement('canvas');
    const W = recipe.aspect === '9:16' ? 720 : 1280;
    const H = recipe.aspect === '9:16' ? 1280 : 720;
    window.CreatorAnimations.drawFrame(cv, recipe, anim, 0.72, { width: W, height: H, mini: false });
    cv.toBlob(blob => {
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = `${recipe.cVisual.slug}-${anim.id}.png`; a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      toast(`Downloaded ${anim.title}.png`);
    });
  }

  function isSavedKey(key) { return state.saved.some(s => s.key === key); }
  function toggleSave(item) {
    const idx = state.saved.findIndex(s => s.key === item.key);
    if (idx >= 0) { state.saved.splice(idx, 1); toast('Removed from Saved'); }
    else { state.saved.unshift(item); toast('Saved to your library'); }
    persistSaved();
    render();
  }

  function parseRoute() {
    const h = (location.hash || '#/').replace(/^#/, '');
    if (state.search.trim()) return { view: 'search' };
    if (h === '/' || h === '') return { view: 'library' };
    if (h.startsWith('/mixer')) return { view: 'mixer' };
    if (h.startsWith('/saved')) return { view: 'saved' };
    if (h.startsWith('/install')) return { view: 'install' };
    const m = h.match(/^\/creator\/([^/]+)(?:\/(\d+))?/);
    if (m && BY_ID[m[1]]) {
      const anims = BY_ID[m[1]].animations || [];
      const idx = Math.max(0, Math.min(Math.max(0, anims.length - 1), (parseInt(m[2] || '1', 10) || 1) - 1));
      return { view: 'detail', id: m[1], animIdx: idx };
    }
    return { view: 'library' };
  }

  function updateNavActive(view) {
    ['library', 'mixer', 'saved', 'install'].forEach(k => {
      const el = document.getElementById('nav-' + k);
      if (el) el.classList.toggle('active', view === k || (view === 'detail' && k === 'library'));
    });
  }

  function teardown() {
    if (scInstance) { scInstance.destroy(); scInstance = null; }
    if (hero3dTeardown) { hero3dTeardown(); hero3dTeardown = null; }
    window.CreatorAnimations.clearDisconnected();
  }

  // Helper to mount a live canvas smoothly
  function bindCanvas(el, recipe, anim, opts = {}) {
    if (!el || !recipe || !anim) return;
    window.CreatorAnimations.register(el, recipe, anim, opts);
  }

  // ============================================================================
  // VIEW 1: 3D SCROLLCRAFT SHOWCASE & 32-CREATOR LIVE GALLERY
  // ============================================================================
  function renderLibrary(app) {
    const heroSpecs = [
      { id: '3blue1brown-long', idx: 0, cls: 'orbit-1' },
      { id: 'johnny-harris-long', idx: 0, cls: 'orbit-2' },
      { id: 'kurzgesagt-long', idx: 0, cls: 'orbit-3' },
      { id: 'veritasium-long', idx: 0, cls: 'orbit-4' },
    ];
    const reelSpecs = [
      { id: '3blue1brown-long', idx: 1 },
      { id: 'dhruv-rathee-long', idx: 1 },
      { id: 'johnny-harris-long', idx: 3 },
      { id: 'kurzgesagt-long', idx: 2 },
      { id: 'veritasium-short', idx: 0 },
      { id: 'mrbeast-short', idx: 1 },
      { id: 'mark-rober-short', idx: 0 },
      { id: 'zack-d-films-short', idx: 0 },
    ];
    const duelCreator = BY_ID[state.duelCreatorId] || BY_ID['dhruv-rathee-long'];
    const filtered = CREATORS.filter(c => {
      if (state.filter === 'long') return c.format === 'long-form';
      if (state.filter === 'short') return c.format === 'short-form';
      if (state.filter === 'dark') return c.polarity === 'dark';
      if (state.filter === 'light') return c.polarity === 'light';
      if (state.filter === 'shotcraft') return c.default_engine === 'video-shotcraft';
      if (state.filter === 'dossier') return c.default_engine === 'Vintage Dossier PRO';
      return true;
    });

    app.innerHTML = `
      <!-- ACT 1: 3D DIMENSIONAL SCROLLCRAFT HERO -->
      <section class="hero3d-act" data-sc-act="pin" data-sc-span="2.2" data-sc-drift="#0c0813" id="act-hero">
        <div class="sc-stage hero3d-stage" data-sc-stage>
          <canvas class="hero3d-canvas" id="hero-3d-canvas" data-sc-parallax="-0.6"></canvas>

          <div class="hero3d-orbit" data-sc-parallax="-0.35">
            ${heroSpecs.map((h, i) => {
              const c = BY_ID[h.id];
              const an = c.animations[h.idx];
              return `
                <a class="orbit-screen ${h.cls}" href="#/creator/${c.id}/${h.idx + 1}" title="Explore ${esc(c.creator)} — ${esc(an.title)}">
                  <canvas data-hero-cv="${i}"></canvas>
                  <span class="orbit-cap">${esc(c.creator)} · ${esc(an.title)}</span>
                </a>`;
            }).join('')}
          </div>

          <div class="hero3d-vignette"></div>

          <!-- Beat 1 (Greet form: 100% opaque at scrollY=0) -->
          <div class="hero3d-copy" data-sc-cue="0 0.50 0 0.35">
            <div class="eyebrow">SCROLLCRAFT 3D STUDIO · 32 CREATORS · ${DATA.total_unique_animations} UNIQUE ANIMATIONS</div>
            <h1>Every Creator's Real Animations. One Locked System.</h1>
            <p class="lead">
              Built directly from each YouTuber's signature animation craft — from <strong>3Blue1Brown Fourier epicycles</strong> and <strong>Veritasium brachistochrone races</strong> to <strong>Johnny Harris border maps</strong> and <strong>Dhruv Rathee red-circle audits</strong>. Mix Colors + Fonts + Animations across 3 creators and paste straight to your AI editing agent.
            </p>
            <div class="cta-row">
              <a class="btn-primary" href="#/mixer" data-sc-magnet="0.22">✦ Open 3-Creator Style Mixer</a>
              <button class="btn-outline" id="open-theater">▶ Live Engine Duel</button>
              <a class="btn-ghost" href="#gallery-anchor" id="jump-gallery">Browse All 32 Creators ↓</a>
            </div>
            <div class="scroll-hint">Scroll to fly through the 3D showcase ↓</div>
          </div>

          <!-- Beat 2 (Mid-pin reveal, cleanly closes at 0.96) -->
          <div class="hero3d-copy" data-sc-cue="0.48 0.96 0.25 0.24">
            <div class="eyebrow">ZERO VISUAL WHIPLASH</div>
            <h2>Never Mix Conflicting Fonts or Colors Mid-Video.</h2>
            <p class="lead">
              Lock <strong>1 Engine</strong> (<code>video-shotcraft</code> or <code>Vintage Dossier PRO</code>), <strong>1 Color Palette</strong>, and <strong>1 Typography System</strong> across every unique animation from frame 0 to the final frame.
            </p>
            <div class="lock-pills-row">
              <span class="lock-chip">✓ 1 Visual Engine</span>
              <span class="lock-chip">✓ 1 Color Palette (60-30-10)</span>
              <span class="lock-chip">✓ 1 Font System</span>
              <span class="lock-chip">✓ 99+ Bespoke Creator Animations</span>
            </div>
          </div>
        </div>
      </section>

      <!-- ACT 2: HORIZONTAL 3D ANIMATION FILMSTRIP RAIL (ScrollCraft pan) -->
      <section data-sc-act="pan" data-sc-span="3.8" data-sc-drift="#110a1f" id="act-reel">
        <div class="sc-stage reel-stage" data-sc-stage>
          <div class="reel-rail" data-sc-pan="0.06">
            <div class="reel-intro">
              <div class="eyebrow">SIGNATURE REEL · 60FPS LIVE</div>
              <h2>No Copy-Paste Templates.</h2>
              <p>Keep scrolling to pan across 8 flagship creators' actual procedural animations — every single frame rendered live in real time.</p>
            </div>
            ${reelSpecs.map((r, i) => {
              const c = BY_ID[r.id];
              const an = c.animations[r.idx];
              return `
                <a class="reel-card" href="#/creator/${c.id}/${r.idx + 1}" data-sc-tilt="6" data-sc-spotlight>
                  <div class="reel-card-stage"><canvas data-reel-cv="${i}"></canvas></div>
                  <div class="reel-card-body">
                    <div class="reel-card-top">
                      <span class="reel-card-title">${esc(c.creator)}</span>
                      <span class="sub-tag">${c.aspect}</span>
                    </div>
                    <div class="reel-card-sub">${esc(an.title)} · ${esc(an.easing)}</div>
                  </div>
                </a>`;
            }).join('')}
            <div class="reel-outro">
              <div class="eyebrow">CUSTOM COMBO</div>
              <h3>Mix Any 3 Creators</h3>
              <p>Take Colors from Creator A, Fonts from Creator B, and Unique Animations from Creator C.</p>
              <a class="btn-primary" href="#/mixer">Launch Mixer →</a>
            </div>
          </div>
        </div>
      </section>

      <!-- ACT 3: ENGINE DUEL WIPE REVEAL (ScrollCraft pin + reveal + count) -->
      <section data-sc-act="pin" data-sc-span="2.1" data-sc-drift="#140c24" id="act-duel">
        <div class="sc-stage duel-stage" data-sc-stage>
          <div class="duel-inner" data-sc-cue="0 0.96 0 0.18">
            <div class="duel-frame" data-sc-tilt="4">
              <div class="duel-layer">
                <span class="duel-label duel-label--right">video-shotcraft · Motion Graphics</span>
                <canvas id="duel-cv-shot"></canvas>
              </div>
              <div class="duel-layer duel-wipe-layer" data-sc-reveal="left" data-sc-reveal-at="0.14 0.70">
                <span class="duel-label duel-label--left">Vintage Dossier PRO · Archival Tabletop</span>
                <canvas id="duel-cv-doss"></canvas>
              </div>
            </div>

            <div>
              <div class="eyebrow">SCROLL TO WIPE ENGINES</div>
              <h2 style="margin:0 0 10px;font-family:var(--sc-font-display);font-size:clamp(26px,2.5vw,40px);font-weight:800;line-height:1.08;letter-spacing:-0.036em;">
                Same Animation. Two Render Worlds.
              </h2>
              <p style="margin:0 0 14px;color:var(--body);font-size:14.5px;line-height:1.55;">
                Every creator's unique animations adapt automatically between <strong>video-shotcraft</strong> and <strong>Vintage Dossier PRO</strong> while preserving your single locked color &amp; font system.
              </p>
              <div class="filters" style="margin-bottom:14px;">
                ${['dhruv-rathee-long', 'johnny-harris-long', '3blue1brown-long', 'veritasium-long', 'kurzgesagt-long'].map(id => {
                  const cr = BY_ID[id];
                  return `<button class="pill ${state.duelCreatorId === id ? 'active' : ''}" data-duel-pick="${id}">${esc(cr.creator)}</button>`;
                }).join('')}
              </div>
              <div class="duel-stats">
                <div class="stat-box"><div class="stat-num" data-sc-count="0 32" data-sc-count-at="0.02 0.36">32</div><div class="stat-lbl">Top YouTube Creators</div></div>
                <div class="stat-box"><div class="stat-num" data-sc-count="0 ${DATA.total_unique_animations}" data-sc-count-at="0.02 0.38">${DATA.total_unique_animations}</div><div class="stat-lbl">Unique Creator Animations</div></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ACT 4: FULL 32-CREATOR INTERACTIVE 3D GALLERY (Flow section) -->
      <section class="wrap gallery-section" id="gallery-anchor" data-sc-act="flow" data-sc-drift="#0c0813">
        <div class="section-bar">
          <div>
            <div class="eyebrow" style="margin-bottom:6px;">COMPLETE OPEN LIBRARY</div>
            <h2>Browse All 32 Creator Animation Worlds</h2>
          </div>
          <span class="meta-muted">${filtered.length} creators shown · Hover to tilt in 3D · Click to open all signature animations</span>
        </div>

        <div class="filters" id="filter-pills">
          ${[
            ['all', `All (${CREATORS.length})`],
            ['long', `Long-Form 16:9 (${DATA.long_form_count})`],
            ['short', `Short-Form 9:16 (${DATA.short_form_count})`],
            ['dark', 'Dark Canvas'],
            ['light', 'Light Editorial'],
            ['shotcraft', 'video-shotcraft'],
            ['dossier', 'Vintage Dossier PRO'],
          ].map(([k, lbl]) => `<button class="pill ${state.filter === k ? 'active' : ''}" data-filter="${k}">${lbl}</button>`).join('')}
        </div>

        <div class="grid-4" id="creator-grid">
          ${filtered.map(c => {
            const rec = buildRecipe({ engine: c.default_engine, aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
            const dots = [rec.palette.canvas, rec.palette.primary, rec.palette.alert];
            const firstAnim = c.animations[0];
            return `
              <a class="tile" href="#/creator/${c.id}/1" data-sc-tilt="6" data-sc-spotlight>
                <div class="thumb"><canvas data-card-id="${c.id}"></canvas></div>
                <h3>
                  <span>${esc(c.creator)}</span>
                  <span class="tile-swatches">${dots.map(d => `<span class="tile-dot" style="background:${d}"></span>`).join('')}</span>
                </h3>
                <div class="tile-anim-tag">✦ ${c.animations.length} Animations · ${esc(firstAnim.title)}</div>
                <div class="sub"><span class="sub-tag">${c.aspect} · ${c.default_engine === 'Vintage Dossier PRO' ? 'Dossier' : 'Shotcraft'}</span>${esc(c.niche)}</div>
              </a>`;
          }).join('')}
        </div>

        <!-- ACT 5: CLOSING 3D STUDIO POD -->
        <div class="close-pod" data-sc-in data-sc-spotlight>
          <div>
            <div class="eyebrow" style="margin-bottom:8px;">OPEN FOR EVERYONE</div>
            <h2>Build Your Locked Style &amp; Hand It to Your AI Agent</h2>
            <p>Install the zero-dependency skill pack into Antigravity, Claude Code, Codex, or Cursor — then copy any creator or 3-creator custom recipe in one click.</p>
          </div>
          <div class="cta-row">
            <a class="btn-primary" href="#/mixer" data-sc-magnet="0.22">✦ Open 3-Creator Mixer</a>
            <a class="btn-outline" href="#/install">Install Skill Pack →</a>
          </div>
        </div>
      </section>
    `;

    // Bind live 3D Hero World
    hero3dTeardown = window.mountHero3D(document.getElementById('hero-3d-canvas'), document.getElementById('act-hero'));

    // Bind 4 floating 3D Hero orbit canvases
    heroSpecs.forEach((h, i) => {
      const c = BY_ID[h.id];
      const rec = buildRecipe({ engine: c.default_engine, aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      bindCanvas(app.querySelector(`[data-hero-cv="${i}"]`), rec, c.animations[h.idx], { mini: true, forceWide: true, width: 480, height: 270, startPhase: i * 0.18 });
    });

    // Bind 8 horizontal reel canvases
    reelSpecs.forEach((r, i) => {
      const c = BY_ID[r.id];
      const rec = buildRecipe({ engine: c.default_engine, aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      bindCanvas(app.querySelector(`[data-reel-cv="${i}"]`), rec, c.animations[r.idx], { mini: true, forceWide: true, width: 560, height: 315, startPhase: i * 0.11 });
    });

    // Bind Act 3 Engine Duel wipe canvases
    const mountDuelCanvases = () => {
      const dc = BY_ID[state.duelCreatorId] || BY_ID['dhruv-rathee-long'];
      const anim = dc.animations[1] || dc.animations[0];
      const rShot = buildRecipe({ engine: 'video-shotcraft', aspect: '16:9', polarity: 'default', colorId: dc.id, fontId: dc.id, visualId: dc.id });
      const rDoss = buildRecipe({ engine: 'Vintage Dossier PRO', aspect: '16:9', polarity: 'default', colorId: dc.id, fontId: dc.id, visualId: dc.id });
      bindCanvas(document.getElementById('duel-cv-shot'), rShot, anim, { mini: false, forceWide: true, width: 800, height: 450, startPhase: 0.62 });
      bindCanvas(document.getElementById('duel-cv-doss'), rDoss, anim, { mini: false, forceWide: true, width: 800, height: 450, startPhase: 0.62 });
    };
    mountDuelCanvases();

    // Bind all visible creator gallery canvases (live 60fps paused automatically offscreen!)
    filtered.forEach((c, i) => {
      const rec = buildRecipe({ engine: c.default_engine, aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      bindCanvas(app.querySelector(`[data-card-id="${c.id}"]`), rec, c.animations[0], { mini: true, forceWide: true, width: 480, height: 270, startPhase: (i * 0.13) % 1 });
    });

    // Interactive listeners
    app.querySelectorAll('#filter-pills button').forEach(b => b.addEventListener('click', () => {
      state.filter = b.dataset.filter;
      const keepY = scrollY;
      render();
      scrollTo({ top: keepY, behavior: 'instant' });
    }));
    app.querySelectorAll('[data-duel-pick]').forEach(b => b.addEventListener('click', () => {
      state.duelCreatorId = b.dataset.duelPick;
      app.querySelectorAll('[data-duel-pick]').forEach(x => x.classList.toggle('active', x.dataset.duelPick === state.duelCreatorId));
      mountDuelCanvases();
    }));
    document.getElementById('open-theater')?.addEventListener('click', openTheater);
    document.getElementById('jump-gallery')?.addEventListener('click', e => {
      e.preventDefault();
      document.getElementById('gallery-anchor')?.scrollIntoView({ behavior: 'smooth' });
    });
  }

  // ============================================================================
  // VIEW 2: CREATOR DETAIL STUDIO (All Unique Signature Animations for Creator)
  // ============================================================================
  function renderDetail(app, id, animIdx) {
    const c = BY_ID[id];
    const engine = state.detailEngine || c.default_engine;
    const aspect = state.detailAspect || c.aspect;
    const rec = buildRecipe({ engine, aspect, polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
    const anims = rec.animations;
    const activeAnim = anims[animIdx] || anims[0];
    const saveKey = `creator:${c.id}:${engine}`;
    const saved = isSavedKey(saveKey);
    const promptText = state.promptTab === 'json' ? generateJson(rec) : state.promptTab === 'ts' ? generateRemotionTs(rec) : generatePrompt(rec);

    app.innerHTML = `
      <div class="wrap page-pad">
        <div class="detail-head">
          <div>
            <a class="crumb" href="#/">← Back to 3D Showcase</a>
            <h1>${esc(c.creator)} <span style="font-size:0.44em;font-weight:700;color:var(--lav);vertical-align:middle;">${c.aspect}</span></h1>
            <div class="meta-muted" style="margin-top:6px;">${esc(c.niche)} · ${anims.length} signature animations</div>
          </div>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;">
            <div class="engine-switch" role="group" aria-label="Choose visual engine">
              <button class="${engine === 'video-shotcraft' ? 'active' : ''}" data-eng="video-shotcraft">video-shotcraft</button>
              <button class="${engine === 'Vintage Dossier PRO' ? 'active' : ''}" data-eng="Vintage Dossier PRO">Vintage Dossier PRO</button>
            </div>
            <div class="engine-switch" role="group" aria-label="Choose aspect ratio">
              <button class="${aspect === '16:9' ? 'active' : ''}" data-asp="16:9">16:9</button>
              <button class="${aspect === '9:16' ? 'active' : ''}" data-asp="9:16">9:16</button>
            </div>
          </div>
        </div>

        <div class="detail-grid">
          <div>
            <div class="stage-shell" data-sc-tilt="3">
              <canvas id="detail-live-cv" class="stage-live ${aspect === '9:16' ? 'portrait-cv' : ''}"></canvas>
            </div>

            <div class="infobar">
              <span class="infobar-tag">ANIMATION 0${animIdx + 1} OF 0${anims.length} · ${esc(activeAnim.ref_clip)}</span>
              <div class="infobar-actions">
                <button class="ctrl-pill" id="btn-play">${state.paused ? '▶ Play' : '⏸ Pause'}</button>
                <button class="ctrl-pill" id="btn-replay">↻ Replay</button>
                ${[0.5, 1, 1.5].map(sp => `<button class="ctrl-pill ${state.speed === sp ? 'active' : ''}" data-spd="${sp}">${sp}×</button>`).join('')}
                <button class="ctrl-pill" id="btn-png">↓ Save PNG</button>
              </div>
            </div>

            <div class="title-row">
              <h2>${esc(activeAnim.title)}</h2>
              <button class="bookmark-btn" id="btn-bookmark" aria-pressed="${saved}" title="Save to library">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="${saved ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>
              </button>
            </div>
            <p class="summary-copy">${esc(activeAnim.desc)} <strong>Easing:</strong> ${esc(activeAnim.easing)} (${activeAnim.duration_s}s loop).</p>

            <div class="spec-strip">
              <span class="lock-chip">✓ 1 Palette · ${rec.palette.canvasContrast}:1 WCAG</span>
              ${[
                ['Canvas', rec.palette.canvas], ['Surface', rec.palette.surface],
                ['Primary', rec.palette.primary], ['Alert', rec.palette.alert], ['Highlight', rec.palette.highlighter],
              ].map(([lbl, hx]) => `
                <button class="swatch-chip" data-hex="${hx}" title="Copy ${hx}">
                  <span class="swatch-box" style="background:${hx};"></span><span>${lbl} ${hx}</span>
                </button>`).join('')}
            </div>

            <div class="cta-row">
              <button class="btn-primary" id="btn-copy-agent">📋 Copy Style for AI Agent</button>
              <button class="btn-outline" id="btn-open-mixer">✦ Mix With 2 Other Creators</button>
              <button class="btn-ghost" id="btn-send-color">Use Colors</button>
              <button class="btn-ghost" id="btn-send-font">Use Fonts</button>
              <button class="btn-ghost" id="btn-send-visual">Use Animations</button>
            </div>

            <details class="prompt-box" open>
              <summary>
                <span>AI Agent Style Lock Prompt &amp; Signature Animations</span>
                <span class="meta-muted">Paste straight to any agent with the skill installed ▾</span>
              </summary>
              <div class="prompt-tabs">
                <button class="${state.promptTab === 'prompt' ? 'active' : ''}" data-ptab="prompt">AI Agent Prompt (.md)</button>
                <button class="${state.promptTab === 'json' ? 'active' : ''}" data-ptab="json">JSON (style-lock.json)</button>
                <button class="${state.promptTab === 'ts' ? 'active' : ''}" data-ptab="ts">Remotion TS</button>
              </div>
              <pre class="prompt-pre">${esc(promptText)}</pre>
              <div class="prompt-foot">
                <span class="meta-muted">Enforces 1 engine · 1 palette · 1 font · ${esc(c.creator)}'s signature animations</span>
                <div style="display:flex;gap:12px;">
                  <button class="btn-ghost" id="btn-copy-code">Copy active tab</button>
                  <button class="btn-ghost" id="btn-dl-code">↓ Download file</button>
                </div>
              </div>
            </details>
          </div>

          <aside>
            <div class="playlist-head">
              <h3>${esc(c.creator)} Animations</h3>
              <span class="meta-muted">${animIdx + 1} of ${anims.length}</span>
            </div>
            <div class="playlist">
              ${anims.map((an, i) => `
                <a class="pl-row ${i === animIdx ? 'active' : ''}" href="#/creator/${c.id}/${i + 1}">
                  <span class="pl-num">0${i + 1}</span>
                  <div class="pl-mini"><canvas data-pl-cv="${i}"></canvas></div>
                  <div>
                    <div class="pl-title">${esc(an.title)}</div>
                    <div class="pl-sub">${esc(an.ref_clip)}</div>
                  </div>
                  <span class="pl-icon">${i === animIdx ? '▶' : '•'}</span>
                </a>`).join('')}
            </div>
          </aside>
        </div>
      </div>
    `;

    const mainCv = document.getElementById('detail-live-cv');
    bindCanvas(mainCv, rec, activeAnim, { mini: false, paused: state.paused, speed: state.speed, startPhase: 0.0 });
    anims.forEach((an, i) => {
      bindCanvas(app.querySelector(`[data-pl-cv="${i}"]`), rec, an, { mini: true, forceWide: true, width: 320, height: 180, startPhase: 0.65 });
    });

    app.querySelectorAll('[data-eng]').forEach(b => b.addEventListener('click', () => { state.detailEngine = b.dataset.eng; render(); }));
    app.querySelectorAll('[data-asp]').forEach(b => b.addEventListener('click', () => { state.detailAspect = b.dataset.asp; render(); }));
    app.querySelectorAll('[data-hex]').forEach(b => b.addEventListener('click', () => copyText(b.dataset.hex, `Copied ${b.dataset.hex}`)));
    app.querySelectorAll('[data-ptab]').forEach(b => b.addEventListener('click', () => { state.promptTab = b.dataset.ptab; render(); }));
    app.querySelectorAll('[data-spd]').forEach(b => b.addEventListener('click', () => {
      state.speed = Number(b.dataset.spd);
      window.CreatorAnimations.setCanvasState(mainCv, { speed: state.speed });
      app.querySelectorAll('[data-spd]').forEach(x => x.classList.toggle('active', Number(x.dataset.spd) === state.speed));
    }));
    document.getElementById('btn-play')?.addEventListener('click', e => {
      state.paused = !state.paused;
      window.CreatorAnimations.setCanvasState(mainCv, { paused: state.paused });
      e.target.textContent = state.paused ? '▶ Play' : '⏸ Pause';
    });
    document.getElementById('btn-replay')?.addEventListener('click', () => {
      state.paused = false;
      window.CreatorAnimations.setCanvasState(mainCv, { phase: 0, paused: false });
      document.getElementById('btn-play').textContent = '⏸ Pause';
    });
    document.getElementById('btn-png')?.addEventListener('click', () => saveCanvasPng(rec, activeAnim));
    document.getElementById('btn-bookmark')?.addEventListener('click', () => toggleSave({
      key: saveKey, kind: 'creator', title: `${c.creator} (${engine})`,
      sub: `${c.aspect} · ${anims.length} signature animations`,
      recipe: { engine, aspect, polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id },
      href: `#/creator/${c.id}/1`,
    }));
    document.getElementById('btn-copy-agent')?.addEventListener('click', () => copyText(generatePrompt(rec), 'Copied Single-Video Style Lock for AI Agent!'));
    document.getElementById('btn-copy-code')?.addEventListener('click', () => copyText(promptText, 'Copied to clipboard'));
    document.getElementById('btn-dl-code')?.addEventListener('click', () => {
      const ext = state.promptTab === 'json' ? 'json' : state.promptTab === 'ts' ? 'ts' : 'txt';
      downloadFile(`style-lock-${c.slug}.${ext}`, promptText);
    });
    document.getElementById('btn-open-mixer')?.addEventListener('click', () => {
      Object.assign(state.mixer, { engine, aspect, polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id, animIdx });
      persistMixer();
      location.hash = '#/mixer';
    });
    document.getElementById('btn-send-color')?.addEventListener('click', () => { state.mixer.colorId = c.id; persistMixer(); toast(`Mixer Colors → ${c.creator}`); });
    document.getElementById('btn-send-font')?.addEventListener('click', () => { state.mixer.fontId = c.id; persistMixer(); toast(`Mixer Fonts → ${c.creator}`); });
    document.getElementById('btn-send-visual')?.addEventListener('click', () => { state.mixer.visualId = c.id; state.mixer.animIdx = 0; persistMixer(); toast(`Mixer Animations → ${c.creator}`); });
  }

  // ============================================================================
  // VIEW 3: 3-CREATOR STUDIO MIXER (Colors A + Fonts B + Unique Animations C)
  // ============================================================================
  function renderMixer(app) {
    const m = state.mixer;
    const rec = buildRecipe(m);
    const anims = rec.animations;
    if (m.animIdx >= anims.length) m.animIdx = 0;
    const activeAnim = anims[m.animIdx] || anims[0];
    const promptText = state.promptTab === 'json' ? generateJson(rec) : state.promptTab === 'ts' ? generateRemotionTs(rec) : generatePrompt(rec);
    const comboKey = `mix:${m.engine}:${m.aspect}:${m.polarity}:${m.colorId}:${m.fontId}:${m.visualId}`;
    const saved = isSavedKey(comboKey);

    const optHtml = sel => CREATORS.map(c => `<option value="${c.id}" ${c.id === sel ? 'selected' : ''}>${esc(c.creator)} (${c.aspect} · ${c.polarity})</option>`).join('');
    const presets = [
      { name: '3Blue1Brown Math Shotcraft', engine: 'video-shotcraft', aspect: '16:9', polarity: 'dark', colorId: '3blue1brown-long', fontId: '3blue1brown-long', visualId: '3blue1brown-long' },
      { name: 'Dhruv Colors + Lemmino Font + Johnny Maps Dossier', engine: 'Vintage Dossier PRO', aspect: '16:9', polarity: 'dark', colorId: 'dhruv-rathee-long', fontId: 'lemmino-long', visualId: 'johnny-harris-long' },
      { name: 'Vox Colors + Montserrat + Veritasium Physics', engine: 'video-shotcraft', aspect: '16:9', polarity: 'light', colorId: 'vox-long', fontId: 'dhruv-rathee-long', visualId: 'veritasium-long' },
      { name: 'Magnates Noir + Cinzel + Nitish Forensic Dossier', engine: 'Vintage Dossier PRO', aspect: '16:9', polarity: 'dark', colorId: 'magnatesmedia-long', fontId: 'lemmino-long', visualId: 'nitish-rajput-long' },
      { name: 'Cleo Colors + Space Grotesk + Zack D. Shorts', engine: 'video-shotcraft', aspect: '9:16', polarity: 'dark', colorId: 'cleo-abram-short', fontId: 'cleo-abram-long', visualId: 'zack-d-films-short' },
    ];

    app.innerHTML = `
      <div class="wrap page-pad">
        <div class="detail-head" style="padding-bottom:14px;">
          <div>
            <div class="eyebrow" style="margin-bottom:6px;">SINGLE-VIDEO STYLE COMPOSER</div>
            <h1>3-Creator Style &amp; Animation Mixer</h1>
            <div class="meta-muted" style="margin-top:6px;">Combine <strong>Colors (Creator A)</strong> + <strong>Fonts (Creator B)</strong> + <strong>Unique Animations (Creator C)</strong> inside 1 locked engine — rendered live at 60fps.</div>
          </div>
          <div class="cta-row">
            <button class="btn-primary" id="mix-copy-top" data-sc-magnet="0.20">📋 Copy Style for AI Agent</button>
            <button class="btn-outline" id="mix-save">${saved ? '★ Saved Combo' : '☆ Save Combo'}</button>
          </div>
        </div>

        <div class="mixer-top-controls">
          <div class="control-group">
            <span class="control-label">1. Visual Engine</span>
            <div class="engine-switch">
              <button class="${m.engine === 'video-shotcraft' ? 'active' : ''}" data-meng="video-shotcraft">video-shotcraft (Motion Graphics)</button>
              <button class="${m.engine === 'Vintage Dossier PRO' ? 'active' : ''}" data-meng="Vintage Dossier PRO">Vintage Dossier PRO (Archival &amp; Maps)</button>
            </div>
          </div>
          <div class="control-group">
            <span class="control-label">Format</span>
            <div class="engine-switch">
              <button class="${m.aspect === '16:9' ? 'active' : ''}" data-masp="16:9">16:9 Long-Form</button>
              <button class="${m.aspect === '9:16' ? 'active' : ''}" data-masp="9:16">9:16 Shorts</button>
            </div>
            <span class="control-label">Canvas</span>
            <div class="engine-switch">
              <button class="${m.polarity === 'default' ? 'active' : ''}" data-mpol="default">Default</button>
              <button class="${m.polarity === 'dark' ? 'active' : ''}" data-mpol="dark">Dark</button>
              <button class="${m.polarity === 'light' ? 'active' : ''}" data-mpol="light">Light</button>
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
                `<span class="swatch-chip" style="padding:3px 7px;font-size:11px;"><span class="swatch-box" style="background:${hx};width:11px;height:11px;"></span>${hx}</span>`
              ).join('')}
            </div>
            <div class="slot-meta">${esc(rec.cColor.color_family)}</div>
          </div>

          <div class="slot-card">
            <div class="slot-head">
              <span class="slot-label">Slot B · Fonts &amp; Type</span>
              <span class="meta-muted" style="font-size:11.5px;white-space:nowrap;">WCAG ${rec.palette.canvasContrast}:1</span>
            </div>
            <select id="sel-font">${optHtml(m.fontId)}</select>
            <div style="padding:8px 11px;border-radius:8px;background:#0b0712;border:1px solid var(--line);font-family:${rec.font.display_css};font-size:18px;font-weight:${rec.font.weight};letter-spacing:${rec.font.tracking};color:var(--sc-ink);">
              Aa Bb · 91,00,000
            </div>
            <div class="slot-meta">${esc(rec.font.label)}</div>
          </div>

          <div class="slot-card">
            <div class="slot-head">
              <span class="slot-label">Slot C · Creator Animations</span>
              <span class="meta-muted" style="font-size:11.5px;white-space:nowrap;">${anims.length} unique</span>
            </div>
            <select id="sel-visual">${optHtml(m.visualId)}</select>
            <div class="slot-meta"><strong>${esc(rec.visual.archetype)}</strong><br/>${esc(rec.visual.motion_feel)}</div>
          </div>
        </div>

        <div class="preset-bar">
          <span class="control-label">Quick Combos:</span>
          ${presets.map((pr, i) => `<button class="pill" data-preset="${i}">${esc(pr.name)}</button>`).join('')}
        </div>

        <div class="detail-grid">
          <div>
            <div class="stage-shell" data-sc-tilt="3">
              <canvas id="mix-live-cv" class="stage-live ${m.aspect === '9:16' ? 'portrait-cv' : ''}"></canvas>
            </div>

            <div class="infobar">
              <span class="infobar-tag">LIVE COMPOSITE · ${esc(activeAnim.title)} · ${esc(m.engine)}</span>
              <div class="infobar-actions">
                <button class="ctrl-pill" id="mix-play">${state.paused ? '▶ Play' : '⏸ Pause'}</button>
                <button class="ctrl-pill" id="mix-replay">↻ Replay</button>
                <button class="ctrl-pill" id="mix-png">↓ Save PNG</button>
              </div>
            </div>

            <div class="spec-strip">
              <span class="lock-chip">✓ Engine: ${esc(m.engine)}</span>
              <span class="lock-chip">✓ Colors: ${esc(rec.cColor.creator)}</span>
              <span class="lock-chip">✓ Fonts: ${esc(rec.cFont.creator)}</span>
              <span class="lock-chip">✓ Animations: ${esc(rec.cVisual.creator)}</span>
            </div>

            <details class="prompt-box" open>
              <summary>
                <span>Generated AI Agent Style Lock Prompt</span>
                <span class="meta-muted">Copy &amp; paste straight into your AI agent ▾</span>
              </summary>
              <div class="prompt-tabs">
                <button class="${state.promptTab === 'prompt' ? 'active' : ''}" data-mptab="prompt">AI Agent Prompt (.md)</button>
                <button class="${state.promptTab === 'json' ? 'active' : ''}" data-mptab="json">JSON (style-lock.json)</button>
                <button class="${state.promptTab === 'ts' ? 'active' : ''}" data-mptab="ts">Remotion TS</button>
              </div>
              <pre class="prompt-pre">${esc(promptText)}</pre>
              <div class="prompt-foot">
                <span class="meta-muted">Single-Video Enforcement active — agent uses ONLY these colors, fonts &amp; animations</span>
                <div style="display:flex;gap:10px;">
                  <button class="btn-primary" id="mix-copy-btn" style="padding:7px 14px;font-size:12.5px;">Copy active tab</button>
                  <button class="btn-outline" id="mix-dl-btn" style="padding:6px 12px;font-size:12.5px;">↓ Download</button>
                </div>
              </div>
            </details>
          </div>

          <aside>
            <div class="playlist-head">
              <h3>${esc(rec.cVisual.creator)} Animations</h3>
              <span class="meta-muted">${m.animIdx + 1} of ${anims.length}</span>
            </div>
            <div class="playlist">
              ${anims.map((an, i) => `
                <button class="pl-row ${i === m.animIdx ? 'active' : ''}" data-manim="${i}">
                  <span class="pl-num">0${i + 1}</span>
                  <div class="pl-mini"><canvas data-mpl-cv="${i}"></canvas></div>
                  <div>
                    <div class="pl-title">${esc(an.title)}</div>
                    <div class="pl-sub">${esc(rec.cColor.creator)} × ${esc(rec.cFont.creator)}</div>
                  </div>
                  <span class="pl-icon">${i === m.animIdx ? '▶' : '•'}</span>
                </button>`).join('')}
            </div>
          </aside>
        </div>
      </div>
    `;

    const mainCv = document.getElementById('mix-live-cv');
    bindCanvas(mainCv, rec, activeAnim, { mini: false, paused: state.paused, speed: state.speed, startPhase: 0.0 });
    anims.forEach((an, i) => {
      bindCanvas(app.querySelector(`[data-mpl-cv="${i}"]`), rec, an, { mini: true, forceWide: true, width: 320, height: 180, startPhase: 0.65 });
    });

    app.querySelectorAll('[data-meng]').forEach(b => b.addEventListener('click', () => { m.engine = b.dataset.meng; persistMixer(); render(); }));
    app.querySelectorAll('[data-masp]').forEach(b => b.addEventListener('click', () => { m.aspect = b.dataset.masp; persistMixer(); render(); }));
    app.querySelectorAll('[data-mpol]').forEach(b => b.addEventListener('click', () => { m.polarity = b.dataset.mpol; persistMixer(); render(); }));
    app.querySelectorAll('[data-manim]').forEach(b => b.addEventListener('click', () => { m.animIdx = Number(b.dataset.manim); persistMixer(); render(); }));
    app.querySelectorAll('[data-mptab]').forEach(b => b.addEventListener('click', () => { state.promptTab = b.dataset.mptab; render(); }));
    app.querySelectorAll('[data-preset]').forEach(b => b.addEventListener('click', () => {
      const pr = presets[Number(b.dataset.preset)];
      Object.assign(m, { engine: pr.engine, aspect: pr.aspect, polarity: pr.polarity, colorId: pr.colorId, fontId: pr.fontId, visualId: pr.visualId, animIdx: 0 });
      persistMixer(); toast(`Loaded: ${pr.name}`); render();
    }));

    document.getElementById('sel-color')?.addEventListener('change', e => { m.colorId = e.target.value; persistMixer(); render(); });
    document.getElementById('sel-font')?.addEventListener('change', e => { m.fontId = e.target.value; persistMixer(); render(); });
    document.getElementById('sel-visual')?.addEventListener('change', e => { m.visualId = e.target.value; m.animIdx = 0; persistMixer(); render(); });
    document.getElementById('sync-all-a')?.addEventListener('click', () => { m.fontId = m.colorId; m.visualId = m.colorId; m.animIdx = 0; persistMixer(); toast('Locked Colors, Fonts & Animations to 1 Creator'); render(); });
    document.getElementById('mix-play')?.addEventListener('click', e => {
      state.paused = !state.paused;
      window.CreatorAnimations.setCanvasState(mainCv, { paused: state.paused });
      e.target.textContent = state.paused ? '▶ Play' : '⏸ Pause';
    });
    document.getElementById('mix-replay')?.addEventListener('click', () => {
      state.paused = false;
      window.CreatorAnimations.setCanvasState(mainCv, { phase: 0, paused: false });
      document.getElementById('mix-play').textContent = '⏸ Pause';
    });
    document.getElementById('mix-png')?.addEventListener('click', () => saveCanvasPng(rec, activeAnim));
    document.getElementById('mix-copy-top')?.addEventListener('click', () => copyText(generatePrompt(rec), 'Copied Style Lock Prompt for AI Agent!'));
    document.getElementById('mix-copy-btn')?.addEventListener('click', () => copyText(promptText, 'Copied to clipboard'));
    document.getElementById('mix-dl-btn')?.addEventListener('click', () => {
      const ext = state.promptTab === 'json' ? 'json' : state.promptTab === 'ts' ? 'ts' : 'txt';
      downloadFile(`custom-style-lock.${ext}`, promptText);
    });
    document.getElementById('mix-save')?.addEventListener('click', () => toggleSave({
      key: comboKey, kind: 'mix',
      title: rec.isSingleCreator ? `${rec.cColor.creator} (${m.engine})` : `${rec.cColor.creator} + ${rec.cFont.creator} + ${rec.cVisual.creator}`,
      sub: `${m.engine} · ${m.aspect} · ${rec.polarity}`,
      recipe: { ...m }, href: '#/mixer',
    }));
  }

  // ============================================================================
  // VIEW 4, 5, 6: SAVED, SEARCH, INSTALL
  // ============================================================================
  function renderSaved(app) {
    app.innerHTML = `
      <div class="wrap page-pad">
        <div class="detail-head">
          <div>
            <div class="eyebrow">YOUR BOOKMARKS</div>
            <h1>Saved Styles &amp; Combos</h1>
            <div class="meta-muted" style="margin-top:6px;">${state.saved.length} saved locally in your browser</div>
          </div>
          <a class="btn-primary" href="#/mixer">✦ Create 3-Creator Combo</a>
        </div>
        ${state.saved.length === 0 ? `
          <div class="info-card" style="text-align:center;padding:48px 24px;">
            <h3>No saved styles yet</h3>
            <p>Bookmark any creator page or click <strong>Save Combo</strong> inside the 3-Creator Mixer.</p>
            <a class="btn-primary" href="#/" style="margin-top:10px;">Explore 3D Showcase →</a>
          </div>` : `
          <div class="grid-4">
            ${state.saved.map((item, i) => `
              <div class="tile" data-saved-open="${i}" data-sc-tilt="6">
                <div class="thumb"><canvas data-saved-cv="${i}"></canvas></div>
                <h3>
                  <span>${esc(item.title)}</span>
                  <button class="btn-ghost" data-saved-copy="${i}" style="padding:2px 8px;font-size:11.5px;">Copy</button>
                </h3>
                <div class="sub"><span class="sub-tag">${esc(item.recipe.engine === 'Vintage Dossier PRO' ? 'Dossier' : 'Shotcraft')}</span>${esc(item.sub)}</div>
              </div>`).join('')}
          </div>`}
      </div>
    `;
    state.saved.forEach((item, i) => {
      const rec = buildRecipe(item.recipe);
      bindCanvas(app.querySelector(`[data-saved-cv="${i}"]`), rec, rec.animations[0], { mini: true, forceWide: true, width: 480, height: 270 });
    });
    app.querySelectorAll('[data-saved-open]').forEach(card => card.addEventListener('click', e => {
      if (e.target.closest('[data-saved-copy]')) return;
      const item = state.saved[Number(card.dataset.savedOpen)];
      if (item.kind === 'mix') { Object.assign(state.mixer, item.recipe); persistMixer(); location.hash = '#/mixer'; }
      else { state.detailEngine = item.recipe.engine; location.hash = item.href; }
    }));
    app.querySelectorAll('[data-saved-copy]').forEach(btn => btn.addEventListener('click', e => {
      e.stopPropagation();
      const item = state.saved[Number(btn.dataset.savedCopy)];
      copyText(generatePrompt(buildRecipe(item.recipe)), 'Copied Style Lock Prompt for AI Agent!');
    }));
  }

  function renderSearch(app) {
    const q = state.search.trim().toLowerCase();
    const hits = CREATORS.filter(c => {
      const animBlob = (c.animations || []).map(a => `${a.title} ${a.id} ${a.desc}`).join(' ');
      return [c.creator, c.niche, c.color_family, c.typography.label, c.visuals.archetype, c.format, c.default_engine, animBlob]
        .join(' ').toLowerCase().includes(q);
    });
    app.innerHTML = `
      <div class="wrap page-pad">
        <div class="section-bar">
          <h2>Search results for “${esc(state.search)}”</h2>
          <span class="meta-muted">${hits.length} matching creator${hits.length === 1 ? '' : 's'} · Press Esc to clear</span>
        </div>
        ${hits.length === 0 ? `<div class="info-card"><p>No creator or animation matched “${esc(state.search)}”. Try <strong>Fourier</strong>, <strong>Brachistochrone</strong>, <strong>radar</strong>, <strong>ECG</strong>, <strong>MrBeast</strong>, or <strong>Dossier</strong>.</p></div>` : `
          <div class="grid-4">
            ${hits.map(c => `
              <a class="tile" href="#/creator/${c.id}/1" data-clear-search="1" data-sc-tilt="6">
                <div class="thumb"><canvas data-srch-cv="${c.id}"></canvas></div>
                <h3>${esc(c.creator)}</h3>
                <div class="tile-anim-tag">✦ ${esc(c.animations[0].title)}</div>
                <div class="sub"><span class="sub-tag">${c.aspect} · ${c.default_engine === 'Vintage Dossier PRO' ? 'Dossier' : 'Shotcraft'}</span>${esc(c.niche)}</div>
              </a>`).join('')}
          </div>`}
      </div>
    `;
    hits.forEach(c => {
      const rec = buildRecipe({ engine: c.default_engine, aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      bindCanvas(app.querySelector(`[data-srch-cv="${c.id}"]`), rec, c.animations[0], { mini: true, forceWide: true, width: 480, height: 270 });
    });
    app.querySelectorAll('[data-clear-search]').forEach(a => a.addEventListener('click', () => {
      state.search = ''; document.getElementById('search-input').value = '';
    }));
  }

  function renderInstall(app) {
    app.innerHTML = `
      <div class="wrap page-pad">
        <div class="detail-head">
          <div>
            <div class="eyebrow">OPEN SOURCE · MIT LICENSE</div>
            <h1>Install the AI Video Editing Skill Pack</h1>
            <div class="meta-muted" style="margin-top:6px;">Clone once, install into Antigravity / Claude Code / Cursor / Codex, and paste any copied Style Lock from this 3D studio.</div>
          </div>
          <a class="btn-primary" href="#/mixer">✦ Pick &amp; Copy a Style</a>
        </div>
        <div class="install-grid">
          <div class="info-card">
            <h3>1. Clone &amp; Install Skills</h3>
            <div class="code-block">git clone https://github.com/singhaniket-hue/creator-style-library.git
cd creator-style-library

# Antigravity (macOS / Linux)
cp -r skill-pack/skills/creator-style-motion ~/.gemini/config/skills/
cp -r skill-pack/skills/editing-ground-rules ~/.gemini/config/skills/

# Claude Code / Cursor / Codex
cp -r skill-pack/skills/creator-style-motion ~/.claude/skills/
cp -r skill-pack/skills/editing-ground-rules ~/.claude/skills/</div>
          </div>
          <div class="info-card">
            <h3>2. Paste Any Copied Style Lock to Your Agent</h3>
            <div class="code-block">Edit my talking-head video at ./footage/intro/ using the
CREATOR-STYLE-LOCK below. Enforce 1 engine, 1 color palette,
1 font system, and the listed signature animations across 100% of scenes.

[Paste copied CREATOR-STYLE-LOCK block here]</div>
          </div>
          <div class="info-card">
            <h3>3. Powered by ScrollCraft 3D + 99 Live Procedural Animations</h3>
            <p>This website embeds the untouched <code>scrollcraft.js</code> + <code>scrollcraft.css</code> engine from <code>nateherkai/scroll-craft</code> alongside a zero-dependency 60fps Canvas/3D projection engine implementing all 32 YouTubers' unique animations.</p>
          </div>
          <div class="info-card">
            <h3>4. Strict Single-System Guarantee</h3>
            <ul>
              <li><strong>1 Engine:</strong> <code>video-shotcraft</code> OR <code>Vintage Dossier PRO</code>.</li>
              <li><strong>1 Color Palette:</strong> 60-30-10 ratios verified for WCAG contrast.</li>
              <li><strong>1 Font System + Creator Signature Animations:</strong> Borrow Colors A + Fonts B + Animations C cleanly and hold that exact system start to finish.</li>
            </ul>
          </div>
        </div>
      </div>
    `;
  }

  // ===== ENGINE COMPARISON THEATER DIALOG =====
  function openTheater() {
    const dlg = document.getElementById('theater');
    const selC = document.getElementById('theater-creator');
    const selA = document.getElementById('theater-anim');
    if (!selC.options.length) {
      selC.innerHTML = CREATORS.map(c => `<option value="${c.id}">${esc(c.creator)} (${c.aspect})</option>`).join('');
      selC.value = '3blue1brown-long';
    }
    const populateAnims = () => {
      const c = BY_ID[selC.value] || CREATORS[0];
      selA.innerHTML = c.animations.map((a, i) => `<option value="${i}">0${i + 1} · ${esc(a.title)}</option>`).join('');
    };
    const drawTheater = () => {
      const c = BY_ID[selC.value] || CREATORS[0];
      const an = c.animations[Number(selA.value) || 0] || c.animations[0];
      const rShot = buildRecipe({ engine: 'video-shotcraft', aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      const rDoss = buildRecipe({ engine: 'Vintage Dossier PRO', aspect: '16:9', polarity: 'default', colorId: c.id, fontId: c.id, visualId: c.id });
      document.getElementById('theater-body').innerHTML = `
        <div class="dlg-col">
          <h4><span>video-shotcraft</span><span class="meta-muted">Pure Motion Graphics</span></h4>
          <div class="stage-shell"><canvas id="th-cv-shot" class="stage-live"></canvas></div>
        </div>
        <div class="dlg-col">
          <h4><span>Vintage Dossier PRO</span><span class="meta-muted">Tactile Archival Tabletop</span></h4>
          <div class="stage-shell"><canvas id="th-cv-doss" class="stage-live"></canvas></div>
        </div>
      `;
      bindCanvas(document.getElementById('th-cv-shot'), rShot, an, { mini: false, forceWide: true, width: 800, height: 450, startPhase: 0 });
      bindCanvas(document.getElementById('th-cv-doss'), rDoss, an, { mini: false, forceWide: true, width: 800, height: 450, startPhase: 0 });
    };
    populateAnims();
    selC.onchange = () => { populateAnims(); drawTheater(); };
    selA.onchange = drawTheater;
    document.getElementById('theater-open-mixer').onclick = () => {
      const cid = selC.value;
      Object.assign(state.mixer, { colorId: cid, fontId: cid, visualId: cid, animIdx: Number(selA.value) || 0 });
      persistMixer(); dlg.close(); location.hash = '#/mixer';
    };
    dlg.showModal();
    drawTheater();
  }
  document.getElementById('close-theater').addEventListener('click', () => document.getElementById('theater').close());
  document.getElementById('theater').addEventListener('click', e => { if (e.target.id === 'theater') e.target.close(); });

  // ===== MAIN RENDER + SCROLLCRAFT MOUNT =====
  function render() {
    teardown();
    const app = document.getElementById('app');
    const r = parseRoute();
    updateNavActive(r.view);
    if (r.view === 'search') renderSearch(app);
    else if (r.view === 'library') renderLibrary(app);
    else if (r.view === 'detail') renderDetail(app, r.id, r.animIdx);
    else if (r.view === 'mixer') renderMixer(app);
    else if (r.view === 'saved') renderSaved(app);
    else if (r.view === 'install') renderInstall(app);

    // Mount real ScrollCraft runtime cleanly on freshly rendered semantic HTML
    scInstance = window.ScrollCraft.mount(document);
  }

  window.addEventListener('hashchange', () => {
    state.detailEngine = null;
    state.detailAspect = null;
    render();
    scrollTo({ top: 0, behavior: 'instant' });
  });

  const searchEl = document.getElementById('search-input');
  searchEl.addEventListener('input', e => { state.search = e.target.value; render(); });

  window.addEventListener('keydown', e => {
    if (e.key === '/' && document.activeElement !== searchEl && document.activeElement?.tagName !== 'SELECT') {
      e.preventDefault(); searchEl.focus();
    } else if (e.key === 'Escape' && state.search) {
      state.search = ''; searchEl.value = ''; searchEl.blur(); render();
    }
  });

  render();
})();
