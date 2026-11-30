/* Physics Atlas — ten canvas simulations */
(function () {
  'use strict';
  var C = {
    ink: '#161d24', accent: '#2f5d8a', copper: '#b4552d', muted: '#7a838b',
    line: '#d9d2c2', paper: '#fbf9f2', good: '#2f7d5a', violet: '#6b4c9a'
  };
  var reg = {}, order = [], running = false, last = 0;

  function $(id) { return document.getElementById(id); }
  function clamp(x, a, b) { return x < a ? a : (x > b ? b : x); }
  function fmt(x, n) { return (Math.round(x * Math.pow(10, n)) / Math.pow(10, n)).toFixed(n); }
  function inView(el) {
    var r = el.getBoundingClientRect();
    return r.bottom > 0 && r.top < (window.innerHeight || 800) && r.right > 0 && r.left < (window.innerWidth || 1200);
  }
  function bg(ctx, W, H) {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = C.paper; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(22,29,36,.055)'; ctx.lineWidth = 1;
    for (var x = 0; x < W; x += 30) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (var y = 0; y < H; y += 30) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  }
  var TEXT_SCALE = 1.45;
  function text(ctx, s, x, y, size, color, align) {
    ctx.fillStyle = color || C.muted;
    ctx.font = Math.round((size || 11) * TEXT_SCALE) + 'px "SF Mono", ui-monospace, Menlo, monospace';
    ctx.textAlign = align || 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(s, x, y);
  }
  function line(ctx, x1, y1, x2, y2, color, w) {
    ctx.strokeStyle = color || C.line; ctx.lineWidth = w || 1;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  }
  function arrow(ctx, x1, y1, x2, y2, color, w) {
    line(ctx, x1, y1, x2, y2, color, w || 1.4);
    var a = Math.atan2(y2 - y1, x2 - x1), s = 7;
    ctx.fillStyle = color; ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - s * Math.cos(a - 0.42), y2 - s * Math.sin(a - 0.42));
    ctx.lineTo(x2 - s * Math.cos(a + 0.42), y2 - s * Math.sin(a + 0.42));
    ctx.closePath(); ctx.fill();
  }
  function dot(ctx, x, y, r, color) {
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill();
  }

  var uid = 0;
  /* slider: returns {get, set, reset, input} */
  function slider(host, label, min, max, step, value, unit, oninput) {
    var wrap = document.createElement('div'); wrap.className = 'ctrl';
    var lab = document.createElement('label');
    var s1 = document.createElement('span'); s1.textContent = label;
    var b = document.createElement('b');
    var inp = document.createElement('input');
    inp.type = 'range'; inp.min = min; inp.max = max; inp.step = step; inp.value = value;
    inp.id = 'sl-' + (++uid); lab.setAttribute('for', inp.id);
    inp.setAttribute('aria-label', label);
    lab.appendChild(s1); lab.appendChild(b); wrap.appendChild(lab); wrap.appendChild(inp); host.appendChild(wrap);
    function show() {
      b.textContent = fmt(parseFloat(inp.value), step < 0.01 ? 2 : (step < 0.1 ? 2 : (step < 1 ? 1 : 0))) + (unit ? ' ' + unit : '');
      inp.setAttribute('aria-valuetext', b.textContent);
    }
    show();
    inp.addEventListener('input', function () { show(); if (oninput) oninput(parseFloat(inp.value)); });
    return {
      get: function () { return parseFloat(inp.value); },
      set: function (v) { inp.value = v; show(); },
      reset: function () { inp.value = value; show(); },
      input: inp, label: b
    };
  }

  /* toggle: two-state button */
  function toggle(host, label, values, initial, onchange) {
    var wrap = document.createElement('div'); wrap.className = 'ctrl';
    var lab = document.createElement('label');
    var s1 = document.createElement('span'); s1.textContent = label;
    var b = document.createElement('b'); b.textContent = values[initial];
    var first = initial;
    lab.appendChild(s1); lab.appendChild(b); wrap.appendChild(lab); host.appendChild(wrap);
    var btn = document.createElement('button'); btn.className = 'sbtn'; btn.textContent = '切换';
    btn.id = 'tg-' + (++uid); btn.style.width = '100%';
    btn.setAttribute('aria-label', label + '：' + values[initial]);
    lab.setAttribute('for', btn.id);
    btn.addEventListener('click', function () {
      initial = (initial + 1) % values.length; b.textContent = values[initial];
      btn.setAttribute('aria-label', label + '：' + values[initial]);
      btn.setAttribute('aria-pressed', initial ? 'true' : 'false');
      onchange(initial);
    });
    wrap.appendChild(btn); host.appendChild(wrap);
    return {
      get: function () { return initial; },
      set: function (i) {
        initial = i; b.textContent = values[i];
        btn.setAttribute('aria-label', label + '：' + values[i]);
        btn.setAttribute('aria-pressed', i ? 'true' : 'false');
      },
      reset: function () { initial = first; b.textContent = values[first]; btn.setAttribute('aria-pressed', first ? 'true' : 'false'); }
    };
  }

  function readout(host, html) { host.innerHTML = html; }
  function out(host, rows) {
    var s = '';
    for (var i = 0; i < rows.length; i++) s += rows[i][0] + ' <b>' + rows[i][1] + '</b><br>';
    host.innerHTML = s;
  }

  function register(id, def) {
    def.paused = false;
    def.autoPaused = false;
    def.id = id;
    reg[id] = def; order.push(id);
  }

  /* ------------------------------------------------------------------ */
  /* 1. Pendulum                                                         */
  /* ------------------------------------------------------------------ */
  function simPendulum(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var st = { th: 0.65, w: 0, t: 0, trail: [], maxTh: 0, maxTimer: 0 };
    var P = { L: 1.0, g: 9.8, damp: 0.06, amp: 0.0, ratio: 1.0 };
    var T0 = 2 * Math.PI / Math.sqrt(P.g / P.L);
    var slL = slider(ctrl, '摆长 L', 0.3, 2.0, 0.05, P.L, 'm', function (v) { P.L = v; T0 = 2 * Math.PI / Math.sqrt(P.g / P.L); resetState(); });
    var slG = slider(ctrl, '重力 g', 1.6, 25, 0.2, P.g, 'm/s²', function (v) { P.g = v; T0 = 2 * Math.PI / Math.sqrt(P.g / P.L); resetState(); });
    var slD = slider(ctrl, '阻尼', 0, 0.6, 0.01, P.damp, '', function (v) { P.damp = v; resetState(); });
    var slA = slider(ctrl, '驱动力', 0, 3.0, 0.05, P.amp, 'rad/s²', function (v) { P.amp = v; resetState(); });
    var slR = slider(ctrl, '驱动频率 / 固有频率', 0.2, 2.2, 0.02, P.ratio, '', function (v) { P.ratio = v; resetState(); });

    function resetState() { st.th = 0.65; st.w = 0; st.t = 0; st.trail = []; st.maxTh = 0; st.maxTimer = 0; }
    function reset() {
      P.L = 1.0; P.g = 9.8; P.damp = 0.06; P.amp = 0; P.ratio = 1.0;
      slL.reset(); slG.reset(); slD.reset(); slA.reset(); slR.reset();
      T0 = 2 * Math.PI / Math.sqrt(P.g / P.L);
      resetState();
    }

    function tick(dt) {
      var w0 = Math.sqrt(P.g / P.L), wd = P.ratio * w0;
      var n = 4, h = Math.min(dt, 0.04) / n;
      for (var i = 0; i < n; i++) {
        var acc = -(P.g / P.L) * Math.sin(st.th) - P.damp * st.w + P.amp * Math.cos(wd * st.t);
        st.w += h * acc; st.th += h * st.w; st.t += h;
      }
      var Lpx = 60 + (P.L / 2.0) * 230;
      var px = W * 0.42 + Lpx * Math.sin(st.th), py = 78 + Lpx * Math.cos(st.th);
      st.trail.push([px, py]); if (st.trail.length > 260) st.trail.shift();
      st.maxTimer += dt;
      if (Math.abs(st.th) > st.maxTh) st.maxTh = Math.abs(st.th);
      if (st.maxTimer > 2.2) { st.maxTh = Math.abs(st.th); st.maxTimer = 0; }
      bg(ctx, W, H);
      /* pivot */
      ctx.fillStyle = C.ink; ctx.fillRect(W * 0.42 - 34, 68, 68, 7);
      dot(ctx, W * 0.42, 78, 5, C.ink);
      /* arc */
      ctx.strokeStyle = 'rgba(47,93,138,.18)'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.arc(W * 0.42, 78, Lpx, Math.PI / 2 - 0.75, Math.PI / 2 + 0.75); ctx.stroke();
      /* trail */
      for (var j = 0; j < st.trail.length; j++) {
        var a = j / st.trail.length;
        ctx.strokeStyle = 'rgba(180,85,45,' + (a * 0.55).toFixed(3) + ')';
        ctx.lineWidth = 1.6; ctx.beginPath();
        if (j) { ctx.moveTo(st.trail[j - 1][0], st.trail[j - 1][1]); ctx.lineTo(st.trail[j][0], st.trail[j][1]); }
        ctx.stroke();
      }
      line(ctx, W * 0.42, 78, px, py, C.ink, 2.2);
      dot(ctx, px, py, 14, C.accent);
      dot(ctx, px - 4, py - 4, 4, 'rgba(255,255,255,.55)');
      /* drive indicator */
      if (P.amp > 0.01) {
        var dx = W * 0.42 + 80 * Math.cos(wd * st.t);
        arrow(ctx, W * 0.42 + 40, 110, W * 0.42 + 40 + 26 * Math.cos(wd * st.t), 110, C.copper, 2);
        text(ctx, '驱动', W * 0.42 + 74, 104, 10, C.copper);
      }
      /* theta history */
      var gx = 40, gy = 330, gw = 250, gh = 56;
      ctx.strokeStyle = 'rgba(22,29,36,.12)'; ctx.strokeRect(gx, gy, gw, gh);
      ctx.beginPath();
      for (var k = 0; k < 220; k++) {
        var tt = st.t - (220 - k) * 0.016;
        var thh = 0.65 * Math.cos(Math.sqrt(P.g / P.L) * tt) * Math.exp(-P.damp * tt);
        var yy = gy + gh / 2 - thh * 28;
        if (k === 0) ctx.moveTo(gx + k, yy); else ctx.lineTo(gx + k, yy);
      }
      ctx.strokeStyle = 'rgba(47,93,138,.5)'; ctx.lineWidth = 1.2; ctx.stroke();
      text(ctx, 'θ(t)', gx + 4, gy - 8, 10);
      /* period info */
      text(ctx, 'T₀ = ' + fmt(T0, 2) + ' s', W - 24, 96, 12, C.accent, 'right');
      text(ctx, '大角时周期变长', W - 24, 116, 10, C.muted, 'right');
      out(outEl, [
        ['小角周期 T₀', fmt(T0, 2) + ' s'],
        ['驱动 / 固有', fmt(P.ratio, 2)],
        ['当前最大摆角', fmt(st.maxTh * 180 / Math.PI, 1) + '°'],
        ['机械能', fmt(0.5 * P.L * st.w * st.w + P.g * P.L * (1 - Math.cos(st.th)), 2) + ' J/kg']
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 2. Double slit                                                      */
  /* ------------------------------------------------------------------ */
  function simWave(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var P = { lam: 550, d: 0.8, L: 1.2 }, t = 0;
    var slLam = slider(ctrl, '波长 λ', 400, 700, 5, P.lam, 'nm', function (v) { P.lam = v; });
    var slD = slider(ctrl, '缝距 d', 0.15, 2.0, 0.05, P.d, 'mm', function (v) { P.d = v; });
    var slL = slider(ctrl, '屏距 L', 0.4, 2.0, 0.05, P.L, 'm', function (v) { P.L = v; });
    function colorFor(lam) {
      if (lam < 450) return '#7a5bd6';
      if (lam < 500) return '#3f6fd8';
      if (lam < 560) return '#3f9a6a';
      if (lam < 610) return '#c9a227';
      return '#c05038';
    }
    function tick(dt) {
      t += dt; bg(ctx, W, H);
      var col = colorFor(P.lam), lamM = P.lam * 1e-9, dM = P.d * 1e-3;
      var sx = 190, sy = H / 2, sep = (P.d / 2.0) * 130, scr = 610;
      /* barrier */
      ctx.fillStyle = '#d9d2c2'; ctx.fillRect(sx - 5, 40, 10, H - 80);
      ctx.fillStyle = C.paper; ctx.fillRect(sx - 6, sy - sep / 2 - 7, 12, 14); ctx.fillRect(sx - 6, sy + sep / 2 - 7, 12, 14);
      text(ctx, '双缝', sx, 28, 11, C.muted, 'center');
      /* wavefronts */
      var k = 2 * Math.PI / (lamM * 1e9 / 2.2); /* visual wavelength ~ λ scaled */
      for (var s = -1; s <= 1; s += 2) {
        var cy = sy + s * sep / 2;
        for (var r = 12; r < 560; r += 16) {
          var phase = Math.sin(k * r - t * 5.5);
          ctx.strokeStyle = col; ctx.globalAlpha = 0.10 + 0.16 * (0.5 + 0.5 * phase);
          ctx.lineWidth = 1.4; ctx.beginPath(); ctx.arc(sx, cy, r, -Math.PI / 2, Math.PI / 2); ctx.stroke();
        }
      }
      ctx.globalAlpha = 1;
      dot(ctx, sx, sy - sep / 2, 4, C.ink); dot(ctx, sx, sy + sep / 2, 4, C.ink);
      /* screen */
      var screenY0 = 60, screenY1 = H - 60, physH = 0.024; /* 24 mm tall screen */
      for (var y = screenY0; y < screenY1; y++) {
        var ym = (y - (screenY0 + screenY1) / 2) / (screenY1 - screenY0) * physH;
        var delta = dM * ym / P.L;
        var I = Math.cos(Math.PI * delta / lamM); I *= I;
        ctx.fillStyle = col; ctx.globalAlpha = 0.10 + 0.9 * I;
        ctx.fillRect(scr, y, 26, 1.4);
      }
      ctx.globalAlpha = 1;
      line(ctx, scr - 4, 50, scr - 4, H - 50, C.ink, 1.2);
      text(ctx, '屏', scr + 13, 36, 11, C.muted, 'center');
      /* fringe spacing in mm on screen */
      var dyM = lamM * P.L / dM;
      var dyPx = dyM / physH * (screenY1 - screenY0);
      text(ctx, '条纹间距 ' + fmt(dyM * 1e3, 2) + ' mm', W - 24, 96, 12, C.accent, 'right');
      text(ctx, 'Δy = λL/d', W - 24, 116, 10, C.muted, 'right');
      out(outEl, [
        ['波长', P.lam + ' nm'],
        ['缝距 d', fmt(P.d, 2) + ' mm'],
        ['条纹间距', fmt(dyM * 1e3, 2) + ' mm'],
        ['屏上条纹数（±1 cm）', fmt(20 / (dyM * 1e3), 1)]
      ]);
    }
    function resetState() { t = 0; }
    function reset() {
      P.lam = 550; P.d = 0.8; P.L = 1.2;
      slLam.reset(); slD.reset(); slL.reset();
      resetState();
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 3. Kepler orbit                                                     */
  /* ------------------------------------------------------------------ */
  function simOrbit(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var GM = 1.0, P = { r0: 1.2, vf: 1.0 };
    var st = {};
    function resetState() {
      st.x = P.r0; st.y = 0; st.vx = 0; st.vy = P.vf * Math.sqrt(GM / P.r0);
      st.trail = []; st.t = 0; st.escaped = false;
    }
    function reset() {
      P.r0 = 1.2; P.vf = 1.0;
      slR.reset(); slV.reset();
      resetState();
    }
    var slR = slider(ctrl, '初始半径 r₀', 0.7, 2.6, 0.05, P.r0, '', function (v) { P.r0 = v; resetState(); });
    var slV = slider(ctrl, '横向速度 / 圆轨道速度', 0.55, 1.65, 0.01, P.vf, '', function (v) { P.vf = v; resetState(); });
    resetState();
    function tick(dt) {
      if (st.escaped) {
        bg(ctx, W, H);
        dot(ctx, W / 2, H / 2, 8, '#c9a227');
        text(ctx, '已逃逸 · 点击「重置」回到轨道', W / 2, H / 2 - 42, 13, C.copper, 'center');
        out(outEl, [['轨道类型', '双曲线（已逃逸）'], ['提示', '速度超过逃逸速度，粒子不再回来']]);
        return;
      }
      var n = 6, h = Math.min(dt, 0.035) / n;
      for (var i = 0; i < n; i++) {
        var r2 = st.x * st.x + st.y * st.y, r = Math.sqrt(r2);
        var a = -GM / (r2 * r);
        st.vx += h * a * st.x; st.vy += h * a * st.y;
        st.x += h * st.vx; st.y += h * st.vy;
      }
      st.t += dt;
      var rNow = Math.hypot(st.x, st.y);
      if (rNow > 4.2) { st.escaped = true; return; }
      var sc = 92;
      var px = W / 2 + st.x * sc, py = H / 2 - st.y * sc;
      st.trail.push([px, py]); if (st.trail.length > 1500) st.trail.shift();
      var r = Math.hypot(st.x, st.y), v2 = st.vx * st.vx + st.vy * st.vy;
      var eps = v2 / 2 - GM / r, hh = st.x * st.vy - st.y * st.vx;
      var e = Math.sqrt(Math.max(0, 1 + 2 * eps * hh * hh / (GM * GM)));
      bg(ctx, W, H);
      /* star */
      var grad = ctx.createRadialGradient(W / 2, H / 2, 2, W / 2, H / 2, 26);
      grad.addColorStop(0, '#f3c46a'); grad.addColorStop(1, 'rgba(243,196,106,0)');
      ctx.fillStyle = grad; ctx.beginPath(); ctx.arc(W / 2, H / 2, 26, 0, 6.2832); ctx.fill();
      dot(ctx, W / 2, H / 2, 8, '#c9a227');
      /* trail */
      ctx.strokeStyle = 'rgba(47,93,138,.62)'; ctx.lineWidth = 1.6; ctx.beginPath();
      for (var j = 0; j < st.trail.length; j++) {
        if (j) ctx.lineTo(st.trail[j][0], st.trail[j][1]); else ctx.moveTo(st.trail[j][0], st.trail[j][1]);
      }
      ctx.stroke();
      /* predicted circle */
      ctx.strokeStyle = 'rgba(22,29,36,.14)'; ctx.setLineDash([4, 5]);
      ctx.beginPath(); ctx.arc(W / 2, H / 2, P.r0 * sc, 0, 6.2832); ctx.stroke(); ctx.setLineDash([]);
      dot(ctx, px, py, 7, C.copper);
      text(ctx, 'v = ' + fmt(Math.sqrt(v2), 3), W - 24, 96, 11, C.accent, 'right');
      text(ctx, 'ε = ' + fmt(eps, 3), W - 24, 114, 11, C.accent, 'right');
      text(ctx, 'e = ' + fmt(e, 3), W - 24, 132, 11, C.accent, 'right');
      var type = eps < -0.002 ? (e < 0.02 ? '圆轨道' : '椭圆轨道') : (eps > 0.002 ? '双曲线（逃逸）' : '抛物线（临界）');
      text(ctx, type, W - 24, 152, 12, C.copper, 'right');
      out(outEl, [
        ['当前半径 r', fmt(r, 3)],
        ['比能量 ε', fmt(eps, 3)],
        ['偏心率 e', fmt(e, 3)],
        ['轨道类型', type]
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 4. Electric field                                                   */
  /* ------------------------------------------------------------------ */
  function simEfield(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var charges = [{ x: W * 0.34, y: H * 0.5, q: 1 }, { x: W * 0.66, y: H * 0.5, q: -1 }];
    var drag = -1, dirty = true;
    var sl1 = slider(ctrl, '电荷 q₁', -2, 2, 0.25, 1, '', function (v) { charges[0].q = v; dirty = true; });
    var sl2 = slider(ctrl, '电荷 q₂', -2, 2, 0.25, -1, '', function (v) { charges[1].q = v; dirty = true; });
    var tog = toggle(ctrl, '布局', ['一正一负', '两个正电荷'], 0, function (i) {
      charges[1].q = i ? 1 : -1; sl2.set(charges[1].q); dirty = true;
    });
    cv.style.touchAction = 'none';
    cv.addEventListener('pointerdown', function (e) {
      var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) * W / r.width, y = (e.clientY - r.top) * H / r.height;
      for (var i = 0; i < charges.length; i++) if (Math.hypot(x - charges[i].x, y - charges[i].y) < 24) { drag = i; break; }
      if (drag >= 0) cv.setPointerCapture(e.pointerId);
    });
    window.addEventListener('pointermove', function (e) {
      if (drag < 0) return;
      var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) * W / r.width, y = (e.clientY - r.top) * H / r.height;
      charges[drag].x = clamp(x, 30, W - 30); charges[drag].y = clamp(y, 30, H - 30); dirty = true;
    });
    window.addEventListener('pointerup', function () { drag = -1; });
    window.addEventListener('pointercancel', function () { drag = -1; });
    function field(x, y) {
      var ex = 0, ey = 0;
      for (var i = 0; i < charges.length; i++) {
        var dx = x - charges[i].x, dy = y - charges[i].y, r2 = dx * dx + dy * dy + 36;
        var q = charges[i].q * 9000 / (r2 * Math.sqrt(r2));
        ex += q * dx; ey += q * dy;
      }
      return [ex, ey];
    }
    function potential(x, y) {
      var p = 0;
      for (var i = 0; i < charges.length; i++) {
        var dx = x - charges[i].x, dy = y - charges[i].y;
        p += charges[i].q * 260 / Math.sqrt(dx * dx + dy * dy + 36);
      }
      return p;
    }
    function draw() {
      bg(ctx, W, H);
      /* potential heatmap */
      var step = 8;
      for (var y = 0; y < H; y += step) for (var x = 0; x < W; x += step) {
        var p = potential(x + step / 2, y + step / 2), a = clamp(Math.abs(p) / 60, 0, 0.30);
        ctx.fillStyle = p > 0 ? 'rgba(180,85,45,' + a + ')' : 'rgba(47,93,138,' + a + ')';
        ctx.fillRect(x, y, step, step);
      }
      /* field lines */
      ctx.lineWidth = 1.2;
      for (var i = 0; i < charges.length; i++) {
        var c = charges[i]; if (Math.abs(c.q) < 0.1) continue;
        var nseed = 14;
        for (var s = 0; s < nseed; s++) {
          var ang = s / nseed * 6.2832;
          var x = c.x + 9 * Math.cos(ang), y = c.y + 9 * Math.sin(ang);
          ctx.strokeStyle = c.q > 0 ? 'rgba(180,85,45,.62)' : 'rgba(47,93,138,.62)';
          ctx.beginPath(); ctx.moveTo(x, y);
          for (var k = 0; k < 260; k++) {
            var f = field(x, y), mag = Math.hypot(f[0], f[1]); if (mag < 1e-9) break;
            var dir = c.q > 0 ? 1 : -1;
            x += dir * 2.4 * f[0] / mag; y += dir * 2.4 * f[1] / mag;
            if (x < 4 || x > W - 4 || y < 4 || y > H - 4) break;
            ctx.lineTo(x, y);
            var stop = false;
            for (var j = 0; j < charges.length; j++) if (j !== i && Math.hypot(x - charges[j].x, y - charges[j].y) < 9) stop = true;
            if (stop) break;
          }
          ctx.stroke();
        }
      }
      /* charges */
      for (var i2 = 0; i2 < charges.length; i2++) {
        var cc = charges[i2], rr = 10 + Math.abs(cc.q) * 5;
        dot(ctx, cc.x, cc.y, rr, cc.q >= 0 ? C.copper : C.accent);
        text(ctx, (cc.q >= 0 ? '+' : '−'), cc.x, cc.y + 1, 18, '#fff', 'center');
        text(ctx, (cc.q >= 0 ? '+' : '') + fmt(cc.q, 2), cc.x, cc.y + rr + 13, 10, C.muted, 'center');
      }
      /* midpoint readout marker */
      var mx = (charges[0].x + charges[1].x) / 2, my = (charges[0].y + charges[1].y) / 2;
      var f = field(mx, my), p = potential(mx, my);
      text(ctx, '中点 E = (' + fmt(f[0], 1) + ', ' + fmt(f[1], 1) + ')', 24, H - 30, 11, C.accent);
      text(ctx, '中点 φ = ' + fmt(p, 1), 24, H - 14, 11, C.accent);
      text(ctx, '拖动电荷可移动', W - 24, H - 20, 10, C.muted, 'right');
      out(outEl, [
        ['中点场强', fmt(Math.hypot(f[0], f[1]), 1)],
        ['中点电势', fmt(p, 1)],
        ['同号电荷零场点', zeroPoint()],
        ['提示', '等势面与场线垂直']
      ]);
    }
    function zeroPoint() {
      if (charges[0].q * charges[1].q <= 0) return '无（异号）';
      var x1 = charges[0].x, x2 = charges[1].x, best = null, bd = 1e9;
      for (var x = Math.min(x1, x2); x <= Math.max(x1, x2); x += 1) {
        var f = field(x, (charges[0].y + charges[1].y) / 2), m = Math.hypot(f[0], f[1]);
        if (m < bd) { bd = m; best = x; }
      }
      return best === null ? '—' : ('x ≈ ' + Math.round(best) + ' px');
    }
    function tick() { if (dirty) { draw(); dirty = false; } }
    return { tick: tick, reset: function () { charges[0] = { x: W * 0.34, y: H * 0.5, q: 1 }; charges[1] = { x: W * 0.66, y: H * 0.5, q: -1 }; sl1.reset(); sl2.reset(); tog.reset(); dirty = true; } };
  }

  /* ------------------------------------------------------------------ */
  /* 5. Gas kinetic theory                                               */
  /* ------------------------------------------------------------------ */
  function simGas(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var N = 140, box = { x: 24, y: 24, w: 430, h: 372 }, T = 300, parts = [], hist = [], frame = 0, collisions = 0;
    var maxV = 4 * Math.sqrt(T);
    var slT = slider(ctrl, '温度 T', 50, 1200, 10, T, 'K', function (v) {
      var s = Math.sqrt(v / T); T = v; maxV = 4 * Math.sqrt(T);
      for (var i = 0; i < parts.length; i++) { parts[i].vx *= s; parts[i].vy *= s; }
      hist = [];
    });
    function gauss() { var u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.2832 * v); }
    function reset() {
      T = 300; maxV = 4 * Math.sqrt(T); slT.reset();
      parts = [];
      for (var i = 0; i < N; i++) parts.push({ x: box.x + Math.random() * box.w, y: box.y + Math.random() * box.h, vx: gauss() * Math.sqrt(T), vy: gauss() * Math.sqrt(T) });
      hist = []; frame = 0; collisions = 0;
    }
    reset();
    function tick(dt) {
      var h = Math.min(dt, 0.04);
      for (var i = 0; i < N; i++) {
        var p = parts[i];
        p.x += p.vx * h * 26; p.y += p.vy * h * 26;
        if (p.x < box.x + 3) { p.x = box.x + 3; p.vx = Math.abs(p.vx); collisions++; }
        if (p.x > box.x + box.w - 3) { p.x = box.x + box.w - 3; p.vx = -Math.abs(p.vx); collisions++; }
        if (p.y < box.y + 3) { p.y = box.y + 3; p.vy = Math.abs(p.vy); collisions++; }
        if (p.y > box.y + box.h - 3) { p.y = box.y + box.h - 3; p.vy = -Math.abs(p.vy); collisions++; }
      }
      frame++;
      bg(ctx, W, H);
      ctx.strokeStyle = C.ink; ctx.lineWidth = 1.6; ctx.strokeRect(box.x, box.y, box.w, box.h);
      var vmax = 0;
      for (var j = 0; j < N; j++) {
        var q = parts[j], sp = Math.hypot(q.vx, q.vy); if (sp > vmax) vmax = sp;
        var t = clamp(sp / (3.2 * Math.sqrt(T)), 0, 1);
        ctx.fillStyle = 'rgb(' + Math.round(47 + 140 * t) + ',' + Math.round(93 + 30 * (1 - t)) + ',' + Math.round(138 - 90 * t) + ')';
        ctx.beginPath(); ctx.arc(q.x, q.y, 2.5, 0, 6.2832); ctx.fill();
      }
      /* histogram */
      var hx = 492, hy = 52, hw = 196, hh = 300, bins = 22;
      if (frame % 10 === 0) {
        hist = []; for (var b = 0; b < bins; b++) hist.push(0);
        for (var k = 0; k < N; k++) {
          var sp2 = Math.hypot(parts[k].vx, parts[k].vy);
          var bi = Math.floor(sp2 / maxV * bins); if (bi >= 0 && bi < bins) hist[bi]++;
        }
      }
      var maxCount = 1; for (var b2 = 0; b2 < hist.length; b2++) maxCount = Math.max(maxCount, hist[b2]);
      for (var b3 = 0; b3 < hist.length; b3++) {
        var bh = hist[b3] / maxCount * (hh - 24);
        ctx.fillStyle = 'rgba(47,93,138,.55)';
        ctx.fillRect(hx + b3 * hw / bins, hy + hh - bh, hw / bins - 2, bh);
      }
      /* Maxwell curve, normalized to the same peak height as the histogram */
      var fmax = Math.sqrt(T) / T * Math.exp(-0.5) * 2;
      ctx.beginPath();
      for (var x = 0; x <= hw; x++) {
        var v = x / hw * maxV, f = (v / T) * Math.exp(-v * v / (2 * T)) * 2;
        var yy = hy + hh - (f / fmax) * (hh - 24) * 0.96;
        if (x === 0) ctx.moveTo(hx + x, yy); else ctx.lineTo(hx + x, yy);
      }
      ctx.strokeStyle = C.copper; ctx.lineWidth = 1.6; ctx.stroke();
      text(ctx, '速率分布', hx + hw / 2, hy - 16, 11, C.muted, 'center');
      text(ctx, 'v →', hx + hw - 6, hy + hh + 12, 10, C.muted, 'right');
      text(ctx, 'T = ' + T + ' K', hx + 4, hy + 12, 11, C.accent);
      out(outEl, [
        ['温度 T', T + ' K'],
        ['方均根速率', fmt(Math.sqrt(3 * T), 1) + '（任意单位）'],
        ['最概然速率', fmt(Math.sqrt(2 * T), 1)],
        ['累计撞壁次数', String(collisions)]
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 6. Infinite well                                                    */
  /* ------------------------------------------------------------------ */
  function simWell(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var P = { n: 1, n2: 2, sup: 0 }, t = 0;
    var slN = slider(ctrl, '量子数 n', 1, 10, 1, P.n, '', function (v) { P.n = v; });
    var slN2 = slider(ctrl, '叠加态 n₂', 1, 10, 1, P.n2, '', function (v) { P.n2 = v; });
    var tog = toggle(ctrl, '显示模式', ['单能级', '两个能级叠加'], 0, function (i) { P.sup = i; });
    function psi(n, x) { return Math.sqrt(2) * Math.sin(n * Math.PI * x); }
    function tick(dt) {
      t += dt; bg(ctx, W, H);
      var x0 = 110, x1 = 590, mid = 205, amp = 90;
      /* walls */
      ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
      line(ctx, x0, 64, x0, 350, C.ink, 3); line(ctx, x1, 64, x1, 350, C.ink, 3);
      line(ctx, x0, 350, x1, 350, C.ink, 2);
      text(ctx, 'V = ∞', x0 - 18, 200, 11, C.muted, 'right');
      text(ctx, 'V = 0', (x0 + x1) / 2, 366, 11, C.muted, 'center');
      /* wavefunction */
      ctx.beginPath();
      for (var i = 0; i <= 300; i++) {
        var x = i / 300, px = x0 + x * (x1 - x0), y;
        if (P.sup) {
          var E1 = 1, E2 = P.n2 * P.n2;
          var re = (psi(P.n, x) * Math.cos(-E1 * t * 3) + psi(P.n2, x) * Math.cos(-E2 * t * 3)) / Math.SQRT2;
          y = mid - re * amp;
        } else y = mid - psi(P.n, x) * amp;
        if (i === 0) ctx.moveTo(px, y); else ctx.lineTo(px, y);
      }
      ctx.strokeStyle = C.accent; ctx.lineWidth = 2; ctx.stroke();
      /* probability density */
      var base = 330;
      ctx.beginPath();
      for (var j = 0; j <= 300; j++) {
        var xx = j / 300, ppx = x0 + xx * (x1 - x0), yy2;
        if (P.sup) {
          var E1b = 1, E2b = P.n2 * P.n2;
          var rr = (psi(P.n, xx) * Math.cos(-E1b * t * 3) + psi(P.n2, xx) * Math.cos(-E2b * t * 3)) / Math.SQRT2;
          var ii = (psi(P.n, xx) * Math.sin(-E1b * t * 3) + psi(P.n2, xx) * Math.sin(-E2b * t * 3)) / Math.SQRT2;
          yy2 = base - (rr * rr + ii * ii) * 62;
        } else yy2 = base - psi(P.n, xx) * psi(P.n, xx) * 62;
        if (j === 0) ctx.moveTo(ppx, yy2); else ctx.lineTo(ppx, yy2);
      }
      ctx.lineTo(x1, base); ctx.lineTo(x0, base); ctx.closePath();
      ctx.fillStyle = 'rgba(180,85,45,.22)'; ctx.fill();
      ctx.strokeStyle = C.copper; ctx.lineWidth = 1.4; ctx.stroke();
      text(ctx, 'ψ(x)', x0 + 8, 92, 11, C.accent);
      text(ctx, '|ψ|²', x0 + 8, 300, 11, C.copper);
      /* energy ladder: equal spacing in sqrt(E), since E ∝ n² */
      var ex = 600, ey = 340;
      for (var n = 1; n <= 10; n++) {
        var yy3 = ey - (n / 10) * 250;
        var cur = (n === P.n) || (P.sup && n === P.n2);
        ctx.strokeStyle = cur ? C.copper : 'rgba(22,29,36,.22)'; ctx.lineWidth = cur ? 2 : 1;
        line(ctx, ex, yy3, ex + 54, yy3, cur ? C.copper : 'rgba(22,29,36,.22)', cur ? 2 : 1);
        text(ctx, 'n=' + n, ex + 60, yy3, 9, cur ? C.copper : C.muted);
      }
      text(ctx, 'Eₙ ∝ n²', ex + 27, 52, 11, C.muted, 'center');
      text(ctx, '√E 刻度', ex + 27, 70, 9, C.muted, 'center');
      var nodes = P.sup ? '叠加态' : String(P.n - 1);
      out(outEl, [
        ['能级 Eₙ/E₁', String(P.n * P.n)],
        ['节点数', nodes],
        ['能隙 Eₙ₊₁−Eₙ', String((P.n + 1) * (P.n + 1) - P.n * P.n) + ' E₁'],
        ['模式', P.sup ? '拍频振荡' : '定态']
      ]);
    }
    return {
      tick: tick,
      reset: function () {
        P.n = 1; P.n2 = 2; P.sup = 0; t = 0;
        slN.reset(); slN2.reset(); tog.reset();
      }
    };
  }

  /* ------------------------------------------------------------------ */
  /* 7. Light clock                                                      */
  /* ------------------------------------------------------------------ */
  function simLightclock(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var P = { beta: 0.5 }, t = 0, shipX = 90, ph = 0, ticks = 0, trail = [];
    var shipW = 190, shipH = 230, mirrorTop = 90, mirrorBot = 300;
    var slV = slider(ctrl, '飞船速度 v/c', 0, 0.95, 0.01, P.beta, '', function (v) { P.beta = v; resetState(); });
    function resetState() { t = 0; shipX = 80; ph = 0; ticks = 0; trail = []; }
    function reset() { P.beta = 0.5; slV.reset(); resetState(); }
    function tick(dt) {
      t += dt; var gamma = 1 / Math.sqrt(1 - P.beta * P.beta);
      var cpx = 150; /* px per second for light in ship frame */
      ph += cpx * dt / (mirrorBot - mirrorTop);
      if (ph >= 1) { ph -= 1; ticks++; }
      shipX += P.beta * cpx * dt;
      if (shipX > W - shipW - 20) shipX = 20;
      var lx = shipX + shipW / 2, ly = mirrorTop + ph * (mirrorBot - mirrorTop);
      trail.push([lx, ly]); if (trail.length > 400) trail.shift();
      bg(ctx, W, H);
      /* ground */
      line(ctx, 20, H - 26, W - 20, H - 26, C.ink, 2);
      text(ctx, '地面观察者', 24, H - 12, 10, C.muted);
      /* ship */
      ctx.strokeStyle = C.ink; ctx.lineWidth = 1.8;
      ctx.strokeRect(shipX, 60, shipW, 290);
      ctx.fillStyle = 'rgba(47,93,138,.08)'; ctx.fillRect(shipX, 60, shipW, 290);
      /* mirrors */
      ctx.fillStyle = C.ink; ctx.fillRect(shipX + 10, mirrorTop - 4, shipW - 20, 6);
      ctx.fillRect(shipX + 10, mirrorBot - 4, shipW - 20, 6);
      text(ctx, '镜', shipX + 8, mirrorTop - 14, 10, C.muted);
      /* trail */
      ctx.strokeStyle = 'rgba(180,85,45,.55)'; ctx.lineWidth = 1.5; ctx.beginPath();
      for (var i = 0; i < trail.length; i++) { if (i) ctx.lineTo(trail[i][0], trail[i][1]); else ctx.moveTo(trail[i][0], trail[i][1]); }
      ctx.stroke();
      dot(ctx, lx, ly, 5, '#f0b429');
      /* velocity arrow */
      arrow(ctx, shipX + shipW / 2, 56, shipX + shipW / 2 + 50 * P.beta, 56, C.accent, 2);
      text(ctx, 'v = ' + fmt(P.beta, 2) + 'c', shipX + shipW / 2, 42, 11, C.accent, 'center');
      /* vertical proper path inset */
      var ix = 30, iy = 300;
      text(ctx, '飞船内看到的路径', ix, iy - 8, 10, C.muted);
      line(ctx, ix + 20, iy, ix + 20, iy - 120, 'rgba(22,29,36,.2)', 1);
      line(ctx, ix + 20, iy - 120, ix + 90, iy - 120, 'rgba(22,29,36,.2)', 1);
      line(ctx, ix + 20, iy, ix + 90, iy, 'rgba(22,29,36,.2)', 1);
      dot(ctx, ix + 20, iy - ph * 120, 4, '#f0b429');
      /* readout */
      text(ctx, 'γ = ' + fmt(gamma, 3), W - 24, 96, 13, C.accent, 'right');
      text(ctx, '实验室时间 ' + fmt(t, 1) + ' s', W - 24, 118, 11, C.muted, 'right');
      text(ctx, '飞船时间 ' + fmt(t / gamma, 1) + ' s', W - 24, 136, 11, C.muted, 'right');
      out(outEl, [
        ['γ', fmt(gamma, 3)],
        ['光钟滴答数', String(ticks)],
        ['实验室时间', fmt(t, 1) + ' s'],
        ['飞船固有时', fmt(t / gamma, 1) + ' s']
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 8. Brownian motion                                                  */
  /* ------------------------------------------------------------------ */
  function simBrownian(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var N = 90, D = 0.8, box = { x: 24, y: 24, w: 440, h: 372 }, parts = [], init = [], msd = [], t = 0, trail = [], frame = 0;
    var slD = slider(ctrl, '扩散系数 D', 0.2, 2.0, 0.05, D, '', function (v) { D = v; resetState(); });
    function gauss() { var u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.2832 * v); }
    function resetState() {
      parts = []; init = []; msd = []; trail = []; t = 0; frame = 0;
      for (var i = 0; i < N; i++) {
        var p = { x: box.x + box.w / 2 + gauss() * 8, y: box.y + box.h / 2 + gauss() * 8 };
        parts.push(p); init.push({ x: p.x, y: p.y });
      }
    }
    function reset() { D = 0.8; slD.reset(); resetState(); }
    resetState();
    function tick(dt) {
      var h = Math.min(dt, 0.04);
      t += h;
      var step = Math.sqrt(2 * D * h) * 60;
      for (var i = 0; i < N; i++) {
        var p = parts[i];
        p.x += gauss() * step; p.y += gauss() * step;
        if (p.x < box.x + 2) p.x = box.x + 2; if (p.x > box.x + box.w - 2) p.x = box.x + box.w - 2;
        if (p.y < box.y + 2) p.y = box.y + 2; if (p.y > box.y + box.h - 2) p.y = box.y + box.h - 2;
      }
      trail.push([parts[0].x, parts[0].y]); if (trail.length > 700) trail.shift();
      if (frame % 6 === 0) {
        var s = 0; for (var k = 0; k < N; k++) { var dx = parts[k].x - init[k].x, dy = parts[k].y - init[k].y; s += dx * dx + dy * dy; }
        msd.push([t, s / N]); if (msd.length > 900) msd.shift();
      }
      frame++;
      bg(ctx, W, H);
      ctx.strokeStyle = C.ink; ctx.lineWidth = 1.4; ctx.strokeRect(box.x, box.y, box.w, box.h);
      for (var j = 0; j < N; j++) dot(ctx, parts[j].x, parts[j].y, 2.6, 'rgba(47,93,138,.55)');
      ctx.strokeStyle = 'rgba(180,85,45,.8)'; ctx.lineWidth = 1.5; ctx.beginPath();
      for (var m = 0; m < trail.length; m++) { if (m) ctx.lineTo(trail[m][0], trail[m][1]); else ctx.moveTo(trail[m][0], trail[m][1]); }
      ctx.stroke();
      dot(ctx, parts[0].x, parts[0].y, 4, C.copper);
      /* MSD plot */
      var gx = 492, gy = 60, gw = 196, gh = 290;
      var maxT = Math.max(8, msd.length ? msd[msd.length - 1][0] : 8);
      var boxLimit = (box.w * box.w + box.h * box.h) / 6;
      var maxY = Math.max(1, Math.min(4 * D * maxT * 3600, boxLimit * 1.12));
      ctx.strokeStyle = 'rgba(22,29,36,.15)'; ctx.strokeRect(gx, gy, gw, gh);
      ctx.beginPath();
      for (var q = 0; q < msd.length; q++) {
        var xx = gx + msd[q][0] / maxT * gw, yy = gy + gh - Math.min(gh - 6, msd[q][1] / maxY * gh);
        if (q === 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy);
      }
      ctx.strokeStyle = C.accent; ctx.lineWidth = 1.5; ctx.stroke();
      /* theoretical line 4Dt (free diffusion, no walls) */
      ctx.setLineDash([4, 3]);
      line(ctx, gx, gy + gh, gx + gw, gy + gh - Math.min(gh - 6, 4 * D * maxT * 3600 / maxY * gh), 'rgba(180,85,45,.5)', 1.2);
      ctx.setLineDash([]);
      text(ctx, 'MSD', gx + 6, gy - 12, 11, C.muted);
      text(ctx, 't →', gx + gw - 4, gy + gh + 12, 10, C.muted, 'right');
      text(ctx, '虚线：无边界 4Dt', gx + 6, gy + gh + 24, 9, C.muted);
      text(ctx, '边界饱和', gx + gw - 6, gy + gh + 24, 9, C.copper, 'right');
      var curMsd = msd.length ? msd[msd.length - 1][1] : 0;
      out(outEl, [
        ['当前 ⟨r²⟩', fmt(curMsd, 1) + ' px²'],
        ['自由扩散 4Dt', fmt(4 * D * t * 3600, 1) + ' px²'],
        ['轨迹点数', String(trail.length)],
        ['时间', fmt(t, 1) + ' s']
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 9. Cyclotron                                                        */
  /* ------------------------------------------------------------------ */
  function simCyclotron(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var P = { B: 1.0, v: 0.8, sign: 1 }, st = {}, trail = [];
    var slB = slider(ctrl, '磁场 B', 0.3, 2.0, 0.05, P.B, '', function (v) { P.B = v; resetState(); });
    var slV = slider(ctrl, '速率 v', 0.2, 1.5, 0.05, P.v, '', function (v) { P.v = v; resetState(); });
    var tog = toggle(ctrl, '电荷符号', ['正电荷 +', '负电荷 −'], 0, function (i) { P.sign = i ? -1 : 1; resetState(); });
    function resetState() {
      var r = P.v / P.B;
      st = { x: r, y: 0, vx: 0, vy: P.v }; trail = [];
    }
    function reset() {
      P.B = 1.0; P.v = 0.8; P.sign = 1;
      slB.reset(); slV.reset(); tog.reset();
      resetState();
    }
    resetState();
    function tick(dt) {
      var n = 8, h = Math.min(dt, 0.04) / n;
      for (var i = 0; i < n; i++) {
        var ax = -P.sign * st.vy * P.B, ay = P.sign * st.vx * P.B;
        st.vx += h * ax; st.vy += h * ay; st.x += h * st.vx; st.y += h * st.vy;
      }
      var sc = 110, cx = W / 2, cy = H / 2;
      var px = cx + st.x * sc, py = cy - st.y * sc;
      trail.push([px, py]); if (trail.length > 1200) trail.shift();
      bg(ctx, W, H);
      /* B field into page: dots grid */
      for (var x = 30; x < W; x += 46) for (var y = 30; y < H; y += 46) {
        ctx.strokeStyle = 'rgba(47,93,138,.25)'; ctx.beginPath(); ctx.arc(x, y, 2.4, 0, 6.2832); ctx.stroke();
        dot(ctx, x, y, 0.9, 'rgba(47,93,138,.35)');
      }
      text(ctx, 'B 垂直纸面向里 ×', 24, 22, 10, C.muted);
      /* trail */
      ctx.strokeStyle = 'rgba(180,85,45,.7)'; ctx.lineWidth = 1.5; ctx.beginPath();
      for (var j = 0; j < trail.length; j++) { if (j) ctx.lineTo(trail[j][0], trail[j][1]); else ctx.moveTo(trail[j][0], trail[j][1]); }
      ctx.stroke();
      /* predicted circle */
      var r = P.v / P.B;
      ctx.strokeStyle = 'rgba(22,29,36,.16)'; ctx.setLineDash([4, 5]);
      ctx.beginPath(); ctx.arc(cx, cy, r * sc, 0, 6.2832); ctx.stroke(); ctx.setLineDash([]);
      dot(ctx, px, py, 7, P.sign > 0 ? C.copper : C.accent);
      arrow(ctx, px, py, px + st.vx * 16, py - st.vy * 16, C.good, 1.8);
      text(ctx, 'v', px + st.vx * 16 + 6, py - st.vy * 16, 10, C.good);
      text(ctx, 'r = ' + fmt(r, 3), W - 24, 96, 12, C.accent, 'right');
      text(ctx, 'T = ' + fmt(2 * Math.PI / P.B, 3), W - 24, 116, 12, C.accent, 'right');
      text(ctx, 'ω = ' + fmt(P.B, 2), W - 24, 136, 11, C.muted, 'right');
      out(outEl, [
        ['回旋半径 r', fmt(r, 3)],
        ['周期 T', fmt(2 * Math.PI / P.B, 3)],
        ['角频率 ω', fmt(P.B, 3)],
        ['旋转方向', P.sign > 0 ? '逆时针' : '顺时针']
      ]);
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  /* 10. Tunneling (Crank–Nicolson)                                      */
  /* ------------------------------------------------------------------ */
  function simTunneling(cv, ctrl, outEl) {
    var ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var N = 360, xmin = 0, xmax = 36, dx = (xmax - xmin) / (N - 1);
    var P = { V0: 2.0, a: 1.6, k0: 2.0 }, psiR = [], psiI = [], V = [], t = 0;
    var barrierX = 18;
    var slV = slider(ctrl, '势垒高度 V₀', 0, 4, 0.1, P.V0, '', function (v) { P.V0 = v; buildV(); initPacket(); });
    var slA = slider(ctrl, '势垒宽度 a', 0.2, 4, 0.1, P.a, '', function (v) { P.a = v; buildV(); initPacket(); });
    var slK = slider(ctrl, '初始波数 k₀', 1, 3.2, 0.05, P.k0, '', function (v) { P.k0 = v; initPacket(); });
    function buildV() {
      V = [];
      for (var i = 0; i < N; i++) {
        var x = xmin + i * dx;
        V.push(Math.abs(x - barrierX) <= P.a / 2 ? P.V0 : 0);
      }
    }
    function initPacket() {
      psiR = []; psiI = []; var sig = 1.2, x0 = 7.5, k = P.k0;
      var norm = 0;
      for (var i = 0; i < N; i++) {
        var x = xmin + i * dx, g = Math.exp(-(x - x0) * (x - x0) / (4 * sig * sig));
        var re = g * Math.cos(k * x), im = g * Math.sin(k * x);
        psiR.push(re); psiI.push(im); norm += g * g;
      }
      var s = 1 / Math.sqrt(norm * dx);
      for (var j = 0; j < N; j++) { psiR[j] *= s; psiI[j] *= s; }
      t = 0;
    }
    buildV(); initPacket();
    /* complex tridiagonal solve: A psi_new = rhs */
    function solve(rhsR, rhsI) {
      var diagR = [], diagI = [], offR = [], offI = [], cpR = [], cpI = [], dpR = [], dpI = [];
      var dt = 0.004;
      var hbar = 1, m = 1;
      var c1 = hbar * hbar / (2 * m * dx * dx); /* 1/dx^2 with hbar=m=1 */
      for (var i = 0; i < N; i++) {
        diagR.push(1); diagI.push(dt / 2 * (2 * c1 + V[i]));
        offR.push(0); offI.push(-dt / 2 * c1);
      }
      /* Thomas forward */
      cpR[0] = offR[1] / diagR[0]; cpI[0] = offI[1] / diagR[0];
      dpR[0] = rhsR[0] / diagR[0]; dpI[0] = rhsI[0] / diagR[0];
      for (var k = 1; k < N; k++) {
        var denR = diagR[k] - (offR[k] * cpR[k - 1] - offI[k] * cpI[k - 1]);
        var denI = diagI[k] - (offR[k] * cpI[k - 1] + offI[k] * cpR[k - 1]);
        var dm = denR * denR + denI * denI;
        if (k < N - 1) {
          var numR = offR[k + 1] * denR + offI[k + 1] * denI;
          var numI = offI[k + 1] * denR - offR[k + 1] * denI;
          cpR[k] = numR / dm; cpI[k] = numI / dm;
        }
        var ar = rhsR[k] - (offR[k] * dpR[k - 1] - offI[k] * dpI[k - 1]);
        var ai = rhsI[k] - (offR[k] * dpI[k - 1] + offI[k] * dpR[k - 1]);
        dpR[k] = (ar * denR + ai * denI) / dm; dpI[k] = (ai * denR - ar * denI) / dm;
      }
      var outR = new Array(N), outI = new Array(N);
      outR[N - 1] = dpR[N - 1]; outI[N - 1] = dpI[N - 1];
      for (var q = N - 2; q >= 0; q--) {
        outR[q] = dpR[q] - (cpR[q] * outR[q + 1] - cpI[q] * outI[q + 1]);
        outI[q] = dpI[q] - (cpR[q] * outI[q + 1] + cpI[q] * outR[q + 1]);
      }
      return [outR, outI];
    }
    function step() {
      var dt = 0.004, hbar = 1, m = 1;
      var c1 = hbar * hbar / (2 * m * dx * dx);
      /* rhs = (I - i dt/2 H) psi */
      var rr = [], ri = [];
      for (var i = 0; i < N; i++) {
        var lapR = 0, lapI = 0;
        if (i > 0) { lapR += psiR[i - 1]; lapI += psiI[i - 1]; }
        if (i < N - 1) { lapR += psiR[i + 1]; lapI += psiI[i + 1]; }
        lapR -= 2 * psiR[i]; lapI -= 2 * psiI[i];
        var hr = -c1 * lapR + V[i] * psiR[i], hi = -c1 * lapI + V[i] * psiI[i];
        /* (1 - i dt/2 H)(a+ib) = a + dt/2 hi + i(b - dt/2 hr) */
        rr.push(psiR[i] + dt / 2 * hi);
        ri.push(psiI[i] - dt / 2 * hr);
      }
      var sol = solve(rr, ri);
      psiR = sol[0]; psiI = sol[1];
      t += dt;
    }
    function tick(dt) {
      var nsub = 3;
      for (var s = 0; s < nsub; s++) step();
      bg(ctx, W, H);
      var x0 = 70, x1 = 660, base = 320, top = 80;
      var maxP = 0;
      for (var i = 0; i < N; i++) { var pp = psiR[i] * psiR[i] + psiI[i] * psiI[i]; if (pp > maxP) maxP = pp; }
      maxP = Math.max(maxP, 1e-6);
      /* potential */
      ctx.fillStyle = 'rgba(180,85,45,.16)';
      var bx0 = x0 + (barrierX - P.a / 2 - xmin) / (xmax - xmin) * (x1 - x0);
      var bx1 = x0 + (barrierX + P.a / 2 - xmin) / (xmax - xmin) * (x1 - x0);
      var vh = P.V0 / 4 * 190;
      ctx.fillRect(bx0, base - vh, bx1 - bx0, vh);
      ctx.strokeStyle = 'rgba(180,85,45,.65)'; ctx.lineWidth = 1.2;
      ctx.strokeRect(bx0, base - vh, bx1 - bx0, vh);
      text(ctx, 'V₀ = ' + fmt(P.V0, 1), (bx0 + bx1) / 2, base - vh - 10, 10, C.copper, 'center');
      /* energy line */
      var E = P.k0 * P.k0 / 2;
      var ey = base - E / 4 * 190;
      line(ctx, x0, ey, x1, ey, 'rgba(47,93,138,.35)', 1);
      text(ctx, 'E = ' + fmt(E, 2), x0 + 6, ey - 8, 10, C.accent);
      /* |psi|^2 */
      ctx.beginPath(); ctx.moveTo(x0, base);
      for (var j = 0; j < N; j++) {
        var xx = x0 + j / (N - 1) * (x1 - x0);
        var yy = base - (psiR[j] * psiR[j] + psiI[j] * psiI[j]) / maxP * 200;
        ctx.lineTo(xx, yy);
      }
      ctx.lineTo(x1, base); ctx.closePath();
      ctx.fillStyle = 'rgba(47,93,138,.20)'; ctx.fill();
      ctx.strokeStyle = C.accent; ctx.lineWidth = 1.4; ctx.stroke();
      /* real part faint */
      ctx.beginPath();
      for (var k = 0; k < N; k++) {
        var px2 = x0 + k / (N - 1) * (x1 - x0);
        var py2 = base - 40 - psiR[k] / Math.sqrt(maxP) * 55;
        if (k === 0) ctx.moveTo(px2, py2); else ctx.lineTo(px2, py2);
      }
      ctx.strokeStyle = 'rgba(180,85,45,.32)'; ctx.lineWidth = 1; ctx.stroke();
      text(ctx, '|ψ|²', x0 + 8, 96, 11, C.accent);
      text(ctx, 'Re ψ', x0 + 8, 112, 10, C.copper);
      /* transmission */
      var tr = 0, tot = 0, rightEdge = barrierX + P.a / 2;
      for (var m = 0; m < N; m++) {
        var p2 = psiR[m] * psiR[m] + psiI[m] * psiI[m]; tot += p2 * dx;
        if (xmin + m * dx > rightEdge) tr += p2 * dx;
      }
      var T = tot > 0 ? tr / tot : 0;
      var kappa = P.V0 > E ? Math.sqrt(2 * (P.V0 - E)) : 0;
      var ana = P.V0 > E ? 16 * E * (P.V0 - E) / (P.V0 * P.V0) * Math.exp(-2 * kappa * P.a) : NaN;
      text(ctx, 'T ≈ ' + (T * 100).toFixed(2) + '%', W - 24, 96, 13, C.accent, 'right');
      text(ctx, 'R ≈ ' + ((1 - T) * 100).toFixed(2) + '%', W - 24, 118, 11, C.muted, 'right');
      out(outEl, [
        ['透射概率 T', (T * 100).toFixed(2) + ' %'],
        ['反射概率 R', ((1 - T) * 100).toFixed(2) + ' %'],
        ['κ', kappa ? fmt(kappa, 3) : '—（E > V₀）'],
        ['平面波近似 T', isNaN(ana) ? '—' : (ana * 100).toFixed(2) + ' %']
      ]);
    }
    function reset() {
      P.V0 = 2.0; P.a = 1.6; P.k0 = 2.0;
      slV.reset(); slA.reset(); slK.reset();
      buildV(); initPacket();
    }
    return { tick: tick, reset: reset };
  }

  /* ------------------------------------------------------------------ */
  function initOne(id) {
    var cv = $('cv-' + id), ctrl = $('ctrl-' + id), outEl = $('out-' + id);
    if (!cv || !ctrl || !outEl) return null;
    var def = null;
    if (id === 'pendulum') def = simPendulum(cv, ctrl, outEl);
    else if (id === 'wave') def = simWave(cv, ctrl, outEl);
    else if (id === 'orbit') def = simOrbit(cv, ctrl, outEl);
    else if (id === 'efield') def = simEfield(cv, ctrl, outEl);
    else if (id === 'gas') def = simGas(cv, ctrl, outEl);
    else if (id === 'well') def = simWell(cv, ctrl, outEl);
    else if (id === 'lightclock') def = simLightclock(cv, ctrl, outEl);
    else if (id === 'brownian') def = simBrownian(cv, ctrl, outEl);
    else if (id === 'cyclotron') def = simCyclotron(cv, ctrl, outEl);
    else if (id === 'tunneling') def = simTunneling(cv, ctrl, outEl);
    if (!def) return null;
    def.canvas = cv; def.ctrl = ctrl; def.out = outEl;
    register(id, def);
    return def;
  }

  function syncPauseButtons() {
    for (var i = 0; i < order.length; i++) {
      var d = reg[order[i]];
      var btn = document.querySelector('[data-act="pause"][data-sim="' + d.id + '"]');
      if (!btn) continue;
      btn.textContent = d.paused ? '继续' : '暂停';
      btn.setAttribute('aria-pressed', d.paused ? 'true' : 'false');
    }
  }

  function centerMobile() {
    if (window.innerWidth > 700) return;
    var wraps = document.querySelectorAll('.cvwrap');
    for (var w = 0; w < wraps.length; w++) {
      if (!wraps[w].clientWidth) continue;
      var cv = wraps[w].querySelector('canvas');
      /* wave: keep the barrier and both slits in view; centring hides them */
      var x = cv && cv.id === 'cv-wave' ? 150 : (cv ? (cv.offsetWidth - wraps[w].clientWidth) / 2 : 0);
      if (cv) wraps[w].scrollLeft = Math.max(0, x);
    }
  }

  function initAll() {
    for (var i = 0; i < 10; i++) {
      var ids = ['pendulum', 'wave', 'orbit', 'efield', 'gas', 'well', 'lightclock', 'brownian', 'cyclotron', 'tunneling'];
      initOne(ids[i]);
    }
    centerMobile();
    document.addEventListener('click', function (e) {
      var b = e.target.closest('[data-act]');
      if (!b) return;
      var id = b.getAttribute('data-sim'), act = b.getAttribute('data-act'), d = reg[id];
      if (!d) return;
      if (act === 'reset') { if (d.reset) d.reset(); d.paused = false; d.autoPaused = false; syncPauseButtons(); }
      if (act === 'pause') { d.paused = !d.paused; if (!d.paused) d.autoPaused = false; syncPauseButtons(); }
    });
    if (!running) {
      running = true; last = performance.now();
      var mm = /[?&]simstep=(\d+)/.exec(location.search);
      if (mm) {
        var steps = Math.min(1200, parseInt(mm[1], 10) * 60);
        for (var j = 0; j < order.length; j++) {
          var dd = reg[order[j]];
          for (var k = 0; k < steps; k++) { try { dd.tick(1 / 60); } catch (e) { } }
          dd.paused = true; dd.autoPaused = false;
        }
      }
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        for (var q = 0; q < order.length; q++) { reg[order[q]].paused = true; reg[order[q]].autoPaused = false; }
      }
      syncPauseButtons();
      requestAnimationFrame(loop);
    }
  }

  function loop(now) {
    var dt = (now - last) / 1000; last = now;
    if (dt < 0) dt = 0;
    if (dt > 0.08) dt = 0.08;
    for (var i = 0; i < order.length; i++) {
      var d = reg[order[i]];
      if (!d || d.paused) continue;
      if (!inView(d.canvas)) continue;
      try { d.tick(dt); } catch (err) { if (!window.__simErr) { window.__simErr = d.id + ': ' + err.message; document.title = 'ERR ' + window.__simErr; } }
    }
    requestAnimationFrame(loop);
  }

  window.__atlasSims = {
    centerMobile: centerMobile,
    resumeAll: function () {
      for (var i = 0; i < order.length; i++) {
        var d = reg[order[i]];
        if (d.autoPaused) { d.paused = false; d.autoPaused = false; }
      }
      syncPauseButtons();
    },
    pauseForView: function () {
      for (var i = 0; i < order.length; i++) {
        var d = reg[order[i]];
        if (!d.paused) { d.paused = true; d.autoPaused = true; }
      }
      syncPauseButtons();
    },
    pauseAll: function () {
      for (var i = 0; i < order.length; i++) { reg[order[i]].paused = true; reg[order[i]].autoPaused = false; }
      syncPauseButtons();
    },
    get: function (id) { return reg[id]; }
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
  else initAll();
})();
