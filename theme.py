"""Shared palette and SVG helpers for the profile graphics. Standard library only."""
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
SANS = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', Consolas, Menlo, monospace"
SERIF = "Georgia, 'Times New Roman', serif"

THEMES = {
    "light": dict(bg="#F3F8F1", line="#CFE0CB", tile="#FFFFFF", soft="#E3F0DF", ink="#173B2C", muted="#4F6B5C",
                  deep="#1F5C43", sage="#8DB596", pastel="#CDE7C9", accent="#2E7D55", on="#FFFFFF",
                  sky="#D8EFE6", cells=["#E3EEE0", "#BFDDBA", "#8DC495", "#4C9A6A", "#1F5C43"]),
    "dark": dict(bg="#0F1D17", line="#264536", tile="#162A20", soft="#1C3529", ink="#E6F4E4", muted="#A3C2AF",
                 deep="#B7E4B0", sage="#6F9C7C", pastel="#2B4A39", accent="#8FD6A0", on="#0F1D17",
                 sky="#14303A", cells=["#1B3026", "#24523A", "#33774F", "#57AA71", "#A9E8B4"]),
}


def esc(s):
    return escape(str(s), {'"': "&quot;"})


def text(x, y, s, size, fill, family=SANS, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-family="{family}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def rect(x, y, w, h, fill, r=12, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


BASE_CSS = """
.fb{transform-box:fill-box;transform-origin:center}
.float{animation:float 5s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-9px)}}
.sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 5s ease-in-out infinite}
@keyframes sway{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-out infinite}
@keyframes pulse{0%{transform:scale(1);opacity:.8}100%{transform:scale(2.3);opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def save(name, w, h, body, t, css="", title=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
           f'<title>{esc(title or name)}</title><style>{BASE_CSS}{css}</style>'
           f'<defs><clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs>'
           f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>{body}</g>'
           f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="21" fill="none" stroke="{t["line"]}" stroke-width="2"/></svg>')
    with open(os.path.join(ASSETS, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def heading(t, title, sub, x=48, y=64):
    leaf = (f'<g transform="translate({x} {y-26})"><g class="sway"><path d="M14 30 C-4 22 0 2 0 2 C18 2 24 14 14 30Z" fill="{t["accent"]}"/>'
            f'<path d="M14 30 C14 16 26 10 30 10 C30 22 24 30 14 30Z" fill="{t["sage"]}"/></g></g>')
    return leaf + text(x + 44, y, title, 34, t["ink"], SERIF) + text(x, y + 34, sub, 19, t["muted"])
