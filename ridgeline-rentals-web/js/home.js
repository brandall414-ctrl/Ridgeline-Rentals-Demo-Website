/* ==========================================================================
   Trailside Rentals — homepage motion
   Photos never move with the scroll. The only things that move are the
   carabiner rail on the left and the slow photo ring, which turns by itself
   and can be dragged.
   ========================================================================== */
(function () {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = (t) => 1 - Math.pow(1 - t, 3);
  const smooth = (t) => t * t * (3 - 2 * t);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const cfg = window.TRAILSIDE;
  let W = innerWidth, H = innerHeight, Y = scrollY, mobile = W <= 760;

  /* ---------- static fills ---------- */
  if (cfg) {
    const item = (id) => cfg.items.find((i) => i.id === id);
    $$("[data-price]").forEach((el) => { const [id, d] = el.dataset.price.split(":"); const it = item(id); if (it) el.textContent = "$" + cfg.priceFor(it, Number(d)); });
    $$("[data-extra]").forEach((el) => { const it = item(el.dataset.extra); if (it) el.textContent = "$" + it.extraDay; });
  }
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  /* ---------- nav ---------- */
  const nav = $("#h-nav");
  const tones = $$("[data-tone]");
  const menuBtn = $(".h-menu-btn"), menu = $("#h-menu");
  const setMenu = (open) => { menuBtn.setAttribute("aria-expanded", String(open)); menu.hidden = !open; };
  menuBtn.addEventListener("click", () => setMenu(menuBtn.getAttribute("aria-expanded") !== "true"));
  menu.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });
  function updateNav() {
    nav.classList.toggle("is-scrolled", Y > 8);
    const probe = 26;
    let tone = "light";
    for (const s of tones) { const r = s.getBoundingClientRect(); if (r.top <= probe && r.bottom > probe) { tone = s.dataset.tone; break; } }
    nav.classList.toggle("is-dark", tone === "dark");
    nav.classList.toggle("is-gray", tone === "gray");
  }

  /* ---------- map: loads by itself on a computer, on tap on a phone or slow connection ---------- */
  const mapFrame = $("#map-frame"), mapBtn = $("#map-load"), mapSeg = $(".loc__seg");
  const showMap = (view) => { mapFrame.src = mapFrame.getAttribute("data-" + view); mapBtn.hidden = true; mapSeg.hidden = false; };
  mapBtn.addEventListener("click", () => showMap("trailhead"));
  const net = navigator.connection || {};
  if (fine && !mobile && !net.saveData && !/2g|3g/.test(net.effectiveType || "")) {
    const mio = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { mio.disconnect(); if (!mapFrame.src) showMap("trailhead"); } }, { rootMargin: "300px" });
    mio.observe(mapFrame);
  }
  $$("[data-map]").forEach((b) => b.addEventListener("click", () => {
    showMap(b.dataset.map);
    $$("[data-map]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
  }));

  /* ======================================================================
     The rail: cable, bolts, two carabiners
     ====================================================================== */
  const svgNS = "http://www.w3.org/2000/svg";
  const rail = { root: $("#rail-root"), cable: $("#cable"), twist: $("#cable-twist"), bolts: $("#bolts"),
    a: $("#biner-a"), b: $("#biner-b"), armA: $("#arm-a"), armB: $("#arm-b"), tether: $("#tether"), pouch: $("#pouch") };
  const pitches = $$("[data-pitch]").slice(1);
  let boltDocY = [], boltEls = [];
  const biners = [{ el: rail.a, t: 0, pop: 0, last: null }, { el: rail.b, t: 0, pop: 0, last: null }];
  let introStart = null;

  function buildBolts() {
    rail.bolts.innerHTML = "";
    boltEls = pitches.map(() => {
      const g = document.createElementNS(svgNS, "g");
      g.innerHTML = `<g class="bolt__in"><rect class="bolt__plate" x="-16" y="-15" width="10" height="30" rx="3"/><circle class="bolt__hole" cx="-11" cy="-8" r="1.7"/><circle class="bolt__hole" cx="-11" cy="8" r="1.7"/><rect class="bolt__plate" x="-7" y="-2" width="4" height="4"/><ellipse class="bolt__eye" cx="0" cy="0" rx="4.6" ry="3.4"/></g>`;
      rail.bolts.appendChild(g);
      return g;
    });
  }
  function measureBolts() { boltDocY = pitches.map((p) => p.getBoundingClientRect().top + scrollY); }

  function drawRail(now) {
    const k = mobile ? 0.74 : 1;
    const cx = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--rail-x")) || 34;
    rail.root.setAttribute("transform", `translate(${cx} 0)`);
    rail.cable.setAttribute("y2", H + 40);
    rail.twist.setAttribute("y2", H + 40);
    rail.twist.style.strokeDashoffset = String(-Y);

    if (introStart == null) introStart = now;
    const intro = reduce ? 1 : ease(clamp((now - introStart - 150) / 1100));
    const baseA = H * (mobile ? 0.5 : 0.42);
    const gap = 92 * k;
    const ys = [lerp(-60, baseA, intro), lerp(-60 - gap, baseA + gap, intro)];
    let busy = intro < 1;

    const by = boltDocY.map((d) => d - Y);
    boltEls.forEach((g, i) => { g.setAttribute("transform", `translate(0 ${by[i].toFixed(1)}) scale(${k})`); g.style.display = by[i] < -40 || by[i] > H + 40 ? "none" : ""; });

    const rIn = 24 * k, rOut = 44 * k;
    biners.forEach((bn, i) => {
      const y = ys[i];
      let d = Infinity, rel = null;
      by.forEach((b) => { const dd = Math.abs(b - y); if (dd < d) { d = dd; rel = b - y; } });
      // a bolt that jumped clean past the carabiner in one frame still gets a visible pop
      if (!reduce && bn.last != null && rel != null && Math.sign(rel) !== Math.sign(bn.last) && Math.abs(rel) < 220) bn.pop = now;
      bn.last = rel;
      const geo = smooth(clamp((rOut - d) / (rOut - rIn)));
      const popT = reduce ? 0 : Math.max(0, 1 - (now - bn.pop) / 340);
      const target = Math.max(geo, popT > 0 ? Math.sin(popT * Math.PI / 2) : 0);
      bn.t = reduce ? target : lerp(bn.t, target, 0.38);
      if (Math.abs(bn.t - target) > 0.002 || popT > 0) busy = true;
      bn.y = y;
      const x = bn.t * 25 * k;
      bn.x = x;
      bn.el.setAttribute("transform", `translate(${x.toFixed(2)} ${y.toFixed(2)})`);
      bn.el.firstElementChild.setAttribute("transform", `rotate(${(-16 * bn.t).toFixed(2)}) scale(${k})`);
    });

    // lanyard: both arms meet at the energy absorber, which hangs off to the right
    const px = (mobile ? 22 : 34) * k, py = ys[1] + 70 * k;
    const arm = (bn, el) => {
      const x0 = bn.x + 1 * k, y0 = bn.y + 18 * k;
      el.setAttribute("d", `M${x0.toFixed(1)} ${y0.toFixed(1)} C ${(x0 + 20 * k).toFixed(1)} ${(y0 + (py - y0) * 0.45).toFixed(1)}, ${px.toFixed(1)} ${(py - 34 * k).toFixed(1)}, ${px.toFixed(1)} ${(py - 11 * k).toFixed(1)}`);
    };
    arm(biners[0], rail.armA); arm(biners[1], rail.armB);
    rail.pouch.setAttribute("transform", `translate(${px.toFixed(1)} ${py.toFixed(1)}) scale(${k})`);
    const tx = mobile ? 2 : 44, tc = mobile ? 4 : 30;   // on phones the tether hangs straight so it never crosses text
    rail.tether.setAttribute("d", `M${px.toFixed(1)} ${(py + 11 * k).toFixed(1)} C ${px.toFixed(1)} ${(py + 60 * k).toFixed(1)}, ${(px + tc * k).toFixed(1)} ${(py + 80 * k).toFixed(1)}, ${(px + tx * k).toFixed(1)} ${(py + 150 * k).toFixed(1)}`);
    return busy;
  }

  /* ======================================================================
     Photo ring: turns slowly by itself (CSS), drag or swipe to turn it by
     hand. Stops when it is off screen.
     ====================================================================== */
  const ring = $("#ring"), spin = $(".ring__spin", ring), ringBtn = $("#ring-btn");
  const turn = spin.getAnimations ? spin.getAnimations()[0] : null;
  if (turn) {
    const LAP = turn.effect.getComputedTiming().duration;
    let paused = reduce, seen = false, drag = null;
    const sync = () => { if (paused || !seen || drag) turn.pause(); else turn.play(); ringBtn.textContent = paused ? "Play photos" : "Pause photos"; };
    ringBtn.hidden = false;
    ringBtn.addEventListener("click", () => { paused = !paused; sync(); });
    new IntersectionObserver((es) => { seen = es[es.length - 1].isIntersecting; sync(); }, { rootMargin: "80px" }).observe(ring);
    ring.addEventListener("pointerdown", (e) => { if (e.button) return; drag = { x: e.clientX, t: Number(turn.currentTime) || 0, r: parseFloat(getComputedStyle(ring).getPropertyValue("--R")) }; ring.setPointerCapture(e.pointerId); ring.classList.add("is-drag"); sync(); });
    ring.addEventListener("pointermove", (e) => { if (!drag) return; const laps = (drag.x - e.clientX) / (2 * Math.PI * drag.r); turn.currentTime = (((drag.t + laps * LAP) % LAP) + LAP) % LAP; });
    const drop = () => { if (!drag) return; drag = null; ring.classList.remove("is-drag"); sync(); };
    ring.addEventListener("pointerup", drop); ring.addEventListener("pointercancel", drop);
    sync();
  }

  /* ======================================================================
     How it works: phone follows the step in view (desktop)
     ====================================================================== */
  const shots = $$(".phone__shot");
  // phone captions (shown above the phone on small screens), built from the step list
  const phoneBox = $(".how__phone");
  const caps = document.createElement("div");
  caps.className = "how__caps";
  caps.innerHTML = $$(".how__step").map((s, i) => `<div class="how__cap${i === 0 ? " is-on" : ""}"><span>${i + 1}</span><h3>${s.querySelector("h3").textContent}</h3><p>${s.querySelector("p").textContent}</p></div>`).join("");
  phoneBox.prepend(caps);
  const capEls = $$(".how__cap", caps);
  const stepIO = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    $$(".how__step").forEach((s) => s.classList.toggle("is-on", s === e.target));
    const n = Number(e.target.dataset.shot);
    shots.forEach((s, i) => s.classList.toggle("is-on", i === n));
    capEls.forEach((c, i) => c.classList.toggle("is-on", i === n));
  }), { rootMargin: "-45% 0px -45% 0px" });
  $$(".how__step").forEach((s) => stepIO.observe(s));

  /* ======================================================================
     More from the gorge: native sideways swipe, arrow buttons on desktop
     ====================================================================== */
  const track = $("#gallery-track");
  const galBtns = $$("[data-gal]");
  function galState() {
    const max = track.scrollWidth - track.clientWidth - 2;
    galBtns.forEach((b) => (b.disabled = Number(b.dataset.gal) < 0 ? track.scrollLeft <= 2 : track.scrollLeft >= max));
  }
  galBtns.forEach((b) => b.addEventListener("click", () => {
    track.scrollBy({ left: Number(b.dataset.gal) * track.clientWidth * 0.8, behavior: reduce ? "auto" : "smooth" });
  }));
  track.addEventListener("scroll", galState, { passive: true });
  // let a mouse wheel's vertical scroll pass through to the page; horizontal trackpad swipes still move the row
  galState();

  /* ======================================================================
     Loop
     ====================================================================== */
  let raf = 0;
  function frame(now) {
    raf = 0;
    Y = scrollY;
    updateNav();
    if (drawRail(now)) kick();
  }
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }
  function layout() {
    W = innerWidth; H = innerHeight; mobile = W <= 760;
    measureBolts();
    galState();
    kick();
  }
  addEventListener("scroll", kick, { passive: true });
  addEventListener("resize", layout);
  addEventListener("load", layout);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  if ("ResizeObserver" in window) new ResizeObserver(() => { measureBolts(); kick(); }).observe(document.body);

  buildBolts();
  layout();
})();
