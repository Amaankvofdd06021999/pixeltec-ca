"use strict";
// The wordmark at the foot of every page, redrawn as a grid of square pixels on a canvas.
// The pixels assemble when the footer scrolls into view, scatter away from the pointer and spring
// back, burst on a click, and a few twinkle yellow. With motion off the grid is drawn once and stays
// still. Without JavaScript the plain text wordmark (.footer-mark .logo-word) is shown instead.
(() => {
  const box = document.querySelector(".footer-mark");
  const word = box && box.querySelector(".logo-word");
  if (!box || !word || !window.HTMLCanvasElement) return;

  const canvas = document.createElement("canvas");
  canvas.className = "mark-canvas";
  canvas.setAttribute("aria-hidden", "true");
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  box.append(canvas);
  box.classList.add("is-pixel");

  const root = document.documentElement;
  const still = () => root.dataset.motion === "off" || matchMedia("(prefers-reduced-motion: reduce)").matches;

  let cells = [];
  let size = 10; // cell size in CSS pixels
  let colors = {};
  let pointer = null; // {x, y} in canvas CSS pixels while the pointer is over the mark
  let visible = false;
  let assembled = false;
  let frame = 0;
  let timer = 0;

  function readColors() {
    const css = getComputedStyle(root);
    colors = {
      ink: css.getPropertyValue("--ink").trim() || "#253b78",
      spark: css.getPropertyValue("--yellow").trim() || "#f3df86",
    };
  }

  // Sample the wordmark's glyphs into cells. The text is drawn offscreen at a fixed size, then each
  // cell of the grid keeps how much of it is covered by ink.
  function build() {
    // Line the mark up with the footer's content edges.
    const edge = document.querySelector(".footer-bottom");
    const boxRect = box.getBoundingClientRect();
    const gutter = edge ? Math.max(0, edge.getBoundingClientRect().left - boxRect.left) : 0;
    canvas.style.marginLeft = `${gutter}px`;
    const width = box.clientWidth - gutter * 2;
    if (width <= 0) return;
    const family = getComputedStyle(word).fontFamily;
    const text = word.textContent;
    const probe = document.createElement("canvas").getContext("2d");
    const base = 200;
    probe.font = `${base}px ${family}`;
    const m = probe.measureText(text);
    const inkLeft = m.actualBoundingBoxLeft || 0;
    const inkWidth = (m.actualBoundingBoxRight || m.width) + inkLeft;
    const ascent = m.actualBoundingBoxAscent || base * 0.8;
    const descent = m.actualBoundingBoxDescent || base * 0.2;
    const scale = width / inkWidth;
    const height = Math.ceil((ascent + descent) * scale);

    size = Math.max(5, Math.round(width / 150));
    const cols = Math.ceil(width / size);
    const rows = Math.ceil(height / size);

    // Draw the text at one pixel per cell-quarter, so each cell averages a 4x4 sample.
    const sub = 4;
    const off = document.createElement("canvas");
    off.width = cols * sub;
    off.height = rows * sub;
    const o = off.getContext("2d");
    const k = (scale * sub) / size;
    o.font = `${base * k}px ${family}`;
    o.fillStyle = "#000";
    o.textBaseline = "alphabetic";
    o.fillText(text, inkLeft * k, ascent * k);
    const data = o.getImageData(0, 0, off.width, off.height).data;

    const dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.round(cols * size * dpr);
    canvas.height = Math.round(rows * size * dpr);
    canvas.style.width = `${cols * size}px`;
    canvas.style.height = `${rows * size}px`;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const next = [];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        let sum = 0;
        for (let y = 0; y < sub; y++)
          for (let x = 0; x < sub; x++) sum += data[((r * sub + y) * off.width + c * sub + x) * 4 + 3];
        const cover = sum / (sub * sub * 255);
        if (cover < 0.3) continue;
        next.push({
          x: c * size,
          y: r * size,
          // Edge cells are lighter, inner cells vary a little, like ink on a grid.
          alpha: cover < 0.6 ? 0.45 : 0.82 + Math.random() * 0.18,
          ox: 0,
          oy: 0,
          vx: 0,
          vy: 0,
          spark: 0,
        });
      }
    }
    cells = next;
    if (!assembled && !still()) scatter(1);
    readColors();
    draw();
    wake();
  }

  // Throw every cell away from where it belongs; the springs bring them home.
  function scatter(strength) {
    for (const cell of cells) {
      cell.ox = (Math.random() - 0.5) * size * 30 * strength;
      cell.oy = (Math.random() - 0.5) * size * 12 * strength;
    }
  }

  function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    const gap = size > 7 ? 1 : 0.5;
    for (const cell of cells) {
      const moved = Math.hypot(cell.ox, cell.oy);
      const s = Math.max(size * 0.35, size - gap - Math.min(size * 0.5, moved * 0.08));
      const inset = (size - s) / 2;
      ctx.globalAlpha = cell.spark > 0 ? 1 : cell.alpha;
      ctx.fillStyle = cell.spark > 0 ? colors.spark : colors.ink;
      ctx.fillRect(cell.x + cell.ox + inset, cell.y + cell.oy + inset, s, s);
    }
    ctx.globalAlpha = 1;
    if (pointer && !still()) {
      ctx.strokeStyle = colors.ink;
      ctx.lineWidth = 1.5;
      ctx.strokeRect(pointer.x - size, pointer.y - size, size * 2, size * 2);
    }
  }

  // One physics step. Returns true while anything is still moving.
  function step() {
    const radius = size * 7;
    let moving = false;
    for (const cell of cells) {
      if (pointer) {
        const dx = cell.x + size / 2 - pointer.x;
        const dy = cell.y + size / 2 - pointer.y;
        const d = Math.hypot(dx, dy);
        if (d < radius && d > 0.01) {
          const push = (1 - d / radius) ** 2 * size * 0.9;
          cell.vx += (dx / d) * push;
          cell.vy += (dy / d) * push;
        }
      }
      cell.vx = (cell.vx - cell.ox * 0.08) * 0.8;
      cell.vy = (cell.vy - cell.oy * 0.08) * 0.8;
      cell.ox += cell.vx;
      cell.oy += cell.vy;
      if (Math.abs(cell.ox) + Math.abs(cell.oy) + Math.abs(cell.vx) + Math.abs(cell.vy) > 0.05) moving = true;
      else cell.ox = cell.oy = cell.vx = cell.vy = 0;
      if (cell.spark > 0) cell.spark--;
    }
    return moving;
  }

  function twinkle() {
    for (let i = 0; i < 3 && cells.length; i++) cells[(Math.random() * cells.length) | 0].spark = 40;
  }

  function tick() {
    frame = 0;
    if (!visible) return;
    if (still()) {
      for (const cell of cells) cell.ox = cell.oy = cell.vx = cell.vy = cell.spark = 0;
      draw();
      return;
    }
    if (Math.random() < 0.08) twinkle();
    const moving = step();
    draw();
    if (moving || pointer) frame = requestAnimationFrame(tick);
    else {
      // At rest, only the twinkles change: a slow timer is enough.
      clearTimeout(timer);
      timer = setTimeout(() => {
        twinkle();
        wake();
      }, 160);
    }
  }

  function wake() {
    if (!frame && visible) frame = requestAnimationFrame(tick);
  }

  function locate(e) {
    const r = canvas.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  }
  canvas.addEventListener("pointermove", (e) => {
    pointer = locate(e);
    wake();
  });
  canvas.addEventListener("pointerleave", () => {
    pointer = null;
    wake();
  });
  canvas.addEventListener("click", (e) => {
    if (still()) return;
    const p = locate(e);
    for (const cell of cells) {
      const dx = cell.x - p.x;
      const dy = cell.y - p.y;
      const d = Math.hypot(dx, dy) || 1;
      const push = Math.max(0, 1 - d / (size * 25)) * size * 4;
      cell.vx += (dx / d) * push;
      cell.vy += (dy / d) * push;
    }
    wake();
  });

  new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
    if (visible) assembled = true;
    wake();
  }).observe(canvas);

  // The motion switch and colour changes take effect on the next frame.
  new MutationObserver(() => {
    readColors();
    wake();
  }).observe(root, { attributes: true, attributeFilter: ["data-motion", "class", "data-theme"] });

  let resizeTimer = 0;
  addEventListener(
    "resize",
    () => {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(build, 150);
    },
    { passive: true },
  );
  if (document.fonts) document.fonts.ready.then(build);
  else build();
})();
