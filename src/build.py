"""Genera los SVG y el README del perfil de GitHub.
Uso:  python build.py            (desde github-profile/src)
Edita la sección DATOS y vuelve a ejecutar.
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

OUT = Path(__file__).resolve().parent.parent
USER = "OscarFabianAnguchoVega242005"

# ───────────────────────── DATOS ─────────────────────────
INFO = [
    ("Subject", "Oscar Fabián Angucho Vega"),
    ("Role", "Full-Stack Developer Jr."),
    ("Origin", "Colombia"),
    ("Status", "Building • Learning"),
    ("Focus", "Web apps · Agentes de IA"),
    ("Core.Stack", "TypeScript · React · Node.js"),
    ("Mobile", "Flutter / Dart"),
    ("Data", "PostgreSQL · Supabase"),
    ("Deploy", "Vercel · Render"),
    ("Venture", "DevPro Solutions"),
    ("Languages", "Español (nativo)"),
]
SKILLS = [("Frontend", 80), ("Backend", 65), ("Bases de datos", 60),
          ("Mobile", 55), ("IA / Agentes", 65), ("UI/UX", 70)]
LANGS = [("TypeScript", 75), ("JavaScript", 75), ("Dart", 60),
         ("SQL", 60), ("HTML/CSS", 85)]
TOOLS = [("GIT", "#f05033"), ("GITHUB", "#e6edf3"), ("VS CODE", "#3ea7f0"),
         ("VERCEL", "#e6edf3"), ("RENDER", "#8a7dff")]
PROJECTS = [
    ("Oil-Industry-Control-System", "Sistema de monitoreo y control industrial", "TypeScript", "#3178c6"),
    ("Agente-AI-Frontend", "Interfaz web para un agente de IA", "TypeScript", "#3178c6"),
    ("Nexo-AI-apks", "Descargas de la app Nexo AI para Android", "HTML", "#e34c26"),
    ("Aura-Music-Player", "Reproductor de música local", "HTML", "#e34c26"),
]
CONNECT = [("GITHUB", f"https://github.com/{USER}", "#e6edf3"),
           ("DEVPRO SOLUTIONS", f"https://github.com/{USER}/DevPro-Solutions", "#9b87ff")]

# ───────────────────────── ESTILO ─────────────────────────
BG, PANEL, LINE, DIM = "#0d1117", "#0f1626", "#243049", "#8b96ab"
TXT, ACC, CYAN, GREEN, RED = "#e6edf3", "#9b87ff", "#58d5e8", "#3fb950", "#ff5f6d"
FONT = "font-family:'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"
MONO = "font-family:'JetBrains Mono',Consolas,'SFMono-Regular',monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>text{{{FONT}}} .m{{{MONO}}}{style}</style>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:28s} {len(content.encode()) / 1024:7.1f} KB")


# ───────────────────────── RETRATO PUNTEADO ─────────────────────────
def dots(pw, ph):
    src = Image.open(Path(__file__).parent / "avatar.png").convert("L").resize((460, 460))
    mask = Image.new("L", src.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((140, 25, 235, 150), fill=255)
    md.polygon([(170, 135), (215, 135), (290, 140), (325, 175), (345, 240), (360, 300),
                (400, 340), (430, 400), (180, 400), (150, 330), (130, 280), (125, 200), (140, 155)], fill=255)
    md.polygon([(212, 90), (262, 90), (262, 190), (212, 190)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(4))
    im = ImageEnhance.Contrast(src).enhance(1.4)
    box = (100, 10, 420, 400)
    im, mask = im.crop(box), mask.crop(box)
    step = 2.4
    gw, gh = int(pw / step), int(ph / step)
    im, mask = im.resize((gw, gh), Image.LANCZOS), mask.resize((gw, gh), Image.LANCZOS)
    px, mk = im.load(), mask.load()
    rnd = random.Random(7)
    pts = []
    for y in range(gh):
        for x in range(gw):
            m = mk[x, y] / 255
            if m < 0.05:
                continue
            v = px[x, y] / 255
            if rnd.random() < (0.12 + 0.88 * v ** 0.85) * m * 0.9:
                pts.append((round(x * step + rnd.uniform(-.5, .5), 1), round(y * step + rnd.uniform(-.5, .5), 1)))
    return pts


# ───────────────────────── TARJETA PRINCIPAL ─────────────────────────
def profile():
    W, H = 1040, 560
    b = []
    b.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{BG}" stroke="{LINE}"/>')
    b.append(f'<path d="M1 15a14 14 0 0 1 14-14h{W-30}a14 14 0 0 1 14 14v25H1z" fill="#111a2c"/>')
    b.append(f'<line x1="1" y1="40" x2="{W-1}" y2="40" stroke="{LINE}"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b.append(f'<circle cx="{24+i*20}" cy="20.5" r="6" fill="{c}"/>')
    b.append(f'<text x="{W/2}" y="25" text-anchor="middle" font-size="13" fill="{DIM}">profile.sh --live</text>')

    # panel izquierdo
    lx, ly, lw, lh = 20, 56, 360, 484
    b.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(f'<line x1="{lx}" y1="{ly+40}" x2="{lx+lw}" y2="{ly+40}" stroke="{LINE}"/>')
    b.append(f'<text x="{lx+18}" y="{ly+25}" font-size="12.5" font-weight="700" fill="{CYAN}" letter-spacing=".5">VISUAL.MAP</text>')
    b.append(f'<text class="m" x="{lx+lw-18}" y="{ly+25}" text-anchor="end" font-size="10" fill="{DIM}">300x360 / 1-BIT</text>')
    ax, ay, aw, ah = lx + 30, ly + 62, 300, 360
    bl = 14
    for (cx, cy, dx, dy) in [(ax, ay, 1, 1), (ax+aw, ay, -1, 1), (ax, ay+ah, 1, -1), (ax+aw, ay+ah, -1, -1)]:
        b.append(f'<path d="M{cx} {cy+dy*bl}V{cy}H{cx+dx*bl}" fill="none" stroke="{CYAN}" stroke-width="1.6"/>')
    pts = dots(aw - 20, ah - 10)
    # agrupa por bandas horizontales para animar la aparición de arriba a abajo
    bands = 12
    bh = (ah - 10) / bands
    groups = [[] for _ in range(bands)]
    for (x, y) in pts:
        groups[min(bands - 1, int(y / bh))].append(f"M{x} {y}h0")
    b.append(f'<g transform="translate({ax+10} {ay+8})" stroke="{ACC}" stroke-width="2.1" stroke-linecap="round">')
    for i, g in enumerate(groups):
        if g:
            b.append(f'<path class="band" style="animation-delay:{0.15+i*0.09:.2f}s" d="{"".join(g)}"/>')
    b.append('</g>')
    b.append(f'<rect class="scan" x="{ax}" y="{ay}" width="{aw}" height="2" fill="{CYAN}" opacity=".55"/>')
    b.append(f'<line x1="{lx+18}" y1="{ly+lh-34}" x2="{lx+lw-18}" y2="{ly+lh-34}" stroke="{LINE}"/>')
    b.append(f'<text class="m" x="{lx+18}" y="{ly+lh-14}" font-size="10" fill="{DIM}">PTS {len(pts)} · FS/DITHER</text>')
    b.append(f'<text class="m" x="{lx+lw-18}" y="{ly+lh-14}" text-anchor="end" font-size="10" fill="{DIM}">SRC: AVATAR</text>')

    # panel derecho
    rx, ry, rw, rh = 396, 56, 624, 484
    b.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="10" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(f'<line x1="{rx}" y1="{ry+40}" x2="{rx+rw}" y2="{ry+40}" stroke="{LINE}"/>')
    b.append(f'<text x="{rx+18}" y="{ry+25}" font-size="12.5" font-weight="700" fill="{CYAN}" letter-spacing=".5">SYSTEM.INFO</text>')
    handle = "@" + USER
    pw = len(handle) * 7.2 + 28
    px = rx + rw - 12 - pw
    b.append(f'<rect x="{px}" y="{ry+8}" width="{pw}" height="24" rx="12" fill="#13324a" stroke="#1f4d6b"/>')
    b.append(f'<text x="{px+pw/2}" y="{ry+24.5}" text-anchor="middle" font-size="12" fill="{CYAN}">{handle}</text>')
    b.append(f'<circle class="blink" cx="{px-52}" cy="{ry+20}" r="4.5" fill="{RED}"/>')
    b.append(f'<text x="{px-42}" y="{ry+24.5}" font-size="11" font-weight="700" fill="{RED}">LIVE</text>')
    y0, gap = ry + 74, 31
    for i, (k, v) in enumerate(INFO):
        y = y0 + i * gap
        d = 0.4 + i * 0.12
        b.append(f'<g class="row" style="animation-delay:{d:.2f}s">'
                 f'<text x="{rx+20}" y="{y}" font-size="13.5" fill="{DIM}">{esc(k)}</text>'
                 f'<line x1="{rx+20+len(k)*7.4+10}" y1="{y-4}" x2="{rx+rw-30-len(v)*7.6}" y2="{y-4}" stroke="{LINE}" stroke-dasharray="1 4"/>'
                 f'<text x="{rx+rw-20}" y="{y}" text-anchor="end" font-size="13.5" font-weight="600" fill="{TXT}">{esc(v)}</text></g>')
    fy = ry + rh - 34
    b.append(f'<line x1="{rx+18}" y1="{fy}" x2="{rx+rw-18}" y2="{fy}" stroke="{LINE}"/>')
    b.append(f'<circle class="blink2" cx="{rx+23}" cy="{fy+16}" r="4" fill="{GREEN}"/>')
    b.append(f'<text class="m" x="{rx+33}" y="{fy+20}" font-size="10.5" fill="{GREEN}">ALL SYSTEMS NOMINAL</text>')
    b.append(f'<text class="m" x="{rx+rw-18}" y="{fy+20}" text-anchor="end" font-size="10.5" fill="{DIM}">UTC-5 · COLOMBIA NODE</text>')
    b.append(f'<text class="m cursor" x="{rx+20}" y="{fy-14}" font-size="12" fill="{ACC}">$ whoami --verbose ▍</text>')

    style = (" .band{opacity:0;animation:fade .6s ease forwards}"
             " .row{opacity:0;animation:row .5s ease forwards}"
             " .scan{animation:scan 3.2s linear infinite}"
             " .blink{animation:blink 1.2s steps(2) infinite}"
             " .blink2{animation:pulse 2s ease-in-out infinite}"
             " .cursor{animation:blink 1s steps(2) infinite}"
             " @keyframes fade{to{opacity:1}}"
             " @keyframes row{from{opacity:0;transform:translateX(8px)}to{opacity:1;transform:none}}"
             f" @keyframes scan{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:.55}}90%{{opacity:.55}}100%{{transform:translateY({ah}px);opacity:0}}}}"
             " @keyframes blink{50%{opacity:0}}"
             " @keyframes pulse{50%{opacity:.35}}")
    write("profile.svg", svg(W, H, "".join(b), style))


# ───────────────────────── TÍTULOS ─────────────────────────
def title(name, text):
    W, H = 1000, 70
    body = (f'<text x="{W/2}" y="42" text-anchor="middle" font-size="32" font-weight="500" fill="{TXT}">{esc(text)}</text>'
            f'<line x1="0" y1="62" x2="{W}" y2="62" stroke="#30363d" stroke-width="1.5"/>')
    write(name, svg(W, H, body))


# ───────────────────────── PILDORAS ─────────────────────────
def pills(name, items, glow=False):
    H, gap = 40, 12
    widths = [len(t) * 10 + 52 for t, *_ in items]
    W = sum(widths) + gap * (len(items) - 1) + 4
    x, b = 2, []
    for (t, *rest), w in zip(items, widths):
        c = rest[-1]
        b.append(f'<rect x="{x}" y="2" width="{w}" height="{H-4}" rx="6" fill="#0d1117" stroke="#30363d"/>'
                 f'<rect x="{x+16}" y="{H/2-5}" width="10" height="10" rx="2" fill="{c}" transform="rotate(45 {x+21} {H/2})"/>'
                 f'<text x="{x+36}" y="{H/2+5.5}" font-size="15" font-weight="500" fill="{TXT}" letter-spacing="1">{esc(t)}</text>')
        x += w + gap
    write(name, svg(W, H, "".join(b)))


# ───────────────────────── RADARES ─────────────────────────
def radar(name, heading, data):
    W, H = 520, 440
    cx, cy, R = W / 2, 245, 120
    n = len(data)
    ang = [-math.pi / 2 + 2 * math.pi * i / n for i in range(n)]
    pt = lambda a, r: (cx + r * math.cos(a), cy + r * math.sin(a))
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{BG}" stroke="#30363d"/>',
         f'<text x="{W/2}" y="40" text-anchor="middle" font-size="17" font-weight="600" fill="{TXT}">{esc(heading)}</text>']
    for k in range(1, 6):
        ring = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(a, R * k / 5) for a in ang))
        b.append(f'<polygon points="{ring}" fill="none" stroke="#2a3140"/>')
    for a in ang:
        x, y = pt(a, R)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#2a3140"/>')
    poly = [pt(a, R * v / 100) for a, (_, v) in zip(ang, data)]
    ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
    b.append(f'<g class="grow" style="transform-origin:{cx}px {cy}px">'
             f'<polygon points="{ps}" fill="{ACC}" fill-opacity=".22" stroke="{ACC}" stroke-width="2.2" stroke-linejoin="round"/>')
    for x, y in poly:
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{ACC}"/>')
    b.append('</g>')
    for a, (lab, v) in zip(ang, data):
        x, y = pt(a, R + 26)
        c = math.cos(a)
        anchor = "middle" if abs(c) < 0.3 else ("start" if c > 0 else "end")
        if abs(c) < 0.3:
            y += -14 if math.sin(a) < 0 else 10
        b.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="13.5" font-weight="500" fill="{TXT}">{esc(lab)}</text>'
                 f'<text x="{x:.1f}" y="{y+16:.1f}" text-anchor="{anchor}" font-size="11.5" fill="{DIM}">{v}</text>')
    style = (" .grow{animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}"
             " @keyframes grow{from{transform:scale(0);opacity:0}to{transform:scale(1);opacity:1}}")
    write(name, svg(W, H, "".join(b), style))


# ───────────────────────── PROYECTOS ─────────────────────────
def project_card(i, repo, desc, lang, color):
    W, H = 490, 120
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="10" fill="{PANEL}" stroke="{LINE}"/>',
         f'<text class="m" x="22" y="32" font-size="11" fill="{CYAN}">REPO.{i+1:02d}</text>',
         f'<text x="22" y="58" font-size="17" font-weight="600" fill="{TXT}">{esc(repo)}</text>',
         f'<text x="22" y="82" font-size="13" fill="{DIM}">{esc(desc)}</text>',
         f'<circle cx="28" cy="101" r="5" fill="{color}"/>',
         f'<text x="40" y="105" font-size="12" fill="{DIM}">{lang}</text>',
         f'<text x="{W-22}" y="32" text-anchor="end" font-size="15" fill="{ACC}">↗</text>']
    write(f"card-{i+1}.svg", svg(W, H, "".join(b)))


# ───────────────────────── README ─────────────────────────
def readme():
    cards = "\n".join(
        f'  <a href="https://github.com/{USER}/{r}"><img src="card-{i+1}.svg" width="49%" alt="{r}" /></a>'
        for i, (r, *_) in enumerate(PROJECTS))
    connect = "\n".join(
        f'  <a href="{url}"><img src="badge-{i+1}.svg" height="34" alt="{t.title()}" /></a>'
        for i, (t, url, _) in enumerate(CONNECT))
    md = f"""<div align="center">

<img src="profile.svg" alt="Oscar Angucho · profile" width="100%" />

</div>

<p align="center"><img src="title-stack.svg" width="100%" alt="Stack" /></p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,js,html,css,react,nodejs,express,flutter,dart,postgres,supabase,vercel&perline=12" alt="Tech stack" />
</p>

<p align="center">
  <img src="badges-tools.svg" height="34" alt="Git, GitHub, VS Code, Vercel, Render" />
</p>

<p align="center"><img src="title-signals.svg" width="100%" alt="Signals" /></p>

<p align="center">
  <img src="radar-skills.svg" width="49%" alt="Skill radar" />
  <img src="radar-languages.svg" width="49%" alt="Language stack" />
</p>

<p align="center"><img src="title-projects.svg" width="100%" alt="Projects" /></p>

<p align="center">
{cards}
</p>

<p align="center"><img src="title-connect.svg" width="100%" alt="Connect" /></p>

<p align="center">
{connect}
</p>
"""
    write("README.md", md)


if __name__ == "__main__":
    profile()
    for n, t in [("stack", "Stack"), ("signals", "Signals"), ("projects", "Projects"), ("connect", "Connect")]:
        title(f"title-{n}.svg", t)
    pills("badges-tools.svg", TOOLS)
    for i, (t, _, c) in enumerate(CONNECT):
        pills(f"badge-{i+1}.svg", [(t, c)])
    radar("radar-skills.svg", "Skill Radar", SKILLS)
    radar("radar-languages.svg", "Language Stack", LANGS)
    for i, p in enumerate(PROJECTS):
        project_card(i, *p)
    readme()
