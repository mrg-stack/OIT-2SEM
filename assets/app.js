(function () {
  const root = document.body.dataset.root || "";
  const topics = document.querySelector(".chips");
  if (topics) {
    const groups = [
      { id: "2-1", title: "2.1 · Samfundsøkonomiske aspekter og digitale trends", links: [] },
      { id: "2-2", title: "2.2 · Projektstyring og IT", links: [] },
      { id: "2-3", title: "2.3 · Relationen mellem forretning og IT", links: [] },
      { id: "2-4", title: "2.4 · Eksamen – Delprøve 2", links: [] }
    ];
    for (const link of topics.querySelectorAll(".chip")) {
      const match = link.getAttribute("href").match(/^forloeb-(2-\d)\//);
      const group = groups.find(item => item.id === match?.[1]);
      if (group) group.links.push(link);
    }

    const intro = document.createElement("p");
    intro.className = "topic-intro";
    intro.textContent = "Vælg et forløb for at se emnerne, eller brug søgningen ovenfor.";
    topics.before(intro);

    topics.className = "topic-groups";
    topics.replaceChildren(...groups.filter(group => group.links.length).map(group => {
      const details = document.createElement("details");
      details.className = "topic-group";
      details.name = "topic-groups";

      const summary = document.createElement("summary");
      const title = document.createElement("span");
      title.textContent = group.title;
      const count = document.createElement("span");
      count.className = "topic-count";
      count.textContent = `${group.links.length} emner`;
      summary.append(title, count);

      const links = document.createElement("div");
      links.className = "chips";
      links.append(...group.links);
      details.append(summary, links);
      return details;
    }));
  }

  const q = document.getElementById("q"), box = document.getElementById("results");
  const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const re = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  q.addEventListener("input", () => {
    const terms = q.value.toLowerCase().split(/\s+/).filter(t => t.length > 1);
    if (!terms.length) { box.hidden = true; return; }
    const scored = [];
    for (const d of window.INDEX || []) {
      const t = d.t.toLowerCase(), x = d.x.toLowerCase();
      let s = 0, ok = true;
      for (const w of terms) {
        const inT = t.includes(w), inX = x.includes(w);
        if (!inT && !inX) { ok = false; break; }
        s += (inT ? 10 : 0) + (inX ? 1 + Math.min(5, x.split(w).length - 1) * 0.3 : 0);
      }
      if (ok) scored.push([s, d]);
    }
    scored.sort((a, b) => b[0] - a[0]);
    const hl = s => esc(s).replace(new RegExp("(" + terms.map(re).join("|") + ")", "ig"), "<mark>$1</mark>");
    box.innerHTML = scored.slice(0, 12).map(([, d]) => {
      const i = d.x.toLowerCase().indexOf(terms[0]);
      const snip = d.x.slice(Math.max(0, i - 50), Math.max(0, i - 50) + 150);
      return `<a href="${root}${d.u}"><b>${hl(d.t)}</b> <small>${esc(d.k)}</small><small>${hl(snip)}…</small></a>`;
    }).join("") || "<a>Ingen resultater</a>";
    box.hidden = false;
  });
  document.addEventListener("click", e => { if (!e.target.closest(".searchbox")) box.hidden = true; });
  document.addEventListener("keydown", e => {
    if (e.key === "/" && document.activeElement.tagName !== "INPUT") { e.preventDefault(); q.focus(); }
    if (e.key === "Escape") { box.hidden = true; q.blur(); }
  });

  const gf = document.getElementById("gf");
  if (gf) gf.addEventListener("input", () => {
    const v = gf.value.toLowerCase();
    document.querySelectorAll(".term").forEach(t => t.style.display = t.dataset.s.includes(v) ? "" : "none");
  });
})();
