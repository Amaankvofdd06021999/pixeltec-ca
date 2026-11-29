"use strict";
// Home intro: the head script adds .loading before first paint; lift the loader once it has played.
if (document.documentElement.classList.contains("loading")) {
  try {
    sessionStorage.setItem("pixeltec-intro", "1");
  } catch {}
  setTimeout(() => document.documentElement.classList.add("loader-out"), 1650);
  setTimeout(() => document.documentElement.classList.remove("loading", "loader-out"), 2350);
}
const $ = (s, root = document) => root.querySelector(s),
  $$ = (s, root = document) => [...root.querySelectorAll(s)];
const preference = matchMedia("(prefers-reduced-motion: reduce)");
let reduced = preference.matches;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const toggle = $("#motion-toggle");
function setMotion() {
  document.documentElement.classList.toggle("no-motion", reduced);
  document.documentElement.dataset.motion = reduced ? "off" : "on";
  if (toggle) {
    toggle.textContent = "Motion: " + (reduced ? "off" : "on");
    toggle.setAttribute("aria-pressed", String(reduced));
  }
  if (reduced)
    $$(".sketch path").forEach((p) => {
      p.getAnimations().forEach((a) => a.cancel());
      p.style.strokeDashoffset = "0";
    });
  schedule();
}
toggle?.addEventListener("click", () => {
  reduced = !reduced;
  setMotion();
});
preference.addEventListener("change", (e) => {
  reduced = e.matches;
  setMotion();
});
$$("[data-year]").forEach((e) => (e.textContent = new Date().getFullYear()));
// The header is sticky. Its height is shared with CSS so anchors, the process story and the phone
// menu start just below it.
const siteHeader = $(".site-header");
function measureHeader() {
  if (siteHeader) document.documentElement.style.setProperty("--header-h", `${siteHeader.offsetHeight}px`);
}
measureHeader();
addEventListener("resize", measureHeader, { passive: true });
if (document.fonts) document.fonts.ready.then(measureHeader);
const menu = $("#mobile-menu"),
  menuButton = $(".menu-toggle");
function closeMenu() {
  if (!menuButton) return;
  menuButton.setAttribute("aria-expanded", "false");
  menuButton.querySelector("span").textContent = "+";
  menu.hidden = true;
}
menuButton?.addEventListener("click", () => {
  const open = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!open));
  menuButton.querySelector("span").textContent = open ? "+" : "−";
  menu.hidden = open;
});
menu?.querySelectorAll("a").forEach((a) => a.addEventListener("click", closeMenu));
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && menuButton?.getAttribute("aria-expanded") === "true") {
    closeMenu();
    menuButton.focus();
  }
});

// Subtle duplicate pencil lines retain an imperfect, hand-drawn edge in every browser.
$$(".sketch .ink").forEach((g) => {
  const paths = $$("path", g).filter((p) => !p.closest(".face") && !p.classList.contains("eye"));
  paths.forEach((p, i) => {
    if (i % 3 !== 0) return;
    const clone = p.cloneNode(false);
    clone.removeAttribute("class");
    clone.classList.add("pencil-shadow");
    clone.setAttribute("fill", "none");
    clone.setAttribute("stroke-width", "1");
    clone.setAttribute("transform", `translate(${i % 2 ? 1.7 : -1.3},${i % 3 ? -0.8 : 1.2})`);
    clone.setAttribute("aria-hidden", "true");
    p.parentNode.insertBefore(clone, p);
  });
});
function drawSketch(el, duration = 1600) {
  // Inked illustrations (ink.js) fade their pencil lines in instead.
  if (reduced || document.documentElement.classList.contains("ink-on")) return;
  $$("path", el)
    .filter((p) => !p.classList.contains("eye") && !p.closest(".no-draw"))
    .forEach((path, i) => {
      let length;
      try {
        length = path.getTotalLength();
      } catch {
        return;
      }
      if (length < 8) return;
      path.getAnimations().forEach((a) => a.cancel());
      path.animate(
        [
          { strokeDasharray: `${length} ${length}`, strokeDashoffset: length },
          { strokeDasharray: `${length} ${length}`, strokeDashoffset: 0 },
        ],
        {
          duration: duration + (i % 6) * 90,
          delay: (i % 5) * 35,
          easing: "cubic-bezier(.22,.6,.3,1)",
          fill: "none",
        },
      );
    });
}
const revealObserver = new IntersectionObserver(
  (entries) =>
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        drawSketch(entry.target);
        revealObserver.unobserve(entry.target);
      }
    }),
  { threshold: 0.25 },
);
$$("[data-sketch]").forEach((el) => revealObserver.observe(el));
const heroArt = $(".hero-figure");

// Scroll changes drawing progress as well as composition; reversing scroll reverses the sequence.
const story = $(".story"),
  scenes = $$("[data-scene]"),
  storyCopies = $$("[data-story-copy]"),
  dots = $$("[data-story-dot]");
const storyPaths = scenes.map((scene) =>
  $$("path", scene)
    .filter((p) => !p.closest(".no-draw"))
    .map((p) => {
    let len = 0;
    try {
      len = p.getTotalLength();
    } catch {}
    return { p, len };
  }),
);
const manifesto = $(".word-reveal");
let words = [];
if (manifesto) {
  const walk = document.createTreeWalker(manifesto, NodeFilter.SHOW_TEXT);
  const textNodes = [];
  let n;
  while ((n = walk.nextNode())) textNodes.push(n);
  textNodes.forEach((node) => {
    const frag = document.createDocumentFragment();
    node.textContent.split(/(\s+)/).forEach((text) => {
      if (!text.trim()) {
        frag.append(document.createTextNode(text));
        return;
      }
      const span = document.createElement("span");
      span.className = "word";
      span.textContent = text;
      frag.append(span);
    });
    node.replaceWith(frag);
  });
  words = $$(".word", manifesto);
}
let queued = false;
function schedule() {
  if (!queued) {
    queued = true;
    requestAnimationFrame(updateScroll);
  }
}
function updateScroll() {
  if (serviceRows.length) updateServices();
  queued = false;
  const vh = innerHeight;
  if (manifesto) {
    const r = manifesto.getBoundingClientRect();
    const p = clamp((vh * 0.88 - r.top) / (vh * 0.55));
    words.forEach((w, i) => w.classList.toggle("lit", reduced || p > (i / words.length) * 0.85));
  }
  if (story) {
    const r = story.getBoundingClientRect();
    const distance = Math.max(1, story.offsetHeight - vh);
    const progress = clamp(-r.top / distance);
    const count = scenes.length;
    const segment = Math.min(count - 1, Math.floor(progress * count));
    const local = clamp(progress * count - segment);
    story.dataset.scrollStage = String(segment + 1);
    story.style.setProperty("--story-progress", progress);
    scenes.forEach((s, i) => {
      s.classList.toggle("active", i === segment);
      s.setAttribute("aria-hidden", String(i !== segment));
      storyCopies[i].classList.toggle("active", i === segment);
      storyCopies[i].setAttribute("aria-hidden", String(i !== segment));
      dots[i].classList.toggle("active", i === segment);
    });
    storyPaths[segment].forEach(({ p, len }, i) => {
      if (len < 8) return;
      const draw = reduced ? 1 : clamp(0.2 + local * 2.1 - (i % 5) * 0.035);
      p.style.strokeDasharray = `${len} ${len}`;
      p.style.strokeDashoffset = String(len * (1 - draw));
    });
    scenes[segment].style.setProperty("--draw", String(reduced ? 1 : clamp(0.2 + local * 2.1)));
  }
}
addEventListener("scroll", schedule, { passive: true });
addEventListener("resize", schedule, { passive: true });
setMotion();

// Services open as the page scrolls over them. A row is open once its heading has crossed a line
// just below the middle of the screen, and closes again when the heading drops back under it.
// Everything that changes height is therefore below the heading being read, so the scroll position
// never has to be corrected while the visitor is scrolling. Each row's height is animated here,
// which works in every browser.
const serviceRows = $$(".svc");
const serviceState = new Map();
const SERVICE_LINE = 0.56; // share of the screen height
// A gentle start, so the first frames of a row opening are never a lurch. Taller panels take
// longer, so they move at about the same speed as short ones.
const serviceTiming = (distance) => ({
  duration: Math.max(600, Math.min(1000, Math.abs(distance) * 1.2)),
  easing: "cubic-bezier(0.4, 0, 0.2, 1)",
  fill: "both",
});
function closedHeight(row) {
  const style = getComputedStyle(row);
  const borders = parseFloat(style.borderTopWidth) + parseFloat(style.borderBottomWidth);
  return row.querySelector("summary").getBoundingClientRect().height + borders;
}
function settleService(row) {
  const state = serviceState.get(row);
  if (state.anim) state.anim.cancel();
  state.anim = null;
  row.classList.remove("is-moving", "is-closing");
  if (!state.want) row.open = false;
}
// Returns the height the row gains (or loses) once it has finished.
function setService(row, open, animate = true) {
  const state = serviceState.get(row);
  if (state.want === open) return 0;
  const from = row.getBoundingClientRect().height;
  if (state.anim) state.anim.cancel();
  state.anim = null;
  state.want = open;
  row.open = true; // the panel has to be laid out to be measured, and to be seen while it closes
  const to = open ? row.getBoundingClientRect().height : closedHeight(row);
  row.classList.toggle("is-closing", !open);
  if (!animate || reduced || Math.abs(to - from) < 1) {
    settleService(row);
    return to - from;
  }
  row.classList.add("is-moving");
  state.to = to;
  state.anim = row.animate({ height: [from + "px", to + "px"] }, serviceTiming(to - from));
  state.anim.onfinish = () => settleService(row);
  return to - from;
}
function updateServices() {
  const vh = innerHeight;
  const line = vh * SERVICE_LINE;
  let pending = 0; // height still to arrive from rows above that are part-way through opening or closing
  let correction = 0;
  serviceRows.forEach((row) => {
    const state = serviceState.get(row);
    const box = row.getBoundingClientRect();
    const top = box.top - correction;
    const above = top + box.height <= 0;
    const below = top >= vh;
    if (above || below) delete row.dataset.manual;
    const want = top + pending <= line;
    if (want !== state.want && !row.dataset.manual) {
      // Off screen there is nothing to watch, so the row changes at once. This only happens after
      // a jump (a link, the End key, a restored scroll position), never during ordinary scrolling.
      if (above) correction += setService(row, true, false);
      else setService(row, want, !below);
    }
    if (state.anim) pending += state.to - row.getBoundingClientRect().height;
  });
  if (correction) scrollBy({ top: correction, behavior: "instant" });
}
// The browser's own scroll anchoring would double that one correction, so it is switched off here.
if (serviceRows.length) document.documentElement.style.overflowAnchor = "none";
serviceRows.forEach((row) => {
  const state = { want: row.open, anim: null, to: 0 };
  serviceState.set(row, state);
  row.removeAttribute("name"); // rows are managed here instead of by the browser's one-open rule
  row.querySelector("summary").addEventListener("click", (event) => {
    event.preventDefault();
    row.dataset.manual = "1"; // opened or closed by hand: leave it alone until it is off screen
    setService(row, !state.want);
  });
  // Opened by the browser itself, for example by find-in-page.
  row.addEventListener("toggle", () => {
    if (state.anim || state.want === row.open) return;
    state.want = row.open;
    row.dataset.manual = "1";
  });
});
if (serviceRows.length) schedule();

const filterButtons = $$("[data-filter]");
filterButtons.forEach((button) =>
  button.addEventListener("click", () => {
    const category = button.dataset.filter;
    filterButtons.forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
    let count = 0;
    $$("[data-category]").forEach((card) => {
      card.hidden = category !== "all" && category !== card.dataset.category;
      if (!card.hidden) count++;
    });
    const status = $(".filter-status");
    if (status)
      status.textContent = count + " concept " + (count === 1 ? "shown" : "studies shown");
  }),
);

// Build a reviewable draft locally. No submissions or external requests occur here.
const form = $("#contact-form");
let inquiry = "";
if (form) {
  const params = new URLSearchParams(location.search);
  const service = params.get("service");
  const match = $$("[data-service]", form).find((e) => e.dataset.service === service);
  if (match) match.checked = true;
  // A link from a pricing card or the Discovery Sprint names the package in the brief.
  let choices = {};
  try {
    choices = JSON.parse(form.dataset.choices || "{}");
  } catch {}
  const picked = choices[params.get("package") || params.get("offer")] || "";
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const selected = data.getAll("services");
    inquiry = `Hello Pixeltec,\n\nI'm ${data.get("name")}.\nEmail: ${data.get("email")}\nCompany / website: ${data.get("company")}\n\nI need: ${selected.join(", ") || "Not sure yet"}.\n${picked ? `Package: ${picked}\n` : ""}Budget: ${data.get("budget")}\nTimeline: ${data.get("timing")}\n\n${data.get("message") || "Happy to explain on a call."}\n\nLooking forward to talking,\n${data.get("name")}`;
    $("#prepared-inquiry").value = inquiry;
    $("#email-draft").href =
      "mailto:hi@pixeltec.ca?subject=" +
      encodeURIComponent("Project brief — " + data.get("name")) +
      "&body=" +
      encodeURIComponent(inquiry);
    $("#inquiry-result").hidden = false;
    $("#inquiry-result").scrollIntoView({
      behavior: reduced ? "auto" : "smooth",
      block: "nearest",
    });
  });
  $(".copy-brief").addEventListener("click", async () => {
    const status = $(".copy-status");
    try {
      await navigator.clipboard.writeText(inquiry);
      status.textContent = "Copied. Paste it into an email to hi@pixeltec.ca.";
    } catch {
      $("#prepared-inquiry").focus();
      $("#prepared-inquiry").select();
      status.textContent = "Select and copy the prepared inquiry below.";
    }
  });
}

// Pricing: the currency toggle (both amounts are in the HTML; the choice is remembered) and the
// service tabs (every panel is in the HTML; ?service= picks one).
const currencyButtons = $$("[data-currency]");
function setCurrency(code) {
  document.documentElement.dataset.currency = code;
  currencyButtons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.currency === code)));
  try {
    localStorage.setItem("pixeltec-currency", code);
  } catch (e) {}
}
// Every page with a price shows the remembered currency, CAD by default (also without JavaScript).
if ($("[data-cur]")) {
  let saved = "CAD";
  try {
    saved = localStorage.getItem("pixeltec-currency") || saved;
  } catch (e) {}
  setCurrency(saved === "USD" ? "USD" : "CAD");
  currencyButtons.forEach((b) => b.addEventListener("click", () => setCurrency(b.dataset.currency)));
}
const priceTabs = $$("[role=tab][data-tab]");
function selectTab(tab, focus) {
  priceTabs.forEach((t) => {
    const on = t === tab;
    t.setAttribute("aria-selected", String(on));
    t.tabIndex = on ? 0 : -1;
    const panel = $(`[data-panel="${t.dataset.tab}"]`);
    if (panel) panel.hidden = !on;
  });
  if (focus) tab.focus();
  if (location.pathname.startsWith("/pricing")) history.replaceState(null, "", `${location.pathname}?service=${tab.dataset.tab}${location.hash}`);
}
if (priceTabs.length) {
  const wanted = new URLSearchParams(location.search).get("service");
  const initial = priceTabs.find((t) => t.dataset.tab === wanted);
  if (initial) selectTab(initial, false);
  priceTabs.forEach((tab, i) => {
    tab.addEventListener("click", () => selectTab(tab, false));
    tab.addEventListener("keydown", (e) => {
      const move = { ArrowRight: 1, ArrowLeft: -1, Home: -i, End: priceTabs.length - 1 - i }[e.key];
      if (move === undefined) return;
      e.preventDefault();
      selectTab(priceTabs[(i + move + priceTabs.length) % priceTabs.length], true);
    });
  });
}

// The wordmark at the foot of every page is sized to span the full width exactly.
const footerMark = $(".footer-mark .logo-word");
function fitMark() {
  if (!footerMark) return;
  footerMark.style.fontSize = "100px";
  const width = footerMark.getBoundingClientRect().width;
  const box = footerMark.parentElement;
  const style = getComputedStyle(box);
  const room = box.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
  if (width) footerMark.style.fontSize = `${Math.floor((100 * room) / width)}px`;
}
fitMark();
addEventListener("resize", fitMark, { passive: true });
if (document.fonts) document.fonts.ready.then(fitMark);
