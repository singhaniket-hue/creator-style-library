/* ============================================================================
   Hero3DWorld — Real-Time 3D Perspective Studio Flight Canvas for ScrollCraft
   ----------------------------------------------------------------------------
   Driven directly by ScrollCraft's --sc-p (0..1) scroll progress + gentle
   pointer yaw/pitch. Flies the camera smoothly along the Z-axis through a
   3D dark-velvet volumetric studio grid, orbiting geometric wireframes, and
   luminous depth dust motes — zero CDN dependency, pauses offscreen, honors
   prefers-reduced-motion.
   ========================================================================== */
(function (global) {
  'use strict';

  function mountHero3D(canvas, actEl) {
    if (!canvas || !actEl) return () => {};
    const ctx = canvas.getContext('2d');
    const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let raf = 0, visible = true, dead = false;
    let mx = 0, my = 0, smx = 0, smy = 0, time = 0;

    // 3D depth points & floating glass frame wireframes in world space
    const motes = Array.from({ length: 85 }, (_, i) => ({
      x: ((i * 197 % 1000) / 1000 - 0.5) * 2600,
      y: ((i * 353 % 1000) / 1000 - 0.5) * 1400,
      z: (i / 85) * 2200 + 120,
      hue: i % 3 === 0 ? '#c59bff' : i % 3 === 1 ? '#58c4dd' : '#ffd700',
      r: (i % 4 === 0) ? 2.4 : 1.3,
    }));

    const frames3D = [
      { x: -580, y: -190, z: 760, w: 260, h: 146, col: '#58c4dd' },
      { x: 600, y: -160, z: 980, w: 260, h: 146, col: '#ffd700' },
      { x: -520, y: 220, z: 1320, w: 260, h: 146, col: '#e63946' },
      { x: 540, y: 210, z: 1580, w: 260, h: 146, col: '#c59bff' },
      { x: 0, y: -260, z: 1880, w: 300, h: 168, col: '#22c55e' },
    ];

    function resize() {
      const dpr = Math.min(global.devicePixelRatio || 1, 1.75);
      const w = canvas.clientWidth || innerWidth;
      const h = canvas.clientHeight || innerHeight;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    resize();

    const onMove = e => {
      mx = (e.clientX / Math.max(1, innerWidth) - 0.5) * 2;
      my = (e.clientY / Math.max(1, innerHeight) - 0.5) * 2;
    };
    const onResize = () => resize();
    if (!reduced) addEventListener('pointermove', onMove, { passive: true });
    addEventListener('resize', onResize, { passive: true });

    const io = ('IntersectionObserver' in global) ? new IntersectionObserver(entries => {
      visible = entries[0]?.isIntersecting ?? true;
    }) : null;
    if (io) io.observe(actEl);

    function project(x, y, z, W, H, camX, camY, camZ) {
      const dz = z - camZ;
      if (dz <= 40) return null;
      const fov = Math.min(W, H) * 0.92;
      const s = fov / dz;
      return { x: W / 2 + (x - camX) * s, y: H / 2 + (y - camY) * s, s, dz };
    }

    function draw() {
      if (dead) return;
      if (!visible) { raf = requestAnimationFrame(draw); return; }
      const W = canvas.clientWidth || innerWidth;
      const H = canvas.clientHeight || innerHeight;
      const p = parseFloat(getComputedStyle(actEl).getPropertyValue('--sc-p')) || 0;

      smx += (mx - smx) * 0.06;
      smy += (my - smy) * 0.06;
      time += 0.008;

      const camZ = p * 980;
      const camX = smx * 110;
      const camY = smy * 65 - p * 40;

      ctx.clearRect(0, 0, W, H);

      // Deep velvet radial atmosphere
      const bg = ctx.createRadialGradient(W * 0.5, H * 0.28, 30, W * 0.5, H * 0.5, Math.max(W, H) * 0.78);
      bg.addColorStop(0, 'rgba(98, 45, 178, 0.26)');
      bg.addColorStop(0.55, 'rgba(18, 11, 31, 0.14)');
      bg.addColorStop(1, 'rgba(12, 8, 19, 0)');
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, W, H);

      // 3D Perspective Floor & Ceiling Architectural Grid
      const drawPlaneGrid = planeY => {
        ctx.strokeStyle = 'rgba(197, 155, 255, 0.11)';
        ctx.lineWidth = 1;
        // Longitudinal lines receding into Z
        for (let gx = -1600; gx <= 1600; gx += 200) {
          const a = project(gx, planeY, camZ + 100, W, H, camX, camY, camZ);
          const b = project(gx, planeY, camZ + 2200, W, H, camX, camY, camZ);
          if (a && b) { ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
        }
        // Transverse depth rungs scrolling past camera
        const zStart = Math.floor((camZ + 120) / 180) * 180;
        for (let gz = zStart; gz < camZ + 2200; gz += 180) {
          const a = project(-1600, planeY, gz, W, H, camX, camY, camZ);
          const b = project(1600, planeY, gz, W, H, camX, camY, camZ);
          if (a && b) {
            const fade = Math.max(0, 1 - (gz - camZ) / 2200);
            ctx.strokeStyle = `rgba(197, 155, 255, ${(0.16 * fade).toFixed(3)})`;
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          }
        }
      };
      drawPlaneGrid(420);
      drawPlaneGrid(-460);

      // Floating 3D Cinema Frame Wireframes flying toward camera on scroll
      frames3D.forEach((f, idx) => {
        const zWrapped = ((f.z - camZ * 0.85) % 1900 + 1900) % 1900 + 160;
        const bobY = Math.sin(time * 1.4 + idx * 1.3) * 18;
        const tl = project(f.x - f.w / 2, f.y + bobY - f.h / 2, zWrapped + camZ, W, H, camX, camY, camZ);
        const br = project(f.x + f.w / 2, f.y + bobY + f.h / 2, zWrapped + camZ, W, H, camX, camY, camZ);
        if (!tl || !br) return;
        const alpha = Math.min(0.45, Math.max(0, (1 - zWrapped / 1950) * 0.65));
        ctx.strokeStyle = f.col;
        ctx.globalAlpha = alpha;
        ctx.lineWidth = 1.6;
        ctx.strokeRect(tl.x, tl.y, br.x - tl.x, br.y - tl.y);
        // Corner ticks
        ctx.fillStyle = f.col;
        ctx.fillRect(tl.x, tl.y, Math.max(4, (br.x - tl.x) * 0.14), 3);
        ctx.globalAlpha = 1;
      });

      // Volumetric depth dust motes
      motes.forEach(m => {
        const zLoop = ((m.z - camZ) % 2200 + 2200) % 2200 + 80;
        const pt = project(m.x, m.y, zLoop + camZ, W, H, camX, camY, camZ);
        if (!pt) return;
        const alpha = Math.min(0.75, Math.max(0, (1 - zLoop / 2200) * 0.9));
        ctx.fillStyle = m.hue;
        ctx.globalAlpha = alpha;
        ctx.beginPath();
        ctx.arc(pt.x, pt.y, Math.max(0.8, m.r * pt.s * 1.2), 0, Math.PI * 2);
        ctx.fill();
      });
      ctx.globalAlpha = 1;

      if (!reduced) raf = requestAnimationFrame(draw);
    }

    draw();

    return () => {
      dead = true;
      cancelAnimationFrame(raf);
      removeEventListener('pointermove', onMove);
      removeEventListener('resize', onResize);
      if (io) io.disconnect();
    };
  }

  global.mountHero3D = mountHero3D;
})(window);
