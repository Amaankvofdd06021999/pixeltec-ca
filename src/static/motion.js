/* Original Pixeltec motion. Readable source intentionally shipped without minification. */
(() => {
  "use strict";
  const all = (s) => [...document.querySelectorAll(s)];
  const one = (s) => document.querySelector(s);
  const limit = (n, a = 0, b = 1) => Math.max(a, Math.min(b, n));
  const off = () => document.documentElement.dataset.motion === "off";
  const fine = matchMedia("(pointer:fine)");
  const progress = document.createElement("div");
  progress.className = "ink-progress";
  progress.setAttribute("aria-hidden", "true");
  document.body.prepend(progress);
  const mascot = one(".hero-mascot"),
    hero = one(".hero");
  const cable = one(".hero-mascot .cable-ink");
  const cableLength = cable ? cable.getTotalLength() : 0;
  const chapters = all(".process-chapter"),
    banners = all(".contact-banner");
  let queued = false;
  function schedule() {
    if (!queued) {
      queued = true;
      requestAnimationFrame(render);
    }
  }
  function render() {
    queued = false;
    const height = innerHeight,
      pageLength = document.documentElement.scrollHeight - height;
    progress.style.transform = `scaleX(${limit(scrollY / Math.max(1, pageLength))})`;
    if (mascot) {
      const edge = hero.getBoundingClientRect().bottom;
      // Legs swing gently while the hero's bottom edge, where the character sits, is on screen.
      const p = off() ? 0 : limit(1 - edge / height);
      const swing = Math.sin(p * Math.PI * 3) * 7;
      mascot.querySelector(".left-leg").style.transform = `rotate(${swing}deg)`;
      mascot.querySelector(".right-leg").style.transform = `rotate(${-swing * 0.8}deg)`;
      // The power cable draws itself down into the next section as that edge scrolls up.
      const amount = off() ? 1 : limit((height * 1.02 - edge) / (height * 0.5));
      cable.style.strokeDasharray = `${cableLength}`;
      cable.style.strokeDashoffset = String(cableLength * (1 - amount));
      hero.dataset.drawProgress = amount.toFixed(2);
    }
    chapters.forEach((ch) => {
      const r = ch.getBoundingClientRect(),
        p = limit((height - r.top) / (height + r.height));
      ch.style.setProperty("--chapter-progress", off() ? "1" : String(limit(p * 1.5)));
      ch.style.setProperty("--chapter-y", off() ? "0px" : `${(p - 0.5) * -35}px`);
    });
    banners.forEach((b) => {
      const r = b.getBoundingClientRect(),
        p = limit((height - r.top) / (height + r.height));
      b.style.setProperty("--launch-x", off() ? "0px" : `${p * 65}px`);
      b.style.setProperty("--launch-y", off() ? "0px" : `${p * -50}px`);
    });
  }
  // Observe only content not already visible: nothing depends on JS to be readable.
  const entrance = new IntersectionObserver(
    (entries) =>
      entries.forEach(({ isIntersecting, target }) => {
        if (isIntersecting) {
          target.classList.remove("is-waiting");
          target.classList.add("is-visible");
          entrance.unobserve(target);
        }
      }),
    { threshold: 0.12 },
  );
  all(
    ".section-heading, .svc, .case, .article-card, .step-grid article, .three-columns article, .deliverables article, .role-grid, .output, .pkg, .bundle, .care, .sprint, .footer-mark",
  ).forEach((el, i) => {
    el.classList.add("motion-enter");
    el.style.setProperty("--reveal-delay", `${(i % 3) * 65}ms`);
    if (el.getBoundingClientRect().top > innerHeight && !off()) el.classList.add("is-waiting");
    entrance.observe(el);
  });
  // Pointer expression uses the original SVG face, not a replacement cursor.
  hero?.addEventListener("pointermove", (e) => {
    if (off() || !fine.matches) return;
    const r = mascot.getBoundingClientRect();
    mascot.style.setProperty(
      "--look-x",
      `${limit((e.clientX - r.left - r.width / 2) / r.width, -1, 1) * 5}px`,
    );
    mascot.style.setProperty(
      "--look-y",
      `${limit((e.clientY - r.top - r.height / 2) / r.height, -1, 1) * 4}px`,
    );
  });
  hero?.addEventListener("pointerleave", () => {
    mascot.style.setProperty("--look-x", "0px");
    mascot.style.setProperty("--look-y", "0px");
  });
  // Every character waves and blinks when the pointer reaches it, or when it is tapped.
  const greetTimers = new WeakMap();
  function greet(svg) {
    if (off()) return;
    clearTimeout(greetTimers.get(svg));
    svg.classList.remove("waving");
    requestAnimationFrame(() => requestAnimationFrame(() => svg.classList.add("waving")));
    greetTimers.set(svg, setTimeout(() => svg.classList.remove("waving"), 2700));
  }
  all("svg.hero-mascot, svg.character:not(.asleep)").forEach((svg) => {
    const body = svg.querySelector(".computer-body") || svg;
    body.addEventListener("pointerenter", () => greet(svg));
    svg.addEventListener("click", () => greet(svg));
  });
  // One greeting after the page settles.
  if (mascot && !off()) setTimeout(() => greet(mascot), document.documentElement.classList.contains("loading") ? 3200 : 1100);
  new MutationObserver(() => {
    if (off()) {
      all(".is-waiting").forEach((e) => e.classList.remove("is-waiting"));
      mascot?.classList.remove("waving");
    }
    schedule();
  }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-motion"] });
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule, { passive: true });
  schedule();
})();
