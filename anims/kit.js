// Motion-graphics kit for every animation (2026-12-17, Prashant: "no boring cartoon pictures").
// Look: cinematic dark scene, soft light and depth, one glowing warm-orange key part, a camera that
// is always moving (slow dolly + eased push-ins), drifting dust, kinetic labels that pop in.
// Use from a page:  <script src="kit.js"></script>  then  K.frame(t, dur, cam, () => { ...draw... })
// Safe zones (1080x1920): keep the top fifth (0-384) and the caption band (1344-1632) free of key art.
(function () {
  const c = document.getElementById('c'), x = c.getContext('2d'), W = 1080, H = 1920;
  const C = {
    bg0: '#070b16', bg1: '#111a33', bg2: '#1b2a52',
    ink: '#eef2fb', dim: '#8d9bbb', line: '#3a4a75',
    key: '#ff9b2f', key2: '#ffcf5a', cool: '#5fd3ff', good: '#43e39a', bad: '#ff5470',
    steel0: '#2a3555', steel1: '#5a6c96', steel2: '#c4d0ea',
  };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const prog = (t, a, b) => clamp((t - a) / (b - a));
  const lerp = (a, b, k) => a + (b - a) * k;
  const ease = t => { t = clamp(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
  const out = t => 1 - Math.pow(1 - clamp(t), 3);
  const back = t => { t = clamp(t); const s = 1.9; return 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2); };
  // seeded random so every frame of a scene draws the same dust/stars
  const rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647);

  function background(t, tint) {
    const g = x.createRadialGradient(W / 2, H * 0.45, 80, W / 2, H * 0.45, H * 0.85);
    g.addColorStop(0, tint || C.bg2); g.addColorStop(0.55, C.bg1); g.addColorStop(1, C.bg0);
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    // slow drifting light beam
    x.save(); x.globalCompositeOperation = 'lighter';
    const bx = W * (0.3 + 0.15 * Math.sin(t * 0.35));
    const b = x.createRadialGradient(bx, H * 0.3, 0, bx, H * 0.3, 700);
    b.addColorStop(0, 'rgba(120,150,255,0.10)'); b.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = b; x.fillRect(0, 0, W, H); x.restore();
    // dust
    const r = rnd(7);
    x.save(); x.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 70; i++) {
      const px = (r() * W + t * (8 + r() * 22)) % W, py = (r() * H - t * (6 + r() * 14) + H) % H;
      const a = 0.05 + 0.18 * r() * (0.6 + 0.4 * Math.sin(t * 1.7 + i));
      x.fillStyle = `rgba(190,210,255,${a})`; x.beginPath(); x.arc(px, py, 1 + r() * 2.6, 0, 7); x.fill();
    }
    x.restore();
  }
  function vignette() {
    const v = x.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.75);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.55)');
    x.fillStyle = v; x.fillRect(0, 0, W, H);
  }
  // cam: [{t, x, y, z}] keyframes in seconds (x,y = point looked at; z = zoom). Eased between keys,
  // plus a tiny constant drift so the frame never sits still.
  function camAt(t, cam) {
    if (!cam || !cam.length) cam = [{ t: 0, x: W / 2, y: H / 2, z: 1 }];
    let a = cam[0], b = cam[cam.length - 1];
    for (let i = 0; i < cam.length - 1; i++) if (t >= cam[i].t && t <= cam[i + 1].t) { a = cam[i]; b = cam[i + 1]; break; }
    if (t < cam[0].t) b = a; if (t > b.t) a = b;
    const k = a === b ? 0 : ease((t - a.t) / (b.t - a.t));
    return { x: lerp(a.x, b.x, k) + Math.sin(t * 0.6) * 6, y: lerp(a.y, b.y, k) + Math.cos(t * 0.5) * 5, z: lerp(a.z, b.z, k) * (1 + 0.006 * t) };
  }
  // Draw one frame: background, then `scene` under the camera, then `hud` (labels in screen space).
  function frame(t, cam, scene, hud, tint) {
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H);
    background(t, tint);
    const k = camAt(t, cam);
    x.save(); x.translate(W / 2, H * 0.5); x.scale(k.z, k.z); x.translate(-k.x, -k.y);
    scene && scene(); x.restore();
    vignette();
    hud && hud();
  }
  function glow(col, blur, fn) { x.save(); x.shadowColor = col; x.shadowBlur = blur; fn(); x.restore(); }
  function shadow(fn, blur = 40, dy = 24) { x.save(); x.shadowColor = 'rgba(0,0,0,0.55)'; x.shadowBlur = blur; x.shadowOffsetY = dy; fn(); x.restore(); }
  function pulseRing(px, py, r, t, col) {
    for (let i = 0; i < 2; i++) {
      const k = ((t * 0.9 + i * 0.5) % 1);
      x.strokeStyle = col || C.key; x.globalAlpha = (1 - k) * 0.8; x.lineWidth = 6;
      x.beginPath(); x.arc(px, py, r * (0.8 + k * 0.7), 0, 7); x.stroke();
    }
    x.globalAlpha = 1;
  }
  // kinetic label: pops in with overshoot at time `at`, optional pill behind it
  function label(str, px, py, size, col, t, at, pill) {
    const s = back(prog(t, at, at + 0.35)); if (s <= 0) return;
    x.save(); x.translate(px, py); x.scale(s, s);
    x.font = `${size}px Anton, Impact, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
    if (pill) {
      const w = x.measureText(str).width + size * 0.9, h = size * 1.45;
      x.fillStyle = pill; x.beginPath(); x.roundRect(-w / 2, -h / 2, w, h, h / 2); x.fill();
    }
    x.lineWidth = size * 0.12; x.lineJoin = 'round'; x.strokeStyle = 'rgba(0,0,0,0.6)';
    if (!pill) x.strokeText(str, 0, 0);
    x.fillStyle = col || C.ink; x.fillText(str, 0, 0); x.restore();
  }
  // big moving number, e.g. counter(…, value, '%')
  function counter(caption, value, suffix, px, py, t, at, col) {
    label(caption, px, py - 80, 46, C.dim, t, at);
    label(`${value}${suffix || ''}`, px, py + 20, 130, col || C.key, t, at);
  }
  // an arrow that draws itself from (ax,ay) to (bx,by) between t0..t1
  function drawArrow(ax, ay, bx, by, t, t0, t1, col, w = 12) {
    const k = out(prog(t, t0, t1)); if (k <= 0) return;
    const ex = lerp(ax, bx, k), ey = lerp(ay, by, k), ang = Math.atan2(by - ay, bx - ax);
    glow(col || C.key, 20, () => {
      x.strokeStyle = col || C.key; x.lineWidth = w; x.lineCap = 'round';
      x.beginPath(); x.moveTo(ax, ay); x.lineTo(ex, ey); x.stroke();
      x.fillStyle = col || C.key; x.beginPath();
      x.moveTo(ex + Math.cos(ang) * w * 2.4, ey + Math.sin(ang) * w * 2.4);
      x.lineTo(ex + Math.cos(ang + 2.4) * w * 2.6, ey + Math.sin(ang + 2.4) * w * 2.6);
      x.lineTo(ex + Math.cos(ang - 2.4) * w * 2.6, ey + Math.sin(ang - 2.4) * w * 2.6); x.closePath(); x.fill();
    });
  }
  // a shaded car seen from above (nose up when rot=0). body = main colour, glowOn = key glow
  function carTop(px, py, s, body, rot, glowOn) {
    x.save(); x.translate(px, py); x.rotate(rot || 0); x.scale(s, s);
    shadow(() => { x.fillStyle = '#000'; x.beginPath(); x.roundRect(-62, -118, 124, 236, 40); x.fill(); }, 30, 18);
    const g = x.createLinearGradient(-62, 0, 62, 0);
    g.addColorStop(0, shade(body, -0.35)); g.addColorStop(0.5, body); g.addColorStop(1, shade(body, -0.35));
    const paint = () => { x.fillStyle = g; x.beginPath(); x.roundRect(-62, -118, 124, 236, 40); x.fill(); };
    glowOn ? glow(C.key, 50, paint) : paint();
    x.fillStyle = 'rgba(10,16,32,0.85)';                     // windscreen + rear window
    x.beginPath(); x.roundRect(-48, -62, 96, 44, 14); x.fill();
    x.beginPath(); x.roundRect(-46, 52, 92, 34, 12); x.fill();
    x.fillStyle = 'rgba(255,255,255,0.22)'; x.beginPath(); x.roundRect(-40, -14, 80, 56, 12); x.fill(); // roof sheen
    x.fillStyle = '#fff6c8'; x.beginPath(); x.roundRect(-52, -120, 26, 10, 4); x.roundRect(26, -120, 26, 10, 4); x.fill(); // lights
    x.fillStyle = '#ff4a5a'; x.beginPath(); x.roundRect(-52, 110, 24, 8, 3); x.roundRect(28, 110, 24, 8, 3); x.fill();
    x.restore();
  }
  function shade(hex, k) {
    const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    const f = v => Math.round(clamp(k < 0 ? v * (1 + k) : v + (255 - v) * k, 0, 255));
    return `rgb(${f(r)},${f(g)},${f(b)})`;
  }
  window.K = { x, W, H, C, clamp, prog, lerp, ease, out, back, rnd, frame, glow, shadow, pulseRing, label, counter, drawArrow, carTop, shade, camAt };
})();
