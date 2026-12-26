/* Trailside Rentals: prices from config.js, phone menu, review. No animation. */
(function () {
  "use strict";
  const cfg = window.TRAILSIDE;
  const all = (s) => Array.from(document.querySelectorAll(s));
  const item = (id) => cfg.items.find((i) => i.id === id);
  const fill = (attr, field) => all(`[data-${attr}]`).forEach((el) => { const it = item(el.dataset[attr]); if (it) el.textContent = "$" + it[field]; });
  fill("price", "price"); fill("extra", "extraDay"); fill("prot", "protection"); fill("dep", "deposit");
  all("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  const btn = document.querySelector(".top__menu"), menu = document.getElementById("menu");
  const set = (open) => { btn.setAttribute("aria-expanded", String(open)); btn.textContent = open ? "Close" : "Menu"; menu.hidden = !open; };
  btn.addEventListener("click", () => set(menu.hidden));
  menu.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !menu.hidden) { set(false); btn.focus(); } });

  // Review: shows the first entry in config.js "reviews". With none, the live site
  // shows nothing, and previews show a labeled sample so the layout can be judged.
  const box = document.getElementById("review");
  if (box) {
    const preview = /^(deploy-preview|localhost|127\.)|--/.test(location.hostname) || location.protocol === "file:";
    const r = (cfg.reviews || [])[0] || (preview ? { text: "Your first customer quote goes here. Keep it to a sentence or two about the pickup and the gear.", by: "Sample, not a real review" } : null);
    if (r) {
      const q = document.createElement("blockquote"), p = document.createElement("p"), f = document.createElement("footer");
      q.className = "say"; p.textContent = `“${r.text}”`; f.textContent = r.by;
      q.append(p, f); box.append(q); box.hidden = false;
    }
  }
})();
