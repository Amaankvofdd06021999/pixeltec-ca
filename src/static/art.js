/* Drives the animated illustrations. See the header of art.css for the values set here. */
(() => {
  "use strict";
  const arts = [...document.querySelectorAll(".art")];
  if (!arts.length) return;
  const root = document.documentElement;
  const off = () => root.dataset.motion === "off";
  const clamp = (n) => Math.max(0, Math.min(1, n));

  // Illustrations with moving parts drawn by the SVG itself only run while visible.
  function setPlaying(art) {
    if (!art.pauseAnimations) return;
    const paused = art.classList.contains("art-motion") && art.classList.contains("is-on");
    if (art.classList.contains("in-view") && !off() && !paused) art.unpauseAnimations();
    else art.pauseAnimations();
  }

  let queued = false;
  function schedule() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(update);
  }
  function update() {
    queued = false;
    const height = innerHeight;
    arts.forEach((art) => {
      const box = art.getBoundingClientRect();
      if (!box.height) return;
      const still = off();
      // --p: 0 as the top edge enters at the bottom of the screen, 1 as the bottom edge leaves.
      const p = still ? 0.5 : clamp((height - box.top) / (height + box.height));
      // --b: 0 until 15% of it is on screen, 1 once 85% is.
      const b = still ? 1 : clamp(((height - box.top) / box.height - 0.15) / 0.7);
      art.style.setProperty("--p", p.toFixed(3));
      art.style.setProperty("--b", b.toFixed(3));
    });
  }

  const watcher = new IntersectionObserver(
    (entries) =>
      entries.forEach(({ target, isIntersecting }) => {
        target.classList.toggle("in-view", isIntersecting);
        setPlaying(target);
      }),
    { threshold: 0.12 },
  );

  arts.forEach((art) => {
    watcher.observe(art);
    setPlaying(art);
    art.addEventListener("pointermove", (event) => {
      if (off() || event.pointerType === "touch") return;
      const box = art.getBoundingClientRect();
      art.style.setProperty("--mx", (((event.clientX - box.left) / box.width) * 2 - 1).toFixed(2));
      art.style.setProperty("--my", (((event.clientY - box.top) / box.height) * 2 - 1).toFixed(2));
    });
    art.addEventListener("pointerleave", () => {
      art.style.setProperty("--mx", "0");
      art.style.setProperty("--my", "0");
    });
    art.addEventListener("click", () => {
      art.classList.toggle("is-on");
      art.classList.remove("poke");
      void art.getBoundingClientRect(); // restart the one-shot animation
      art.classList.add("poke");
      setPlaying(art);
    });
  });

  new MutationObserver(() => {
    arts.forEach(setPlaying);
    schedule();
  }).observe(root, { attributes: true, attributeFilter: ["data-motion"] });
  // Opening an accordion row or changing story scene can reveal an illustration without a scroll.
  document.addEventListener("toggle", schedule, true);
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule, { passive: true });
  schedule();
})();
