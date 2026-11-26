/* Pixel dissolves.

   1. Bands: an element with data-pixel-reveal that is below the fold when the page loads is covered in
      paper, and the cover dissolves away cell by cell as the band scrolls into view.
   2. Pages: a click on a link to another page of this site covers the page in paper pixels, then
      navigates. The next page starts under a solid cover (added in the head from a session flag) that
      dissolves away once it has loaded.

   The cover is a canvas drawn at one pixel per 16px cell and scaled up by CSS, so it costs almost
   nothing. Both effects stand down for prefers-reduced-motion and the footer motion switch. Without
   JavaScript nothing is covered. */
(() => {
  "use strict";
  const root = document.documentElement;
  const CELL = 16;
  const FLAG = "pixeltec-dissolve";
  const paper = () => getComputedStyle(root).getPropertyValue("--paper").trim() || "#faf7ec";
  const off = () => root.dataset.motion === "off" || matchMedia("(prefers-reduced-motion: reduce)").matches;

  // A small seeded shuffle, so every run flips its cells in a different but even order.
  function order(count, seed) {
    const out = new Uint32Array(count);
    for (let i = 0; i < count; i++) out[i] = i;
    let a = seed >>> 0;
    const rand = () => {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    for (let i = count - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      const t = out[i];
      out[i] = out[j];
      out[j] = t;
    }
    return out;
  }
  const ease = { out: (p) => 1 - (1 - p) ** 3, inOut: (p) => (p < 0.5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2) };

  // Sizes the backing store to one pixel per cell; keeps the pixels when resuming at the same size.
  function fit(canvas, keep) {
    const box = canvas.getBoundingClientRect();
    const w = Math.max(1, Math.ceil(box.width / CELL));
    const h = Math.max(1, Math.ceil(box.height / CELL));
    const kept = keep && canvas.width === w && canvas.height === h;
    if (!kept) {
      canvas.width = w;
      canvas.height = h;
    }
    return kept;
  }
  function paintSolid(canvas) {
    fit(canvas, false);
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = paper();
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }
  function release(canvas) {
    canvas.width = 0;
    canvas.height = 0;
  }
  /* mode "cover" fills cells in until solid; "clear" removes them from a solid fill. Resolves when done
     or when the signal aborts (the canvas is then left as it is). */
  function dissolve(canvas, mode, duration, curve, signal, resume) {
    return new Promise((resolve) => {
      if (signal && signal.aborted) return resolve();
      const kept = fit(canvas, resume);
      const ctx = canvas.getContext("2d");
      const cols = canvas.width;
      const rows = canvas.height;
      const total = cols * rows;
      const cells = order(total, Date.now());
      ctx.fillStyle = paper();
      if (!kept) {
        if (mode === "clear") ctx.fillRect(0, 0, cols, rows);
        else ctx.clearRect(0, 0, cols, rows);
      }
      const t0 = performance.now();
      let done = 0;
      let frame = 0;
      const stop = () => {
        cancelAnimationFrame(frame);
        resolve();
      };
      if (signal) signal.addEventListener("abort", stop, { once: true });
      const step = (now) => {
        const p = duration > 0 ? Math.min(1, (now - t0) / duration) : 1;
        const target = Math.round(total * ease[curve](p));
        for (; done < target; done++) {
          const x = cells[done] % cols;
          const y = Math.floor(cells[done] / cols);
          if (mode === "clear") ctx.clearRect(x, y, 1, 1);
          else ctx.fillRect(x, y, 1, 1);
        }
        if (done < total) {
          frame = requestAnimationFrame(step);
          return;
        }
        if (signal) signal.removeEventListener("abort", stop);
        if (mode === "cover") ctx.fillRect(0, 0, cols, rows);
        else ctx.clearRect(0, 0, cols, rows);
        resolve();
      };
      frame = requestAnimationFrame(step);
    });
  }
  function canvasIn(parent, cls) {
    const canvas = document.createElement("canvas");
    canvas.className = cls;
    canvas.setAttribute("aria-hidden", "true");
    parent.append(canvas);
    return canvas;
  }

  /* ---- 1. Bands ---- */
  document.querySelectorAll("[data-pixel-reveal]").forEach((band) => {
    if (off() || band.getBoundingClientRect().top < innerHeight) return;
    const canvas = canvasIn(band, "pixel-cover");
    paintSolid(canvas);
    const controller = new AbortController();
    let started = false;
    const finish = () => {
      controller.abort();
      watcher.disconnect();
      clearTimeout(safety);
      canvas.remove();
    };
    const start = () => {
      if (started) return;
      started = true;
      watcher.disconnect();
      clearTimeout(safety);
      if (off()) return finish();
      dissolve(canvas, "clear", 720, "out", controller.signal, true).then(() => !controller.signal.aborted && finish());
    };
    const watcher = new IntersectionObserver((entries) => entries.some((e) => e.isIntersecting) && start(), {
      rootMargin: "0px 0px -5% 0px",
    });
    watcher.observe(band);
    band.addEventListener("focusin", finish, { once: true });
    // Never leave a band covered: if it is on screen soon after loading, clear it anyway.
    const safety = setTimeout(() => {
      const box = band.getBoundingClientRect();
      if (box.top < innerHeight && box.bottom > 0) start();
    }, 800);
  });

  /* ---- 2. Pages ---- */
  const sheet = document.createElement("div");
  sheet.className = "pixel-page";
  sheet.setAttribute("aria-hidden", "true");
  const pageCanvas = canvasIn(sheet, "pixel-cover");
  document.body.append(sheet);
  let leaving = null;

  // The page being entered: clear the cover the head script asked for.
  try {
    sessionStorage.removeItem(FLAG);
  } catch (e) {}
  if (root.classList.contains("pixel-in")) {
    if (off() || root.classList.contains("loading")) {
      root.classList.remove("pixel-in");
    } else {
      sheet.classList.add("is-on");
      paintSolid(pageCanvas);
      root.classList.remove("pixel-in"); // the canvas now holds the cover
      dissolve(pageCanvas, "clear", 300, "inOut").then(() => {
        sheet.classList.remove("is-on");
        release(pageCanvas);
      });
    }
  }

  // Which clicks lead to another page of this site.
  function pageTarget(event, a) {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return null;
    const href = a.getAttribute("href");
    if (!href || href.startsWith("#") || a.hasAttribute("download")) return null;
    const target = a.getAttribute("target");
    if (target && target !== "_self") return null;
    let url;
    try {
      url = new URL(href, location.href);
    } catch (e) {
      return null;
    }
    if (!/^https?:$/.test(url.protocol) || url.origin !== location.origin) return null;
    const same = (s) => s.replace(/(.)\/+$/, "$1");
    if (same(url.pathname) === same(location.pathname)) return null;
    if (/\.[a-z0-9]+$/i.test(url.pathname) && !/\.html$/i.test(url.pathname)) return null;
    return url.href;
  }
  addEventListener(
    "click",
    (event) => {
      const a = event.target instanceof Element ? event.target.closest("a") : null;
      if (!a || off() || leaving) return;
      const href = pageTarget(event, a);
      if (!href) return;
      event.preventDefault();
      leaving = new AbortController();
      try {
        sessionStorage.setItem(FLAG, "1");
      } catch (e) {}
      sheet.classList.add("is-on");
      dissolve(pageCanvas, "cover", 340, "inOut", leaving.signal).then(() => {
        if (!leaving.signal.aborted) location.href = href;
      });
      // If the browser does not leave (a blocked navigation), uncover again.
      setTimeout(() => {
        if (!leaving) return;
        leaving.abort();
        leaving = null;
        dissolve(pageCanvas, "clear", 250, "out").then(() => {
          sheet.classList.remove("is-on");
          release(pageCanvas);
        });
      }, 3000);
    },
    true,
  );
  // Coming back through the history cache: nothing should be covered.
  addEventListener("pageshow", (event) => {
    if (!event.persisted) return;
    if (leaving) leaving.abort();
    leaving = null;
    sheet.classList.remove("is-on");
    release(pageCanvas);
  });
})();
