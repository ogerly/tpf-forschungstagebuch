#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_journal_html.py — generiert das self-contained HTML des TPF-Forschungstagebuchs
für den STATIC-Space `ogerl/tpf-forschungstagebuch` (WP-030).

Quelle : site/forschungstagebuch.md  (die kuratierte Story — D-1)
Ausgabe: WORKING/TOOLS/hf/space_tagebuch/index.html (+ README.md für den Space)

Deterministisch, stdlib + `markdown` (venv). Kanonik wird nie angetastet.
Usage: WORKING/TOOLS/.venv/bin/python WORKING/TOOLS/site/build_journal_html.py
"""
from __future__ import annotations

import hashlib
import os
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPF = HERE.parents[2]
SRC = TPF / "site" / "forschungstagebuch.md"
OUT_DIR = HERE.parent / "hf" / "space_tagebuch"

CSS = """
:root { --bg:#0d1117; --card:#161b22; --ink:#e6edf3; --mut:#8b949e;
        --acc:#58a6ff; --gold:#d29922; --grn:#3fb950; --red:#f85149; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink);
       font:16px/1.7 -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }
main { max-width:860px; margin:0 auto; padding:2.2rem 1.2rem 5rem; }
h1 { font-size:2rem; line-height:1.25; }
h2 { font-size:1.45rem; margin-top:2.8rem; padding-top:1.2rem;
     border-top:1px solid #21262d; }
h2,h3 { color:var(--acc); }
a { color:var(--acc); }
blockquote { margin:1.2rem 0; padding:.9rem 1.2rem; background:var(--card);
             border-left:4px solid var(--gold); border-radius:0 8px 8px 0; }
blockquote p { margin:.2rem 0; color:var(--ink); }
code { background:#21262d; padding:.15em .4em; border-radius:6px; font-size:.9em; }
li { margin:.35rem 0; }
.badge { display:inline-block; background:var(--card); border:1px solid #21262d;
         color:var(--mut); border-radius:999px; padding:.2rem .8rem;
         font-size:.8rem; margin-right:.4rem; }
.goal { background:linear-gradient(160deg,#12203a,#0d1117); border:1px solid #1f3a5f;
        border-radius:12px; padding:1.2rem 1.4rem; margin:1.6rem 0; }
.goal b { color:var(--gold); }
footer { margin-top:3rem; padding-top:1.2rem; border-top:1px solid #21262d;
         color:var(--mut); font-size:.85rem; }
hr { border:0; border-top:1px solid #21262d; margin:2.5rem 0; }
"""


def main() -> int:
    import markdown

    md = SRC.read_text(encoding="utf-8")
    body = markdown.markdown(md, extensions=["extra", "sane_lists", "toc"])
    stamp = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    sha = hashlib.sha256(SRC.read_bytes()).hexdigest()[:16]

    html = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TPF-Forschungstagebuch</title>
<style>{CSS}</style></head><body><main>
<span class="badge">🔭 TPF — Tiefpassfilter verschiedener Ordnung</span>
<span class="badge">Begleitender Forschungsbericht</span>
<span class="badge">Build {stamp}</span>
<span class="badge">Quelle-SHA {sha}…</span>
{body}
<footer>I-7: deskriptive Forschung an einer Stichprobe — kein Anlagerat, kein Handelssignal.
Quelle: AAMS-Record (LTM #1–96 · Diary · WH-001 v1.20 · WH-003 E-15…E-18 · WP-INDEX) · Freeze v1.0 <code>af72229d…</code>
· Modell m4-v1.0 · <a href="https://github.com/ogerly/tpf-forschungstagebuch">GitHub-Spiegel</a> ·
<a href="https://huggingface.co/ogerl/tpf-zustands-explorer">Zustands-Explorer</a> ·
<a href="https://huggingface.co/datasets/ogerl/tpf-trainingsdaten-v1">Trainingsdaten</a> ·
<a href="https://huggingface.co/ogerl/tpf-erstmodell-v1">Erstmodell</a></footer>
</main></body></html>"""

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    (OUT_DIR / "README.md").write_text(
        "---\n"
        "title: TPF Forschungstagebuch\n"
        "emoji: 🔭\n"
        "colorFrom: indigo\n"
        "colorTo: purple\n"
        "sdk: static\n"
        "pinned: false\n"
        "---\n\n"
        "# TPF-Forschungstagebuch\n\n"
        "Die Geschichte unserer Forschung als begleitender Bericht: was wir wann gemacht, "
        "gedacht, probiert und herausgefunden haben — locker erzählt, wissenschaftlich sauber.\n\n"
        f"Quelle: `site/forschungstagebuch.md` (SHA {sha}…) · Build {stamp}\n", encoding="utf-8")
    print(f"OK: {OUT_DIR / 'index.html'} ({len(html):,} Bytes, Quelle-SHA {sha}…)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
