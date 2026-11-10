/* Re-inks every illustration by hand with p5.brush.

   The SVGs in src/illustrations.py carry clean geometry. For each stroked shape this script draws
   the same line with a soft pencil brush (plus a lighter retrace and a little wobble), then places
   that drawing directly after the shape inside the SVG and hides the shape's own stroke. Because
   the drawing sits in the same group and copies the shape's classes, every animation in art.css
   and motion.js moves it exactly as it moves the shape.

   All drawings for one illustration are made in one pass on a shared canvas, then cut into one
   small image per shape.
   Without WebGL2 or p5.brush nothing changes and the clean SVG strokes stay. */
(() => {
  "use strict";
  const targets = [...document.querySelectorAll("svg.art, svg.character, svg.hero-mascot")];
  const root = document.documentElement;
  if (!targets.length || !window.brush) return;
  if (!document.createElement("canvas").getContext("webgl2")) return;

  const NS = "http://www.w3.org/2000/svg";
  const SIZE = 2048; // atlas width and height in pixels
  const clamp = (n, a, b) => Math.max(a, Math.min(b, n));
  const brushes = new Set();
  let glCanvas, gl;

  let seed = 1;
  const random = () => ((seed = (seed * 16807) % 2147483647) / 2147483647) * 2 - 1;

  function setup() {
    const holder = document.createElement("div");
    holder.hidden = true;
    document.body.append(holder);
    glCanvas = brush.createCanvas(SIZE, SIZE, { parent: holder, pixelDensity: 1, id: "ink-canvas" });
    gl = glCanvas.getContext("webgl2");
  }

  // Brushes are sized in canvas pixels, so each drawing scale gets its own pair.
  function brushFor(kind, scale) {
    const s = Number(scale.toFixed(1));
    const name = `${kind}-${s}`;
    if (brushes.has(name)) return name;
    const shared = { type: "default", rotate: "natural", noise: 0.3 };
    brush.add(
      name,
      kind === "line"
        ? { ...shared, weight: 5.4 * s, scatter: 1.9 * s, sharpness: 0.45, grain: 1, opacity: 150, spacing: 0.05 * s, pressure: [0.8, 1.15, 0.8] }
        : { ...shared, weight: 2.2 * s, scatter: 1.1 * s, sharpness: 0.5, grain: 1.2, opacity: 100, spacing: 0.06 * s, pressure: [0.7, 1.1, 0.6] },
    );
    brushes.add(name);
    return name;
  }

  // Every stroked shape, with its sub-paths and its bounding box in the shape's own coordinates.
  function collect(svg) {
    const items = [];
    svg.querySelectorAll("path, circle, rect, ellipse, line").forEach((el) => {
      if (el.closest(".no-brush, .ink")) return;
      const style = getComputedStyle(el);
      const width = parseFloat(style.strokeWidth);
      if (style.stroke === "none" || !width || style.display === "none") return;
      const parts = el.tagName === "path" ? el.getAttribute("d").split(/(?=M)/) : [null];
      const strokes = [];
      let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
      parts.forEach((d) => {
        let shape = el;
        if (parts.length > 1) {
          shape = document.createElementNS(NS, "path");
          shape.setAttribute("d", d);
        }
        let length = 0;
        try {
          length = shape.getTotalLength();
        } catch {}
        if (!length) return;
        strokes.push({ shape, length });
        const steps = Math.max(2, Math.ceil(length / 12));
        for (let i = 0; i <= steps; i++) {
          const point = shape.getPointAtLength((length * i) / steps);
          x0 = Math.min(x0, point.x);
          y0 = Math.min(y0, point.y);
          x1 = Math.max(x1, point.x);
          y1 = Math.max(y1, point.y);
        }
      });
      if (!strokes.length) return;
      // Dashed lines are drawn as dashes. Self-drawing lines (pathLength="1") are drawn whole.
      const dashes = el.hasAttribute("pathLength") || style.strokeDasharray === "none" ? null : style.strokeDasharray.split(/[ ,]+/).map(parseFloat);
      const pad = width * 1.7 + 5;
      items.push({ el, color: style.stroke, width, strokes, dashes, x: x0 - pad, y: y0 - pad, w: x1 - x0 + pad * 2, h: y1 - y0 + pad * 2 });
    });
    return items;
  }

  // Shelf-pack the items into as many atlas pages as they need.
  function pack(items, scale) {
    const pages = [[]];
    let x = 0, y = 0, shelf = 0;
    [...items]
      .sort((a, b) => b.h - a.h)
      .forEach((item) => {
        item.pw = Math.ceil(item.w * scale) + 2;
        item.ph = Math.ceil(item.h * scale) + 2;
        if (x + item.pw > SIZE) {
          x = 0;
          y += shelf;
          shelf = 0;
        }
        if (y + item.ph > SIZE) {
          pages.push([]);
          x = y = shelf = 0;
        }
        item.ax = x;
        item.ay = y;
        x += item.pw;
        shelf = Math.max(shelf, item.ph);
        pages[pages.length - 1].push(item);
      });
    return pages;
  }

  function drawItem(item, scale) {
    const main = brushFor("line", scale);
    const light = brushFor("retrace", scale);
    const stroke = (shape, from, to, brushName, weight, drift, wobble) => {
      const span = to - from;
      const steps = Math.max(2, Math.ceil(span / 9));
      const ax = random() * drift, ay = random() * drift, bx = random() * drift, by = random() * drift;
      const phase = random() * 3.14;
      const waves = 1 + span / 240;
      const points = [];
      for (let i = 0; i <= steps; i++) {
        const t = i / steps;
        const point = shape.getPointAtLength(from + span * t);
        const sway = wobble * Math.sin(t * 6.283 * waves + phase);
        points.push([
          (point.x + ax + (bx - ax) * t + sway * 0.6 - item.x) * scale + item.ax + 1,
          (point.y + ay + (by - ay) * t + sway * 0.6 - item.y) * scale + item.ay + 1,
          1,
        ]);
      }
      brush.set(brushName, item.color, weight);
      brush.spline(points, 0.2);
    };
    item.strokes.forEach(({ shape, length }) => {
      const wobble = Math.min(1.3, length / 70);
      if (item.dashes) {
        const [on, gap = on] = item.dashes;
        for (let at = 0; at < length; at += on + gap) stroke(shape, at, Math.min(length, at + on * 1.3), main, (item.width / 7) * 0.7, 0, 0);
        return;
      }
      stroke(shape, 0, length, main, item.width / 7, 0, wobble);
      if (length > 46 && item.width > 4.5) stroke(shape, 0, length, light, 1, 2, wobble);
    });
  }

  function toBlobUrl(canvas) {
    return new Promise((resolve) => canvas.toBlob((blob) => resolve(blob ? URL.createObjectURL(blob) : null), "image/png"));
  }

  // An illustration inside a closed row has no size yet. It is inked ahead of time anyway, so that
  // the work never lands on the frames in which the row opens. The width only sets the resolution
  // of the drawing, so an estimate from the row is enough.
  function widthOf(svg) {
    const width = svg.getBoundingClientRect().width;
    if (width) return { width, hidden: false };
    const row = svg.closest("details");
    return { width: row ? Math.min(340, row.getBoundingClientRect().width * 0.5) : 0, hidden: true };
  }

  async function ink(svg) {
    const box = widthOf(svg);
    const view = svg.viewBox.baseVal;
    if (!box.width || !view.width) return false;
    const items = collect(svg);
    if (!items.length) return !box.hidden; // a browser that cannot measure hidden shapes: wait until shown
    const largest = Math.max(...items.map((item) => Math.max(item.w, item.h)));
    const density = Math.min(devicePixelRatio || 1, 2);
    const scale = Math.min(clamp((box.width * density) / view.width, 0.8, 2.2), (SIZE - 4) / largest);
    seed = 11 + targets.indexOf(svg) * 97;
    brush.seed(seed);

    const pending = [];
    for (const page of pack(items, scale)) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.clearColor(0, 0, 0, 0);
      gl.clear(gl.COLOR_BUFFER_BIT);
      brush.push();
      brush.translate(-SIZE / 2, -SIZE / 2);
      brush.noFill();
      brush.noHatch();
      page.forEach((item) => drawItem(item, scale));
      brush.pop();
      brush.render();
      // Read the shared canvas back once, then cut each drawing out of that copy.
      const used = Math.max(...page.map((item) => item.ay + item.ph));
      const sheet = document.createElement("canvas");
      sheet.width = SIZE;
      sheet.height = used;
      sheet.getContext("2d").drawImage(glCanvas, 0, 0, SIZE, used, 0, 0, SIZE, used);
      page.forEach((item) => {
        const cut = document.createElement("canvas");
        cut.width = item.pw;
        cut.height = item.ph;
        cut.getContext("2d").drawImage(sheet, item.ax, item.ay, item.pw, item.ph, 0, 0, item.pw, item.ph);
        pending.push(toBlobUrl(cut).then((url) => (item.url = url)));
      });
    }
    await Promise.all(pending);
    if (items.some((item) => !item.url)) return false;

    // Place each drawing straight after its shape so paint order and group animations are kept.
    items.forEach((item, index) => {
      const { el } = item;
      const group = document.createElementNS(NS, "g");
      group.setAttribute("class", `ink ${el.getAttribute("class") || ""}`.trim());
      ["style", "transform", "opacity"].forEach((name) => el.hasAttribute(name) && group.setAttribute(name, el.getAttribute(name)));
      group.style.setProperty("--k", (index / items.length).toFixed(3));
      const image = document.createElementNS(NS, "image");
      image.setAttribute("href", item.url);
      image.setAttribute("x", item.x);
      image.setAttribute("y", item.y);
      image.setAttribute("width", item.pw / scale);
      image.setAttribute("height", item.ph / scale);
      image.setAttribute("preserveAspectRatio", "none");
      group.append(image);
      el.after(group);
      el.classList.add("inked");
    });
    return true;
  }

  // Ink each illustration shortly before it scrolls into view, one at a time.
  const queue = [];
  let working = false;
  async function work() {
    if (working) return;
    working = true;
    while (queue.length) {
      // Never draw while a services row is opening or closing: it would make the movement stutter.
      while (document.querySelector(".is-moving")) await new Promise((resolve) => setTimeout(resolve, 80));
      const svg = queue.shift();
      try {
        if (!glCanvas) setup();
        if (await ink(svg)) {
          svg.classList.add("is-inked");
          if (root.dataset.motion !== "off" && !svg.closest(".story-scene")) svg.classList.add("ink-in");
          watcher.unobserve(svg);
        } else {
          delete svg.dataset.ink; // could not be measured yet: try again when it shows
        }
      } catch (error) {
        // Fall back to the clean SVG strokes everywhere that has not been inked yet.
        root.classList.remove("ink-on");
        watcher.disconnect();
        queue.length = 0;
        console.warn("Ink layer disabled:", error);
      }
      await new Promise((resolve) => requestAnimationFrame(resolve));
    }
    working = false;
  }
  const watcher = new IntersectionObserver(
    (entries) =>
      entries.forEach(({ target, isIntersecting }) => {
        if (!isIntersecting) return;
        // A closed row stands in for the illustrations inside it.
        const found = target.matches("svg") ? [target] : targets.filter((svg) => target.contains(svg));
        found.forEach((svg) => {
          if (svg.dataset.ink) return;
          svg.dataset.ink = "queued";
          queue.push(svg);
        });
        work();
      }),
    { rootMargin: "500px 0px" },
  );
  root.classList.add("ink-on");
  targets.forEach((svg) => {
    watcher.observe(svg);
    const row = svg.closest("details");
    if (row) watcher.observe(row);
  });
})();
