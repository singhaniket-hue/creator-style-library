/* ============================================================================
   CreatorAnimations — 60fps Real-Time Per-YouTuber Animation Engine
   ----------------------------------------------------------------------------
   Renders all 99 authentic signature animations across 32 YouTube creators
   directly from their Style Reference animation specs, dynamically themed by:
     - Engine  : video-shotcraft (motion graphics) OR Vintage Dossier PRO (archival desk + paper)
     - Slot A  : Locked 60-30-10 Color Palette
     - Slot B  : Locked Typography System
     - Slot C  : Creator's unique signature animations[]
   ========================================================================== */
(function (global) {
  'use strict';

  const clamp = (x, a, b) => (x < a ? a : x > b ? b : x);
  const clamp01 = x => clamp(x, 0, 1);
  const lerp = (a, b, t) => a + (b - a) * t;
  const easeOutCubic = t => 1 - Math.pow(1 - clamp01(t), 3);
  const easeInOutCubic = t => {
    t = clamp01(t);
    return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  };
  const easeOutBack = t => {
    t = clamp01(t);
    const c1 = 1.70158, c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  };
  const sub = (t, a, b) => clamp01((t - a) / Math.max(0.0001, b - a));

  function hexToRgb(hex) {
    const h = String(hex || '#111827').replace('#', '');
    const f = h.length === 3 ? h.split('').map(c => c + c).join('') : h.slice(0, 6);
    return [parseInt(f.slice(0, 2), 16) || 16, parseInt(f.slice(2, 4), 16) || 20, parseInt(f.slice(4, 6), 16) || 32];
  }
  function rgba(hex, a) {
    const [r, g, b] = hexToRgb(hex);
    return `rgba(${r},${g},${b},${a})`;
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
  function bestInk(bg, dark = '#12151E', light = '#F4F6FA') {
    return wcag(bg, dark) >= wcag(bg, light) ? dark : light;
  }

  function cleanFont(css, fallback) {
    if (!css) return fallback;
    return css.replace(/['"]/g, '');
  }

  function roundRectPath(ctx, x, y, w, h, r) {
    r = Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2);
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function fillRound(ctx, x, y, w, h, r, fill, stroke, lw = 1.5) {
    roundRectPath(ctx, x, y, w, h, r);
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
  }

  function drawArrow(ctx, x1, y1, x2, y2, color, lw = 3, head = 10) {
    const ang = Math.atan2(y2 - y1, x2 - x1);
    ctx.save();
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = lw;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - head * Math.cos(ang - 0.42), y2 - head * Math.sin(ang - 0.42));
    ctx.lineTo(x2 - head * Math.cos(ang + 0.42), y2 - head * Math.sin(ang + 0.42));
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function wrapLines(ctx, text, maxW) {
    const words = String(text || '').split(/\s+/);
    const lines = [];
    let cur = '';
    for (const w of words) {
      const test = cur ? cur + ' ' + w : w;
      if (ctx.measureText(test).width > maxW && cur) {
        lines.push(cur);
        cur = w;
      } else cur = test;
    }
    if (cur) lines.push(cur);
    return lines;
  }

  // ===== SHARED STAGE BACKDROP + DOSSIER PHYSICAL PAPER WRAPPER =====
  function drawBackdrop(ctx, W, H, recipe, opts) {
    const p = recipe.palette;
    const isDossier = recipe.engine === 'Vintage Dossier PRO';
    const motif = recipe.visual.bg_motif || 'coord_grid';

    // Base fill
    const g = ctx.createRadialGradient(W * 0.36, H * 0.24, 10, W * 0.5, H * 0.5, Math.max(W, H) * 0.8);
    if (isDossier) {
      g.addColorStop(0, p.surface);
      g.addColorStop(1, p.deskBg);
    } else {
      g.addColorStop(0, p.surface);
      g.addColorStop(1, p.canvas);
    }
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    // Subtle background pattern (never flat dead black)
    ctx.save();
    const gridCol = isDossier
      ? rgba(p.primary, 0.09)
      : (recipe.isLight ? 'rgba(20,24,34,0.065)' : 'rgba(241,245,249,0.065)');
    if (motif === 'halftone' || motif === 'dots' || motif === 'paper_dots') {
      ctx.fillStyle = isDossier ? rgba(p.primary, 0.14) : (recipe.isLight ? 'rgba(20,24,34,0.10)' : rgba(p.primary, 0.16));
      const step = 22;
      for (let x = step; x < W; x += step) {
        for (let y = step; y < H; y += step) {
          ctx.beginPath();
          ctx.arc(x, y, 1.2, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    } else if (motif === 'starfield') {
      for (let i = 0; i < 65; i++) {
        const sx = ((i * 197) % 1000) / 1000 * W;
        const sy = ((i * 353) % 1000) / 1000 * H;
        const r = (i % 3 === 0) ? 1.8 : 1.0;
        ctx.fillStyle = i % 5 === 0 ? rgba(p.primary, 0.45) : 'rgba(255,255,255,0.28)';
        ctx.beginPath();
        ctx.arc(sx, sy, r, 0, Math.PI * 2);
        ctx.fill();
      }
    } else {
      ctx.strokeStyle = gridCol;
      ctx.lineWidth = 1;
      const step = 42;
      for (let x = step; x < W; x += step) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
      for (let y = step; y < H; y += step) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    }
    ctx.restore();

    // Soft ambient accent bloom
    const bloom = ctx.createRadialGradient(W * 0.78, H * 0.35, 10, W * 0.78, H * 0.35, Math.max(W, H) * 0.55);
    bloom.addColorStop(0, rgba(p.primary, recipe.isLight && !isDossier ? 0.08 : 0.13));
    bloom.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = bloom;
    ctx.fillRect(0, 0, W, H);

    // If Vintage Dossier PRO, stage a physical archival parchment sheet with masking tape!
    const inner = { x: W * 0.075, y: H * 0.12, w: W * 0.85, h: H * 0.76, isPaper: false };
    if (isDossier) {
      const px = W * 0.07, py = H * 0.11, pw = W * 0.86, ph = H * 0.78;
      ctx.save();
      ctx.translate(W / 2, H / 2);
      ctx.rotate(-0.008);
      ctx.translate(-W / 2, -H / 2);
      ctx.shadowColor = 'rgba(0,0,0,0.52)';
      ctx.shadowBlur = 34;
      ctx.shadowOffsetY = 14;
      fillRound(ctx, px, py, pw, ph, 4, p.paperBg, 'rgba(22,25,34,0.28)', 1.5);
      ctx.shadowColor = 'transparent';
      // Top locked accent tape strip
      ctx.fillStyle = p.primary;
      ctx.fillRect(px, py, pw, 6);
      // Masking tape corners
      const drawTape = (tx, ty, rot) => {
        ctx.save();
        ctx.translate(tx, ty);
        ctx.rotate(rot);
        ctx.fillStyle = 'rgba(232,222,198,0.78)';
        ctx.fillRect(-30, -9, 60, 18);
        ctx.restore();
      };
      drawTape(px + 8, py + 8, -0.62);
      drawTape(px + pw - 8, py + 8, 0.62);
      ctx.restore();
      inner.x = px + 26;
      inner.y = py + 28;
      inner.w = pw - 52;
      inner.h = ph - 50;
      inner.isPaper = true;
    }

    // Subtle 4-corner safe badges on full stage (omitted on tiny thumbnails)
    if (!opts.mini) {
      const fDisp = cleanFont(recipe.font.display_css, 'Montserrat, sans-serif');
      const fBody = cleanFont(recipe.font.body_css, 'Inter, sans-serif');
      // TL badge
      const tlTxt = opts.animTitle ? opts.animTitle.toUpperCase() : recipe.cVisual.creator.toUpperCase();
      ctx.save();
      ctx.font = `700 ${Math.round(Math.min(W, H) * 0.023)}px ${fDisp}`;
      const tw = ctx.measureText(tlTxt).width + 26;
      fillRound(ctx, W * 0.055, H * 0.04, tw, 28, 5, rgba(p.surface, 0.92), rgba(p.ink, 0.16), 1);
      ctx.fillStyle = p.primary;
      ctx.fillRect(W * 0.055, H * 0.04, 4, 28);
      ctx.fillStyle = p.ink;
      ctx.textBaseline = 'middle';
      ctx.fillText(tlTxt, W * 0.055 + 14, H * 0.04 + 14);
      // BR engine pill
      const brTxt = `${recipe.cColor.creator} · ${recipe.engine}`;
      ctx.font = `600 ${Math.round(Math.min(W, H) * 0.020)}px ${fBody}`;
      const bw = ctx.measureText(brTxt).width + 26;
      fillRound(ctx, W * 0.945 - bw, H * 0.96 - 24, bw, 24, 12, rgba(p.surface, 0.90), rgba(p.ink, 0.16), 1);
      ctx.fillStyle = p.primary;
      ctx.beginPath(); ctx.arc(W * 0.945 - bw + 12, H * 0.96 - 12, 3.5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = p.muted;
      ctx.fillText(brTxt, W * 0.945 - bw + 21, H * 0.96 - 12);
      ctx.restore();
    }

    return inner;
  }

  // Helper palette accessor aware of Dossier parchment surface!
  function themeCtx(recipe, inner) {
    const p = recipe.palette;
    const isPaper = inner.isPaper;
    const ink = isPaper ? p.paperInk : p.ink;
    const muted = isPaper ? '#475569' : p.muted;
    const cardBg = isPaper ? '#FAF7F0' : p.surface;
    const primText = isPaper ? (wcag(p.paperBg, p.primary) >= 3.2 ? p.primary : '#1D4ED8') : p.primaryTextOnCanvas;
    const alertText = isPaper ? (wcag(p.paperBg, p.alert) >= 3.5 ? p.alert : '#B91C1C') : p.alertTextOnCanvas;
    const fDisp = cleanFont(recipe.font.display_css, 'Montserrat, sans-serif');
    const fBody = cleanFont(recipe.font.body_css, 'Inter, sans-serif');
    const fW = recipe.font.weight || 800;
    const rad = isPaper ? 4 : Math.min(recipe.visual.card_radius || 10, 18);
    return { p, isPaper, ink, muted, cardBg, primText, alertText, fDisp, fBody, fW, rad };
  }

  // ==========================================================================
  // DEDICATED PER-YOUTUBER SIGNATURE ANIMATION RENDERERS (100% REAL-TIME 60FPS)
  // ==========================================================================
  const RENDERERS = {

    // 1. 3Blue1Brown — Matrix Shear Grid Transform
    matrix_shear_grid(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.52, cy = B.y + B.h * 0.55;
      const unit = Math.min(B.w, B.h) * 0.145;
      const k = Math.sin(t * Math.PI * 2 - Math.PI / 2) * 0.65 + 0.65; // 0 -> 1.3 -> 0

      // Unwarped faint reference grid
      ctx.save();
      ctx.beginPath(); ctx.rect(B.x, B.y, B.w, B.h); ctx.clip();
      ctx.strokeStyle = rgba(T.ink, 0.12); ctx.lineWidth = 1;
      for (let i = -5; i <= 5; i++) {
        ctx.beginPath(); ctx.moveTo(cx + i * unit, B.y); ctx.lineTo(cx + i * unit, B.y + B.h); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(B.x, cy + i * unit); ctx.lineTo(B.x + B.w, cy + i * unit); ctx.stroke();
      }
      // Sheared cyan grid
      const tx = (x, y) => cx + (x + k * y) * unit;
      const ty = (x, y) => cy - y * unit;
      ctx.strokeStyle = rgba(T.p.primary, 0.52); ctx.lineWidth = 1.6;
      for (let i = -4; i <= 4; i++) {
        ctx.beginPath(); ctx.moveTo(tx(i, -4), ty(i, -4)); ctx.lineTo(tx(i, 4), ty(i, 4)); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(tx(-5, i), ty(-5, i)); ctx.lineTo(tx(5, i), ty(5, i)); ctx.stroke();
      }
      // Determinant area unit parallelogram
      ctx.fillStyle = rgba(T.p.highlighter, 0.28);
      ctx.strokeStyle = T.p.highlighter; ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(tx(0, 0), ty(0, 0)); ctx.lineTo(tx(1, 0), ty(1, 0));
      ctx.lineTo(tx(1, 1), ty(1, 1)); ctx.lineTo(tx(0, 1), ty(0, 1));
      ctx.closePath(); ctx.fill(); ctx.stroke();
      // Basis vectors i-hat & j-hat
      drawArrow(ctx, tx(0, 0), ty(0, 0), tx(1, 0), ty(1, 0), T.p.secondary, 4, 12);
      drawArrow(ctx, tx(0, 0), ty(0, 0), tx(0, 1), ty(0, 1), T.p.alert, 4, 12);
      ctx.restore();

      // Floating theorem box
      fillRound(ctx, B.x + 12, B.y + 12, Math.min(260, B.w * 0.44), 68, T.rad, rgba(T.cardBg, 0.94), rgba(T.p.primary, 0.5), 1.5);
      ctx.fillStyle = T.primText; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText(`SHEAR k = ${k.toFixed(2)}  ·  det(A) = 1.00`, B.x + 26, B.y + 36);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(`î = [1, 0]   ĵ = [${k.toFixed(1)}, 1]`, B.x + 26, B.y + 62);
    },

    // 2. 3Blue1Brown — Fourier Square-Wave Epicycles
    fourier_epicycles(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const ang = t * Math.PI * 2;
      const ox = B.x + B.w * 0.27, oy = B.y + B.h * 0.54;
      const baseR = Math.min(B.w * 0.16, B.h * 0.27);
      const cols = [T.p.primary, T.p.secondary, T.p.alert, T.p.highlighter, T.ink];
      let x = ox, y = oy;
      for (let i = 0; i < 5; i++) {
        const n = i * 2 + 1;
        const r = baseR * (4 / (n * Math.PI));
        ctx.strokeStyle = rgba(cols[i % cols.length], 0.42);
        ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.stroke();
        const nx = x + r * Math.cos(n * ang);
        const ny = y + r * Math.sin(n * ang);
        ctx.strokeStyle = cols[i % cols.length]; ctx.lineWidth = 2.4;
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(nx, ny); ctx.stroke();
        x = nx; y = ny;
      }
      // Wave trace on right
      const wx0 = B.x + B.w * 0.48, ww = B.w * 0.48;
      ctx.strokeStyle = rgba(T.p.highlighter, 0.55); ctx.setLineDash([5, 5]); ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(wx0, y); ctx.stroke();
      ctx.setLineDash([]);
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3;
      ctx.beginPath();
      for (let px = 0; px <= ww; px += 3) {
        const ph = ang - (px / ww) * Math.PI * 3.2;
        let wy = 0;
        for (let i = 0; i < 5; i++) { const n = i * 2 + 1; wy += baseR * (4 / (n * Math.PI)) * Math.sin(n * ph); }
        if (px === 0) ctx.moveTo(wx0 + px, oy + wy); else ctx.lineTo(wx0 + px, oy + wy);
      }
      ctx.stroke();
      ctx.fillStyle = T.p.highlighter;
      ctx.beginPath(); ctx.arc(wx0, y, 5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.eq || 'f(t) = Σ (4/nπ) sin(nωt)', B.x + 14, B.y + 28);
    },

    // 3. 3Blue1Brown — Riemann Integral Convergence
    riemann_integral(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 36, gy = B.y + B.h - 46, gw = B.w - 72, gh = B.h - 110;
      const steps = [4, 8, 14, 24, 42];
      const n = steps[Math.min(steps.length - 1, Math.floor(t * steps.length))];
      const fn = u => 0.18 + 0.68 * Math.sin(u * Math.PI * 0.85) + 0.14 * Math.sin(u * Math.PI * 2.2);

      // Axes
      ctx.strokeStyle = rgba(T.ink, 0.35); ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh); ctx.lineTo(gx, gy); ctx.lineTo(gx + gw, gy); ctx.stroke();

      // Rectangles
      const dx = gw / n;
      for (let i = 0; i < n; i++) {
        const h = fn((i + 0.5) / n) * gh;
        ctx.fillStyle = rgba(T.p.primary, 0.28 + 0.15 * (i % 2));
        ctx.strokeStyle = T.p.primary; ctx.lineWidth = n > 20 ? 0.9 : 1.5;
        ctx.fillRect(gx + i * dx, gy - h, dx - 1, h);
        ctx.strokeRect(gx + i * dx, gy - h, dx - 1, h);
      }
      // True curve
      ctx.strokeStyle = T.p.highlighter; ctx.lineWidth = 3.2;
      ctx.beginPath();
      for (let px = 0; px <= gw; px += 4) {
        const y = gy - fn(px / gw) * gh;
        if (px === 0) ctx.moveTo(gx + px, y); else ctx.lineTo(gx + px, y);
      }
      ctx.stroke();

      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 20px ${T.fDisp}`;
      ctx.fillText(params.eq || '∫ f(x) dx', B.x + 36, B.y + 30);
      ctx.fillStyle = T.primText; ctx.font = `700 14px ${T.fBody}`;
      ctx.fillText(`n = ${n} rectangles   ·   Δx = ${(1 / n).toFixed(3)}`, B.x + 36, B.y + 54);
    },

    // 4. 3Blue1Brown / Veritasium — Bayes Area Square Proof
    bayes_area_proof(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const sq = Math.min(B.w * 0.44, B.h * 0.72);
      const sx = B.x + B.w * 0.08, sy = B.y + (B.h - sq) * 0.56;
      const pH = lerp(0.18, 0.34, easeInOutCubic((Math.sin(t * Math.PI * 2) + 1) / 2));
      const truePos = 0.88, falsePos = 0.16;

      fillRound(ctx, sx, sy, sq, sq, 6, rgba(T.ink, 0.06), rgba(T.ink, 0.25), 1.5);
      // True positives (H & E)
      ctx.fillStyle = rgba(T.p.secondary, 0.75);
      ctx.fillRect(sx, sy + sq * (1 - truePos), sq * pH, sq * truePos);
      // False positives (~H & E)
      ctx.fillStyle = rgba(T.p.alert, 0.65);
      ctx.fillRect(sx + sq * pH, sy + sq * (1 - falsePos), sq * (1 - pH), sq * falsePos);
      // Vertical prior divider
      ctx.strokeStyle = T.p.highlighter; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(sx + sq * pH, sy); ctx.lineTo(sx + sq * pH, sy + sq); ctx.stroke();

      const post = (pH * truePos) / (pH * truePos + (1 - pH) * falsePos);
      const rx = sx + sq + 28;
      ctx.fillStyle = T.primText; ctx.font = `700 13px ${T.fBody}`;
      ctx.fillText(params.title || 'BAYESIAN CONDITIONING', rx, sy + 24);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 38px ${T.fDisp}`;
      ctx.fillText(`${(post * 100).toFixed(1)}%`, rx, sy + 72);
      ctx.fillStyle = T.muted; ctx.font = `600 14px ${T.fBody}`;
      ctx.fillText(`Prior P(H) = ${(pH * 100).toFixed(0)}%`, rx, sy + 104);
      ctx.fillStyle = T.p.secondary; ctx.fillRect(rx, sy + 126, 12, 12);
      ctx.fillStyle = T.ink; ctx.fillText('True Positive Area', rx + 18, sy + 137);
      ctx.fillStyle = T.p.alert; ctx.fillRect(rx, sy + 150, 12, 12);
      ctx.fillStyle = T.ink; ctx.fillText('False Positive Area', rx + 18, sy + 161);
    },
    bayesian_sweep(ctx, B, t, rec, params) { return RENDERERS.bayes_area_proof(ctx, B, t, rec, params); },

    // 5. Alex Hormozi — Value Equation Live Build
    value_equation(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const p1 = easeOutBack(sub(t, 0.04, 0.28));
      const p2 = easeOutBack(sub(t, 0.24, 0.48));
      const slash = easeOutCubic(sub(t, 0.52, 0.78));
      const cx = B.x + B.w * 0.5, cy = B.y + B.h * 0.5;

      // Numerator
      ctx.save(); ctx.globalAlpha = clamp01(p1);
      ctx.textAlign = 'center';
      ctx.fillStyle = T.p.primary; ctx.font = `900 ${Math.round(B.w * 0.036)}px ${T.fDisp}`;
      ctx.fillText(`${params.num1 || 'DREAM OUTCOME'}  ×  ${params.num2 || 'LIKELIHOOD'}`, cx, cy - 36);
      ctx.restore();

      // Fraction bar
      const bw = B.w * 0.78 * easeOutCubic(sub(t, 0.16, 0.42));
      ctx.fillStyle = T.ink;
      ctx.fillRect(cx - bw / 2, cy - 6, bw, 5);

      // Denominator
      ctx.save(); ctx.globalAlpha = clamp01(p2);
      ctx.textAlign = 'center';
      ctx.fillStyle = T.alertText; ctx.font = `800 ${Math.round(B.w * 0.033)}px ${T.fDisp}`;
      ctx.fillText(`${params.den1 || 'TIME DELAY'}  ×  ${params.den2 || 'EFFORT'}`, cx, cy + 44);
      // Slash through denominator -> 0
      if (slash > 0) {
        ctx.strokeStyle = T.p.alert; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.moveTo(cx - bw * 0.42, cy + 36); ctx.lineTo(cx - bw * 0.42 + bw * 0.84 * slash, cy + 36); ctx.stroke();
      }
      ctx.restore();

      // Result badge
      const p3 = easeOutBack(sub(t, 0.68, 0.88));
      if (p3 > 0.01) {
        ctx.save(); ctx.translate(cx, cy + 106); ctx.scale(p3, p3);
        fillRound(ctx, -110, -24, 220, 48, 8, T.p.secondary);
        ctx.fillStyle = bestInk(T.p.secondary); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.font = `900 22px ${T.fDisp}`;
        ctx.fillText(params.result || 'VALUE → ∞', 0, 1);
        ctx.restore();
      }
    },

    // 6. Alex Hormozi — LTV:CAC Profit Multiplier
    ltv_cac_multiplier(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const p1 = easeOutCubic(sub(t, 0.05, 0.45));
      const p2 = easeOutBack(sub(t, 0.48, 0.80));
      const baseY = B.y + B.h * 0.84;
      const maxH = B.h * 0.62;
      const barW = B.w * 0.17;

      // CAC Bar
      const h1 = maxH * 0.18 * p1;
      fillRound(ctx, B.x + B.w * 0.14, baseY - h1, barW, h1, 6, T.p.alert);
      ctx.fillStyle = T.ink; ctx.font = `800 18px ${T.fDisp}`; ctx.textAlign = 'center';
      ctx.fillText(`CAC ${params.cac || '$420'}`, B.x + B.w * 0.14 + barW / 2, baseY + 24);

      // LTV Bar
      const h2 = maxH * 0.96 * easeOutCubic(sub(t, 0.16, 0.68));
      fillRound(ctx, B.x + B.w * 0.40, baseY - h2, barW, h2, 6, T.p.secondary);
      ctx.fillText(`LTV ${params.ltv || '$5,964'}`, B.x + B.w * 0.40 + barW / 2, baseY + 24);

      // Multiplier callout
      ctx.save();
      ctx.translate(B.x + B.w * 0.78, B.y + B.h * 0.46);
      ctx.scale(Math.max(0.01, p2), Math.max(0.01, p2));
      fillRound(ctx, -92, -62, 184, 124, 12, T.cardBg, T.p.primary, 3);
      ctx.fillStyle = T.primText; ctx.font = `900 46px ${T.fDisp}`; ctx.textAlign = 'center';
      ctx.fillText(params.ratio || '14.2×', 0, 8);
      ctx.fillStyle = T.muted; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText('LEVERAGE RATIO', 0, 38);
      ctx.restore();
      ctx.textAlign = 'left';
    },

    // 7. Alex Hormozi — Yellow Legal Pad Checklist Slam
    legal_pad_checklist(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const pw = Math.min(B.w * 0.76, 560), ph = B.h * 0.86;
      const px = B.x + (B.w - pw) / 2, py = B.y + (B.h - ph) / 2;
      fillRound(ctx, px, py, pw, ph, 6, T.p.highlighter, 'rgba(0,0,0,0.22)', 2);
      // Pad top binding + red margin
      ctx.fillStyle = '#18181B'; ctx.fillRect(px, py, pw, 36);
      ctx.fillStyle = '#FFFFFF'; ctx.font = `800 14px ${T.fDisp}`;
      ctx.fillText(params.header || 'GRAND SLAM CHECKLIST', px + 22, py + 23);
      ctx.strokeStyle = 'rgba(220,38,38,0.45)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(px + 54, py + 36); ctx.lineTo(px + 54, py + ph); ctx.stroke();

      const items = params.items || ['Guarantee', 'Speed', 'Proof', 'Scarcity'];
      const rowH = (ph - 58) / items.length;
      items.forEach((txt, i) => {
        const ry = py + 48 + i * rowH;
        ctx.strokeStyle = 'rgba(15,23,42,0.14)'; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(px + 12, ry + rowH - 8); ctx.lineTo(px + pw - 12, ry + rowH - 8); ctx.stroke();
        const prog = easeOutBack(sub(t, 0.08 + i * 0.18, 0.24 + i * 0.18));
        if (prog > 0.02) {
          ctx.save(); ctx.globalAlpha = clamp01(prog);
          ctx.strokeStyle = '#15803D'; ctx.lineWidth = 4; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(px + 20, ry + rowH * 0.48); ctx.lineTo(px + 30, ry + rowH * 0.62); ctx.lineTo(px + 46, ry + rowH * 0.30); ctx.stroke();
          ctx.fillStyle = '#111827'; ctx.font = `800 ${Math.round(Math.min(20, pw * 0.042))}px ${T.fDisp}`;
          ctx.fillText(txt, px + 68, ry + rowH * 0.56);
          ctx.restore();
        }
      });
    },

    // 8. Ali Abdaal — Notion Checklist Card Pop
    notion_checklist(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.78, 560), ch = B.h * 0.82;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      const scale = lerp(0.94, 1, easeOutBack(sub(t, 0, 0.22)));
      ctx.save();
      ctx.translate(cx + cw / 2, cy + ch / 2); ctx.scale(scale, scale); ctx.translate(-(cx + cw / 2), -(cy + ch / 2));
      fillRound(ctx, cx, cy, cw, ch, Math.max(12, T.rad), T.cardBg, rgba(T.ink, 0.14), 1.5);
      // Notion top accent dot row
      ctx.fillStyle = T.p.primary; ctx.beginPath(); ctx.arc(cx + 26, cy + 28, 7, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 20px ${T.fDisp}`;
      ctx.fillText(params.header || 'Focus Checklist', cx + 44, cy + 34);
      const items = params.items || ['Block 1', 'Block 2', 'Block 3'];
      const rowH = (ch - 66) / items.length;
      items.forEach((txt, i) => {
        const ry = cy + 56 + i * rowH;
        const done = easeOutBack(sub(t, 0.16 + i * 0.18, 0.34 + i * 0.18));
        fillRound(ctx, cx + 20, ry, cw - 40, rowH - 12, 10, done > 0.5 ? rgba(T.p.secondary, 0.24) : rgba(T.ink, 0.04), rgba(T.ink, 0.08), 1);
        fillRound(ctx, cx + 34, ry + (rowH - 34) / 2, 22, 22, 6, done > 0.4 ? T.p.secondary : 'transparent', T.p.secondary, 2);
        if (done > 0.4) {
          ctx.strokeStyle = bestInk(T.p.secondary); ctx.lineWidth = 2.6; ctx.beginPath();
          ctx.moveTo(cx + 39, ry + (rowH - 12) / 2); ctx.lineTo(cx + 43, ry + (rowH - 12) / 2 + 5); ctx.lineTo(cx + 51, ry + (rowH - 12) / 2 - 5); ctx.stroke();
        }
        ctx.fillStyle = T.ink; ctx.font = `600 15px ${T.fBody}`;
        ctx.fillText(txt, cx + 68, ry + (rowH - 12) / 2 + 5);
      });
      ctx.restore();
    },

    // 9. Ali Abdaal — Joy × Leverage Procreate Quadrant Sketch
    joy_leverage_quadrant(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const ox = B.x + B.w * 0.14, oy = B.y + B.h * 0.82;
      const aw = B.w * 0.72, ah = B.h * 0.66;
      const pAxis = easeOutCubic(sub(t, 0.04, 0.35));
      ctx.strokeStyle = T.ink; ctx.lineWidth = 3; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + aw * pAxis, oy); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox, oy - ah * pAxis); ctx.stroke();
      // Quadrant dashed center lines
      ctx.strokeStyle = rgba(T.ink, 0.22); ctx.setLineDash([6, 6]); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(ox + aw / 2, oy); ctx.lineTo(ox + aw / 2, oy - ah); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ox, oy - ah / 2); ctx.lineTo(ox + aw, oy - ah / 2); ctx.stroke();
      ctx.setLineDash([]);
      // Sweet spot highlight circle drawing in top-right quadrant
      const pCirc = easeOutCubic(sub(t, 0.42, 0.82));
      const sx = ox + aw * 0.76, sy = oy - ah * 0.74;
      ctx.fillStyle = rgba(T.p.highlighter, 0.38 * pCirc);
      ctx.beginPath(); ctx.ellipse(sx, sy, aw * 0.22, ah * 0.22, 0, 0, Math.PI * 2 * pCirc); ctx.fill();
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3.5;
      ctx.beginPath(); ctx.ellipse(sx, sy, aw * 0.22, ah * 0.22, -0.08, 0, Math.PI * 2 * pCirc); ctx.stroke();

      ctx.fillStyle = T.ink; ctx.font = `700 13px ${T.fBody}`;
      ctx.fillText(params.y || '↑ HIGH JOY', ox + 10, oy - ah + 14);
      ctx.fillText(params.x || 'HIGH LEVERAGE →', ox + aw - 130, oy + 22);
      if (pCirc > 0.4) {
        ctx.textAlign = 'center'; ctx.font = `${T.fW} 15px ${T.fDisp}`;
        ctx.fillText(params.zone || 'SWEET SPOT ★', sx, sy + 5);
        ctx.textAlign = 'left';
      }
    },

    // 10. Editorial Highlight Documents (Ali Abdaal / Vox / Johnny Harris / PubMed / LLA)
    book_pastel_highlight(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.84, 620), ch = B.h * 0.76;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, T.rad, T.cardBg, rgba(T.ink, 0.16), 1.5);
      ctx.fillStyle = T.primText; ctx.font = `700 12.5px ${T.fBody}`;
      ctx.fillText(params.book || params.paper || params.doc || params.journal || 'EXCERPT', cx + 26, cy + 32);
      ctx.strokeStyle = rgba(T.ink, 0.18); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(cx + 26, cy + 44); ctx.lineTo(cx + cw - 26, cy + 44); ctx.stroke();

      const fs = Math.round(Math.min(22, cw * 0.039));
      ctx.font = `700 ${fs}px ${T.fDisp}`;
      const pre = params.pre || '';
      const hl = params.hl || '';
      const post = params.post || '';
      let y = cy + 78;
      for (const ln of wrapLines(ctx, pre, cw - 52)) {
        ctx.fillStyle = T.ink; ctx.fillText(ln, cx + 26, y); y += fs * 1.42;
      }
      // Animated chisel-tip highlighter strictly BEHIND ink!
      const sw = easeOutCubic(sub(t, 0.22, 0.68));
      for (const ln of wrapLines(ctx, hl, cw - 52)) {
        const lw = ctx.measureText(ln).width;
        ctx.fillStyle = T.p.highlighter;
        ctx.fillRect(cx + 22, y - fs * 0.84, (lw + 10) * sw, fs * 1.06);
        ctx.fillStyle = bestInk(T.p.highlighter, '#111827', '#FFFFFF');
        ctx.fillText(ln, cx + 26, y);
        y += fs * 1.42;
      }
      for (const ln of wrapLines(ctx, post, cw - 52)) {
        ctx.fillStyle = T.muted; ctx.fillText(ln, cx + 26, y); y += fs * 1.42;
      }
      if (params.stamp) {
        const sp = easeOutBack(sub(t, 0.68, 0.88));
        if (sp > 0.02) {
          ctx.save(); ctx.translate(cx + cw - 96, cy + ch - 36); ctx.rotate(-0.11); ctx.scale(sp, sp);
          fillRound(ctx, -74, -18, 148, 36, 4, rgba(T.p.alert, 0.08), T.p.alert, 3);
          ctx.fillStyle = T.p.alert; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.font = `900 15px ${T.fDisp}`; ctx.fillText(params.stamp, 0, 1);
          ctx.restore();
        }
      }
    },
    broadsheet_marker(ctx, B, t, rec, params) { return RENDERERS.book_pastel_highlight(ctx, B, t, rec, params); },
    canary_gazette(ctx, B, t, rec, params) { return RENDERERS.book_pastel_highlight(ctx, B, t, rec, params); },
    pubmed_wipe(ctx, B, t, rec, params) { return RENDERERS.book_pastel_highlight(ctx, B, t, rec, params); },
    gazette_clause_stamp(ctx, B, t, rec, params) { return RENDERERS.book_pastel_highlight(ctx, B, t, rec, params); },

    // 11. Cleo Abram — Huge If True Asterisk Thesis
    asterisk_thesis(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const ax = B.x + B.w * 0.22, ay = B.y + B.h * 0.5;
      const r = Math.min(B.w, B.h) * 0.16;
      const spin = t * Math.PI * 2;
      ctx.save();
      ctx.translate(ax, ay); ctx.rotate(spin);
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = r * 0.24; ctx.lineCap = 'round';
      for (let i = 0; i < 4; i++) {
        ctx.rotate(Math.PI / 4);
        ctx.beginPath(); ctx.moveTo(-r, 0); ctx.lineTo(r, 0); ctx.stroke();
      }
      ctx.fillStyle = T.p.highlighter;
      ctx.beginPath(); ctx.arc(0, 0, r * 0.24, 0, Math.PI * 2); ctx.fill();
      ctx.restore();

      const tx = B.x + B.w * 0.40;
      const p = easeOutCubic(sub(t, 0.1, 0.45));
      ctx.save(); ctx.globalAlpha = p;
      ctx.fillStyle = T.primText; ctx.font = `800 14px ${T.fBody}`;
      ctx.fillText(params.kicker || 'HUGE IF TRUE', tx, ay - 46);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} ${Math.round(B.w * 0.044)}px ${T.fDisp}`;
      let yy = ay - 4;
      for (const ln of wrapLines(ctx, params.title || 'CLEAN ABUNDANT ENERGY', B.w * 0.54)) {
        ctx.fillText(ln, tx, yy); yy += Math.round(B.w * 0.048);
      }
      ctx.fillStyle = T.muted; ctx.font = `500 14.5px ${T.fBody}`;
      for (const ln of wrapLines(ctx, params.sub || '', B.w * 0.54)) {
        ctx.fillText(ln, tx, yy + 8); yy += 20;
      }
      ctx.restore();
    },

    // 12. Cleo Abram — Exponential Cost Collapse Curve (Wright's Law)
    wrights_cost_plunge(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 42, gy = B.y + B.h - 52, gw = B.w - 84, gh = B.h - 115;
      ctx.strokeStyle = rgba(T.ink, 0.25); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh); ctx.lineTo(gx, gy); ctx.lineTo(gx + gw, gy); ctx.stroke();
      const prog = easeOutCubic(sub(t, 0.06, 0.72));
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 4;
      ctx.beginPath();
      const pts = 60;
      for (let i = 0; i <= pts * prog; i++) {
        const u = i / pts;
        const yVal = Math.exp(-4.2 * u);
        const px = gx + u * gw, py = gy - yVal * gh;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      // Glowing end beacon
      const ex = gx + prog * gw, ey = gy - Math.exp(-4.2 * prog) * gh;
      ctx.fillStyle = T.p.highlighter; ctx.beginPath(); ctx.arc(ex, ey, 7, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'EXPONENTIAL COST COLLAPSE', gx, B.y + 30);
      if (prog > 0.7) {
        fillRound(ctx, gx + gw - 126, gy - gh * 0.75, 118, 44, 8, T.p.secondary);
        ctx.fillStyle = bestInk(T.p.secondary); ctx.font = `900 22px ${T.fDisp}`; ctx.textAlign = 'center';
        ctx.fillText(params.drop || '-99.8%', gx + gw - 67, gy - gh * 0.75 + 29);
        ctx.textAlign = 'left';
      }
      ctx.fillStyle = T.muted; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText(params.start || '$100M', gx + 8, gy - gh + 16);
      ctx.fillText(params.end || '$200', gx + gw - 74, gy - 12);
    },

    // 13. Cleo Abram — Fusion Q-Factor Ignition Bars
    fusion_q_ignition(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const bars = params.bars || [['1997', 0.67], ['2021', 0.72], ['2022', 1.54], ['2025', 2.4]];
      const gx = B.x + 34, gy = B.y + B.h - 46, gw = B.w - 68, gh = B.h - 110;
      const thY = gy - (1.0 / 2.6) * gh;
      // Ignition laser line
      ctx.strokeStyle = T.p.highlighter; ctx.setLineDash([7, 5]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, thY); ctx.lineTo(gx + gw, thY); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = T.p.highlighter; ctx.font = `800 11px ${T.fBody}`;
      ctx.fillText(params.threshold || 'Q = 1.0 IGNITION', gx + 6, thY - 8);

      const slot = gw / bars.length;
      bars.forEach(([lbl, val], i) => {
        const p = easeOutBack(sub(t, 0.08 + i * 0.14, 0.36 + i * 0.14));
        const h = (val / 2.6) * gh * clamp01(p);
        const bx = gx + i * slot + slot * 0.18, bw = slot * 0.64;
        const col = val >= 1 ? T.p.primary : rgba(T.muted, 0.55);
        fillRound(ctx, bx, gy - h, bw, h, 6, col);
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `800 14px ${T.fDisp}`;
        ctx.fillText(`Q=${val}`, bx + bw / 2, gy - h - 8);
        ctx.fillStyle = T.muted; ctx.font = `600 12px ${T.fBody}`;
        ctx.fillText(lbl, bx + bw / 2, gy + 18);
      });
      ctx.textAlign = 'left';
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'FUSION Q-FACTOR', gx, B.y + 30);
    },

    // 14. Dhruv Rathee — Investigative Chapter Banner Wipe
    chapter_banner_wipe(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const wipe = easeOutCubic(sub(t, 0.05, 0.45));
      const bw = B.w * 0.86, bh = B.h * 0.58;
      const bx = B.x + (B.w - bw) / 2, by = B.y + (B.h - bh) / 2;
      ctx.save();
      ctx.beginPath(); ctx.rect(bx, by, bw * wipe, bh); ctx.clip();
      fillRound(ctx, bx, by, bw, bh, T.rad, T.cardBg, rgba(T.p.primary, 0.5), 2);
      ctx.fillStyle = T.p.primary; ctx.fillRect(bx, by, 10, bh);
      ctx.fillStyle = T.primText; ctx.font = `800 15px ${T.fBody}`;
      ctx.fillText(params.chapter || 'CHAPTER 02', bx + 36, by + 48);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} ${Math.round(B.w * 0.056)}px ${T.fDisp}`;
      ctx.fillText(params.title || 'THE REALITY', bx + 36, by + 106);
      ctx.fillStyle = T.muted; ctx.font = `500 16px ${T.fBody}`;
      ctx.fillText(params.sub || '', bx + 36, by + 142);
      ctx.fillStyle = T.p.alert; ctx.fillRect(bx + 36, by + bh - 26, bw * 0.36 * easeOutCubic(sub(t, 0.38, 0.72)), 5);
      ctx.restore();
    },

    // 15. Dhruv Rathee — Gazette Audit Red-Circle Reveal
    gazette_red_circle(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.84, 620), ch = B.h * 0.78;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, T.rad, T.cardBg, rgba(T.ink, 0.16), 1.5);
      ctx.fillStyle = T.alertText; ctx.font = `800 12.5px ${T.fBody}`;
      ctx.fillText(params.doc || 'GAZETTE AUDIT', cx + 26, cy + 32);
      const fs = Math.round(Math.min(22, cw * 0.04));
      ctx.font = `700 ${fs}px ${T.fDisp}`;
      ctx.fillStyle = T.ink; ctx.fillText(params.pre || 'Software flagged', cx + 26, cy + 78);
      // Highlight + hand-drawn crimson circle around focal metric!
      const hlTxt = params.hl || '91,00,000 voter entries';
      const hlW = ctx.measureText(hlTxt).width;
      const sw = easeOutCubic(sub(t, 0.14, 0.45));
      ctx.fillStyle = T.p.highlighter;
      ctx.fillRect(cx + 22, cy + 92, (hlW + 12) * sw, fs * 1.15);
      ctx.fillStyle = bestInk(T.p.highlighter);
      ctx.fillText(hlTxt, cx + 26, cy + 92 + fs * 0.9);
      // Animated hand-drawn red circle!
      const circ = easeOutCubic(sub(t, 0.45, 0.82));
      if (circ > 0.01) {
        ctx.save();
        ctx.strokeStyle = T.p.alert; ctx.lineWidth = 4; ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.ellipse(cx + 26 + hlW / 2, cy + 92 + fs * 0.56, hlW * 0.58, fs * 0.92, -0.04, 0, Math.PI * 2.08 * circ);
        ctx.stroke();
        ctx.restore();
      }
      ctx.fillStyle = T.muted; ctx.font = `600 ${Math.round(fs * 0.78)}px ${T.fBody}`;
      ctx.fillText(params.post || '', cx + 26, cy + 92 + fs * 2.2);
      if (params.source) {
        ctx.fillStyle = T.primText; ctx.font = `700 11.5px ${T.fBody}`;
        ctx.fillText(`SOURCE: ${params.source}`, cx + 26, cy + ch - 20);
      }
    },

    // 16. Dhruv Rathee — Claim vs Audited Fact Comparison
    claim_vs_fact_bars(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 28, gw = B.w - 56;
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 20px ${T.fDisp}`;
      ctx.fillText(params.title || 'CLAIM VS AUDITED FACT', gx, B.y + 34);
      const pA = easeOutCubic(sub(t, 0.08, 0.45));
      const pB = easeOutCubic(sub(t, 0.28, 0.68));
      const drawRow = (y, lbl, val, col, prog) => {
        fillRound(ctx, gx, y, gw, 72, T.rad, T.cardBg, rgba(col, 0.45), 1.5);
        ctx.fillStyle = T.ink; ctx.font = `700 14px ${T.fBody}`; ctx.fillText(lbl, gx + 16, y + 26);
        ctx.fillStyle = col; ctx.textAlign = 'right'; ctx.font = `900 18px ${T.fDisp}`;
        ctx.fillText(`${Math.round(val * prog)}%`, gx + gw - 16, y + 27); ctx.textAlign = 'left';
        fillRound(ctx, gx + 16, y + 40, gw - 32, 18, 5, rgba(T.ink, 0.09));
        fillRound(ctx, gx + 16, y + 40, Math.max(8, (gw - 32) * (val / 100) * prog), 18, 5, col);
      };
      drawRow(B.y + 60, params.aLabel || 'Official Claim', params.aVal || 94, T.p.secondary, pA);
      drawRow(B.y + 150, params.bLabel || 'Audited Reality', params.bVal || 28, T.p.alert, pB);
      if (params.source) {
        ctx.fillStyle = T.muted; ctx.font = `600 12px ${T.fBody}`;
        ctx.fillText(`Source: ${params.source}`, gx, B.y + B.h - 14);
      }
    },

    // 17. Dhruv Rathee — Budget Comparison Tower Reveal
    budget_capex_towers(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const yrs = params.years || [['2020', 28], ['2022', 46], ['2024', 71], ['2026', 94]];
      const gx = B.x + 36, gy = B.y + B.h - 44, gw = B.w - 72, gh = B.h - 110;
      const slot = gw / yrs.length;
      yrs.forEach(([yLbl, v], i) => {
        const p = easeOutCubic(sub(t, 0.06 + i * 0.14, 0.36 + i * 0.14));
        const h = (v / 100) * gh * p;
        const bx = gx + i * slot + slot * 0.18, bw = slot * 0.64;
        fillRound(ctx, bx, gy - h, bw, h, 5, i === yrs.length - 1 ? T.p.primary : rgba(T.p.secondary, 0.65));
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `700 13px ${T.fBody}`;
        ctx.fillText(yLbl, bx + bw / 2, gy + 18);
      });
      ctx.textAlign = 'left';
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'MULTI-YEAR BUDGET AUDIT', gx, B.y + 28);
      const bp = easeOutBack(sub(t, 0.56, 0.80));
      if (bp > 0.02) {
        fillRound(ctx, gx + gw - 140, B.y + 12, 134, 34, 6, T.p.alert);
        ctx.fillStyle = bestInk(T.p.alert); ctx.textAlign = 'center'; ctx.font = `900 14px ${T.fDisp}`;
        ctx.fillText(params.badge || '+312% SURGE', gx + gw - 73, B.y + 34);
        ctx.textAlign = 'left';
      }
    },

    // 18. Gawx Art — Kodak 16mm Film Gate Slam
    kodak_16mm_gate(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const stepT = Math.floor(t * 14) / 14; // authentic 12-14fps indie cadence!
      const jitterX = Math.sin(stepT * 43) * 2.5, jitterY = Math.cos(stepT * 31) * 2.0;
      ctx.save(); ctx.translate(jitterX, jitterY);
      // 16mm film strips left & right
      ctx.fillStyle = '#0D0C0E';
      ctx.fillRect(B.x, B.y, 34, B.h); ctx.fillRect(B.x + B.w - 34, B.y, 34, B.h);
      const sprockets = 6;
      for (let i = 0; i < sprockets; i++) {
        const sy = B.y + ((i + (stepT * 2) % 1) / sprockets) * B.h;
        fillRound(ctx, B.x + 8, sy, 18, 22, 4, '#2A2524');
        fillRound(ctx, B.x + B.w - 26, sy, 18, 22, 4, '#2A2524');
      }
      // Halation coral rim glow
      fillRound(ctx, B.x + 42, B.y + 10, B.w - 84, B.h - 20, 14, T.cardBg, T.p.alert, 3);
      const sc = easeOutBack(sub(t, 0.08, 0.34));
      ctx.translate(B.x + B.w / 2, B.y + B.h / 2); ctx.scale(sc, sc);
      ctx.textAlign = 'center';
      ctx.fillStyle = T.alertText; ctx.font = `800 13px ${T.fBody}`;
      ctx.fillText(params.code || 'KODAK 250D · 16MM', 0, -44);
      ctx.fillStyle = T.ink; ctx.font = `900 ${Math.round(B.w * 0.068)}px ${T.fDisp}`;
      ctx.fillText(params.title || 'CREATE ANYWAY.', 0, 12);
      ctx.fillStyle = T.primText; ctx.font = `700 15px ${T.fBody}`;
      ctx.fillText(params.sub || '', 0, 48);
      ctx.restore();
    },

    // 19. Gawx Art — Four-Panel Jazz Beat Split
    jazz_four_panel(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const panels = params.panels || ['01 SKETCH', '02 INK', '03 COLOR', '04 FILM'];
      const cols = [T.p.primary, T.p.alert, T.p.secondary, T.p.highlighter];
      const gap = 12, pw = (B.w - gap) / 2, ph = (B.h - gap) / 2;
      panels.forEach((lbl, i) => {
        const c = i % 2, r = Math.floor(i / 2);
        const px = B.x + c * (pw + gap), py = B.y + r * (ph + gap);
        const p = easeOutBack(sub(t, i * 0.16, 0.20 + i * 0.16));
        if (p < 0.02) return;
        ctx.save();
        ctx.translate(px + pw / 2, py + ph / 2); ctx.scale(p, p); ctx.translate(-(px + pw / 2), -(py + ph / 2));
        fillRound(ctx, px, py, pw, ph, 10, T.cardBg, cols[i], 3);
        // Live doodle squiggle inside each beat panel
        ctx.strokeStyle = cols[i]; ctx.lineWidth = 3; ctx.lineCap = 'round';
        ctx.beginPath();
        for (let k = 0; k < 24; k++) {
          const ux = px + 24 + (k / 23) * (pw - 48);
          const uy = py + ph * 0.56 + Math.sin(k * 0.8 + i + t * 8) * 14;
          if (k === 0) ctx.moveTo(ux, uy); else ctx.lineTo(ux, uy);
        }
        ctx.stroke();
        ctx.fillStyle = T.ink; ctx.font = `900 17px ${T.fDisp}`;
        ctx.fillText(lbl, px + 18, py + 32);
        ctx.restore();
      });
    },

    // 20. Gawx Art — Marker Swatch Palette Pop
    marker_swatch_pop(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const names = params.names || ['CORAL', 'OCHRE', 'TEAL', 'YELLOW'];
      const cols = [T.p.alert, T.p.primary, T.p.secondary, T.p.highlighter];
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.82;
      names.forEach((nm, i) => {
        const p = easeOutBack(sub(t, 0.06 + i * 0.14, 0.30 + i * 0.14));
        const ang = lerp(0, (-0.42 + i * 0.28), p);
        ctx.save();
        ctx.translate(cx, cy); ctx.rotate(ang);
        const sw = Math.min(115, B.w * 0.18), sh = B.h * 0.64;
        fillRound(ctx, -sw / 2, -sh, sw, sh, 10, '#FAF7F0', 'rgba(0,0,0,0.25)', 2);
        fillRound(ctx, -sw / 2 + 8, -sh + 8, sw - 16, sh * 0.64, 6, cols[i]);
        ctx.fillStyle = '#18181B'; ctx.textAlign = 'center'; ctx.font = `800 11px ${T.fDisp}`;
        ctx.fillText(nm, 0, -sh * 0.18);
        ctx.restore();
      });
    },

    // 21. Iman Gadzhi — Stripe Revenue Odometer Card
    revenue_odometer(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.78, 560), ch = B.h * 0.62;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 14, T.cardBg, T.p.primary, 2);
      // Specular champagne-gold rim sweep
      const sx = cx + cw * t;
      const sg = ctx.createLinearGradient(sx - 60, cy, sx + 60, cy);
      sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.5, rgba(T.p.primary, 0.35)); sg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = sg; ctx.fillRect(cx, cy, cw, 4);

      const val = Math.round((params.target || 1420850) * easeOutCubic(sub(t, 0.04, 0.72)));
      ctx.fillStyle = T.muted; ctx.font = `700 13px ${T.fBody}`;
      ctx.fillText(params.kicker || 'NET REVENUE', cx + 32, cy + 44);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} ${Math.round(cw * 0.115)}px ${T.fDisp}`;
      ctx.fillText(`${params.prefix || '$'}${val.toLocaleString('en-US')}`, cx + 32, cy + ch * 0.58);
      fillRound(ctx, cx + 32, cy + ch - 48, 178, 28, 14, rgba(T.p.secondary, 0.20), T.p.secondary, 1);
      ctx.fillStyle = T.p.secondary; ctx.font = `800 12px ${T.fBody}`;
      ctx.fillText(params.delta || '+78.4% MARGIN', cx + 46, cy + ch - 30);
    },

    // 22. Iman Gadzhi / Think School — Global Hub / Trade Corridor Arcs
    global_hub_arcs(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const hubs = params.hubs || params.ports || ['LONDON', 'ZURICH', 'DUBAI', 'SINGAPORE'];
      const pts = hubs.map((_, i) => ({
        x: B.x + B.w * (0.12 + (i / (hubs.length - 1)) * 0.76),
        y: B.y + B.h * (0.58 - Math.sin((i / (hubs.length - 1)) * Math.PI) * 0.22 + (i % 2 ? 0.06 : -0.04)),
      }));
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`;
      ctx.fillText(params.label || params.title || 'GLOBAL CORRIDOR', B.x + 20, B.y + 30);
      // Curved gold Bezier hops
      for (let i = 0; i < pts.length - 1; i++) {
        const a = pts[i], b = pts[i + 1];
        const mx = (a.x + b.x) / 2, my = Math.min(a.y, b.y) - B.h * 0.18;
        ctx.strokeStyle = rgba(T.p.primary, 0.35); ctx.setLineDash([6, 5]); ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.quadraticCurveTo(mx, my, b.x, b.y); ctx.stroke();
        ctx.setLineDash([]);
        // Animated glowing courier pulse along curve
        const u = clamp01((t * 3 - i * 0.7) % 1.3);
        if (u <= 1) {
          const px = (1 - u) * (1 - u) * a.x + 2 * (1 - u) * u * mx + u * u * b.x;
          const py = (1 - u) * (1 - u) * a.y + 2 * (1 - u) * u * my + u * u * b.y;
          ctx.fillStyle = T.p.highlighter; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
        }
      }
      pts.forEach((pt, i) => {
        ctx.fillStyle = T.p.primary; ctx.beginPath(); ctx.arc(pt.x, pt.y, 7, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = T.cardBg; ctx.lineWidth = 2; ctx.stroke();
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `800 12px ${T.fDisp}`;
        ctx.fillText(hubs[i], pt.x, pt.y + 24);
      });
      ctx.textAlign = 'left';
    },
    trade_corridor_map(ctx, B, t, rec, params) { return RENDERERS.global_hub_arcs(ctx, B, t, rec, params); },

    // 23. Iman Gadzhi / Nerdwriter1 / Matt D'Avella — Editorial Quote / Roman Placard / Swiss Alabaster
    gold_quote_stone(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const p = easeOutCubic(sub(t, 0.05, 0.45));
      const cx = B.x + B.w / 2, cy = B.y + B.h / 2;
      ctx.save(); ctx.globalAlpha = p; ctx.textAlign = 'center';
      ctx.fillStyle = T.primText; ctx.font = `700 14px ${T.fBody}`;
      ctx.fillText(params.act || params.roman || params.num || 'ACT II', cx, cy - 58);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} ${Math.round(Math.min(34, B.w * 0.044))}px ${T.fDisp}`;
      const lines = wrapLines(ctx, params.quote || params.title || 'Editorial Statement', B.w * 0.78);
      lines.forEach((ln, i) => ctx.fillText(ln, cx, cy - 12 + i * 38));
      const rw = B.w * 0.34 * easeOutCubic(sub(t, 0.28, 0.72));
      ctx.fillStyle = T.p.primary; ctx.fillRect(cx - rw / 2, cy + lines.length * 32, rw, 3);
      if (params.sub) {
        ctx.fillStyle = T.muted; ctx.font = `500 14px ${T.fBody}`;
        ctx.fillText(params.sub, cx, cy + lines.length * 32 + 26);
      }
      ctx.restore();
    },
    roman_placard_fade(ctx, B, t, rec, params) {
      // Add cinema 2.39:1 matte letterbox bars!
      ctx.fillStyle = '#050507';
      ctx.fillRect(B.x, B.y, B.w, B.h * 0.12);
      ctx.fillRect(B.x, B.y + B.h * 0.88, B.w, B.h * 0.12);
      return RENDERERS.gold_quote_stone(ctx, B, t, rec, params);
    },
    swiss_alabaster(ctx, B, t, rec, params) { return RENDERERS.gold_quote_stone(ctx, B, t, rec, params); },

    // 24. Johnny Harris — Crimson Border Corridor Map Draw
    crimson_border_map(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const mx = B.x + 14, my = B.y + 14, mw = B.w - 28, mh = B.h - 28;
      fillRound(ctx, mx, my, mw, mh, 8, T.p.deskBg, rgba(T.p.primary, 0.35), 1.5);
      // Shaded-relief landmass polygon
      ctx.fillStyle = T.p.paperBg; ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(mx + mw * 0.18, my + mh * 0.22); ctx.lineTo(mx + mw * 0.44, my + mh * 0.14);
      ctx.lineTo(mx + mw * 0.68, my + mh * 0.28); ctx.lineTo(mx + mw * 0.84, my + mh * 0.56);
      ctx.lineTo(mx + mw * 0.62, my + mh * 0.84); ctx.lineTo(mx + mw * 0.28, my + mh * 0.78);
      ctx.closePath(); ctx.fill(); ctx.stroke();
      // Highlighted focal region
      ctx.fillStyle = rgba(T.p.primary, 0.85);
      ctx.beginPath();
      ctx.moveTo(mx + mw * 0.52, my + mh * 0.28); ctx.lineTo(mx + mw * 0.72, my + mh * 0.38);
      ctx.lineTo(mx + mw * 0.66, my + mh * 0.62); ctx.lineTo(mx + mw * 0.48, my + mh * 0.52);
      ctx.closePath(); ctx.fill();
      // Animated hand-drawn crimson border corridor!
      const prog = easeOutCubic(sub(t, 0.08, 0.74));
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 4.5; ctx.lineCap = 'round';
      ctx.setLineDash([mw * 0.8]); ctx.lineDashOffset = mw * 0.8 * (1 - prog);
      ctx.beginPath();
      ctx.moveTo(mx + mw * 0.26, my + mh * 0.64);
      ctx.bezierCurveTo(mx + mw * 0.40, my + mh * 0.34, mx + mw * 0.54, my + mh * 0.56, mx + mw * 0.64, my + mh * 0.44);
      ctx.stroke(); ctx.setLineDash([]);
      // Pulsing waypoint pin
      const pulse = 7 + Math.sin(t * Math.PI * 6) * 4;
      ctx.strokeStyle = rgba(T.p.alert, 0.65); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(mx + mw * 0.64, my + mh * 0.44, pulse + 6, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(mx + mw * 0.64, my + mh * 0.44, 6.5, 0, Math.PI * 2); ctx.fill();
      // Region badge
      const reg = params.region || 'DISPUTED CORRIDOR';
      ctx.font = `800 13px ${T.fDisp}`;
      const rw = Math.min(mw - 32, ctx.measureText(reg).width + 26);
      fillRound(ctx, mx + mw - rw - 16, my + 16, rw, 30, 5, T.p.alert);
      ctx.fillStyle = bestInk(T.p.alert); ctx.textAlign = 'center';
      ctx.fillText(reg, mx + mw - rw / 2 - 16, my + 35); ctx.textAlign = 'left';
    },

    // 25. Johnny Harris / Nitish Rajput — Detective Red-String Timeline
    red_string_timeline(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const evs = params.events || params.nodes || [['1916', 'Treaty'], ['1947', 'Border'], ['1979', 'Crisis'], ['2026', 'Flashpoint']];
      const pts = evs.map((_, i) => ({
        x: B.x + B.w * (0.12 + (i / (evs.length - 1)) * 0.76),
        y: B.y + B.h * (i % 2 === 0 ? 0.36 : 0.66),
      }));
      // Animated red string connecting pins sequentially
      for (let i = 0; i < pts.length - 1; i++) {
        const segP = easeOutCubic(sub(t, 0.14 + i * 0.20, 0.34 + i * 0.20));
        if (segP <= 0) continue;
        ctx.strokeStyle = T.p.alert; ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(pts[i].x, pts[i].y);
        ctx.lineTo(lerp(pts[i].x, pts[i + 1].x, segP), lerp(pts[i].y, pts[i + 1].y, segP));
        ctx.stroke();
      }
      pts.forEach((pt, i) => {
        const p = easeOutBack(sub(t, i * 0.18, 0.20 + i * 0.18));
        if (p < 0.02) return;
        ctx.save(); ctx.translate(pt.x, pt.y); ctx.scale(p, p);
        fillRound(ctx, -64, 14, 128, 56, 6, T.cardBg, rgba(T.ink, 0.22), 1.5);
        ctx.fillStyle = T.primText; ctx.textAlign = 'center'; ctx.font = `900 17px ${T.fDisp}`;
        ctx.fillText(evs[i][0], 0, 36);
        ctx.fillStyle = T.ink; ctx.font = `600 11.5px ${T.fBody}`;
        ctx.fillText(evs[i][1], 0, 56);
        // Pushpin
        ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(0, 0, 8, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#FFFFFF'; ctx.beginPath(); ctx.arc(-2, -2, 2.5, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      });
    },
    forensic_chain(ctx, B, t, rec, params) { return RENDERERS.red_string_timeline(ctx, B, t, rec, params); },

    // 26. Johnny Harris — Chokepoint Optical Loupe Zoom Callout
    chokepoint_zoom(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.31, cy = B.y + B.h * 0.52;
      const r = Math.min(B.w * 0.21, B.h * 0.35);
      // Concentric target rings
      for (let k = 1; k <= 3; k++) {
        ctx.strokeStyle = rgba(T.p.alert, 0.22 + k * 0.18); ctx.lineWidth = k === 3 ? 2.5 : 1.2;
        ctx.beginPath(); ctx.arc(cx, cy, r * (k / 3), 0, Math.PI * 2); ctx.stroke();
      }
      // Rotating optical reticle ticks
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * Math.PI * 2);
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3;
      for (let i = 0; i < 4; i++) {
        ctx.rotate(Math.PI / 2);
        ctx.beginPath(); ctx.moveTo(r - 12, 0); ctx.lineTo(r + 12, 0); ctx.stroke();
      }
      ctx.restore();
      ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(cx, cy, 7 + Math.sin(t * Math.PI * 6) * 2.5, 0, Math.PI * 2); ctx.fill();
      // Telemetry readout on right (dynamically fitted inside bounds)
      const rx = cx + r + 22;
      const availW = Math.max(120, B.x + B.w - rx - 14);
      ctx.fillStyle = T.primText; ctx.font = `700 11.5px ${T.fBody}`;
      ctx.fillText(params.coord || '26.56° N · 56.25° E', rx, cy - 34);
      const metFs = Math.min(28, Math.round(availW * 0.135));
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} ${metFs}px ${T.fDisp}`;
      ctx.fillText(params.metric || '21% OIL', rx, cy + 6);
      ctx.fillStyle = T.muted; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText(params.title || 'STRATEGIC CHOKEPOINT', rx, cy + 32);
    },

    // 27. Kurzgesagt — Cosmic Chapter Orbital Title
    orbital_cosmos_title(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.5, cy = B.y + B.h * 0.5;
      const rx1 = B.w * 0.34, ry1 = B.h * 0.32;
      const rx2 = B.w * 0.22, ry2 = B.h * 0.20;
      // Glowing sun halo
      const sg = ctx.createRadialGradient(cx, cy, 6, cx, cy, ry1 * 1.1);
      sg.addColorStop(0, rgba(T.p.highlighter, 0.48)); sg.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = sg; ctx.beginPath(); ctx.arc(cx, cy, ry1 * 1.1, 0, Math.PI * 2); ctx.fill();
      // Dashed rounded orbits
      ctx.strokeStyle = rgba(T.p.primary, 0.45); ctx.setLineDash([8, 8]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.ellipse(cx, cy, rx1, ry1, -0.15, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = rgba(T.p.alert, 0.45);
      ctx.beginPath(); ctx.ellipse(cx, cy, rx2, ry2, 0.22, 0, Math.PI * 2); ctx.stroke();
      ctx.setLineDash([]);
      // Orbiting flat-vector planets
      const a1 = t * Math.PI * 2, a2 = -t * Math.PI * 2 + 1.4;
      const p1x = cx + rx1 * Math.cos(a1), p1y = cy + ry1 * Math.sin(a1);
      const p2x = cx + rx2 * Math.cos(a2), p2y = cy + ry2 * Math.sin(a2);
      ctx.fillStyle = T.p.primary; ctx.beginPath(); ctx.arc(p1x, p1y, 13, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(p2x, p2y, 10, 0, Math.PI * 2); ctx.fill();
      // Center title pill
      ctx.textAlign = 'center';
      ctx.fillStyle = T.ink; ctx.font = `900 ${Math.round(B.w * 0.048)}px ${T.fDisp}`;
      ctx.fillText(params.title || 'THE DYSON SWARM', cx, cy + 6);
      ctx.fillStyle = T.primText; ctx.font = `700 14px ${T.fBody}`;
      ctx.fillText(params.sub || '', cx, cy + 34);
      ctx.textAlign = 'left';
    },

    // 28. Kurzgesagt — Kardashev Monolith Bars
    kardashev_monoliths(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const bars = params.bars || [['TYPE 0.7', 18, '10¹³ W'], ['TYPE I', 44, '10¹⁶ W'], ['TYPE II', 74, '10²⁶ W'], ['TYPE III', 96, '10³⁶ W']];
      const cols = [T.p.secondary, T.p.primary, T.p.highlighter, T.p.alert];
      const gx = B.x + 34, gy = B.y + B.h - 46, gw = B.w - 68, gh = B.h - 110;
      const slot = gw / bars.length;
      bars.forEach(([lbl, val, pwr], i) => {
        const p = easeOutBack(sub(t, 0.06 + i * 0.14, 0.34 + i * 0.14));
        const h = (val / 100) * gh * clamp01(p);
        const bx = gx + i * slot + slot * 0.20, bw = slot * 0.60;
        fillRound(ctx, bx, gy - h, bw, h, bw / 2, cols[i % cols.length]);
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `800 13px ${T.fDisp}`;
        ctx.fillText(pwr, bx + bw / 2, gy - h - 10);
        ctx.fillStyle = T.muted; ctx.font = `700 12px ${T.fBody}`;
        ctx.fillText(lbl, bx + bw / 2, gy + 20);
      });
      ctx.textAlign = 'left';
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'KARDASHEV SCALE', gx, B.y + 30);
    },

    // 29. Kurzgesagt — Neutron Star Concentric Cutaway Layers
    neutron_star_layers(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.30, cy = B.y + B.h * 0.52;
      const maxR = Math.min(B.w * 0.22, B.h * 0.36);
      const layers = params.layers || ['IRON CRUST', 'NUCLEAR PASTA', 'SUPERFLUID', 'QUARK CORE'];
      const cols = [T.p.secondary, T.p.primary, T.p.highlighter, T.p.alert];
      layers.forEach((lbl, i) => {
        const p = easeOutBack(sub(t, 0.06 + i * 0.14, 0.32 + i * 0.14));
        const r = maxR * (1 - i * 0.22) * clamp01(p);
        ctx.fillStyle = cols[i % cols.length];
        ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
        // Leader line to label (generous right margin)
        const ly = B.y + B.h * (0.24 + i * 0.18);
        const lx = cx + maxR + 24;
        ctx.strokeStyle = cols[i % cols.length]; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(cx + r * 0.65, cy - r * 0.3 + i * 10); ctx.lineTo(lx - 8, ly); ctx.stroke();
        ctx.fillStyle = T.ink; ctx.font = `800 12.5px ${T.fDisp}`;
        ctx.fillText(lbl, lx, ly + 4);
      });
    },

    // 30. Lemmino — Museum Tracked Chapter Placard
    museum_tracking_card(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h / 2;
      const drift = lerp(0.08, 0.26, easeInOutCubic(t));
      ctx.save(); ctx.textAlign = 'center';
      ctx.fillStyle = T.alertText; ctx.font = `700 22px ${T.fDisp}`;
      ctx.fillText(params.num || 'III', cx, cy - 52);
      // Draw spaced museum letters manually for universal Canvas support
      const title = (params.title || 'THE VANISHING').toUpperCase();
      const fs = Math.round(Math.min(36, B.w * 0.044));
      ctx.font = `700 ${fs}px ${T.fDisp}`;
      const step = fs * (0.68 + drift);
      const totalW = step * (title.length - 1);
      ctx.fillStyle = T.ink;
      for (let i = 0; i < title.length; i++) {
        ctx.fillText(title[i], cx - totalW / 2 + i * step, cy + 6);
      }
      ctx.fillStyle = T.muted; ctx.font = `600 12.5px ${T.fBody}`;
      ctx.fillText(params.sub || '01:21 UTC', cx, cy + 44);
      ctx.restore();
    },

    // 31. Lemmino — ATC Radar Contact Vanish Trace
    radar_vanish_trace(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.36, cy = B.y + B.h * 0.52;
      const r = Math.min(B.w * 0.25, B.h * 0.39);
      for (let k = 1; k <= 3; k++) {
        ctx.strokeStyle = rgba(T.ink, 0.18); ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.arc(cx, cy, r * (k / 3), 0, Math.PI * 2); ctx.stroke();
      }
      ctx.beginPath(); ctx.moveTo(cx - r, cy); ctx.lineTo(cx + r, cy); ctx.moveTo(cx, cy - r); ctx.lineTo(cx, cy + r); ctx.stroke();
      // Rotating phosphor sweep wedge
      const ang = t * Math.PI * 4;
      ctx.save(); ctx.translate(cx, cy);
      ctx.fillStyle = rgba(T.p.primary, 0.22);
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, ang - 0.55, ang); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(r * Math.cos(ang), r * Math.sin(ang)); ctx.stroke();
      ctx.restore();
      // Vanishing aircraft blip!
      const bx = cx - r * 0.45 + r * 0.85 * clamp01(t * 1.4);
      const by = cy + r * 0.25 - r * 0.45 * clamp01(t * 1.4);
      const lost = t > 0.62;
      ctx.fillStyle = lost ? rgba(T.p.alert, Math.max(0, 1 - (t - 0.62) * 3)) : T.p.secondary;
      ctx.beginPath(); ctx.arc(bx, by, 6, 0, Math.PI * 2); ctx.fill();
      // Telemetry right column
      const rx = cx + r + 28;
      ctx.fillStyle = T.ink; ctx.font = `700 20px ${T.fDisp}`; ctx.fillText(params.callsign || 'MH370', rx, cy - 18);
      ctx.fillStyle = lost ? T.alertText : T.primText; ctx.font = `700 13px ${T.fBody}`;
      ctx.fillText(lost ? (params.status || 'SIGNAL LOST') : 'RADAR TRACK ACTIVE', rx, cy + 12);
    },

    // 32. Lemmino — Microfiche Logbook Light-Table Scan
    microfiche_logbook(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const rows = params.rows || [['01:07 UTC', 'HANDSHAKE', 'OK'], ['01:21 UTC', 'TRANSPONDER OFF', 'ANOMALY']];
      const cw = B.w * 0.86, cx = B.x + (B.w - cw) / 2, cy = B.y + 24;
      ctx.fillStyle = T.primText; ctx.font = `700 13px ${T.fBody}`;
      ctx.fillText(params.header || 'DECLASSIFIED LOGBOOK', cx, cy + 14);
      const activeIdx = Math.min(rows.length - 1, Math.floor(t * rows.length));
      const rowH = (B.h - 76) / rows.length;
      rows.forEach((rw, i) => {
        const y = cy + 32 + i * rowH;
        const isHit = i === activeIdx;
        fillRound(ctx, cx, y, cw, rowH - 8, 5, isHit ? rgba(T.p.primary, 0.16) : rgba(T.cardBg, 0.85), isHit ? T.p.primary : rgba(T.ink, 0.12), isHit ? 2 : 1);
        ctx.fillStyle = T.primText; ctx.font = `700 13px JetBrains Mono, monospace`; ctx.fillText(rw[0], cx + 14, y + rowH * 0.52);
        ctx.fillStyle = T.ink; ctx.font = `600 14px ${T.fBody}`; ctx.fillText(rw[1], cx + 116, y + rowH * 0.52);
        ctx.fillStyle = rw[2] === 'ANOMALY' ? T.alertText : T.muted; ctx.textAlign = 'right';
        ctx.fillText(rw[2], cx + cw - 14, y + rowH * 0.52); ctx.textAlign = 'left';
      });
    },

    // 33. MagnatesMedia — Noir Dynasty Chapter Card
    noir_dynasty_card(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const sc = lerp(0.96, 1.05, t);
      ctx.save();
      ctx.translate(B.x + B.w / 2, B.y + B.h / 2); ctx.scale(sc, sc);
      ctx.textAlign = 'center';
      ctx.fillStyle = T.primText; ctx.font = `800 14px ${T.fBody}`;
      ctx.fillText(params.act || 'ACT III · THE FALL', 0, -48);
      ctx.fillStyle = T.ink; ctx.font = `900 ${Math.round(B.w * 0.062)}px ${T.fDisp}`;
      ctx.fillText(params.title || 'HOUSE OF CARDS', 0, 8);
      ctx.fillStyle = T.muted; ctx.font = `600 14.5px ${T.fBody}`;
      ctx.fillText(params.sub || '', 0, 44);
      // Sweeping metallic gold flare
      const fx = lerp(-B.w * 0.45, B.w * 0.45, easeInOutCubic(t));
      const lg = ctx.createLinearGradient(fx - 70, -60, fx + 70, 60);
      lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(0.5, rgba(T.p.primary, 0.34)); lg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = lg; ctx.fillRect(-B.w * 0.45, -70, B.w * 0.9, 140);
      ctx.restore();
    },

    // 34. MagnatesMedia — Empire Surge & -96.4% Collapse
    empire_surge_crash(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 34, gy = B.y + B.h - 46, gw = B.w - 68, gh = B.h - 108;
      const pts = [0.06, 0.14, 0.25, 0.44, 0.72, 0.96, 0.88, 0.32, 0.04];
      const prog = clamp01(t * 1.25);
      const maxI = Math.floor(prog * (pts.length - 1));
      ctx.lineWidth = 4; ctx.lineJoin = 'round';
      for (let i = 0; i < maxI; i++) {
        const x1 = gx + (i / (pts.length - 1)) * gw, y1 = gy - pts[i] * gh;
        const x2 = gx + ((i + 1) / (pts.length - 1)) * gw, y2 = gy - pts[i + 1] * gh;
        ctx.strokeStyle = i >= 5 ? T.p.alert : T.p.primary;
        ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      }
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'VALUATION COLLAPSE', gx, B.y + 30);
      if (prog > 0.65) {
        const px = gx + (5 / (pts.length - 1)) * gw, py = gy - 0.96 * gh;
        fillRound(ctx, px - 58, py - 24, 116, 26, 4, T.p.primary);
        ctx.fillStyle = bestInk(T.p.primary); ctx.textAlign = 'center'; ctx.font = `900 12px ${T.fDisp}`;
        ctx.fillText(params.peak || '$47B PEAK', px, py - 7);
      }
      if (prog > 0.85) {
        fillRound(ctx, gx + gw - 150, gy - 44, 146, 34, 5, T.p.alert);
        ctx.fillStyle = bestInk(T.p.alert); ctx.textAlign = 'center'; ctx.font = `900 14px ${T.fDisp}`;
        ctx.fillText(params.crash || '-96.4% WIPEOUT', gx + gw - 77, gy - 22);
      }
      ctx.textAlign = 'left';
    },

    // 35. MagnatesMedia — Subpoenaed Ledger Expose
    subpoena_ledger(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.78, 540), ch = B.h * 0.76;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 6, T.cardBg, T.p.primary, 2);
      ctx.fillStyle = T.primText; ctx.font = `800 14px ${T.fDisp}`;
      ctx.fillText(params.title || 'BALANCE SHEET AUDIT', cx + 24, cy + 34);
      const rows = params.rows || [['CASH', '$4.2B'], ['HIDDEN DEBT', '-$11.8B'], ['STATUS', 'INSOLVENT']];
      rows.forEach(([k, v], i) => {
        const y = cy + 74 + i * 44;
        ctx.fillStyle = T.muted; ctx.font = `700 14px ${T.fBody}`; ctx.fillText(k, cx + 24, y);
        ctx.fillStyle = i > 0 ? T.alertText : T.ink; ctx.textAlign = 'right'; ctx.font = `900 18px ${T.fDisp}`;
        ctx.fillText(v, cx + cw - 24, y); ctx.textAlign = 'left';
      });
      const sp = easeOutBack(sub(t, 0.52, 0.76));
      if (sp > 0.02) {
        ctx.save(); ctx.translate(cx + cw / 2, cy + ch - 46); ctx.rotate(-0.09); ctx.scale(sp, sp);
        fillRound(ctx, -104, -22, 208, 44, 5, rgba(T.p.alert, 0.14), T.p.alert, 4);
        ctx.fillStyle = T.p.alert; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 22px ${T.fDisp}`;
        ctx.fillText(params.stamp || 'SUBPOENAED', 0, 1);
        ctx.restore();
      }
    },

    // 36. Matt D'Avella — 30-Day Habit Check Cascade
    thirty_day_grid(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cols = 6, rows = 5, gap = 8;
      const gw = Math.min(B.w * 0.76, 480), gh = B.h * 0.68;
      const gx = B.x + (B.w - gw) / 2, gy = B.y + B.h * 0.22;
      const cw = (gw - gap * (cols - 1)) / cols, ch = (gh - gap * (rows - 1)) / rows;
      ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `${T.fW} 19px ${T.fDisp}`;
      ctx.fillText(params.title || '30-DAY HABIT TRACKER', B.x + B.w / 2, B.y + 34);
      const activeCount = Math.floor(easeOutCubic(t) * 31);
      for (let i = 0; i < 30; i++) {
        const c = i % cols, r = Math.floor(i / cols);
        const x = gx + c * (cw + gap), y = gy + r * (ch + gap);
        const done = i < activeCount;
        fillRound(ctx, x, y, cw, ch, 6, done ? T.p.secondary : rgba(T.ink, 0.06), rgba(T.ink, 0.14), 1);
        ctx.fillStyle = done ? bestInk(T.p.secondary) : T.muted;
        ctx.font = `700 13px ${T.fBody}`;
        ctx.fillText(done ? '✓' : String(i + 1), x + cw / 2, y + ch / 2 + 5);
      }
      ctx.textAlign = 'left';
    },

    // 37. Matt D'Avella — Noise-to-Clarity Minimal Curve
    noise_to_clarity(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const midY = B.y + B.h * 0.54;
      const calm = easeInOutCubic(t);
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3.5; ctx.beginPath();
      for (let x = 0; x <= B.w - 40; x += 3) {
        const u = x / (B.w - 40);
        const noise = (Math.sin(u * 38 + t * 10) * 34 + Math.cos(u * 61) * 18) * (1 - calm);
        const pure = Math.sin(u * Math.PI * 2 + t * 4) * 28 * calm;
        const py = midY + noise + pure;
        if (x === 0) ctx.moveTo(B.x + 20 + x, py); else ctx.lineTo(B.x + 20 + x, py);
      }
      ctx.stroke();
      ctx.fillStyle = calm < 0.5 ? T.alertText : T.primText; ctx.textAlign = 'center';
      ctx.font = `${T.fW} 20px ${T.fDisp}`;
      ctx.fillText(calm < 0.5 ? (params.left || 'NOISE') : (params.right || 'ESSENTIAL CLARITY'), B.x + B.w / 2, B.y + 42);
      ctx.textAlign = 'left';
    },

    // 38. Mrwhosetheboss — Flagship Bento Spec Grid Pop
    bento_spec_pop(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const tiles = params.tiles || [['3nm', 'CHIP'], ['5500', 'mAh'], ['120Hz', 'OLED'], ['200MP', 'LENS'], ['120W', 'FAST'], ['IP69', 'SEAL']];
      const cols = 3, rows = 2, gap = 12;
      const tw = (B.w - gap * (cols - 1)) / cols, th = (B.h - gap * (rows - 1)) / rows;
      tiles.forEach(([big, subTxt], i) => {
        const c = i % cols, r = Math.floor(i / cols);
        const x = B.x + c * (tw + gap), y = B.y + r * (th + gap);
        const p = easeOutBack(sub(t, i * 0.10, 0.28 + i * 0.10));
        if (p < 0.02) return;
        ctx.save();
        ctx.translate(x + tw / 2, y + th / 2); ctx.scale(p, p); ctx.translate(-(x + tw / 2), -(y + th / 2));
        fillRound(ctx, x, y, tw, th, Math.max(10, T.rad), T.cardBg, i === 0 ? T.p.primary : rgba(T.p.primary, 0.4), i === 0 ? 2.5 : 1.5);
        ctx.textAlign = 'center';
        ctx.fillStyle = i % 2 === 0 ? T.primText : T.ink; ctx.font = `900 ${Math.round(Math.min(30, tw * 0.20))}px ${T.fDisp}`;
        ctx.fillText(big, x + tw / 2, y + th * 0.48);
        ctx.fillStyle = T.muted; ctx.font = `700 11.5px ${T.fBody}`;
        ctx.fillText(subTxt, x + tw / 2, y + th * 0.72);
        ctx.restore();
      });
      ctx.textAlign = 'left';
    },

    // 39. Mrwhosetheboss / Varun Mayya — Horizontal Shootout / Benchmark Bar Race
    battery_drain_race(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const items = params.phones || params.models || [['Flagship A', 96, '11h 42m'], ['Flagship B', 82, '10h 10m'], ['Flagship C', 68, '8h 45m']];
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'LIVE BENCHMARK RACE', B.x + 14, B.y + 28);
      const rowH = (B.h - 54) / items.length;
      const p = easeOutCubic(sub(t, 0.05, 0.74));
      items.forEach(([nm, val, tag], i) => {
        const y = B.y + 44 + i * rowH;
        ctx.fillStyle = T.ink; ctx.font = `700 13.5px ${T.fBody}`; ctx.fillText(nm, B.x + 14, y + 16);
        const col = i === 0 ? T.p.secondary : i === 1 ? T.p.primary : T.muted;
        fillRound(ctx, B.x + 14, y + 24, B.w - 28, Math.min(20, rowH - 34), 6, rgba(T.ink, 0.09));
        fillRound(ctx, B.x + 14, y + 24, Math.max(10, (B.w - 28) * (val / 100) * p), Math.min(20, rowH - 34), 6, col);
        ctx.fillStyle = col; ctx.textAlign = 'right'; ctx.font = `800 13px ${T.fDisp}`;
        ctx.fillText(tag, B.x + B.w - 14, y + 16); ctx.textAlign = 'left';
      });
    },
    token_bench_race(ctx, B, t, rec, params) { return RENDERERS.battery_drain_race(ctx, B, t, rec, params); },

    // 40. Mrwhosetheboss — Kinetic Verdict Score Ring Slam
    verdict_ring_slam(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.34, cy = B.y + B.h * 0.52;
      const r = Math.min(B.w * 0.19, B.h * 0.34);
      const prog = easeOutCubic(sub(t, 0.06, 0.62));
      ctx.strokeStyle = rgba(T.ink, 0.14); ctx.lineWidth = 14;
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = T.p.primary; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * 0.94 * prog); ctx.stroke();
      ctx.textAlign = 'center'; ctx.fillStyle = T.ink; ctx.font = `900 ${Math.round(r * 0.62)}px ${T.fDisp}`;
      ctx.fillText((9.4 * prog).toFixed(1), cx, cy + r * 0.18);
      // Verdict slam right
      const rx = cx + r + 32;
      const vp = easeOutBack(sub(t, 0.55, 0.80));
      ctx.textAlign = 'left';
      if (vp > 0.02) {
        fillRound(ctx, rx, cy - 36, Math.min(220, B.x + B.w - rx - 12), 44, 8, T.p.highlighter);
        ctx.fillStyle = bestInk(T.p.highlighter); ctx.font = `900 18px ${T.fDisp}`;
        ctx.fillText(params.verdict || 'FLAGSHIP KING', rx + 14, cy - 8);
      }
      ctx.fillStyle = T.muted; ctx.font = `600 13.5px ${T.fBody}`;
      ctx.fillText(params.sub || '', rx, cy + 32);
    },

    // 41. Nerdwriter1 — Letterbox Golden-Ratio Blocking Overlay
    golden_ratio_letterbox(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const barH = B.h * 0.12;
      const fy = B.y + barH, fh = B.h - barH * 2;
      ctx.fillStyle = '#050507'; ctx.fillRect(B.x, B.y, B.w, barH); ctx.fillRect(B.x, B.y + B.h - barH, B.w, barH);
      // Rule-of-thirds & golden grid
      ctx.strokeStyle = rgba(T.p.primary, 0.32); ctx.lineWidth = 1.2;
      ctx.strokeRect(B.x + 12, fy + 8, B.w - 24, fh - 16);
      const gx = B.x + 12 + (B.w - 24) * 0.618;
      ctx.beginPath(); ctx.moveTo(gx, fy + 8); ctx.lineTo(gx, fy + fh - 8); ctx.stroke();
      // Live animated Fibonacci golden spiral drawing!
      const prog = easeOutCubic(sub(t, 0.08, 0.80));
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3;
      ctx.beginPath();
      const maxA = Math.PI * 2.75 * prog;
      for (let a = 0; a <= maxA; a += 0.06) {
        const rr = 6 * Math.exp(0.306 * a);
        const px = gx + rr * Math.cos(a + Math.PI);
        const py = fy + fh * 0.56 + rr * Math.sin(a + Math.PI);
        if (a === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.fillStyle = T.primText; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText(params.ratio || '2.39:1 · φ = 1.618', B.x + 22, B.y + barH * 0.66);
      ctx.fillStyle = T.ink; ctx.font = `600 13px ${T.fDisp}`;
      ctx.fillText(params.caption || 'GOLDEN RATIO BLOCKING', B.x + 22, B.y + B.h - barH * 0.32);
    },

    // 42. Nerdwriter1 — Dialogue Subtext Line Dissection
    screenplay_subtext(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.86, 620), ch = B.h * 0.76;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 4, T.cardBg, rgba(T.ink, 0.16), 1.5);
      ctx.fillStyle = T.muted; ctx.font = `700 12px JetBrains Mono, monospace`;
      ctx.fillText(params.scene || 'INT. SCENE - NIGHT', cx + 26, cy + 34);
      ctx.fillStyle = T.ink; ctx.font = `700 22px ${T.fDisp}`;
      ctx.fillText(params.line || '“Everything is fine.”', cx + 26, cy + 84);
      // Animated subtext bracket & annotation
      const p = easeOutCubic(sub(t, 0.25, 0.68));
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(cx + 26, cy + 102); ctx.lineTo(cx + 26, cy + 102 + 58 * p); ctx.stroke();
      ctx.save(); ctx.globalAlpha = p;
      ctx.fillStyle = T.primText; ctx.font = `700 14px ${T.fBody}`;
      wrapLines(ctx, params.note || 'SUBTEXT ANALYSIS', cw - 72).forEach((ln, i) => ctx.fillText(ln, cx + 44, cy + 124 + i * 22));
      ctx.restore();
    },

    // 43. Nitish Rajput — Gazette Redaction Peel & Crimson Highlight
    redaction_reveal(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.84, 610), ch = B.h * 0.76;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, T.rad, T.cardBg, rgba(T.ink, 0.18), 1.5);
      ctx.fillStyle = T.alertText; ctx.font = `800 12px ${T.fBody}`;
      ctx.fillText(params.doc || 'FORENSIC AUDIT EXHIBIT', cx + 22, cy + 30);
      const rfs = Math.round(Math.min(18, cw * 0.036));
      ctx.fillStyle = T.ink; ctx.font = `700 ${rfs}px ${T.fDisp}`;
      ctx.fillText(params.line1 || 'Discretionary approval cleared', cx + 22, cy + 68);
      const secTxt = params.secret || '₹4,820 CRORE TRANSFER';
      const sw = Math.min(cw - 44, ctx.measureText(secTxt).width + 18);
      // Highlighted exposed text
      ctx.fillStyle = T.p.highlighter; ctx.fillRect(cx + 18, cy + 84, sw, rfs + 12);
      ctx.fillStyle = bestInk(T.p.highlighter); ctx.fillText(secTxt, cx + 24, cy + 84 + rfs + 4);
      // Black redaction bar sliding away!
      const peel = easeInOutCubic(sub(t, 0.18, 0.62));
      ctx.fillStyle = '#09090B';
      ctx.fillRect(cx + 18 + sw * peel, cy + 82, sw * (1 - peel), rfs + 16);
      ctx.fillStyle = T.muted; ctx.font = `600 ${Math.round(rfs * 0.82)}px ${T.fBody}`;
      ctx.fillText(params.line2 || 'bypassing competitive bids.', cx + 22, cy + 136);
    },

    // 44. Nitish Rajput — Red-Yarn 4-Card Dossier Board
    red_yarn_board(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cards = params.cards || ['HOLDING CO.', 'SHELL TRUST', 'OFFSHORE', 'CONTRACT'];
      const pos = [
        [B.x + B.w * 0.22, B.y + B.h * 0.28], [B.x + B.w * 0.76, B.y + B.h * 0.26],
        [B.x + B.w * 0.26, B.y + B.h * 0.74], [B.x + B.w * 0.74, B.y + B.h * 0.72],
      ];
      const edges = [[0, 1], [0, 2], [1, 3], [2, 3], [0, 3]];
      edges.forEach(([a, b], i) => {
        const p = easeOutCubic(sub(t, 0.14 + i * 0.12, 0.34 + i * 0.12));
        if (p <= 0) return;
        ctx.strokeStyle = T.p.alert; ctx.lineWidth = 2.6;
        ctx.beginPath(); ctx.moveTo(pos[a][0], pos[a][1]);
        ctx.lineTo(lerp(pos[a][0], pos[b][0], p), lerp(pos[a][1], pos[b][1], p)); ctx.stroke();
      });
      pos.forEach(([x, y], i) => {
        const p = easeOutBack(sub(t, i * 0.12, 0.24 + i * 0.12));
        ctx.save(); ctx.translate(x, y); ctx.scale(Math.max(0.01, p), Math.max(0.01, p));
        fillRound(ctx, -68, -24, 136, 48, 5, T.cardBg, rgba(T.p.primary, 0.6), 1.8);
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `800 12.5px ${T.fDisp}`;
        ctx.fillText(cards[i], 0, 5);
        ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(0, -24, 6, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
      });
    },

    // 45. Think School — Revenue vs Cash-Burn Paired Column Race
    revenue_vs_burn(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const pairs = params.pairs || [['FY22', 24, 62], ['FY23', 46, 74], ['FY24', 72, 48], ['FY25', 92, 22]];
      const gx = B.x + 34, gy = B.y + B.h - 46, gw = B.w - 68, gh = B.h - 110;
      const slot = gw / pairs.length;
      pairs.forEach(([yr, rev, burn], i) => {
        const p = easeOutCubic(sub(t, 0.06 + i * 0.14, 0.40 + i * 0.14));
        const x = gx + i * slot + slot * 0.14, bw = slot * 0.32;
        fillRound(ctx, x, gy - (rev / 100) * gh * p, bw, (rev / 100) * gh * p, 4, T.p.primary);
        fillRound(ctx, x + bw + 6, gy - (burn / 100) * gh * p, bw, (burn / 100) * gh * p, 4, T.p.alert);
        ctx.fillStyle = T.muted; ctx.textAlign = 'center'; ctx.font = `700 12px ${T.fBody}`;
        ctx.fillText(yr, x + bw + 3, gy + 18);
      });
      ctx.textAlign = 'left';
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(params.title || 'REVENUE VS BURN', gx, B.y + 30);
    },

    // 46. Think School — 4-Pillar Business Moat Flywheel
    flywheel_moat(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h / 2;
      const r = Math.min(B.w * 0.25, B.h * 0.34);
      const nodes = params.nodes || ['Scale', 'Lower Cost', 'Margin', 'Reinvest'];
      // Rotating outer flywheel ring
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * Math.PI * 2);
      ctx.strokeStyle = rgba(T.p.primary, 0.55); ctx.setLineDash([18, 12]); ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.stroke();
      ctx.restore();
      // Core hub
      fillRound(ctx, cx - 44, cy - 44, 88, 88, 44, T.cardBg, T.p.primary, 3);
      ctx.fillStyle = T.primText; ctx.textAlign = 'center'; ctx.font = `900 16px ${T.fDisp}`;
      ctx.fillText(params.core || 'MOAT', cx, cy + 6);
      const activeIdx = Math.floor(t * 4) % 4;
      nodes.forEach((lbl, i) => {
        const a = -Math.PI / 2 + i * (Math.PI / 2);
        const nx = cx + Math.cos(a) * r, ny = cy + Math.sin(a) * r;
        const on = i === activeIdx;
        fillRound(ctx, nx - 64, ny - 18, 128, 36, 18, on ? T.p.primary : T.cardBg, T.p.primary, 2);
        ctx.fillStyle = on ? bestInk(T.p.primary) : T.ink; ctx.font = `800 12px ${T.fBody}`;
        ctx.fillText(lbl, nx, ny + 4);
      });
      ctx.textAlign = 'left';
    },

    // 47. Veritasium — Double-Slit Wave Interference (LIVE DUAL-SOURCE RIPPLES!)
    double_slit_waves(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const barrierX = B.x + B.w * 0.22, screenX = B.x + B.w * 0.78;
      const s1y = B.y + B.h * 0.39, s2y = B.y + B.h * 0.63;
      const waveCol1 = T.primText;
      const waveCol2 = (rec.isLight && !T.isPaper) ? T.p.alert : T.p.secondary;
      const fringeCol = (rec.isLight || T.isPaper) ? T.p.alert : T.p.highlighter;
      ctx.save(); ctx.beginPath(); ctx.rect(barrierX, B.y + 38, screenX - barrierX, B.h - 50); ctx.clip();
      const waves = 10;
      const maxR = screenX - barrierX + 40;
      for (let i = 0; i < waves; i++) {
        const r = ((i / waves + t * 1.4) % 1) * maxR;
        const al = Math.max(0.08, 0.68 * (1 - r / maxR));
        ctx.strokeStyle = rgba(waveCol1, al); ctx.lineWidth = 2.4;
        ctx.beginPath(); ctx.arc(barrierX, s1y, r, -Math.PI / 2, Math.PI / 2); ctx.stroke();
        ctx.strokeStyle = rgba(waveCol2, al);
        ctx.beginPath(); ctx.arc(barrierX, s2y, r, -Math.PI / 2, Math.PI / 2); ctx.stroke();
      }
      ctx.restore();
      // Barrier with two slits (starts cleanly below header!)
      ctx.fillStyle = T.ink;
      ctx.fillRect(barrierX - 4, B.y + 42, 8, s1y - B.y - 52);
      ctx.fillRect(barrierX - 4, s1y + 10, 8, s2y - s1y - 20);
      ctx.fillRect(barrierX - 4, s2y + 10, 8, B.y + B.h - s2y - 20);
      // Detector screen & glowing interference intensity curve!
      ctx.strokeStyle = fringeCol; ctx.lineWidth = 3.2;
      ctx.beginPath();
      for (let y = B.y + 44; y <= B.y + B.h - 18; y += 3) {
        const dy = (y - (B.y + B.h * 0.52)) / (B.h * 0.40);
        const env = Math.exp(-dy * dy * 2.2);
        const inten = env * Math.pow(Math.cos(dy * Math.PI * 5.5), 2);
        const px = screenX + inten * B.w * 0.14;
        if (y === B.y + 44) ctx.moveTo(px, y); else ctx.lineTo(px, y);
      }
      ctx.stroke();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 16.5px ${T.fDisp}`;
      ctx.fillText(params.title || 'DOUBLE-SLIT INTERFERENCE', barrierX + 18, B.y + 26);
    },

    // 48. Veritasium — Inclined Plane Vector Balance
    inclined_vectors(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const deg = lerp(18, 38, (Math.sin(t * Math.PI * 2) + 1) / 2);
      const rad = deg * Math.PI / 180;
      const ox = B.x + B.w * 0.16, oy = B.y + B.h * 0.80, len = B.w * 0.66;
      const tx = ox + len * Math.cos(rad), ty = oy - len * Math.sin(rad);
      ctx.fillStyle = rgba(T.ink, 0.08); ctx.strokeStyle = T.ink; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(tx, oy); ctx.lineTo(tx, ty); ctx.closePath(); ctx.fill(); ctx.stroke();
      // Block centered on ramp
      const bx = (ox + tx) / 2, by = (oy + ty) / 2;
      ctx.save(); ctx.translate(bx, by); ctx.rotate(-rad);
      fillRound(ctx, -28, -42, 56, 42, 5, T.cardBg, T.p.primary, 2.5);
      ctx.restore();
      const cx = bx - 20 * Math.sin(rad), cy = by - 20 * Math.cos(rad);
      // Gravity mg straight down
      drawArrow(ctx, cx, cy, cx, cy + 88, T.p.highlighter, 3.5, 11);
      // Normal N perpendicular
      drawArrow(ctx, cx, cy, cx - 72 * Math.sin(rad), cy - 72 * Math.cos(rad), T.p.primary, 3.5, 11);
      // Friction up ramp
      drawArrow(ctx, cx, cy, cx + 56 * Math.cos(rad), cy - 56 * Math.sin(rad), T.p.alert, 3.5, 11);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`;
      ctx.fillText(`θ = ${deg.toFixed(1)}°   ·   F = mg sin θ`, B.x + 20, B.y + 34);
    },

    // 49. Vox — Torn-Paper Halftone Chapter Collage
    torn_paper_collage(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const stepT = Math.floor(t * 10) / 10; // authentic 10fps stop-motion!
      const p1 = easeOutCubic(sub(stepT, 0, 0.35));
      const p2 = easeOutBack(sub(stepT, 0.25, 0.60));
      const cx = B.x + B.w * 0.5, cy = B.y + B.h * 0.5;
      // Tilted paper strip 1
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.04);
      fillRound(ctx, -B.w * 0.42, -B.h * 0.28 + (1 - p1) * 34, B.w * 0.84, B.h * 0.56, 4, '#FAF8F3', '#161922', 2);
      ctx.restore();
      // Canary yellow highlighter headline strip
      ctx.save(); ctx.translate(cx, cy - 10); ctx.rotate(0.015); ctx.scale(Math.max(0.01, p2), Math.max(0.01, p2));
      fillRound(ctx, -B.w * 0.38, -32, B.w * 0.76, 64, 3, T.p.highlighter);
      ctx.fillStyle = bestInk(T.p.highlighter); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = `900 ${Math.round(Math.min(28, B.w * 0.042))}px ${T.fDisp}`;
      ctx.fillText(params.title || 'VOX EXPLAINED', 0, 1);
      ctx.restore();
      ctx.fillStyle = T.alertText; ctx.font = `800 13px ${T.fBody}`;
      ctx.fillText(params.kicker || 'VOX EXPLAINED', B.x + B.w * 0.14, cy - B.h * 0.18);
    },

    // 50. Vox — Editorial Multi-Line Slope Chart
    slope_chart_story(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 42, gy = B.y + B.h - 46, gw = B.w - 84, gh = B.h - 110;
      const p = easeOutCubic(sub(t, 0.08, 0.72));
      // Dimmed context lines
      const greys = [[0.52, 0.48, 0.46], [0.40, 0.44, 0.38], [0.64, 0.58, 0.54]];
      greys.forEach(arr => {
        ctx.strokeStyle = rgba(T.muted, 0.32); ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(gx, gy - arr[0] * gh); ctx.lineTo(gx + gw * 0.5, gy - arr[1] * gh); ctx.lineTo(gx + gw, gy - arr[2] * gh); ctx.stroke();
      });
      // Hero primary line
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 4.5;
      ctx.beginPath(); ctx.moveTo(gx, gy - 0.55 * gh); ctx.lineTo(gx + gw * 0.5 * p, gy - 0.70 * gh); ctx.lineTo(gx + gw * p, gy - 0.88 * gh); ctx.stroke();
      // Alert contrast line
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(gx, gy - 0.55 * gh); ctx.lineTo(gx + gw * 0.5 * p, gy - 0.38 * gh); ctx.lineTo(gx + gw * p, gy - 0.22 * gh); ctx.stroke();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'SLOPE CHART', gx, B.y + 30);
      if (p > 0.75) {
        ctx.fillStyle = T.primText; ctx.font = `800 13px ${T.fBody}`; ctx.fillText(params.hero || '+14%', gx + gw - 86, gy - 0.90 * gh);
        ctx.fillStyle = T.alertText; ctx.fillText(params.alt || '-26%', gx + gw - 86, gy - 0.14 * gh);
      }
    },

    // 51. Ali Abdaal Short — 1% Procreate Exponential Compounding Curve
    procreate_compound(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const gx = B.x + 36, gy = B.y + B.h - 50, gw = B.w - 72, gh = B.h - 115;
      const p = easeOutCubic(sub(t, 0.06, 0.74));
      ctx.strokeStyle = rgba(T.ink, 0.25); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh); ctx.lineTo(gx, gy); ctx.lineTo(gx + gw, gy); ctx.stroke();
      // Flat linear baseline
      ctx.strokeStyle = rgba(T.muted, 0.45); ctx.setLineDash([6, 6]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, gy - gh * 0.18); ctx.lineTo(gx + gw, gy - gh * 0.24); ctx.stroke(); ctx.setLineDash([]);
      // Exponential curve
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 5; ctx.lineCap = 'round';
      ctx.beginPath();
      for (let i = 0; i <= 50 * p; i++) {
        const u = i / 50;
        const px = gx + u * gw, py = gy - (0.12 + 0.85 * Math.pow(u, 3.2)) * gh;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 38px ${T.fDisp}`; ctx.fillText(params.stat || '37.78×', gx + 14, B.y + 62);
      ctx.fillStyle = T.muted; ctx.font = `700 13px ${T.fBody}`; ctx.fillText(params.title || '1% BETTER DAILY', gx + 14, B.y + 28);
    },

    // 52. Ankur Warikoo — SIP Compounding Spreadsheet Table
    sip_corpus_table(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const rows = params.rows || [['Year 5', '₹6L', '₹8.2L'], ['Year 10', '₹12L', '₹23.2L'], ['Year 20', '₹24L', '₹99.9L'], ['Year 30', '₹36L', '₹3.53 Cr']];
      ctx.fillStyle = T.primText; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'SIP COMPOUNDING', B.x + 16, B.y + 30);
      const rowH = (B.h - 58) / rows.length;
      rows.forEach((rw, i) => {
        const p = easeOutCubic(sub(t, 0.08 + i * 0.16, 0.28 + i * 0.16));
        if (p < 0.02) return;
        const y = B.y + 48 + i * rowH;
        ctx.save(); ctx.globalAlpha = p;
        fillRound(ctx, B.x + 14, y, B.w - 28, rowH - 10, 8, T.cardBg, i === rows.length - 1 ? T.p.secondary : rgba(T.ink, 0.12), i === rows.length - 1 ? 2 : 1);
        ctx.fillStyle = T.ink; ctx.font = `700 14px ${T.fBody}`; ctx.fillText(rw[0], B.x + 28, y + rowH * 0.50);
        ctx.fillStyle = T.muted; ctx.fillText(rw[1], B.x + B.w * 0.42, y + rowH * 0.50);
        ctx.fillStyle = T.p.secondary; ctx.textAlign = 'right'; ctx.font = `900 17px ${T.fDisp}`;
        ctx.fillText(rw[2], B.x + B.w - 28, y + rowH * 0.50); ctx.textAlign = 'left';
        ctx.restore();
      });
    },

    // 53. Ankur Warikoo — Age 22 vs 32 Twin Investor Towers
    age_investor_bars(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const a = params.a || ['START AT 32', 34, '₹1.38 Cr'];
      const b = params.b || ['START AT 22', 94, '₹3.53 Cr'];
      const p = easeOutCubic(sub(t, 0.08, 0.72));
      const baseY = B.y + B.h - 44, maxH = B.h - 116;
      const bw = Math.min(110, B.w * 0.28);
      const x1 = B.x + B.w * 0.22 - bw / 2, x2 = B.x + B.w * 0.74 - bw / 2;
      fillRound(ctx, x1, baseY - maxH * (a[1] / 100) * p, bw, maxH * (a[1] / 100) * p, 8, T.p.alert);
      fillRound(ctx, x2, baseY - maxH * (b[1] / 100) * p, bw, maxH * (b[1] / 100) * p, 8, T.p.secondary);
      ctx.textAlign = 'center';
      ctx.fillStyle = T.ink; ctx.font = `900 17px ${T.fDisp}`;
      ctx.fillText(a[2], x1 + bw / 2, baseY - maxH * (a[1] / 100) * p - 10);
      ctx.fillText(b[2], x2 + bw / 2, baseY - maxH * (b[1] / 100) * p - 10);
      ctx.fillStyle = T.muted; ctx.font = `700 12px ${T.fBody}`;
      ctx.fillText(a[0], x1 + bw / 2, baseY + 20); ctx.fillText(b[0], x2 + bw / 2, baseY + 20);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'COMPOUNDING GAP', B.x + B.w / 2, B.y + 28);
      ctx.textAlign = 'left';
    },

    // 54. Ankur Warikoo — 50 / 30 / 20 Salary Allocator Ring
    salary_503020_ring(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.38, cy = B.y + B.h * 0.54;
      const r = Math.min(B.w * 0.22, B.h * 0.32);
      const slices = params.slices || [['50% Needs', 50], ['30% Wants', 30], ['20% Invest', 20]];
      const cols = [T.p.primary, T.p.alert, T.p.secondary];
      const prog = easeOutCubic(sub(t, 0.05, 0.72));
      let a = -Math.PI / 2;
      slices.forEach(([lbl, pct], i) => {
        const span = (pct / 100) * Math.PI * 2 * prog;
        ctx.strokeStyle = cols[i]; ctx.lineWidth = 22;
        ctx.beginPath(); ctx.arc(cx, cy, r, a, a + span); ctx.stroke();
        a += span;
        const lx = cx + r + 34, ly = cy - 36 + i * 36;
        ctx.fillStyle = cols[i]; ctx.fillRect(lx, ly - 10, 12, 12);
        ctx.fillStyle = T.ink; ctx.font = `700 14px ${T.fDisp}`; ctx.fillText(lbl, lx + 20, ly);
      });
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || '50 / 30 / 20 RULE', B.x + 18, B.y + 30);
    },

    // 55. Cleo Abram Short — Tokamak Fusion Plasma Torus Cutaway
    tokamak_plasma(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.54;
      const rx = Math.min(B.w * 0.34, 175), ry = Math.min(B.h * 0.22, 92);
      // Outer superconducting coils
      for (let i = 0; i < 8; i++) {
        const a = (i / 8) * Math.PI * 2;
        const px = cx + Math.cos(a) * rx, py = cy + Math.sin(a) * ry;
        ctx.strokeStyle = rgba(T.p.primary, 0.45); ctx.lineWidth = 3;
        ctx.beginPath(); ctx.ellipse(px, py, 14, 24, a, 0, Math.PI * 2); ctx.stroke();
      }
      // Glowing plasma ring
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 14;
      ctx.shadowColor = T.p.alert; ctx.shadowBlur = 22;
      ctx.beginPath(); ctx.ellipse(cx, cy, rx * 0.78, ry * 0.72, 0, 0, Math.PI * 2); ctx.stroke();
      ctx.shadowBlur = 0;
      // Swirling plasma particles
      for (let i = 0; i < 14; i++) {
        const a = (i / 14) * Math.PI * 2 + t * Math.PI * 4;
        ctx.fillStyle = T.p.highlighter;
        ctx.beginPath(); ctx.arc(cx + Math.cos(a) * rx * 0.78, cy + Math.sin(a) * ry * 0.72, 3.5, 0, Math.PI * 2); ctx.fill();
      }
      ctx.textAlign = 'center';
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 18px ${T.fDisp}`; ctx.fillText(params.title || 'TOKAMAK TORUS', cx, B.y + 30);
      ctx.fillStyle = T.primText; ctx.font = `800 16px ${T.fDisp}`; ctx.fillText(params.temp || '150,000,000 °C', cx, cy + 6);
      ctx.textAlign = 'left';
    },

    // 56. Cleo Abram Short — Pill Caption Burst
    pill_caption_burst(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const pills = params.pills || ['2001: $100M', '2014: $1,000', 'TODAY: $200'];
      const cols = [T.cardBg, T.p.primary, T.p.secondary];
      const cx = B.x + B.w / 2;
      pills.forEach((txt, i) => {
        const p = easeOutBack(sub(t, 0.08 + i * 0.20, 0.30 + i * 0.20));
        if (p < 0.02) return;
        const y = B.y + B.h * (0.28 + i * 0.24);
        ctx.save(); ctx.translate(cx, y); ctx.scale(p, p);
        const pw = Math.min(B.w * 0.82, 360);
        fillRound(ctx, -pw / 2, -26, pw, 52, 26, cols[i % cols.length], T.p.primary, 2);
        ctx.fillStyle = i === 0 ? T.ink : bestInk(cols[i % cols.length]);
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 19px ${T.fDisp}`;
        ctx.fillText(txt, 0, 1);
        ctx.restore();
      });
    },

    // 57. Codie Sanchez — SDE Cashflow P&L Ledger
    sde_pnl_ledger(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.88, 520), ch = B.h - 24, cx = B.x + (B.w - cw) / 2, cy = B.y + 12;
      fillRound(ctx, cx, cy, cw, ch, 10, T.cardBg, T.p.primary, 2);
      ctx.fillStyle = T.primText; ctx.font = `800 14px ${T.fDisp}`; ctx.fillText(params.title || 'BORING BUSINESS P&L', cx + 20, cy + 28);
      const rows = params.rows || [['Revenue', '$38,400'], ['Expenses', '-$19,200'], ['SBA Debt', '-$6,800']];
      const pillH = 38;
      const bodyH = Math.max(76, ch - 44 - pillH - 22);
      const rowStep = bodyH / rows.length;
      rows.forEach(([k, v], i) => {
        const p = easeOutCubic(sub(t, 0.08 + i * 0.16, 0.26 + i * 0.16));
        if (p < 0.02) return;
        const y = cy + 54 + i * rowStep;
        ctx.save(); ctx.globalAlpha = p;
        ctx.fillStyle = T.ink; ctx.font = `600 13px ${T.fBody}`; ctx.fillText(k, cx + 20, y);
        ctx.fillStyle = v.startsWith('-') ? T.alertText : T.ink; ctx.textAlign = 'right'; ctx.font = `800 15px ${T.fDisp}`;
        ctx.fillText(v, cx + cw - 20, y); ctx.textAlign = 'left'; ctx.restore();
      });
      const np = easeOutBack(sub(t, 0.62, 0.86));
      if (np > 0.02) {
        fillRound(ctx, cx + 16, cy + ch - pillH - 12, cw - 32, pillH, 8, T.p.secondary);
        ctx.fillStyle = bestInk(T.p.secondary); ctx.textAlign = 'center'; ctx.font = `900 16px ${T.fDisp}`;
        ctx.fillText(params.net || '$12,400 / MO NET', cx + cw / 2, cy + ch - pillH / 2 - 6);
        ctx.textAlign = 'left';
      }
    },

    // 58. Codie Sanchez — SBA Multiple ROI Gauge Meter
    sba_roi_gauge(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.66;
      const r = Math.min(B.w * 0.34, B.h * 0.44);
      ctx.strokeStyle = rgba(T.ink, 0.14); ctx.lineWidth = 18; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.arc(cx, cy, r, Math.PI, Math.PI * 2); ctx.stroke();
      const prog = easeOutBack(sub(t, 0.08, 0.68));
      const ang = Math.PI + Math.PI * 0.72 * clamp01(prog);
      ctx.strokeStyle = T.p.secondary; ctx.beginPath(); ctx.arc(cx, cy, r, Math.PI, ang); ctx.stroke();
      // Brass needle
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(ang) * (r - 12), cy + Math.sin(ang) * (r - 12)); ctx.stroke();
      ctx.fillStyle = T.p.primary; ctx.beginPath(); ctx.arc(cx, cy, 9, 0, Math.PI * 2); ctx.fill();
      ctx.textAlign = 'center';
      ctx.fillStyle = T.ink; ctx.font = `900 28px ${T.fDisp}`; ctx.fillText(params.val || '3.2× SDE', cx, cy + 40);
      ctx.fillStyle = T.p.secondary; ctx.font = `800 13px ${T.fBody}`; ctx.fillText(params.roi || '42% ROI', cx, cy + 64);
      ctx.textAlign = 'left';
    },

    // 59. Dhruv Rathee Short — Top Hook Investigative Karaoke Bar
    hook_karaoke_bar(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const words = params.words || ['WHY', '91 LAKH', 'VOTERS', 'WERE', 'FLAGGED'];
      const active = Math.floor(t * words.length) % words.length;
      const cw = B.w * 0.90, ch = B.h * 0.72, cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 12, T.cardBg, T.p.primary, 2.5);
      ctx.fillStyle = T.alertText; ctx.textAlign = 'center'; ctx.font = `800 11.5px ${T.fBody}`;
      ctx.fillText(params.kicker || 'FACT CHECK', B.x + B.w / 2, cy + 28);
      const fs = Math.round(Math.min(17.5, cw * 0.046));
      ctx.font = `900 ${fs}px ${T.fDisp}`;
      const rows = Math.ceil(words.length / 2);
      const rowStep = (ch - 52) / Math.max(1, rows);
      words.forEach((w, i) => {
        const col = i % 2, row = Math.floor(i / 2);
        const wx = cx + cw * (0.26 + col * 0.48), wy = cy + 58 + row * rowStep;
        if (i === active) {
          const mw = Math.min(cw * 0.44, ctx.measureText(w).width + 14);
          fillRound(ctx, wx - mw / 2, wy - fs * 0.82, mw, fs * 1.16, 6, T.p.primary);
          ctx.fillStyle = bestInk(T.p.primary);
        } else ctx.fillStyle = T.ink;
        ctx.fillText(w, wx, wy);
      });
      ctx.textAlign = 'left';
    },

    // 60. Doctor Mike — Myth Busted / Fact Verified Clinical Rubber Stamp
    myth_busted_stamp(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const impact = sub(t, 0.36, 0.48);
      const shake = impact > 0 && impact < 1 ? Math.sin(impact * Math.PI * 8) * 5 : 0;
      ctx.save(); ctx.translate(shake, shake * 0.6);
      const cw = Math.min(B.w * 0.84, 520), ch = B.h * 0.72;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 10, '#FFFFFF', rgba('#0B2545', 0.25), 2);
      ctx.fillStyle = '#0B2545'; ctx.font = `700 17px ${T.fBody}`;
      wrapLines(ctx, params.claim || 'VIRAL HEALTH CLAIM', cw - 48).forEach((ln, i) => ctx.fillText(ln, cx + 24, cy + 56 + i * 26));
      const sp = easeOutBack(sub(t, 0.32, 0.54));
      if (sp > 0.02) {
        const col = params.colorRole === 'secondary' ? T.p.secondary : T.p.alert;
        ctx.save(); ctx.translate(cx + cw / 2, cy + ch * 0.68); ctx.rotate(-0.12); ctx.scale(lerp(1.5, 1.0, clamp01(sp)), lerp(1.5, 1.0, clamp01(sp)));
        fillRound(ctx, -118, -28, 236, 56, 6, rgba(col, 0.12), col, 5);
        ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 24px ${T.fDisp}`;
        ctx.fillText(params.stamp || 'MYTH BUSTED', 0, 2);
        ctx.restore();
      }
      ctx.restore();
    },
    fact_verified_stamp(ctx, B, t, rec, params) { return RENDERERS.myth_busted_stamp(ctx, B, t, rec, params); },

    // 61. Doctor Mike — Real-Time ECG Cardiac Vitals Monitor
    ecg_vitals_monitor(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      fillRound(ctx, B.x + 12, B.y + 12, B.w - 24, B.h - 24, 10, '#061224', T.p.secondary, 2);
      const midY = B.y + B.h * 0.56;
      // Scrolling P-QRS-T cardiac waveform!
      ctx.strokeStyle = T.p.secondary; ctx.lineWidth = 3.2; ctx.shadowColor = T.p.secondary; ctx.shadowBlur = 12;
      ctx.beginPath();
      const gx = B.x + 26, gw = B.w - 52;
      for (let x = 0; x <= gw; x += 3) {
        const ph = ((x / 110) - t * 2.6 + 10) % 1;
        let v = 0;
        if (ph > 0.18 && ph < 0.24) v = -0.15;
        else if (ph >= 0.26 && ph < 0.29) v = 0.20;
        else if (ph >= 0.29 && ph < 0.34) v = -1.0;
        else if (ph >= 0.34 && ph < 0.38) v = 0.35;
        else if (ph >= 0.44 && ph < 0.54) v = -0.22 * Math.sin(((ph - 0.44) / 0.10) * Math.PI);
        const py = midY + v * (B.h * 0.26);
        if (x === 0) ctx.moveTo(gx + x, py); else ctx.lineTo(gx + x, py);
      }
      ctx.stroke(); ctx.shadowBlur = 0;
      ctx.fillStyle = T.p.secondary; ctx.font = `900 34px ${T.fDisp}`;
      ctx.fillText(`♥ ${params.bpm || 118} BPM`, gx, B.y + 56);
      ctx.fillStyle = T.p.highlighter; ctx.font = `800 13px ${T.fBody}`;
      ctx.fillText(params.banner || 'CLINICAL TRIAGE MONITOR', gx, B.y + B.h - 28);
    },

    // 62. Jeff Nippard — Hypertrophy S-to-F Tier List Snap
    tier_list_snap(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const rows = params.rows || [['S', 'Incline Cable Fly'], ['A', 'DB Press'], ['B', 'Machine Dip'], ['F', 'Plate Squeeze']];
      const cols = [T.p.highlighter, T.p.primary, T.p.secondary, T.p.alert];
      const rowH = (B.h - 32) / rows.length;
      rows.forEach(([tier, ex], i) => {
        const y = B.y + 16 + i * rowH;
        const p = easeOutBack(sub(t, 0.06 + i * 0.16, 0.26 + i * 0.16));
        fillRound(ctx, B.x + 14, y, 52, rowH - 10, 6, cols[i % cols.length]);
        ctx.fillStyle = bestInk(cols[i % cols.length]); ctx.textAlign = 'center'; ctx.font = `900 22px ${T.fDisp}`;
        ctx.fillText(tier, B.x + 40, y + (rowH - 10) * 0.65);
        ctx.textAlign = 'left';
        const slideX = lerp(60, 0, clamp01(p));
        ctx.save(); ctx.globalAlpha = clamp01(p);
        fillRound(ctx, B.x + 76 + slideX, y, B.w - 90, rowH - 10, 6, T.cardBg, rgba(cols[i % cols.length], 0.45), 1.5);
        ctx.fillStyle = T.ink; ctx.font = `700 15px ${T.fDisp}`;
        ctx.fillText(ex, B.x + 92 + slideX, y + (rowH - 10) * 0.62);
        ctx.restore();
      });
    },

    // 63. Jeff Nippard — EMG Muscle Activation Bars
    emg_activation_bars(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const bars = params.bars || [['Lengthened Partial', 94], ['Full ROM', 78], ['Shortened', 46]];
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'EMG ACTIVATION', B.x + 16, B.y + 30);
      const p = easeOutCubic(sub(t, 0.08, 0.68));
      const rowH = (B.h - 58) / bars.length;
      bars.forEach(([lbl, v], i) => {
        const y = B.y + 48 + i * rowH;
        const col = i === 0 ? T.p.primary : i === 1 ? T.p.secondary : T.p.alert;
        ctx.fillStyle = T.ink; ctx.font = `700 13.5px ${T.fBody}`; ctx.fillText(lbl, B.x + 16, y + 16);
        fillRound(ctx, B.x + 16, y + 24, B.w - 32, 22, 6, rgba(T.ink, 0.09));
        fillRound(ctx, B.x + 16, y + 24, (B.w - 32) * (v / 100) * p, 22, 6, col);
        ctx.fillStyle = col; ctx.textAlign = 'right'; ctx.font = `900 15px ${T.fDisp}`;
        ctx.fillText(`${Math.round(v * p)}%`, B.x + B.w - 16, y + 16); ctx.textAlign = 'left';
      });
    },

    // 64. Johnny Harris Short — Declassified FOIA Cable Typewriter
    foia_cable_stamp(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.86, 520), ch = B.h * 0.78;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 4, T.cardBg, rgba(T.ink, 0.22), 1.5);
      ctx.fillStyle = T.alertText; ctx.font = `700 12px JetBrains Mono, monospace`;
      ctx.fillText(params.header || 'FOIA CABLE', cx + 22, cy + 32);
      const lines = params.lines || ['TO: STATION', 'RE: CORRIDOR', 'STATUS: CONFIRMED'];
      lines.forEach((ln, i) => {
        const lp = clamp01(sub(t, 0.06 + i * 0.16, 0.26 + i * 0.16));
        const shown = ln.slice(0, Math.floor(ln.length * lp));
        ctx.fillStyle = T.ink; ctx.font = `700 13.5px JetBrains Mono, monospace`;
        ctx.fillText(shown + (lp > 0 && lp < 1 ? '█' : ''), cx + 22, cy + 72 + i * 32);
      });
      const sp = easeOutBack(sub(t, 0.62, 0.84));
      if (sp > 0.02) {
        ctx.save(); ctx.translate(cx + cw / 2, cy + ch - 46); ctx.rotate(-0.08); ctx.scale(sp, sp);
        fillRound(ctx, -96, -20, 192, 40, 4, rgba(T.p.alert, 0.10), T.p.alert, 4);
        ctx.fillStyle = T.p.alert; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 18px ${T.fDisp}`;
        ctx.fillText(params.stamp || 'DECLASSIFIED', 0, 1);
        ctx.restore();
      }
    },

    // 65. Labour Law Advisor — CTC vs In-Hand Rupee Waterfall
    ctc_waterfall(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const steps = params.steps || [['Gross CTC', '₹18L', 100], ['PF', '-₹2.1L', 82], ['Tax', '-₹2.7L', 64], ['In-Hand', '₹13.2L', 64]];
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'CTC WATERFALL', B.x + 16, B.y + 28);
      const rowH = (B.h - 54) / steps.length;
      steps.forEach(([lbl, val, pct], i) => {
        const p = easeOutCubic(sub(t, 0.06 + i * 0.16, 0.30 + i * 0.16));
        const y = B.y + 44 + i * rowH;
        const col = i === steps.length - 1 ? T.p.secondary : val.startsWith('-') ? T.p.alert : T.p.primary;
        fillRound(ctx, B.x + 16, y, (B.w - 32) * (pct / 100) * p, rowH - 12, 8, rgba(col, 0.22), col, 2);
        ctx.fillStyle = T.ink; ctx.font = `700 14px ${T.fBody}`; ctx.fillText(lbl, B.x + 28, y + (rowH - 12) * 0.60);
        ctx.fillStyle = col; ctx.textAlign = 'right'; ctx.font = `900 16px ${T.fDisp}`;
        ctx.fillText(val, B.x + B.w - 24, y + (rowH - 12) * 0.60); ctx.textAlign = 'left';
      });
    },

    // 66. Labour Law Advisor — Hidden Bank Charge SMS Alert
    sms_charge_alert(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const drop = easeOutBack(sub(t, 0.06, 0.38));
      const cw = Math.min(B.w * 0.86, 480), cx = B.x + (B.w - cw) / 2, cy = B.y + lerp(-60, B.h * 0.24, drop);
      fillRound(ctx, cx, cy, cw, 118, 16, T.cardBg, T.p.alert, 2.5);
      ctx.fillStyle = T.alertText; ctx.font = `800 12px ${T.fBody}`; ctx.fillText(params.sender || 'BANK SMS ALERT', cx + 20, cy + 28);
      ctx.fillStyle = T.ink; ctx.font = `600 15px ${T.fBody}`;
      wrapLines(ctx, params.msg || 'Hidden fee debited.', cw - 40).forEach((ln, i) => ctx.fillText(ln, cx + 20, cy + 58 + i * 22));
      const bp = easeOutBack(sub(t, 0.48, 0.74));
      if (bp > 0.02) {
        fillRound(ctx, cx, cy + 136, cw, 44, 10, T.p.alert);
        ctx.fillStyle = bestInk(T.p.alert); ctx.textAlign = 'center'; ctx.font = `900 16px ${T.fDisp}`;
        ctx.fillText(params.badge || 'ILLEGAL UNDER RBI RULE', cx + cw / 2, cy + 163);
        ctx.textAlign = 'left';
      }
    },

    // 67. Mark Rober — Ballistic Reticle Arc Tracker
    ballistic_arc_hud(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const x0 = B.x + 30, y0 = B.y + B.h - 44, x1 = B.x + B.w - 30;
      const apex = B.h * 0.62;
      ctx.strokeStyle = rgba(T.p.primary, 0.38); ctx.setLineDash([6, 6]); ctx.lineWidth = 2;
      ctx.beginPath();
      for (let i = 0; i <= 50; i++) {
        const u = i / 50;
        const px = lerp(x0, x1, u), py = y0 - 4 * apex * u * (1 - u);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke(); ctx.setLineDash([]);
      const u = clamp01(t * 1.15);
      const px = lerp(x0, x1, u), py = y0 - 4 * apex * u * (1 - u);
      // Tracking crosshair reticle locked onto projectile!
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(px, py, 18, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(px - 26, py); ctx.lineTo(px + 26, py); ctx.moveTo(px, py - 26); ctx.lineTo(px, py + 26); ctx.stroke();
      ctx.fillStyle = T.p.highlighter; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(`${params.vel || '142 MPH'}  ·  APEX ${params.apex || '48.2 FT'}`, B.x + 20, B.y + 30);
    },

    // 68. Mark Rober — CAD Blueprint Dimension Callout
    cad_dimension_draw(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.54;
      const w = B.w * 0.48, h = B.h * 0.34;
      const p = easeOutCubic(sub(t, 0.05, 0.55));
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 2.5;
      ctx.strokeRect(cx - w / 2, cy - h / 2, w * p, h);
      ctx.beginPath(); ctx.arc(cx, cy, h * 0.32 * p, 0, Math.PI * 2); ctx.stroke();
      // Dimension arrows
      const dp = easeOutCubic(sub(t, 0.45, 0.80));
      if (dp > 0.02) {
        drawArrow(ctx, cx - w / 2, cy - h / 2 - 22, cx + w / 2 * dp, cy - h / 2 - 22, T.p.alert, 2, 8);
        ctx.fillStyle = T.p.highlighter; ctx.textAlign = 'center'; ctx.font = `800 13px JetBrains Mono, monospace`;
        const dims = params.dims || ['Ø 18.4 MM', '420 PSI', '0.008s'];
        ctx.fillText(dims[0], cx, cy - h / 2 - 30);
        ctx.fillText(`${dims[1]}   ·   ${dims[2]}`, cx, cy + h / 2 + 28);
        ctx.textAlign = 'left';
      }
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 16px ${T.fDisp}`; ctx.fillText(params.title || 'CAD BLUEPRINT', B.x + 18, B.y + 28);
    },

    // 69. Mark Rober — Phantom 10,000 FPS Slow-Mo Velocity HUD
    phantom_slowmo_hud(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      // Viewfinder corner brackets
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 3;
      const L = 26;
      const corners = [[B.x + 14, B.y + 14, 1, 1], [B.x + B.w - 14, B.y + 14, -1, 1], [B.x + 14, B.y + B.h - 14, 1, -1], [B.x + B.w - 14, B.y + B.h - 14, -1, -1]];
      corners.forEach(([x, y, dx, dy]) => { ctx.beginPath(); ctx.moveTo(x + dx * L, y); ctx.lineTo(x, y); ctx.lineTo(x, y + dy * L); ctx.stroke(); });
      ctx.textAlign = 'center';
      ctx.fillStyle = T.p.alert; ctx.font = `900 15px JetBrains Mono, monospace`;
      ctx.fillText(`● REC  ${params.fps || '10,000 FPS'}`, B.x + B.w / 2, B.y + 44);
      ctx.fillStyle = T.ink; ctx.font = `900 ${Math.round(B.w * 0.08)}px JetBrains Mono, monospace`;
      ctx.fillText(`t = ${(t * 0.0084).toFixed(4)}s`, B.x + B.w / 2, B.y + B.h * 0.54);
      ctx.fillStyle = T.p.highlighter; ctx.font = `900 20px ${T.fDisp}`;
      ctx.fillText(`PEAK IMPACT: ${params.gforce || '84.6 G'}`, B.x + B.w / 2, B.y + B.h * 0.74);
      ctx.textAlign = 'left';
    },

    // 70. MrBeast — Live $500K Jackpot Prize Counter
    jackpot_led_counter(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const val = Math.round((params.target || 500000) * easeOutCubic(sub(t, 0.04, 0.76)));
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.52;
      fillRound(ctx, B.x + 18, cy - 66, B.w - 36, 132, 16, T.cardBg, T.p.primary, 4);
      // Celebratory bursts
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * Math.PI * 2 + t * 2;
        const dist = 54 + ((t * 120 + i * 17) % 90);
        ctx.fillStyle = i % 2 === 0 ? T.p.highlighter : T.p.alert;
        ctx.beginPath(); ctx.arc(cx + Math.cos(a) * dist, cy + Math.sin(a) * dist * 0.55, 4, 0, Math.PI * 2); ctx.fill();
      }
      ctx.textAlign = 'center';
      ctx.fillStyle = T.primText; ctx.font = `900 14px ${T.fDisp}`; ctx.fillText(params.title || 'GRAND PRIZE', cx, cy - 32);
      ctx.fillStyle = T.p.highlighter; ctx.strokeStyle = '#09090B'; ctx.lineWidth = 6;
      ctx.font = `900 ${Math.round(Math.min(54, B.w * 0.11))}px ${T.fDisp}`;
      const txt = `$${val.toLocaleString('en-US')}`;
      ctx.strokeText(txt, cx, cy + 20); ctx.fillText(txt, cx, cy + 20);
      ctx.textAlign = 'left';
    },

    // 71. MrBeast — 100-Player Red-X Elimination Grid
    elimination_100_grid(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const n = 10, gap = 4;
      const side = Math.min(B.w * 0.78, B.h * 0.74);
      const gx = B.x + (B.w - side) / 2, gy = B.y + B.h * 0.18;
      const cell = (side - gap * (n - 1)) / n;
      const elimCount = Math.min(99, Math.floor(easeOutCubic(t) * 100));
      const winnerIdx = 54;
      for (let i = 0; i < 100; i++) {
        const order = ((i * 37) % 100);
        const dead = i !== winnerIdx && order < elimCount;
        const c = i % n, r = Math.floor(i / n);
        const x = gx + c * (cell + gap), y = gy + r * (cell + gap);
        fillRound(ctx, x, y, cell, cell, 3, i === winnerIdx && elimCount >= 95 ? T.p.highlighter : dead ? rgba(T.p.alert, 0.25) : rgba(T.p.primary, 0.35));
        if (dead) {
          ctx.strokeStyle = T.p.alert; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(x + 3, y + 3); ctx.lineTo(x + cell - 3, y + cell - 3);
          ctx.moveTo(x + cell - 3, y + 3); ctx.lineTo(x + 3, y + cell - 3); ctx.stroke();
        }
      }
      ctx.textAlign = 'center'; ctx.fillStyle = T.ink; ctx.font = `900 17px ${T.fDisp}`;
      ctx.fillText(`${100 - elimCount} CONTESTANTS REMAINING`, B.x + B.w / 2, B.y + 28);
      ctx.textAlign = 'left';
    },

    // 72. MrBeast — Hyper Yellow Scale-Bounce Viral Caption Burst
    hyper_caption_burst(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const words = params.words || ['$1', 'VS', '$500,000', 'VAULT!'];
      const idx = Math.floor(t * words.length) % words.length;
      const local = (t * words.length) % 1;
      const sc = easeOutBack(clamp01(local * 3.5));
      ctx.save();
      ctx.translate(B.x + B.w / 2, B.y + B.h / 2); ctx.scale(sc, sc);
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = `900 ${Math.round(Math.min(72, B.w * 0.14))}px ${T.fDisp}`;
      ctx.strokeStyle = '#09090B'; ctx.lineWidth = 10; ctx.lineJoin = 'round';
      ctx.strokeText(words[idx], 0, 0);
      ctx.fillStyle = idx % 2 === 0 ? T.p.highlighter : T.p.primary;
      ctx.fillText(words[idx], 0, 0);
      ctx.restore();
    },

    // 73. Varun Mayya — Autonomous Agent Swarm Node Pulse
    agent_swarm_pulse(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const nodes = params.nodes || ['PLANNER', 'CODER', 'CRITIC', 'DEPLOY'];
      const pos = [
        [B.x + B.w * 0.22, B.y + B.h * 0.34], [B.x + B.w * 0.76, B.y + B.h * 0.32],
        [B.x + B.w * 0.24, B.y + B.h * 0.72], [B.x + B.w * 0.76, B.y + B.h * 0.72],
      ];
      const edges = [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3]];
      edges.forEach(([a, b], i) => {
        ctx.strokeStyle = rgba(T.p.primary, 0.36); ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(pos[a][0], pos[a][1]); ctx.lineTo(pos[b][0], pos[b][1]); ctx.stroke();
        const u = (t * 2.2 + i * 0.23) % 1;
        ctx.fillStyle = T.p.secondary;
        ctx.beginPath(); ctx.arc(lerp(pos[a][0], pos[b][0], u), lerp(pos[a][1], pos[b][1], u), 5, 0, Math.PI * 2); ctx.fill();
      });
      pos.forEach(([x, y], i) => {
        fillRound(ctx, x - 56, y - 22, 112, 44, 10, T.cardBg, T.p.secondary, 2);
        ctx.fillStyle = T.ink; ctx.textAlign = 'center'; ctx.font = `800 13px JetBrains Mono, monospace`;
        ctx.fillText(nodes[i], x, y + 5);
      });
      ctx.textAlign = 'left';
      ctx.fillStyle = T.primText; ctx.font = `800 14px ${T.fDisp}`; ctx.fillText(params.title || 'AGENT SWARM', B.x + 18, B.y + 28);
    },

    // 74. Varun Mayya — ArXiv Breakthrough Laser Box Scan
    arxiv_box_scan(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cw = Math.min(B.w * 0.86, 520), ch = B.h * 0.74;
      const cx = B.x + (B.w - cw) / 2, cy = B.y + (B.h - ch) / 2;
      fillRound(ctx, cx, cy, cw, ch, 10, T.cardBg, rgba(T.p.secondary, 0.45), 1.5);
      ctx.fillStyle = T.muted; ctx.font = `700 12px JetBrains Mono, monospace`; ctx.fillText(params.paper || 'ARXIV PREPRINT', cx + 20, cy + 32);
      ctx.fillStyle = T.ink; ctx.font = `800 19px ${T.fDisp}`;
      wrapLines(ctx, params.finding || '12× KV-Cache Breakthrough', cw - 40).forEach((ln, i) => ctx.fillText(ln, cx + 20, cy + 74 + i * 28));
      // Animated emerald scanner laser
      const sy = cy + 20 + ((t * 1.4) % 1) * (ch - 40);
      ctx.strokeStyle = T.p.secondary; ctx.lineWidth = 2.5; ctx.shadowColor = T.p.secondary; ctx.shadowBlur = 12;
      ctx.beginPath(); ctx.moveTo(cx + 8, sy); ctx.lineTo(cx + cw - 8, sy); ctx.stroke(); ctx.shadowBlur = 0;
      fillRound(ctx, cx + 20, cy + ch - 44, 140, 28, 6, T.p.secondary);
      ctx.fillStyle = bestInk(T.p.secondary); ctx.font = `900 12px JetBrains Mono, monospace`;
      ctx.fillText(params.tag || 'SOTA VERIFIED', cx + 34, cy + ch - 26);
    },

    // 75. Veritasium Short — LIVE Brachistochrone Cycloid Bead Race!
    brachistochrone_race(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const x0 = B.x + 36, y0 = B.y + 62, x1 = B.x + B.w - 36, y1 = B.y + B.h - 46;
      const dx = x1 - x0, dy = y1 - y0;
      const u = clamp01(t * 1.18);
      // 1. Straight line (slowest)
      ctx.strokeStyle = rgba(T.muted, 0.55); ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
      const sU = Math.pow(u, 1.55);
      ctx.fillStyle = T.muted; ctx.beginPath(); ctx.arc(x0 + dx * sU, y0 + dy * sU, 7, 0, Math.PI * 2); ctx.fill();
      // 2. Circular arc (medium)
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo(x0 + dx * 0.25, y1 + 10, x1, y1); ctx.stroke();
      const cU = clamp01(u * 1.12);
      const cx2 = (1 - cU) * (1 - cU) * x0 + 2 * (1 - cU) * cU * (x0 + dx * 0.25) + cU * cU * x1;
      const cy2 = (1 - cU) * (1 - cU) * y0 + 2 * (1 - cU) * cU * (y1 + 10) + cU * cU * y1;
      ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(cx2, cy2, 7.5, 0, Math.PI * 2); ctx.fill();
      // 3. Cycloid Brachistochrone (FASTEST — dips steep then shoots across!)
      ctx.strokeStyle = T.p.primary; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.bezierCurveTo(x0 + dx * 0.04, y1 + 36, x0 + dx * 0.54, y1 + 26, x1, y1); ctx.stroke();
      const bU = clamp01(u * 1.32);
      const bx = Math.pow(1 - bU, 3) * x0 + 3 * Math.pow(1 - bU, 2) * bU * (x0 + dx * 0.04) + 3 * (1 - bU) * bU * bU * (x0 + dx * 0.54) + Math.pow(bU, 3) * x1;
      const by = Math.pow(1 - bU, 3) * y0 + 3 * Math.pow(1 - bU, 2) * bU * (y1 + 36) + 3 * (1 - bU) * bU * bU * (y1 + 26) + Math.pow(bU, 3) * y1;
      ctx.fillStyle = T.p.highlighter; ctx.beginPath(); ctx.arc(bx, by, 9, 0, Math.PI * 2); ctx.fill();

      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(params.title || 'BRACHISTOCHRONE RACE', x0, B.y + 30);
      if (bU >= 0.99) {
        fillRound(ctx, x1 - 134, y0, 132, 30, 6, T.p.primary);
        ctx.fillStyle = bestInk(T.p.primary); ctx.textAlign = 'center'; ctx.font = `900 12px ${T.fDisp}`;
        ctx.fillText('CYCLOID WINS!', x1 - 68, y0 + 20); ctx.textAlign = 'left';
      }
    },

    // 76. Veritasium Short — 5-Sec Physics Riddle Split
    riddle_countdown(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.54;
      ctx.textAlign = 'center'; ctx.fillStyle = T.ink;
      const qfs = Math.round(Math.min(16, B.w * 0.042));
      ctx.font = `${T.fW} ${qfs}px ${T.fDisp}`;
      ctx.fillText(params.q || 'WHICH FALLS FIRST?', cx, B.y + 30);
      const bw = B.w * 0.42;
      fillRound(ctx, B.x + 14, cy - 44, bw, 88, 10, T.cardBg, T.p.primary, 2);
      fillRound(ctx, B.x + B.w - 14 - bw, cy - 44, bw, 88, 10, T.cardBg, T.p.alert, 2);
      ctx.fillStyle = T.ink; ctx.font = `800 13px ${T.fDisp}`;
      ctx.fillText(params.a || 'OPTION A', B.x + 14 + bw / 2, cy + 4);
      ctx.fillText(params.b || 'OPTION B', B.x + B.w - 14 - bw / 2, cy + 4);
      // Countdown circle center
      const rem = Math.max(0, Math.ceil((1 - clamp01(t * 1.3)) * 5));
      fillRound(ctx, cx - 26, cy - 26, 52, 52, 26, T.p.highlighter);
      ctx.fillStyle = bestInk(T.p.highlighter); ctx.font = `900 22px ${T.fDisp}`;
      ctx.fillText(rem > 0 ? String(rem) : '✓', cx, cy + 8);
      if (rem === 0) {
        fillRound(ctx, cx - 115, B.y + B.h - 46, 230, 34, 8, T.p.secondary);
        ctx.fillStyle = bestInk(T.p.secondary); ctx.font = `900 14px ${T.fDisp}`;
        ctx.fillText(params.ans || 'EXACT SAME TIME!', cx, B.y + B.h - 24);
      }
      ctx.textAlign = 'left';
    },

    // 77. Veritasium Short — Gyroscope Torque Precession Vectors
    gyro_precession(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w / 2, cy = B.y + B.h * 0.56;
      const precess = t * Math.PI * 2;
      const tipX = cx + Math.cos(precess) * 90, tipY = cy - 42 + Math.sin(precess) * 28;
      // Precession orbit ellipse
      ctx.strokeStyle = rgba(T.p.primary, 0.35); ctx.setLineDash([5, 5]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.ellipse(cx, cy - 42, 90, 28, 0, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
      // Pivot & spinning rotor disk
      ctx.strokeStyle = T.ink; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(cx, cy + 56); ctx.lineTo(tipX, tipY); ctx.stroke();
      ctx.save(); ctx.translate(tipX, tipY); ctx.rotate(Math.atan2(tipY - (cy + 56), tipX - cx) + Math.PI / 2);
      ctx.fillStyle = rgba(T.p.primary, 0.30); ctx.strokeStyle = T.p.primary; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.ellipse(0, 0, 44, 15, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.restore();
      // Live angular momentum L & torque τ vectors
      drawArrow(ctx, tipX, tipY, tipX + Math.cos(precess) * 48, tipY - 22, T.p.primary, 3.5, 10);
      drawArrow(ctx, tipX, tipY, tipX - Math.sin(precess) * 52, tipY + Math.cos(precess) * 18, T.p.highlighter, 3.5, 10);
      ctx.fillStyle = T.ink; ctx.font = `${T.fW} 17px ${T.fDisp}`; ctx.fillText(`${params.title || 'PRECESSION'}  ·  ${params.eq || 'τ = dL/dt'}`, B.x + 18, B.y + 30);
    },

    // 78. Zack D. Films — Hydrostatic Pressure Cutaway Gauge
    pressure_cutaway_gauge(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const p = easeInOutCubic(sub(t, 0.05, 0.85));
      const psi = Math.round((params.maxPsi || 4200) * p);
      // Flexing cutaway hull on left
      const hx = B.x + B.w * 0.30, hy = B.y + B.h * 0.54;
      const rx = Math.min(B.w * 0.19, 86) * (1 - 0.18 * p), ry = Math.min(B.h * 0.28, 96);
      ctx.strokeStyle = p > 0.7 ? T.p.alert : T.p.primary; ctx.lineWidth = 7;
      ctx.beginPath(); ctx.ellipse(hx, hy, rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
      // Crushing inward arrows
      for (let i = 0; i < 6; i++) {
        const a = (i / 6) * Math.PI * 2;
        drawArrow(ctx, hx + Math.cos(a) * (rx + 42), hy + Math.sin(a) * (ry + 28), hx + Math.cos(a) * (rx + 10), hy + Math.sin(a) * (ry + 6), T.p.alert, 2.5, 8);
      }
      // Pressure gauge right
      const gx = B.x + B.w * 0.74, gy = B.y + B.h * 0.60, gr = Math.min(B.w * 0.19, 82);
      ctx.strokeStyle = rgba(T.ink, 0.18); ctx.lineWidth = 14;
      ctx.beginPath(); ctx.arc(gx, gy, gr, Math.PI, Math.PI * 2); ctx.stroke();
      const ang = Math.PI + Math.PI * p;
      ctx.strokeStyle = p > 0.65 ? T.p.alert : T.p.highlighter;
      ctx.beginPath(); ctx.arc(gx, gy, gr, Math.PI, ang); ctx.stroke();
      ctx.strokeStyle = T.ink; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + Math.cos(ang) * (gr - 8), gy + Math.sin(ang) * (gr - 8)); ctx.stroke();
      ctx.textAlign = 'center'; ctx.fillStyle = p > 0.65 ? T.alertText : T.ink; ctx.font = `900 22px ${T.fDisp}`;
      ctx.fillText(`${psi.toLocaleString()} PSI`, gx, gy + 34);
      ctx.textAlign = 'left';
    },

    // 79. Zack D. Films — Barotrauma Pressure Wave Pulse + Curiosity Pointer
    shockwave_pulse(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const cx = B.x + B.w * 0.5, cy = B.y + B.h * 0.52;
      for (let i = 0; i < 4; i++) {
        const u = (t * 1.6 + i * 0.25) % 1;
        ctx.strokeStyle = rgba(T.p.alert, 0.85 * (1 - u)); ctx.lineWidth = 4;
        ctx.beginPath(); ctx.arc(cx, cy, 18 + u * Math.min(B.w, B.h) * 0.38, 0, Math.PI * 2); ctx.stroke();
      }
      ctx.fillStyle = T.p.alert; ctx.beginPath(); ctx.arc(cx, cy, 16, 0, Math.PI * 2); ctx.fill();
      // Chunky white-stroked curiosity pointer arrow!
      const bob = Math.sin(t * Math.PI * 8) * 6;
      drawArrow(ctx, cx + 105 + bob, cy - 68 - bob, cx + 26, cy - 16, '#FFFFFF', 7, 16);
      drawArrow(ctx, cx + 105 + bob, cy - 68 - bob, cx + 26, cy - 16, T.p.highlighter, 3.5, 13);
      ctx.textAlign = 'center'; ctx.fillStyle = T.ink; ctx.font = `900 17px ${T.fDisp}`;
      ctx.fillText(params.pointer || 'WEAK VALVE FAILS HERE', cx, B.y + B.h - 24);
      ctx.textAlign = 'left';
    },

    // 80. Zack D. Films — Method A vs Method B Dual Outcome Split
    dual_outcome_split(ctx, B, t, rec, params) {
      const T = themeCtx(rec, B);
      const halfH = (B.h - 14) / 2;
      // Top FAIL lane
      fillRound(ctx, B.x + 12, B.y + 8, B.w - 24, halfH, 10, rgba(T.p.alert, 0.14), T.p.alert, 2.5);
      ctx.strokeStyle = T.p.alert; ctx.lineWidth = 3; ctx.beginPath();
      for (let x = 0; x <= B.w - 64; x += 4) {
        const y = B.y + 8 + halfH * 0.62 + Math.sin(x * 0.14 + t * 18) * 18;
        if (x === 0) ctx.moveTo(B.x + 32 + x, y); else ctx.lineTo(B.x + 32 + x, y);
      }
      ctx.stroke();
      ctx.fillStyle = T.ink; ctx.font = `900 16px ${T.fDisp}`; ctx.fillText(`${params.topTitle || 'METHOD A'} · ${params.topTag || 'FAIL'}`, B.x + 28, B.y + 34);
      // Bottom SAFE lane
      const y2 = B.y + halfH + 18;
      fillRound(ctx, B.x + 12, y2, B.w - 24, halfH, 10, rgba(T.p.secondary, 0.14), T.p.secondary, 2.5);
      ctx.strokeStyle = T.p.secondary; ctx.lineWidth = 3.5; ctx.beginPath();
      for (let x = 0; x <= B.w - 64; x += 4) {
        const y = y2 + halfH * 0.62 + Math.sin(x * 0.03 + t * 6) * 6;
        if (x === 0) ctx.moveTo(B.x + 32 + x, y); else ctx.lineTo(B.x + 32 + x, y);
      }
      ctx.stroke();
      ctx.fillStyle = T.ink; ctx.fillText(`${params.botTitle || 'METHOD B'} · ${params.botTag || 'SAFE'}`, B.x + 28, y2 + 28);
    },
  };

  function drawFrame(canvas, recipe, anim, phase, opts = {}) {
    if (!canvas || !recipe || !anim) return;
    const dpr = Math.min(global.devicePixelRatio || 1, opts.mini ? 1.5 : 2);
    const W = opts.width || (recipe.aspect === '9:16' && !opts.forceWide ? 450 : 800);
    const H = opts.height || (recipe.aspect === '9:16' && !opts.forceWide ? 800 : 450);
    if (canvas.width !== Math.round(W * dpr) || canvas.height !== Math.round(H * dpr)) {
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
    }
    const ctx = canvas.getContext('2d');
    ctx.save();
    ctx.scale(dpr, dpr);

    const inner = drawBackdrop(ctx, W, H, recipe, { mini: !!opts.mini, animTitle: anim.title });
    const fn = RENDERERS[anim.renderer] || RENDERERS.chapter_banner_wipe;
    ctx.save();
    fn(ctx, inner, clamp01(phase), recipe, anim.params || {});
    ctx.restore();
    ctx.restore();
  }

  // Centralized 60fps manager with offscreen pause via IntersectionObserver
  const active = new Map();
  let rafId = 0;
  let lastTs = 0;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const io = ('IntersectionObserver' in global) ? new IntersectionObserver(entries => {
    entries.forEach(e => {
      const rec = active.get(e.target);
      if (rec) rec.visible = e.isIntersecting;
    });
  }, { rootMargin: '120px' }) : null;

  function tick(ts) {
    const dt = lastTs ? Math.min(0.05, (ts - lastTs) / 1000) : 0.016;
    lastTs = ts;
    active.forEach((item, canvas) => {
      if (!canvas.isConnected) {
        if (io) io.unobserve(canvas);
        active.delete(canvas);
        return;
      }
      if (!item.visible && item.drawnOnce) return;
      if (reduced) {
        if (!item.drawnOnce) {
          drawFrame(canvas, item.recipe, item.anim, 0.72, item.opts);
          item.drawnOnce = true;
        }
        return;
      }
      if (!item.paused) {
        const dur = (item.anim.duration_s || 5.0) / (item.speed || 1);
        item.phase = (item.phase + dt / dur) % 1;
      }
      drawFrame(canvas, item.recipe, item.anim, item.phase, item.opts);
      item.drawnOnce = true;
    });
    rafId = active.size > 0 ? requestAnimationFrame(tick) : 0;
  }

  function register(canvas, recipe, anim, opts = {}) {
    if (!canvas) return null;
    const item = {
      recipe, anim, opts,
      phase: opts.startPhase !== undefined ? opts.startPhase : (opts.mini ? 0.64 : 0.0),
      paused: !!opts.paused,
      speed: opts.speed || 1,
      visible: true,
      drawnOnce: false,
    };
    active.set(canvas, item);
    if (io) io.observe(canvas);
    drawFrame(canvas, recipe, anim, reduced ? 0.72 : item.phase, opts);
    item.drawnOnce = true;
    if (!rafId && !reduced) rafId = requestAnimationFrame(tick);
    return item;
  }

  function clearDisconnected() {
    active.forEach((_, cv) => {
      if (!cv.isConnected) { if (io) io.unobserve(cv); active.delete(cv); }
    });
  }

  function setCanvasState(canvas, patch) {
    const it = active.get(canvas);
    if (!it) return;
    Object.assign(it, patch);
    drawFrame(canvas, it.recipe, it.anim, it.phase, it.opts);
  }

  global.CreatorAnimations = {
    drawFrame,
    register,
    clearDisconnected,
    setCanvasState,
    rendererCount: Object.keys(RENDERERS).length,
  };
})(window);
