# -*- coding: utf-8 -*-
"""Bygger det statiske site i ./site fra content.py og content/<forløb>/*.md.
Kør:  .venv/bin/python build.py   og åbn site/index.html (eller `python -m http.server -d site`)."""
import os, re, json, shutil, html
import markdown
import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
esc = html.escape

# ---------- hjælpere ----------
def slugify(s):
    s = s.lower().replace("æ", "ae").replace("ø", "oe").replace("å", "aa")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def parse_md(path):
    t = open(path, encoding="utf-8").read()
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    body = t
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
        body = m.group(2)
    return meta, body

def normalize_md(body):
    # Python-Markdown kræver tom linje før tabeller og lister
    out, fence, prev = [], False, ""
    for line in body.splitlines():
        if line.lstrip().startswith("```"): fence = not fence
        if not fence and prev.strip() and not line.startswith(" "):
            is_tbl = line.startswith("|") and not prev.lstrip().startswith("|")
            is_li = re.match(r"^([-*+]|\d+\.)\s", line) and not re.match(r"^([-*+]|\d+\.)\s|^\s", prev) and not prev.startswith("|")
            if is_tbl or is_li: out.append("")
        out.append(line); prev = line
    return "\n".join(out)

def md_html(body):
    body = normalize_md(body)
    html = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "toc"],
                             extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})
    return badge_sources(html)

def badge_sources(html):
    # Markér Kilde-linjer: slide-kilde / uden for kursusmateriale / forslag / uverificeret
    def repl(m):
        txt = m.group(1).lower()
        if "forslag" in txt:
            cls, lab = "b-forslag", "Forslag"
        elif "udenfor kursusmateriale" in txt or "almen" in txt:
            cls, lab = "b-ekstern", "Uden for kursusmateriale"
        elif "ikke fastslået" in txt or "ikke angivet" in txt or "uverificeret" in txt:
            cls, lab = "b-uvis", "Kilde ikke fastslået"
        else:
            cls, lab = "b-kursus", "Kursusmateriale"
        return f'<p class="kilde {cls}"><span class="badge">{lab}</span> <em>{m.group(1)}</em></p>'
    return re.sub(r"<p><em>(Kilde.*?)</em></p>", repl, html, flags=re.S)

def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))

# ---------- layout ----------
NAV = [("index.html", "Forside"), ("emner.html", "Alle emner"), ("begreber.html", "Begreber"),
       ("vaerktoejer.html", "Værktøjer"), ("eksamen.html", "Eksamen"), ("litteratur.html", "Litteratur"), ("uddannelsen.html", "Uddannelsen")]

def layout(title, body, depth=0, active="", extra_head=""):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}"{" class=on" if h == active else ""}>{esc(n)}</a>' for h, n in NAV)
    mods = "".join(f'<a href="{p}{m["slug"]}/index.html">{m["id"]}</a>' for m in C.MODULES)
    return f"""<!doctype html><html lang="da"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {esc(C.SITE["title"])}</title>
<link rel="stylesheet" href="{p}assets/style.css">{extra_head}</head>
<body data-root="{p}">
<header class="top"><div class="wrap bar">
<a class="brand" href="{p}index.html"><span class="logo">Ø/IT</span><span><b>{esc(C.SITE["title"])}</b><small>{esc(C.SITE["subtitle"])}</small></span></a>
<nav>{nav}</nav>
<div class="modnav">{mods}</div>
<div class="searchbox"><input id="q" type="search" placeholder="Søg i teorier, modeller, begreber…" autocomplete="off"><div id="results" hidden></div></div>
</div></header>
<main class="wrap">{body}</main>
<footer class="wrap foot">Lavet ud fra undervisningsmaterialet i itslearning. Tjek altid originalkilden og de officielle krav (studieordning, WISEflow) – denne side er en genopfriskning, ikke facit.</footer>
<script src="{p}assets/index.js"></script><script src="{p}assets/app.js"></script></body></html>"""

def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)

# ---------- indlæs emner ----------
def load_topics():
    topics = {}
    for mod in C.MODULES:
        d = os.path.join(ROOT, "content", mod["id"]); lst = []
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if not f.endswith(".md"): continue
                meta, body = parse_md(os.path.join(d, f))
                slug = re.sub(r"^\d+-", "", f[:-3])
                lst.append({"mod": mod, "slug": slug, "file": f, "title": meta.get("title", slug),
                            "summary": meta.get("summary", ""), "tags": meta.get("tags", ""),
                            "sources": meta.get("sources", ""), "body": body, "html": md_html(body)})
        topics[mod["id"]] = lst
    return topics

# ---------- sider ----------
def topic_card(t, depth=0):
    p = "../" * depth
    tags = "".join(f"<span class=tag>{esc(x.strip())}</span>" for x in t["tags"].split(",")[:5] if x.strip())
    return (f'<a class="card topic" href="{p}{t["mod"]["slug"]}/{t["slug"]}.html"><span class="pill">{t["mod"]["id"]}</span>'
            f'<h3>{esc(t["title"])}</h3><p>{esc(t["summary"])}</p><div class="tags">{tags}</div></a>')

def build_module(mod, topics):
    ts = topics[mod["id"]]
    cards = "".join(topic_card(t, 1) for t in ts) or "<p class=muted>Indhold kommer snart.</p>"
    # undervisningsdage (uden datoer)
    days = ""
    for d in mod["days"]:
        def sec(label, items):
            return f"<h4>{label}</h4><ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>" if items else ""
        days += (f'<details><summary><b>Dag {d["n"]}</b> · {esc(d["title"])}</summary>'
                 f'{sec("Forberedelse", d["before"])}{sec("I undervisningen", d["under"])}{sec("Efter", d["after"])}'
                 '</details>')
    case = next((c for c in C.CASES if c["mod"] == mod["id"]), None)
    case_html = (f'<section class="callout"><h2>Case: {esc(case["name"])}</h2><p><b>{esc(case["theme"])}</b></p><p>{esc(case["text"])}</p></section>' if case else "")
    body = f"""<div class="hero small"><span class="pill big">{mod["id"]}</span><h1>{esc(mod["title"])}</h1><p>{esc(mod["summary"])}</p></div>
{case_html}
<h2>Teorier, modeller og emner</h2><div class="grid">{cards}</div>
<h2>Prøveform</h2><p>{esc(mod["deliverable"])}</p>
<h2>Undervisningsdage – hvad der blev gennemgået</h2><div class="days">{days}</div>"""
    write(f'{mod["slug"]}/index.html', layout(f'{mod["id"]} {mod["title"]}', body, 1))

def build_topic(t, ts):
    mod = t["mod"]; i = ts.index(t)
    side = "".join(f'<a href="{x["slug"]}.html"{" class=on" if x is t else ""}>{esc(x["title"])}</a>' for x in ts)
    prev = f'<a href="{ts[i-1]["slug"]}.html">← {esc(ts[i-1]["title"])}</a>' if i else "<span></span>"
    nxt = f'<a href="{ts[i+1]["slug"]}.html">{esc(ts[i+1]["title"])} →</a>' if i < len(ts) - 1 else "<span></span>"
    tags = "".join(f"<span class=tag>{esc(x.strip())}</span>" for x in t["tags"].split(",") if x.strip())
    body = f"""<div class="topicpage"><aside class="side"><a class="back" href="index.html">← {mod["id"]} {esc(mod["title"])}</a>{side}</aside>
<article class="doc"><span class="pill">{mod["id"]}</span><h1>{esc(t["title"])}</h1><p class="lead">{esc(t["summary"])}</p>
<p class="legend">Kildemærker: <span class="badge" style="background:#e6f4ea;color:#1e6b34">Kursusmateriale</span><span class="badge" style="background:#fff4d6;color:#8a5a00">Forslag</span><span class="badge" style="background:#e8edfb;color:#2a4a9a">Uden for kursusmateriale</span><span class="badge" style="background:#fde8e8;color:#9a2a2a">Kilde ikke fastslået</span></p>
<div class="tags">{tags}</div>{t["html"]}
<p class="src">Kilder: {esc(t["sources"])}</p><div class="pn">{prev}{nxt}</div></article></div>"""
    write(f'{mod["slug"]}/{t["slug"]}.html', layout(t["title"], body, 1))

def build_all_topics(topics):
    out = ""
    for mod in C.MODULES:
        out += f'<h2 id="m{mod["id"]}">{mod["id"]} · {esc(mod["title"])}</h2><div class="grid">' + "".join(topic_card(t) for t in topics[mod["id"]]) + "</div>"
    write("emner.html", layout("Alle emner", f'<div class="hero small"><h1>Alle emner</h1><p>Teorier, modeller og metoder samlet på tværs af forløbene.</p></div>{out}', 0, "emner.html"))

def build_glossary():
    items = sorted(C.GLOSSARY, key=lambda x: x[0].lower())
    rows = "".join(f'<div class="term" data-s="{esc((a+" "+c+" "+d).lower())}"><h3 id="{slugify(a)}">{esc(a)} <span class=pill>{esc(b)}</span></h3><p>{esc(c)}</p><p class="kilde"><span class="badge">Kilde</span> <em>{esc(d)}</em></p></div>' for a, b, c, d in items)
    body = f'<div class="hero small"><h1>Begreber</h1><p>Hurtige definitioner. Dybden findes under hvert emne.</p><input id="gf" type="search" placeholder="Filtrér begreber…"></div><div id="terms">{rows}</div>'
    write("begreber.html", layout("Begreber", body, 0, "begreber.html"))

def build_tools():
    cats = {}
    for t in C.TOOLS: cats.setdefault(t["cat"], []).append(t)
    out = ""
    for c, lst in cats.items():
        out += f"<h2>{esc(c)}</h2><div class=grid>"
        for t in lst:
            link = f'<a href="{t["url"]}" target="_blank" rel="noopener">{esc(t["url"])}</a>' if t["url"] else ""
            out += f'<div class="card"><h3>{esc(t["name"])}</h3><p>{esc(t["what"])}</p><p class="tip">💡 {esc(t["tip"])}</p><p class="muted">{link}</p></div>'
        out += "</div>"
    tips = "".join(f"<li>{esc(x)}</li>" for x in C.TIPS)
    body = f'<div class="hero small"><h1>Værktøjer</h1><p>Programmer og platforme vi bruger på semesteret.</p></div>{out}<h2>Gode vaner</h2><ul>{tips}</ul>'
    write("vaerktoejer.html", layout("Værktøjer", body, 0, "vaerktoejer.html"))

def build_exam(topics):
    ex = "".join(f'<tr><td><b>{esc(e["name"])}</b></td><td>{esc(e["form"])}</td><td>{esc(e["grade"])}</td></tr>' for e in C.EXAMS)
    subj = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(n)}</a> – {esc(e)}</li>' for n, e, u in C.SUBJECTS)
    ai = "".join(f"<li>{esc(x)}</li>" for x in C.AI_RULES["rules"]); rem = "".join(f"<li>{esc(x)}</li>" for x in C.AI_RULES["remember"])
    must = "".join(f"<li>{esc(x)}</li>" for x in C.AI_RULES["must_document"]); nodoc = "".join(f"<li>{esc(x)}</li>" for x in C.AI_RULES["no_document"])
    bil = "".join(f"<li>{esc(x)}</li>" for x in C.AI_RULES["bilag"])
    ms = "".join(f'<tr><td>{m["id"]}</td><td>{esc(a)}</td><td>{esc(c)}</td></tr>' for m in C.MODULES for _, a, c in m["milestones"])
    ex24 = "".join(topic_card(t) for t in topics["2.4"])
    body = f"""<div class="hero small"><h1>Eksamen og semesterguide</h1><p>Prøveformer, fagelementer og AI-regler.</p></div>
<h2>Fire fagelementer</h2><ul>{subj}</ul>
<h2>Prøver</h2><table><tr><th>Prøve</th><th>Form</th><th>Bedømmelse</th></tr>{ex}</table>
<h2>Brug af GAI</h2><p>{esc(C.AI_RULES["intro"])}</p><ul>{ai}</ul>
<h3>Skal dokumenteres (i metodeafsnit eller bilag)</h3><ul>{must}</ul>
<h3>Kræver ikke dokumentation</h3><ul>{nodoc}</ul>
<h3>GAI-bilag</h3><ul>{bil}</ul>
<h3>Husk</h3><ul>{rem}</ul>
<h2>Eksamensrelaterede emner</h2><div class="grid">{ex24}</div>
<h2>Afleveringer (praktisk)</h2><table><tr><th>Forløb</th><th>Aflevering</th><th>Note</th></tr>{ms}</table>
<p class="muted">Frister kan ændres – tjek altid itslearning og WISEflow. Case-beskrivelsen og itslearning-planen afviger enkelte steder.</p>"""
    write("eksamen.html", layout("Eksamen", body, 0, "eksamen.html"))

def build_lit():
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c, _ in C.LITERATURE)
    links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(n)}</a></li>' for n, u in C.LIT_LINKS)
    rd = {}
    for m, r in C.READINGS: rd.setdefault(m, []).append(r)
    rdh = "".join(f"<h3>{m}</h3><ul>" + "".join(f"<li>{esc(x)}</li>" for x in v) + "</ul>" for m, v in sorted(rd.items()))
    body = f'<div class="hero small"><h1>Litteratur</h1><p>{esc(C.LIT_NOTE)}</p></div><table><tr><th>Fag</th><th>Titel</th><th>Status</th></tr>{rows}</table><h2>Links</h2><ul>{links}</ul><h2>Artikler og kapitler pr. forløb</h2>{rdh}'
    write("litteratur.html", layout("Litteratur", body, 0, "litteratur.html"))

def build_program():
    meta, body = parse_md(os.path.join(ROOT, "content", "uddannelsen.md"))
    html = f'<div class="hero small"><h1>{esc(meta["title"])}</h1><p>{esc(meta["summary"])}</p></div><article class="doc">{md_html(body)}</article>'
    write("uddannelsen.html", layout(meta["title"], html, 0, "uddannelsen.html"))

def build_index(topics):
    cards = ""
    for m in C.MODULES:
        n = len(topics[m["id"]])
        cards += (f'<a class="card mod" href="{m["slug"]}/index.html"><span class="pill big">{m["id"]}</span><h3>{esc(m["title"])}</h3>'
                  f'<p>{esc(m["summary"])}</p><p class="muted">{n} emner · Case: {esc(m["case"].split(" – ")[0])}</p></a>')
    allt = [t for m in C.MODULES for t in topics[m["id"]]]
    quick = "".join(f'<a class="chip" href="{t["mod"]["slug"]}/{t["slug"]}.html">{esc(t["title"])}</a>' for t in allt)
    body = f"""<div class="hero"><h1>Alt du skal bruge for at genopfriske 2. semester</h1>
<p>Teorier, modeller, formler og værktøjer fra forløb 2.1–2.4 – ét sted. Brug søgefeltet øverst til at finde et begreb eller en model.</p></div>
<h2>Forløb</h2><div class="grid">{cards}</div>
<h2>Hop direkte til et emne</h2><div class="chips">{quick}</div>
<h2>Mere</h2><div class="grid"><a class="card" href="begreber.html"><h3>Begreber</h3><p>{len(C.GLOSSARY)} korte definitioner.</p></a>
<a class="card" href="vaerktoejer.html"><h3>Værktøjer</h3><p>Figma, MySQL, Python, Flask, VS Code m.fl.</p></a>
<a class="card" href="eksamen.html"><h3>Eksamen</h3><p>Prøveformer, GAI-retningslinjer, afleveringer.</p></a>
<a class="card" href="litteratur.html"><h3>Litteratur</h3><p>Pensum og læsninger.</p></a></div>"""
    write("index.html", layout("Forside", body, 0, "index.html"))

def build_search(topics):
    idx = []
    for m in C.MODULES:
        for t in topics[m["id"]]:
            idx.append({"t": t["title"], "u": f'{m["slug"]}/{t["slug"]}.html', "k": f'Emne {m["id"]}', "x": t["summary"] + " " + t["tags"] + " " + strip_tags(t["html"])[:6000]})
        idx.append({"t": f'{m["id"]} {m["title"]}', "u": f'{m["slug"]}/index.html', "k": "Forløb", "x": m["summary"] + " " + m["case"]})
    for a, b, c, d in C.GLOSSARY:
        idx.append({"t": a, "u": f"begreber.html#{slugify(a)}", "k": f"Begreb {b}", "x": c + " " + d})
    for t in C.TOOLS:
        idx.append({"t": t["name"], "u": "vaerktoejer.html", "k": "Værktøj", "x": t["what"] + " " + t["tip"]})
    write("assets/index.js", "window.INDEX=" + json.dumps(idx, ensure_ascii=False) + ";")

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for f in ("style.css", "app.js"): shutil.copy(os.path.join(ROOT, "assets", f), os.path.join(OUT, "assets", f))
    topics = load_topics()
    for m in C.MODULES:
        build_module(m, topics)
        for t in topics[m["id"]]: build_topic(t, topics[m["id"]])
    build_all_topics(topics); build_glossary(); build_tools(); build_exam(topics); build_lit(); build_program()
    build_index(topics); build_search(topics)
    print("Bygget", sum(len(v) for v in topics.values()), "emner →", OUT)

if __name__ == "__main__":
    main()
