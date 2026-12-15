"""Regenerates the static graphics:  python scripts/build.py
Every panel is written four times: desktop/mobile x light/dark."""
import base64, os, random
from theme import *

ICONS = os.path.join(ROOT, "scripts", "icons")


def icon(name, x, y, s):
    with open(os.path.join(ICONS, name + ".svg"), "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return f'<image x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/svg+xml;base64,{data}"/>'


def pills(t, x, y, names, maxw, size=17):
    """Wrapping row of tags. Returns (markup, bottom y)."""
    out, cx = [], x
    for n in names:
        w = len(n) * size * .6 + 28
        if cx + w > x + maxw:
            cx, y = x, y + size + 26
        out.append(rect(cx, y, w, size + 17, t["soft"], (size + 17) / 2, f'stroke="{t["line"]}"'))
        out.append(text(cx + w / 2, y + size + 5, n, size, t["ink"], anchor="middle"))
        cx += w + 10
    return "".join(out), y + size + 17


def ladybug(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="17" cy="0" r="7" fill="#1D2B24"/>'
            '<path d="M-14 4 A15 14 0 0 1 16 4 Z" fill="#E5604D"/><path d="M1 -10 V4" stroke="#1D2B24" stroke-width="2"/>'
            '<circle cx="-6" cy="-3" r="2.6" fill="#1D2B24"/><circle cx="8" cy="-3" r="2.6" fill="#1D2B24"/>'
            '<path d="M-8 4 l-3 4 M2 4 v4 M11 4 l3 4" stroke="#1D2B24" stroke-width="2"/></g>')


def pot(t, x, y, s=1.0):
    leaves = "".join(
        f'<g transform="rotate({a} 0 0)"><path d="M0 0 C-20 -24 -12 -54 0 -66 C12 -54 20 -24 0 0Z" fill="{c}"/></g>'
        for a, c in [(-48, "#6FAE7E"), (44, "#5B9C6C"), (-16, "#3F8259"), (16, "#8CC79A")])
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="sway">{leaves}</g>'
            '<path d="M-28 -4 H28 L20 40 H-20Z" fill="#D99273"/><rect x="-32" y="-10" width="64" height="12" rx="4" fill="#E6A889"/></g>')


# ---------------------------------------------------------------- hero illustration (520 x 440)
def scene(t, dark):
    skin, hair, shirt = "#E8B08C", "#2A1F22", "#3F8A64"
    o = [f'<ellipse cx="262" cy="232" rx="252" ry="205" fill="{t["soft"]}"/>']
    # window with sky
    o.append('<defs><clipPath id="win"><path d="M58 250 V118 C58 70 96 44 138 44 S218 70 218 118 V250Z"/></clipPath></defs>')
    o.append(f'<g clip-path="url(#win)"><rect x="58" y="40" width="160" height="212" fill="{t["sky"]}"/>')
    if dark:
        random.seed(3)
        o += [f'<circle class="tw" style="animation-delay:{random.random()*3:.1f}s" cx="{random.randint(70,208)}" cy="{random.randint(60,180)}" r="1.8" fill="#E6F4E4"/>' for _ in range(16)]
        o.append(f'<circle cx="176" cy="94" r="20" fill="#F4E9B8"/><circle cx="186" cy="87" r="17" fill="{t["sky"]}"/>')
    else:
        o.append('<circle cx="176" cy="94" r="22" fill="#FFD879"/>')
    for yy, d, sc in [(108, 0, 1), (158, -9, .7)]:
        o.append(f'<g transform="translate(0 {yy})"><g class="cloud" style="animation-delay:{d}s"><g transform="scale({sc})" fill="{"#2C5560" if dark else "#FFFFFF"}">'
                 '<circle cx="20" cy="10" r="13"/><circle cx="38" cy="4" r="18"/><circle cx="58" cy="11" r="12"/><rect x="18" y="8" width="42" height="15" rx="7"/></g></g></g>')
    o.append(f'<path d="M58 222 Q100 184 140 214 T218 204 V252 H58Z" fill="{t["sage"]}"/></g>')
    o.append(f'<path d="M58 250 V118 C58 70 96 44 138 44 S218 70 218 118 V250Z M138 44 V250 M58 150 H218" fill="none" stroke="{t["tile"]}" stroke-width="8"/>')
    o.append(f'<rect x="48" y="248" width="180" height="12" rx="5" fill="{t["sage"]}"/>')
    # hanging plant
    o.append('<g transform="translate(438 30)"><g class="hang"><path d="M0 0 V54" stroke="#8B7A63" stroke-width="3"/><path d="M-30 54 H30 L20 92 H-20Z" fill="#D99273"/>')
    for x0, ln in [(-22, 100), (2, 70), (22, 122)]:
        o.append(f'<path d="M{x0} 60 q-14 {ln/2} 2 {ln}" fill="none" stroke="#4C8F62" stroke-width="3"/>')
        o += [f'<ellipse cx="{x0 + (-9 if k % 2 else 5)}" cy="{80 + k*24}" rx="9" ry="6" fill="{"#6FAE7E" if k % 2 else "#4C8F62"}"/>' for k in range(int(ln / 26) + 1)]
    o.append('</g></g>')
    # developer
    o.append(f'<g class="breathe"><path d="M327 116 C262 116 244 176 256 236 C262 270 250 296 266 316 H390 C408 292 392 270 398 232 C410 172 390 116 327 116Z" fill="{hair}"/>'
             f'<path d="M230 372 C232 296 272 270 327 270 S422 296 424 372Z" fill="{shirt}"/>'
             f'<rect x="310" y="236" width="34" height="46" rx="14" fill="#D89C79"/><path d="M303 272 Q327 298 351 272" fill="none" stroke="#2F6D4E" stroke-width="7"/>'
             f'<ellipse cx="327" cy="200" rx="52" ry="58" fill="{skin}"/>'
             f'<path d="M272 196 C268 140 296 130 330 130 C368 130 388 154 383 200 C366 188 352 172 346 154 C330 178 302 192 272 196Z" fill="{hair}"/>'
             f'<path d="M294 186 q10 -6 20 0 M340 186 q10 -6 20 0" stroke="{hair}" stroke-width="3" fill="none" stroke-linecap="round"/>'
             f'<g class="blink"><ellipse cx="305" cy="202" rx="5" ry="6.5" fill="{hair}"/><ellipse cx="349" cy="202" rx="5" ry="6.5" fill="{hair}"/></g>'
             '<circle cx="327" cy="180" r="3" fill="#B8323F"/><circle cx="294" cy="220" r="8" fill="#E08C7D" opacity=".55"/><circle cx="361" cy="220" r="8" fill="#E08C7D" opacity=".55"/>'
             '<path d="M313 229 Q327 241 341 229" stroke="#8E3F3F" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
             '<circle cx="276" cy="225" r="4" fill="#F1C24B"/><circle cx="378" cy="225" r="4" fill="#F1C24B"/>')
    # braid + headphones
    o += [f'<ellipse cx="{386 + (4 if i % 2 else -2)}" cy="{238 + i*17}" rx="{15 - i}" ry="12" fill="{hair}" stroke="#4A3840" stroke-width="1.5"/>' for i in range(7)]
    o.append(f'<circle cx="388" cy="351" r="7" fill="#E5604D"/>'
             f'<path d="M270 198 C262 96 392 96 384 198" fill="none" stroke="{t["accent"]}" stroke-width="10" stroke-linecap="round"/>'
             f'<rect x="258" y="184" width="22" height="38" rx="10" fill="{t["accent"]}"/><rect x="374" y="184" width="22" height="38" rx="10" fill="{t["accent"]}"/></g>')
    # desk, laptop, mug, plant
    o.append('<rect x="28" y="370" width="470" height="18" rx="8" fill="#C99B73"/><path d="M62 388 h16 l-6 44 h-10Z M450 388 h16 v44 h-10Z" fill="#A87C58"/>')
    o.append(f'<path d="M250 370 L262 292 Q263 284 272 284 H382 Q391 284 392 292 L404 370Z" fill="{"#C5D9CC" if dark else "#DDE8E0"}"/>'
             '<circle cx="327" cy="327" r="15" fill="#8DB596"/><path d="M327 337 C316 332 318 318 327 316 C337 320 338 332 327 337Z" fill="#1F5C43"/>'
             '<rect x="236" y="362" width="182" height="9" rx="4" fill="#9DB5A6"/>')
    o.append('<g transform="translate(196 338)"><path d="M28 8 q18 0 16 12 t-18 8" fill="none" stroke="#F4F7F2" stroke-width="5"/><rect width="30" height="32" rx="7" fill="#F4F7F2"/><rect y="12" width="30" height="8" fill="#8DB596"/>'
             + "".join(f'<path class="steam" style="animation-delay:{i*.8}s" d="M{8+i*7} -4 q-7 -9 0 -18 t0 -18" fill="none" stroke="{t["sage"]}" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
             + '</g>')
    o.append(pot(t, 76, 330, 1.05))
    # sleeping cat
    o.append('<g transform="translate(452 352)"><g class="tail"><path d="M24 10 q28 4 18 26 q-5 12 -18 8" fill="none" stroke="#D8914F" stroke-width="9" stroke-linecap="round"/></g>'
             '<ellipse cx="2" cy="4" rx="36" ry="18" fill="#E8A866"/><circle cx="-26" cy="-4" r="17" fill="#E8A866"/><path d="M-40 -12 l1 -16 l13 9 M-21 -20 l12 -8 l1 17" fill="#E8A866"/>'
             '<path d="M-36 -5 q4 4 8 0 M-23 -5 q4 4 8 0" stroke="#5A3A22" stroke-width="2" fill="none"/></g>')
    # floating code chips
    for x, y, lab, d in [(246, 62, "</>", 0), (456, 214, "{ }", -1.6), (26, 278, "SQL", -3)]:
        o.append(f'<g class="float" style="animation-delay:{d}s">{rect(x, y, 64, 40, t["tile"], 12, "stroke=%s" % chr(34)+t["line"]+chr(34))}'
                 f'{text(x+32, y+27, lab, 19, t["accent"], MONO, "middle", "font-weight=" + chr(34) + "700" + chr(34))}</g>')
    o.append(f'<g class="crawl">{ladybug(104, 364, .8)}</g>')
    return "".join(o)


SCENE_CSS = """
.cloud{animation:cloud 18s linear infinite}@keyframes cloud{from{transform:translateX(0)}to{transform:translateX(250px)}}
.tw{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}
.hang{transform-origin:0 0;animation:hang 6s ease-in-out infinite}@keyframes hang{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
.breathe{animation:breathe 4s ease-in-out infinite}@keyframes breathe{50%{transform:translateY(-3px)}}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 4.5s infinite}@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
.steam{animation:steam 2.6s ease-in infinite;opacity:0}@keyframes steam{0%{opacity:0;transform:translateY(8px)}40%{opacity:.9}100%{opacity:0;transform:translateY(-14px)}}
.tail{transform-origin:24px 12px;animation:tail 2.8s ease-in-out infinite}@keyframes tail{50%{transform:rotate(-18deg)}}
.crawl{animation:crawl 16s linear infinite}@keyframes crawl{0%{transform:translateX(0)}70%,100%{transform:translateX(64px)}}
"""

LINES = ["Building web apps with React.js", "Writing Java, Python and SQL", "Exploring data with Excel and Power BI",
         "Currently learning Docker", "Debugging life, one step at a time"]


def typing(t, x, y, size):
    """Typewriter: a background-coloured cover slides off each line in steps."""
    cw, slot = size * .6, 4.2
    total = slot * len(LINES)
    o, css = [], []
    for i, line in enumerate(LINES):
        n, w = len(line), len(line) * cw
        a = i * slot / total * 100
        p = lambda s: f"{a + s / total * 100:.3f}%"
        css.append(f".ln{i}{{opacity:{1 if i == 0 else 0};animation:ln{i} {total}s linear infinite}}")
        css.append(f"@keyframes ln{i}{{0%{{opacity:{1 if i == 0 else 0}}}" + (f"{a-.001:.3f}%{{opacity:0}}" if i else "") +
                   f"{p(0)}{{opacity:1}}{p(slot-.05)}{{opacity:1}}{p(slot)},100%{{opacity:0}}}}")
        css.append(f".cv{i}{{transform:translateX({w}px);animation:cv{i} {total}s linear infinite}}")
        css.append(f"@keyframes cv{i}{{0%{{transform:translateX(0)}}{p(0)}{{transform:translateX(0);animation-timing-function:steps({n})}}"
                   f"{p(1.7)}{{transform:translateX({w}px)}}{p(3.3)}{{transform:translateX({w}px);animation-timing-function:steps({n})}}"
                   f"{p(slot-.1)},100%{{transform:translateX(0)}}}}")
        o.append(f'<g class="ln{i}">' + text(x, y, line, size, t["accent"], MONO, extra=f'textLength="{w:.0f}" lengthAdjust="spacingAndGlyphs"')
                 + f'<g class="cv{i}"><rect x="{x}" y="{y-size}" width="{w+4}" height="{size*1.4}" fill="{t["bg"]}"/>'
                 f'<rect class="cur" x="{x+2}" y="{y-size*.86}" width="3" height="{size*1.1}" fill="{t["ink"]}"/></g></g>')
    css.append(".cur{animation:cur .8s steps(1) infinite}@keyframes cur{50%{opacity:0}}")
    return "".join(o), "".join(css)


def hero(t, theme, mobile):
    dark = theme == "dark"
    W, H = (600, 920) if mobile else (1200, 520)
    x = 36 if mobile else 56
    ty, tcss = typing(t, x, 300 if mobile else 318, 22 if mobile else 23)
    b = []
    b.append(rect(x, 46, 250, 38, t["pastel"], 19) + f'<circle cx="{x+22}" cy="65" r="6" fill="{t["accent"]}"/><circle class="pulse" cx="{x+22}" cy="65" r="6" fill="{t["accent"]}"/>'
             + text(x + 40, 71, "Bengaluru, India", 18, t["ink"]))
    b.append(text(x, 140, "Hello, I'm", 30, t["muted"], SERIF, extra='font-style="italic"'))
    b.append(text(x, 208, "Vaishnavi V", 66 if mobile else 74, t["deep"], SERIF, extra='font-weight="700"'))
    b.append(text(x, 250, "Master of Computer Applications", 24, t["ink"], extra='font-weight="600"'))
    if mobile:
        b.append(ty + text(x, 260 + 92, "Aspiring Software Developer", 22, t["muted"]))
        b.append(f'<g transform="translate(20 420) scale(1.077)">{scene(t, dark)}</g>')
    else:
        b.append(text(x, 280, "Aspiring Software Developer", 22, t["muted"]) + ty)
        chips, _ = pills(t, x, 376, ["Web Development", "Software Development", "Data Analytics"], 640, 15)
        b.append(chips)
        b.append(f'<g transform="translate(650 40)">{scene(t, dark)}</g>')
    save(f"hero-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, tcss + SCENE_CSS,
         "Vaishnavi V, Master of Computer Applications, aspiring software developer in Bengaluru")


# ---------------------------------------------------------------- about: terminal + orbit
TERM = [("$ whoami", 1), ("MCA student who likes building things", 0), ("$ cat focus.txt", 1),
        ("software dev · web apps · data analytics", 0), ("$ ls toolbox/", 1), ("React.js  Java  Python  SQL", 0),
        ("$ tail -f learning.log", 1), ("Docker, containerization, Power BI ...", 0)]


def about(t, theme, mobile):
    W, H = (600, 760) if mobile else (1200, 470)
    tw, size = (536, 18) if mobile else (700, 21)
    x, y = 32 if mobile else 48, 128
    b = [heading(t, "About me", "Frontend with React.js; Java, Python and SQL underneath.", x)]
    b.append(rect(x, y, tw, 306, "#10251B", 16, f'stroke="{t["sage"]}"'))
    b += [f'<circle cx="{x+24+i*20}" cy="{y+22}" r="6" fill="{c}"/>' for i, c in enumerate(["#E5796A", "#E9C46A", "#7BC47F"])]
    b.append(text(x + tw / 2, y + 28, "vaishnavi@bengaluru: ~", 15, "#86A894", MONO, "middle"))
    css = []
    for i, (line, cmd) in enumerate(TERM):
        css.append(f".t{i}{{animation:t{i} 14s steps(1) infinite}}@keyframes t{i}{{0%{{opacity:0}}{4+i*8}%,95%{{opacity:1}}100%{{opacity:0}}}}")
        b.append(f'<g class="t{i}">' + text(x + 24, y + 70 + i * 30, line, size if not mobile else 18, "#9BE3A8" if cmd else "#E3F1E4", MONO) + "</g>")
    cx, cy = (300, 610) if mobile else (970, 270)
    b.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="none" stroke="{t["sage"]}" stroke-width="2" stroke-dasharray="4 10" class="fb spin"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="66" fill="{t["pastel"]}"/>' + text(cx, cy + 14, "</>", 40, t["deep"], MONO, "middle", 'font-weight="700"'))
    for i, n in enumerate(["react", "java", "python", "javascript"]):
        b.append(f'<g transform="rotate({i*90} {cx} {cy})"><g class="orbit" style="transform-origin:{cx}px {cy}px">'
                 f'<g class="counter" style="transform-origin:{cx}px {cy-120}px"><g transform="rotate({-i*90} {cx} {cy-120})">'
                 f'<circle cx="{cx}" cy="{cy-120}" r="31" fill="#F2F7F0" stroke="{t["sage"]}" stroke-width="2"/>{icon(n, cx-19, cy-139, 38)}</g></g></g></g>')
    css.append(".orbit{animation:orb 24s linear infinite}@keyframes orb{to{transform:rotate(360deg)}}"
               ".counter{animation:ctr 24s linear infinite}@keyframes ctr{to{transform:rotate(-360deg)}}"
               ".spin{animation:orb 60s linear infinite}")
    save(f"about-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, "".join(css), "About me, shown as a terminal session")


# ---------------------------------------------------------------- journey
STEPS = [("2022", "BSc begins", "Computer Science", "Surana College"), ("2025", "First internship", "Frontend with React.js", "Dyashin Technosoft"),
         ("2025", "MCA begins", "RV Institute of", "Technology & Mgmt"), ("2026", "Swasthya AI", "Multilingual medical", "chatbot"),
         ("Now", "Go Payana", "Mobility analytics,", "in progress"), ("2027", "MCA graduation", "Expected in June", "Next: developer role")]


def journey(t, theme, mobile):
    b, W = [], 600 if mobile else 1200
    if mobile:
        H = 990
        pts = [(90 + (26 if i % 2 else -10), 190 + i * 142) for i in range(6)]
    else:
        H = 610
        pts = [(110 + i * 196, 420 if i % 2 == 0 else 340) for i in range(6)]
    b.append(heading(t, "Developer journey", "From first year of computer science to what I'm building now.", 36 if mobile else 48))
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        d += (f" C{ax} {(ay+by)/2} {bx} {(ay+by)/2} {bx} {by}" if mobile else f" C{(ax+bx)/2} {ay} {(ax+bx)/2} {by} {bx} {by}")
    b.append(f'<path d="{d}" fill="none" stroke="{t["pastel"]}" stroke-width="14" stroke-linecap="round"/>')
    b.append(f'<path d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="3 13" class="march"/>')
    for i, ((px, py), (yr, title, l1, l2)) in enumerate(zip(pts, STEPS)):
        now = yr == "Now"
        if mobile:
            cx, cy, cw = 170, py - 58, 394
        else:
            cw = 180
            cx, cy = px - cw / 2, (py - 185 if i % 2 else py + 44)
            b.append(f'<path d="M{px} {py} V{cy+124 if i % 2 else cy}" stroke="{t["sage"]}" stroke-width="2"/>')
        b.append(f'<g class="float" style="animation-delay:{-i*.7}s">{rect(cx, cy, cw, 124 if not mobile else 116, t["tile"], 16, "stroke=%s%s%s" % (chr(34), t["accent"] if now else t["line"], chr(34)))}')
        tx = cx + (20 if mobile else cw / 2)
        an = "start" if mobile else "middle"
        b.append(text(tx, cy + 28, yr, 16, t["accent"], MONO, an, 'font-weight="700"') + text(tx, cy + 56, title, 21 if mobile else 19, t["ink"], SERIF, an, 'font-weight="700"'))
        if mobile:
            b.append(text(tx, cy + 82, f"{l1} · {l2}" if i in (0, 5) else f"{l1} {l2}", 17, t["muted"], anchor=an) + "</g>")
        else:
            b.append(text(tx, cy + 83, l1, 15, t["muted"], anchor=an) + text(tx, cy + 104, l2, 15, t["muted"], anchor=an) + "</g>")
        if now:
            b.append(f'<circle class="pulse" cx="{px}" cy="{py}" r="15" fill="{t["accent"]}"/>')
        b.append(f'<circle cx="{px}" cy="{py}" r="16" fill="{t["accent"] if i < 5 else t["tile"]}" stroke="{t["accent"]}" stroke-width="4"/>')
        b.append(f'<g transform="translate({px} {py-14})"><g class="sway" style="animation-delay:{-i}s"><path d="M0 0 C-2 -16 8 -24 20 -24 C20 -10 12 -2 0 0Z" fill="#6FAE7E"/></g></g>')
    css = ".march{animation:march 1.6s linear infinite}@keyframes march{to{stroke-dashoffset:-32}}"
    save(f"journey-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, css, "Developer journey from 2022 to 2027")


# ---------------------------------------------------------------- skills
GROUPS = [("Programming", [("java", "Java"), ("python", "Python"), ("javascript", "JavaScript")]),
          ("Frontend", [("html5", "HTML5"), ("css3", "CSS3"), ("react", "React.js"), ("angularjs", "AngularJS")]),
          ("Data and databases", [("sql", "SQL"), ("excel", "Excel"), ("powerbi", "Power BI")]),
          ("Tools and learning next", [("github", "GitHub"), ("docker", "Docker"), ("containers", "Containers")])]


def glyph(t, name, x, y):
    """Devicon logos where they exist; simple generic symbols for the rest."""
    if name in ("java", "python", "javascript", "html5", "css3", "react", "angularjs", "github", "docker"):
        return icon(name, x, y, 46)
    g = f'<g transform="translate({x} {y})" fill="none" stroke="#2E7D55" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
    shape = {"sql": '<ellipse cx="23" cy="9" rx="18" ry="6"/><path d="M5 9V37c0 3 8 6 18 6s18-3 18-6V9M5 23c0 3 8 6 18 6s18-3 18-6"/>',
             "excel": '<rect x="4" y="6" width="38" height="34" rx="4"/><path d="M4 17H42M4 29H42M17 6V40M30 6V40"/>',
             "powerbi": '<path d="M5 43H42"/><rect x="7" y="27" width="8" height="10"/><rect x="20" y="17" width="8" height="20"/><rect x="33" y="5" width="8" height="32"/>',
             "containers": '<rect x="4" y="25" width="18" height="17" rx="3"/><rect x="25" y="25" width="18" height="17" rx="3"/><rect x="14" y="5" width="18" height="17" rx="3"/>'}[name]
    return g + shape + "</g>"


def skills(t, theme, mobile):
    W = 600 if mobile else 1200
    cw, ch = (536, 180) if mobile else (542, 190)
    H = 140 + (4 if mobile else 2) * (ch + 20) + 16
    b = [heading(t, "Tech stack", "What I work with, and what I'm picking up now.", 32 if mobile else 48)]
    k = 0
    for i, (title, items) in enumerate(GROUPS):
        x = 32 if mobile else 48 + (i % 2) * (cw + 20)
        y = 128 + (i if mobile else i // 2) * (ch + 20)
        learn = i == 3
        b.append(rect(x, y, cw, ch, t["tile"], 18, f'stroke="{t["line"]}"'))
        b.append(text(x + 24, y + 36, title, 20, t["ink"], SERIF, extra='font-weight="700"'))
        step = (cw - 40) / 4
        for j, (key, label) in enumerate(items):
            ix = x + 20 + j * step + (step - 88) / 2
            dashed = learn and key != "github"
            extra = f'stroke="{t["accent"]}" stroke-width="2" ' + ('stroke-dasharray="6 6" class="march"' if dashed else 'stroke-opacity=".25"')
            b.append(f'<g class="float" style="animation-delay:{-k*.45:.2f}s">{rect(ix, y+56, 88, 80, "#EEF6EC", 20, extra)}{glyph(t, key, ix+21, y+73)}</g>')
            b.append(text(ix + 44, y + 166, label, 16, t["muted"], anchor="middle"))
            k += 1
    css = ".march{animation:march 2s linear infinite}@keyframes march{to{stroke-dashoffset:-24}}"
    save(f"skills-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, css, "Tech stack: " + ", ".join(l for _, it in GROUPS for _, l in it))


# ---------------------------------------------------------------- projects
def art(t, kind):
    """400 x 250 illustration for a project card."""
    o = [rect(0, 0, 400, 250, t["soft"], 20)]
    if kind == "payana":
        o.append("".join(f'<path d="M{x} 0V250" stroke="{t["pastel"]}" stroke-width="10"/>' for x in (70, 170, 290)))
        o.append("".join(f'<path d="M0 {y}H400" stroke="{t["pastel"]}" stroke-width="10"/>' for y in (60, 140, 205)))
        route = "M50 205 H170 V140 H290 V60 H350"
        o.append(f'<path d="{route}" fill="none" stroke="{t["accent"]}" stroke-width="7" stroke-linejoin="round" stroke-dasharray="14 10" class="march"/>')
        o.append(f'<circle class="pulse" cx="230" cy="140" r="14" fill="#E9A23B"/><circle cx="230" cy="140" r="9" fill="#E9A23B"/><circle class="pulse" style="animation-delay:-1.2s" cx="70" cy="60" r="12" fill="#E5604D"/><circle cx="70" cy="60" r="8" fill="#E5604D"/>')
        o.append('<g><animateMotion dur="7s" repeatCount="indefinite" path="' + route + '"/><rect x="-20" y="-13" width="40" height="24" rx="7" fill="#1F5C43"/><path d="M-13 -7h10v8h-10zM2 -7h10v8H2z" fill="#D8EFE6"/><circle cx="-10" cy="11" r="5" fill="#10251B"/><circle cx="10" cy="11" r="5" fill="#10251B"/></g>')
        o.append('<g transform="translate(350 60)"><g class="float"><path d="M0 0 C-22 -26 -20 -48 0 -48 S22 -26 0 0Z" fill="#E5604D"/><circle cy="-31" r="8" fill="#fff"/></g></g>')
    elif kind == "swasthya":
        for i, (x, y, w, c, fg, s) in enumerate([(24, 24, 230, t["tile"], t["ink"], "I have fever and headache."), (196, 84, 180, t["accent"], t["on"], "Since when?")]):
            o.append(f'<g class="msg" style="animation-delay:{i*.3}s">{rect(x, y, w, 44, c, 18)}{text(x+18, y+28, s, 16, fg)}</g>')
        o.append(f'<g class="msg" style="animation-delay:.6s">{rect(24, 144, 92, 36, t["tile"], 16)}' + "".join(f'<circle class="dot" style="animation-delay:{i*.2}s" cx="{48+i*22}" cy="162" r="5" fill="{t["sage"]}"/>' for i in range(3)) + "</g>")
        o.append(f'<path d="M20 218H120l14-22 18 40 18-52 16 34h40l10-14 12 14h132" fill="none" stroke="#E5604D" stroke-width="4" stroke-linejoin="round" class="ecg"/>')
        o.append('<g transform="translate(330 164)"><g class="float"><circle r="28" fill="#E5604D"/><path d="M-6 -15h12v9h9v12h-9v9h-12v-9h-9v-12h9z" fill="#fff"/></g></g>')
    else:
        for i, (x, y, r) in enumerate([(70, 46, -9), (110, 34, -2), (150, 28, 5)]):
            o.append(f'<g transform="rotate({r} {x+70} {y+95})">{rect(x, y, 140, 190, t["tile"] if i else t["pastel"], 10, "stroke=%s%s%s" % (chr(34), t["sage"], chr(34)))}</g>')
        o.append('<g transform="rotate(5 220 123)">' + rect(168, 52, 90, 10, t["deep"], 4) + "".join(rect(168, 78 + i * 20, 104 - (i % 3) * 18, 7, t["sage"], 3) for i in range(7))
                 + '<rect class="hl" x="166" y="115" width="108" height="14" rx="4" fill="#E9C46A" opacity=".55"/></g>')
        o.append(f'<g class="scan"><circle cx="262" cy="130" r="42" fill="#D8EFE6" fill-opacity=".35" stroke="{t["accent"]}" stroke-width="9"/><path d="M292 162l34 36" stroke="{t["accent"]}" stroke-width="14" stroke-linecap="round"/></g>')
    return "".join(o)


ART_CSS = """
.march{animation:march 1.4s linear infinite}@keyframes march{to{stroke-dashoffset:-48}}
.msg{animation:msg 7s ease-out infinite}@keyframes msg{0%,80%{opacity:1;transform:translateY(0)}86%,90%{opacity:0;transform:translateY(12px)}100%{opacity:1;transform:translateY(0)}}
.dot{animation:dot 1s ease-in-out infinite}@keyframes dot{50%{opacity:.2}}
.ecg{stroke-dasharray:520 90;animation:ecg 3s linear infinite}@keyframes ecg{to{stroke-dashoffset:-610}}
.scan{animation:scan 6s ease-in-out infinite}@keyframes scan{50%{transform:translate(-70px,-30px)}}
.hl{animation:hl 3s ease-in-out infinite}@keyframes hl{50%{opacity:.12}}
"""

PROJECTS = [
    ("payana", "Go Payana", "AI-based urban mobility demand analytics and prediction",
     ["Uses live traffic data and machine learning to", "study congestion and predict traffic conditions,", "with FastAPI services and a passenger app."],
     ["Python", "FastAPI", "Scikit-learn", "Pandas", "React Native", "TomTom API"], "In progress"),
    ("swasthya", "Swasthya AI", "Intelligent medical chatbot",
     ["Symptom guidance in English, Hindi, Kannada and", "Telugu, nearby hospitals, prescription PDFs and", "SOS SMS. Educational project, not medical advice."],
     ["Python", "Streamlit", "Llama", "Hugging Face", "SQLite", "Twilio"], "View repository →"),
    ("research", "ResearchHub", "Academic research management application",
     ["A static AngularJS web app for browsing research", "publications, with a demonstration of plagiarism", "checking and AI-content highlighting."],
     ["AngularJS", "JavaScript", "HTML", "CSS"], "View repository →"),
]


def project(t, theme, mobile, p):
    kind, name, sub, lines, tags, status = p
    W, H = (600, 690) if mobile else (1200, 340)
    b, x = [], 32 if mobile else 48
    if mobile:
        b.append(f'<g transform="translate(32 28) scale(1.34)">{art(t, kind)}</g>')
        y = 420
    else:
        b.append(f'<g transform="translate(752 45)">{art(t, kind)}</g>')
        y = 70
    b.append(text(x, y, name, 36, t["deep"], SERIF, extra='font-weight="700"') + text(x, y + 34, sub, 19 if mobile else 20, t["ink"], extra='font-weight="600"'))
    b += [text(x, y + 72 + i * 26, l, 18, t["muted"]) for i, l in enumerate(lines)]
    chips, bottom = pills(t, x, y + 142, tags, 536 if mobile else 680, 15)
    b.append(chips + text(x, H - 24, status, 17, t["accent"], extra='font-weight="700"'))
    save(f"project-{kind}-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, ART_CSS, f"{name}: {sub}")


# ---------------------------------------------------------------- education + internship
def education(t, theme, mobile):
    W = 600 if mobile else 1200
    cards = [("EDUCATION", "Master of Computer Applications", ["RV Institute of Technology & Management", "VTU, Bengaluru · 2025 to 2027", "CGPA 9.28"]),
             ("EDUCATION", "BSc Computer Science", ["Surana College Autonomous", "Bangalore University · 2022 to 2025", "CGPA 9.3 · Overall 2nd rank"]),
             ("INTERNSHIP", "Frontend Development Intern", ["Dyashin Technosoft · Jan to Mar 2025", "Responsive React.js interfaces and", "10+ reusable UI components"])]
    b = [heading(t, "Education and internship", "Where I've studied and worked.", 32 if mobile else 48)]
    for i, (kind, title, lines) in enumerate(cards):
        w = 536 if mobile else 357
        x, y = (32, 128 + i * 196) if mobile else (48 + i * (w + 16), 128)
        b.append(rect(x, y, w, 180, t["tile"], 18, f'stroke="{t["line"]}"') + rect(x, y + 20, 6, 140, t["accent"], 3))
        b.append(text(x + 24, y + 34, kind, 13, t["accent"], MONO, extra='font-weight="700"') + text(x + 24, y + 68, title, 19, t["ink"], SERIF, extra='font-weight="700"'))
        b += [text(x + 24, y + 102 + k * 26, l, 16, t["muted"]) for k, l in enumerate(lines)]
        b.append(f'<g transform="translate({x+w-38} {y+36})"><g class="float" style="animation-delay:{-i}s">' +
                 (f'<path d="M-20 0L0 -9 20 0 0 9Z" fill="{t["accent"]}"/><path d="M-11 5v8c6 5 16 5 22 0V5L0 10Z" fill="{t["sage"]}"/>' if kind == "EDUCATION" else
                  f'<rect x="-18" y="-7" width="36" height="22" rx="4" fill="{t["accent"]}"/><path d="M-8 -7v-6h16v6" fill="none" stroke="{t["sage"]}" stroke-width="4"/>') + "</g></g>")
    y = 128 + (3 * 196 if mobile else 204)
    b.append(text(32 if mobile else 48, y + 14, "Certifications", 22, t["ink"], SERIF, extra='font-weight="700"'))
    chips, bottom = pills(t, 32 if mobile else 48, y + 34, ["Java Basics · HackerRank", "Python 101 for Data Science · IBM Cognitive Class", "Data Science & Analytics · HP LIFE",
                          "Networking Basics · Cisco Networking Academy", "Introduction to MongoDB · MongoDB"], 536 if mobile else 1104, 16)
    save(f"education-{'mobile-' if mobile else ''}{theme}", W, int(bottom + 32), "".join(b) + chips, t, "", "Education, internship and certifications")


# ---------------------------------------------------------------- footer + buttons
def footer(t, theme, mobile):
    W, H = (600, 300) if mobile else (1200, 300)
    k = W / 1200
    b = [text(W / 2, 74, "Thanks for stopping by!", 32, t["deep"], SERIF, "middle", 'font-weight="700"'),
         text(W / 2, 112, "Let's build something useful together.", 20, t["muted"], anchor="middle")]
    b.append(f'<g transform="scale({k} 1)"><path class="hill" d="M-60 210 Q200 130 460 205 T960 195 T1260 190 V300 H-60Z" fill="{t["pastel"]}"/>'
             f'<path class="hill" style="animation-delay:-4s" d="M-60 250 Q260 190 600 245 T1260 230 V300 H-60Z" fill="{t["sage"]}"/></g>')
    random.seed(11)
    for i in range(int(W / 60)):
        x, h = 25 + i * 60 + random.randint(-12, 12), random.randint(28, 62)
        c = random.choice(["#F4A7A0", "#F6D47A", "#FFFFFF", "#C9B8F0"])
        b.append(f'<g class="sway" style="animation-delay:{-random.random()*5:.1f}s"><path d="M{x} 282 V{282-h}" stroke="#2F6D4E" stroke-width="3"/>'
                 f'<path d="M{x} {282-h/3} q14 -4 16 -16 q-14 0 -16 16" fill="#3F8259"/>'
                 + "".join(f'<circle cx="{x+dx}" cy="{282-h+dy}" r="6" fill="{c}"/>' for dx, dy in [(-6, 0), (6, 0), (0, -6), (0, 6)])
                 + f'<circle cx="{x}" cy="{282-h}" r="4" fill="#E9A23B"/></g>')
    b.append(f'<rect y="280" width="{W}" height="20" fill="#2F6D4E"/><g class="walk">{ladybug(0, 273, 1.1)}</g>')
    css = (".hill{animation:hill 9s ease-in-out infinite}@keyframes hill{50%{transform:translateX(40px)}}"
           f".walk{{animation:walk 22s linear infinite}}@keyframes walk{{from{{transform:translateX(-30px)}}to{{transform:translateX({W+30}px)}}}}")
    save(f"footer-{'mobile-' if mobile else ''}{theme}", W, H, "".join(b), t, css, "Thanks for stopping by")


def buttons(t, theme):
    marks = {"portfolio": '<circle r="11"/><path d="M-11 0H11M0 -11C-7 -5 -7 5 0 11C7 5 7 -5 0 -11"/>',
             "linkedin": '<circle cx="-6" cy="-5" r="3.5"/><circle cx="7" cy="-2" r="3"/><path d="M-12 10c1-9 11-9 12 0M2 9c1-7 9-7 10 0"/>',
             "email": '<rect x="-12" y="-9" width="24" height="18" rx="3"/><path d="M-12 -7L0 2 12 -7"/>',
             "github": '<path d="M-5 -9L-12 0-5 9M5 -9L12 0 5 9"/>'}
    for n, label in [("portfolio", "Portfolio"), ("linkedin", "LinkedIn"), ("email", "Email"), ("github", "Repositories")]:
        b = (rect(0, 0, 220, 64, t["deep"], 22) + f'<g transform="translate(40 32)" fill="none" stroke="{t["on"]}" stroke-width="2.5" stroke-linecap="round">{marks[n]}</g>'
             + text(66, 39, label, 20, t["on"], extra='font-weight="700"') + '<rect class="shine" x="-60" y="0" width="30" height="64" fill="#fff" opacity=".22"/>')
        save(f"btn-{n}-{theme}", 220, 64, b, t, ".shine{animation:shine 4s ease-in-out infinite}@keyframes shine{0%,60%{transform:translateX(0) skewX(-20deg)}100%{transform:translateX(340px) skewX(-20deg)}}", label)


if __name__ == "__main__":
    for theme, t in THEMES.items():
        buttons(t, theme)
        for mobile in (False, True):
            for fn in (hero, about, journey, skills, education, footer):
                fn(t, theme, mobile)
            for p in PROJECTS:
                project(t, theme, mobile, p)
    print("built", len(os.listdir(ASSETS)), "files")
