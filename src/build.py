"""Genera los SVG y el README del perfil de GitHub (diseño "editor de código").
Uso:  python build.py   (desde github-profile/src)
Edita la sección DATOS y vuelve a ejecutar.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
USER = "OscarFabianAnguchoVega242005"

# ───────────────────────── DATOS ─────────────────────────
NAME_SHORT = "Oscar Angucho"
TAGLINE = "full-stack developer jr. · colombia"

# Código que aparece en el editor. Cada línea es una lista de (tipo, texto).
# tipos: k=keyword, s=string, p=propiedad, n=número/bool, c=comentario, t=tipo, x=texto normal
CODE = [
    [("c", "// perfil.ts")],
    [("k", "import "), ("x", "{ Café, Código } "), ("k", "from "), ("s", '"@colombia/dev"'), ("x", ";")],
    [],
    [("k", "const "), ("p", "oscar"), ("x", ": "), ("t", "Developer"), ("x", " = {")],
    [("x", "  "), ("p", "nombre"), ("x", ": "), ("s", '"Oscar Fabián Angucho Vega"'), ("x", ",")],
    [("x", "  "), ("p", "rol"), ("x", ": "), ("s", '"Full-Stack Developer Jr."'), ("x", ",")],
    [("x", "  "), ("p", "ubicación"), ("x", ": "), ("s", '"Colombia"'), ("x", ",")],
    [("x", "  "), ("p", "enfoque"), ("x", ": ["), ("s", '"Web apps"'), ("x", ", "), ("s", '"Agentes de IA"'), ("x", ", "), ("s", '"Apps móviles"'), ("x", ", "), ("s", '"IoT"'), ("x", "],")],
    [("x", "  "), ("p", "stack"), ("x", ": {")],
    [("x", "    "), ("p", "frontend"), ("x", ": ["), ("s", '"TypeScript"'), ("x", ", "), ("s", '"React"'), ("x", ", "), ("s", '"Tailwind"'), ("x", ", "), ("s", '"Vite"'), ("x", "],")],
    [("x", "    "), ("p", "backend"), ("x", ": ["), ("s", '"Node.js"'), ("x", ", "), ("s", '"Express"'), ("x", ", "), ("s", '"Python"'), ("x", ", "), ("s", '"PostgreSQL"'), ("x", ", "), ("s", '"MySQL"'), ("x", "],")],
    [("x", "    "), ("p", "mobile"), ("x", ": ["), ("s", '"Flutter"'), ("x", ", "), ("s", '"Dart"'), ("x", ", "), ("s", '"Kotlin"'), ("x", "],")],
    [("x", "    "), ("p", "iot"), ("x", ": ["), ("s", '"ESP32"'), ("x", ", "), ("s", '"C/C++"'), ("x", ", "), ("s", '"PlatformIO"'), ("x", "],")],
    [("x", "  },")],
    [("x", "  "), ("p", "deploy"), ("x", ": [")],
    [("x", "    "), ("s", '"Cloudflare"'), ("x", ", "), ("s", '"Vercel"'), ("x", ", "), ("s", '"Netlify"'), ("x", ", "), ("s", '"Render"'), ("x", ",")],
    [("x", "    "), ("s", '"Supabase"'), ("x", ", "), ("s", '"Firebase"'), ("x", ", "), ("s", '"VPS"'), ("x", ",")],
    [("x", "  ],")],
    [("x", "  "), ("p", "seguridad"), ("x", ": "), ("s", '"cero secretos en los repos"'), ("x", ",")],
    [("x", "  "), ("p", "emprendimiento"), ("x", ": "), ("s", '"DevPro Solutions"'), ("x", ",")],
    [("x", "  "), ("p", "aprendiendo"), ("x", ": "), ("n", "true"), ("x", ",")],
    [("x", "};")],
    [],
    [("k", "export default "), ("p", "oscar"), ("x", ";")],
]
# (nombre, nivel 0-100, respaldo)
SKILLS = [("Frontend", 85, "React · Tailwind · Vite"), ("Backend", 75, "Express · JWT · Zod"),
          ("Bases de datos", 75, "Postgres · MySQL · Firestore"), ("Mobile", 80, "Flutter · 8 apps · auto-update"),
          ("IA / Agentes", 70, "Gemini · MCP · voz"), ("DevOps / Deploy", 70, "VPS · Workers · Actions"),
          ("Seguridad", 85, "Helmet · CSP · JWT · rate-limit"), ("IoT", 55, "ESP32 · sensores")]
LANGS = [("TypeScript", 85, "lenguaje principal"), ("JavaScript", 85, "9 repos"),
         ("HTML / CSS", 85, "19 repos"), ("Dart", 80, "8 apps Flutter"),
         ("SQL", 70, "Postgres · MySQL · Supabase"), ("Python", 60, "voz · Flask")]
# % real del código en los 29 repos (GitHub, sin código generado por Flutter ni este repo; 12/2026)
USAGE = [("TypeScript", 33.6, "#3178c6"), ("Dart", 23.9, "#00b4ab"), ("JavaScript", 18.2, "#f1e05a"),
         ("HTML", 11.9, "#e34c26"), ("Python", 4.9, "#4b8bbe"), ("CSS", 4.6, "#a27ce6"), ("Kotlin", 1.6, "#f18e33")]
# Vercel, Render y Supabase ya salen como íconos en el stack.
TOOLS = ["GIT", "GITHUB", "GITHUB ACTIONS", "VS CODE", "ANDROID STUDIO", "PLATFORMIO"]
PROJECTS = [
    ("Oil-Industry-Control-System", "Sistema de monitoreo y control industrial", "TypeScript", "#3178c6"),
    ("Agente-AI-Frontend", "Interfaz web para un agente de IA", "TypeScript", "#3178c6"),
    ("Nexo-AI-apks", "Descargas de la app Nexo AI para Android", "HTML", "#e34c26"),
    ("Aura-Music-Player", "Reproductor de música local", "HTML", "#e34c26"),
]
CONNECT = [  # (archivo, ícono, etiqueta, texto visible, acción, enlace)
    ("contact-web", "web", "sitio web", "devpro-solutions.pages.dev", "visitar", "https://devpro-solutions.pages.dev/"),
    ("contact-mail", "mail", "correo", "Oscarfabianangucho@gmail.com", "escribirme", "mailto:Oscarfabianangucho@gmail.com"),
]

# ───────────────────────── ESTILO ─────────────────────────
BG, PANEL, PANEL2, LINE = "#0b0e14", "#11151f", "#0e121a", "#222938"
TXT, DIM, FAINT = "#e6e9ef", "#7f8aa3", "#4a5368"
AMBER, PINK, BLUE, GREEN, CYAN = "#ffb86c", "#ff7ab2", "#7aa2ff", "#a5e075", "#7dcfff"
TOK = {"k": PINK, "s": GREEN, "p": CYAN, "n": AMBER, "c": FAINT, "t": BLUE, "x": "#c8cfdc"}
SANS = "font-family:'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"
MONO = "font-family:'JetBrains Mono','Cascadia Code',Consolas,'SFMono-Regular',monospace"
GRAD = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{AMBER}"/><stop offset=".5" stop-color="{PINK}"/>'
        f'<stop offset="1" stop-color="{BLUE}"/></linearGradient>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, style="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{GRAD}{defs}</defs>'
            f'<style>text{{{SANS}}} .m{{{MONO}}}{style}</style>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:22s} {len(content.encode()) / 1024:6.1f} KB")


# ───────────────────────── HERO ─────────────────────────
def hero():
    W, H = 1000, 230
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{BG}" stroke="{LINE}"/>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#dots)"/>',
         f'<rect x="24" y="0" width="{W-48}" height="3" rx="1.5" fill="url(#g)"/>']
    cx, cy = 840, 115
    for r, d, c in [(78, 18, AMBER), (54, 12, PINK), (30, 8, BLUE)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-dasharray="2 5"/>')
        b.append(f'<g class="spin" style="animation-duration:{d}s;transform-origin:{cx}px {cy}px">'
                 f'<circle cx="{cx+r}" cy="{cy}" r="5" fill="{c}"/></g>')
    b.append(f'<text class="m" x="{cx}" y="{cy+5}" text-anchor="middle" font-size="15" font-weight="700" fill="{TXT}">&lt;/&gt;</text>')

    b.append(f'<text class="m" x="56" y="70" font-size="14" fill="{DIM}">hola, soy</text>')
    b.append(f'<text x="54" y="128" font-size="54" font-weight="800" fill="url(#g)" letter-spacing="-1">{esc(NAME_SHORT)}</text>')
    tw = len(TAGLINE) * 9.7 + 30
    b.append(f'<g clip-path="url(#tag)"><text class="m" x="56" y="168" font-size="16" fill="{TXT}">'
             f'<tspan fill="{PINK}">&gt;</tspan> {esc(TAGLINE)}</text>'
             f'<rect class="type" x="52" y="150" width="{tw}" height="26" fill="{BG}"/></g>')
    b.append(f'<rect class="caret" x="{56+tw-18}" y="153" width="9" height="19" fill="{AMBER}"/>')
    x = 56
    for t, c in [("disponible para proyectos", GREEN), ("UTC-5", BLUE)]:
        w = len(t) * 7.2 + 34
        b.append(f'<rect x="{x}" y="186" width="{w}" height="24" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<circle class="pulse" cx="{x+14}" cy="198" r="4" fill="{c}"/>'
                 f'<text class="m" x="{x+25}" y="202" font-size="11.5" fill="{DIM}">{t}</text>')
        x += w + 10
    defs = (f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1" fill="#1a2030"/></pattern>'
            f'<clipPath id="tag"><rect x="50" y="148" width="{tw+10}" height="30"/></clipPath>')
    style = (" .spin{animation:spin linear infinite}"
             f" .type{{animation:type 2.4s steps({len(TAGLINE)+2}) .6s forwards}}"
             " .caret{opacity:0;animation:show 0s 3s forwards,blink 1s steps(2) 3s infinite}"
             " .pulse{animation:pulse 2s ease-in-out infinite}"
             " @keyframes spin{to{transform:rotate(360deg)}}"
             f" @keyframes type{{to{{transform:translateX({tw}px)}}}}"
             " @keyframes show{to{opacity:1}}"
             " @keyframes blink{50%{opacity:0}}"
             " @keyframes pulse{50%{opacity:.3}}")
    write("hero.svg", svg(W, H, "".join(b), style, defs))


# ───────────────────────── EDITOR ─────────────────────────
def editor():
    W = 1000
    lh, top = 22, 86
    H = top + len(CODE) * lh + 52
    side = 230
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{PANEL2}" stroke="{LINE}"/>']
    b.append(f'<path d="M1 13a12 12 0 0 1 12-12h{W-26}a12 12 0 0 1 12 12v23H1z" fill="{PANEL}"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b.append(f'<circle cx="{22+i*18}" cy="18" r="5.5" fill="{c}"/>')
    b.append(f'<text x="{W/2}" y="23" text-anchor="middle" font-size="12.5" fill="{DIM}">{USER} — Visual Studio Code</text>')
    b.append(f'<line x1="1" y1="36" x2="{W-1}" y2="36" stroke="{LINE}"/>')
    b.append(f'<rect x="1" y="36" width="{side}" height="{H-62}" fill="{PANEL}"/>')
    b.append(f'<line x1="{side+1}" y1="36" x2="{side+1}" y2="{H-26}" stroke="{LINE}"/>')
    b.append(f'<text x="20" y="62" font-size="11" font-weight="700" fill="{DIM}" letter-spacing="1">EXPLORADOR</text>')
    b.append(f'<text class="m" x="20" y="90" font-size="12.5" fill="{TXT}">▾ oscar</text>')
    y = 112
    for f, c, act in [("perfil.ts", BLUE, True), ("README.md", CYAN, False)]:
        if act:
            b.append(f'<rect x="1" y="{y-15}" width="{side}" height="22" fill="#1a2233"/>')
        b.append(f'<rect x="38" y="{y-9}" width="8" height="8" rx="2" fill="{c}"/>'
                 f'<text class="m" x="54" y="{y}" font-size="12.5" fill="{TXT if act else DIM}">{f}</text>')
        y += 24
    b.append(f'<text class="m" x="20" y="{y+8}" font-size="12.5" fill="{TXT}">▾ proyectos</text>')
    y += 32
    for r, _, _, c in PROJECTS:
        name = r if len(r) <= 20 else r[:19] + "…"
        b.append(f'<circle cx="42" cy="{y-4}" r="4" fill="{c}"/>'
                 f'<text class="m" x="54" y="{y}" font-size="12" fill="{DIM}">{esc(name)}</text>')
        y += 24
    tx = side + 1
    b.append(f'<rect x="{tx}" y="37" width="130" height="32" fill="{PANEL2}"/>'
             f'<rect x="{tx}" y="37" width="130" height="2" fill="url(#g)"/>'
             f'<rect x="{tx+16}" y="49" width="8" height="8" rx="2" fill="{BLUE}"/>'
             f'<text class="m" x="{tx+32}" y="58" font-size="12.5" fill="{TXT}">perfil.ts</text>'
             f'<text class="m" x="{tx+110}" y="58" font-size="12" fill="{DIM}">×</text>')
    b.append(f'<rect x="{tx+130}" y="37" width="{W-tx-131}" height="32" fill="{PANEL}"/>'
             f'<text class="m" x="{tx+148}" y="58" font-size="12.5" fill="{FAINT}">README.md</text>')
    b.append(f'<line x1="{tx}" y1="69" x2="{W-1}" y2="69" stroke="{LINE}"/>')
    cx0 = side + 60
    cw = W - cx0 - 20
    t, cps, kf, segs = 0.5, 0.012, [], []
    for i, ln in enumerate(CODE):
        y = top + 14 + i * lh
        b.append(f'<text class="m" x="{side+40}" y="{y}" text-anchor="end" font-size="12.5" fill="{FAINT}">{i+1}</text>')
        if not ln:
            continue
        spans = "".join(f'<tspan fill="{TOK[k]}">{esc(s)}</tspan>' for k, s in ln)
        n = len("".join(s for _, s in ln))
        dur = n * cps
        width = n * 7.6 + 4
        b.append(f'<text class="m" x="{cx0}" y="{y}" font-size="13" xml:space="preserve">{spans}</text>')
        b.append(f'<g clip-path="url(#code)"><rect x="{cx0-2}" y="{y-15}" width="{cw}" height="{lh}" fill="{PANEL2}" '
                 f'class="cv" style="animation-name:t{i}"/></g>')
        segs.append((i, n, width, t, t + dur))
        t += dur + 0.05
    total = t + 0.3
    for i, n, width, a, e in segs:
        pa, pe = 100 * a / total, 100 * e / total
        kf.append(f" @keyframes t{i}{{0%,{pa:.2f}%{{transform:none;animation-timing-function:steps({n})}}"
                  f"{pe:.2f}%,100%{{transform:translateX({width:.0f}px)}}}}")
    kf.append(f" .cv{{animation-duration:{total:.2f}s;animation-fill-mode:forwards}}"
              f" .caret{{animation:show {total:.2f}s steps(1,end) forwards,blink 1s steps(2) infinite}}"
              " @keyframes show{0%{opacity:0}99%{opacity:0}100%{opacity:1}}")
    end_y = top + 14 + (len(CODE) - 1) * lh
    endx = cx0 + len("".join(s for _, s in CODE[-1])) * 7.6 + 4
    b.append(f'<rect class="caret" x="{endx:.0f}" y="{end_y-13}" width="2" height="17" fill="{AMBER}"/>')
    sy = H - 26
    b.append(f'<path d="M1 {sy}h{W-2}v13a12 12 0 0 1-12 12H13A12 12 0 0 1 1 {sy+13}z" fill="#1b2130"/>')
    b.append(f'<text class="m" x="18" y="{sy+17}" font-size="11.5" fill="{TXT}" xml:space="preserve"><tspan fill="{PINK}">⎇</tspan> main   <tspan fill="{GREEN}">✓</tspan> 0 errores</text>')
    b.append(f'<text class="m" x="{W-18}" y="{sy+17}" text-anchor="end" font-size="11.5" fill="{DIM}" xml:space="preserve">'
             f'Ln {len(CODE)}, Col 1   UTF-8   TypeScript   <tspan fill="{GREEN}">● en línea</tspan></text>')
    defs = f'<clipPath id="code"><rect x="{cx0-2}" y="70" width="{cw}" height="{H-96}"/></clipPath>'
    style = "".join(kf) + " @keyframes blink{50%{opacity:0}}"
    write("editor.svg", svg(W, H, "".join(b), style, defs))


# ───────────────────────── TÍTULOS DE SECCIÓN ─────────────────────────
def section(name, num, text):
    W, H = 1000, 56
    tw = len(text) * 13.5
    body = (f'<text class="m" x="2" y="36" font-size="15" fill="{PINK}">// {num:02d}</text>'
            f'<text x="56" y="37" font-size="24" font-weight="700" fill="{TXT}">{esc(text)}</text>'
            f'<rect x="{70+tw}" y="28" width="{W-72-tw}" height="1.5" fill="url(#g)" opacity=".5"/>')
    write(name, svg(W, H, body))


# ───────────────────────── BARRAS ─────────────────────────
def bars():
    W = 1000
    rows = max(len(SKILLS), len(LANGS))
    uy = 84 + rows * 40 + 18          # inicio del bloque de uso real
    H = uy + 92
    tw = 420
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{PANEL}" stroke="{LINE}"/>']
    for col, (head, data, note) in enumerate([("habilidades", SKILLS, "// nivel"),
                                              ("lenguajes", LANGS, "// dominio")]):
        x0 = 36 + col * 490
        b.append(f'<text class="m" x="{x0}" y="44" font-size="13" fill="{DIM}">'
                 f'<tspan fill="{PINK}">const</tspan> {head} <tspan fill="{FAINT}">= {note}</tspan></text>')
        for i, (lab, v, why) in enumerate(data):
            y = 84 + i * 40
            d = 0.2 + (col * len(SKILLS) + i) * 0.08
            b.append(f'<text x="{x0}" y="{y}" font-size="14" font-weight="600" fill="{TXT}">{esc(lab)}</text>'
                     f'<text class="m" x="{x0+tw}" y="{y}" text-anchor="end" font-size="12.5" fill="{DIM}">{v}</text>'
                     f'<rect x="{x0}" y="{y+9}" width="{tw}" height="7" rx="3.5" fill="#1c2232"/>'
                     f'<rect class="bar" style="animation-delay:{d:.2f}s" x="{x0}" y="{y+9}" width="{tw*v/100:.0f}" height="7" rx="3.5" fill="url(#g)"/>')
    # uso real: una sola barra repartida
    x0, full = 36, W - 72
    b.append(f'<line x1="{x0}" y1="{uy-14}" x2="{W-36}" y2="{uy-14}" stroke="{LINE}"/>')
    b.append(f'<text class="m" x="{x0}" y="{uy+10}" font-size="13" fill="{DIM}">'
             f'<tspan fill="{PINK}">const</tspan> uso <tspan fill="{FAINT}">= // reparto real del código en 29 repos</tspan></text>')
    tot = sum(p for _, p, _ in USAGE)
    b.append(f'<clipPath id="uc"><rect x="{x0}" y="{uy+24}" width="{full}" height="10" rx="5"/></clipPath><g clip-path="url(#uc)">')
    x = x0
    for _, p, c in USAGE:
        w = full * p / tot
        b.append(f'<rect x="{x:.1f}" y="{uy+24}" width="{w+0.5:.1f}" height="10" fill="{c}"/>')
        x += w
    b.append('</g>')
    x = x0
    for lab, p, c in USAGE:
        t = f"{lab} {p}%"
        b.append(f'<circle cx="{x+5}" cy="{uy+56}" r="5" fill="{c}"/>'
                 f'<text class="m" x="{x+15}" y="{uy+60}" font-size="12" fill="{DIM}"><tspan fill="{TXT}">{lab}</tspan> {p}%</text>')
        x += len(t) * 7.4 + 34
    style = (" .bar{transform-box:fill-box;transform-origin:left;transform:scaleX(0);"
             "animation:grow 1.2s cubic-bezier(.2,.8,.2,1) forwards}"
             " @keyframes grow{to{transform:scaleX(1)}}")
    write("habilidades.svg", svg(W, H, "".join(b), style))


# ───────────────────────── CHIPS ─────────────────────────
def chips(name, items, big=False):
    fs, H, gap = (15, 40, 12) if big else (13, 32, 10)
    cw = 8.8 if big else 7.8
    widths = [len(t) * cw + (58 if big else 30) for t in items]
    W = sum(widths) + gap * (len(items) - 1) + 4
    b, x = [], 2
    for t, w in zip(items, widths):
        b.append(f'<rect x="{x}" y="2" width="{w}" height="{H-4}" rx="{(H-4)/2}" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
        if big:
            b.append(f'<text class="m" x="{x+20}" y="{H/2+5}" font-size="{fs}" fill="{PINK}">↗</text>')
        tx = x + w / 2 + (10 if big else 0)
        b.append(f'<text class="m" x="{tx}" y="{H/2+4.5}" text-anchor="middle" font-size="{fs}" fill="{TXT}">{esc(t)}</text>')
        x += w + gap
    write(name, svg(W, H, "".join(b)))


# ───────────────────────── PROYECTOS ─────────────────────────
def project_card(i, repo, desc, lang, color):
    W, H = 490, 132
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{PANEL}" stroke="{LINE}"/>',
         f'<rect x="1" y="16" width="4" height="{H-32}" rx="2" fill="url(#gv)"/>',
         f'<text class="m" x="24" y="32" font-size="11.5" fill="{FAINT}">./proyectos/<tspan fill="{AMBER}">{i+1:02d}</tspan></text>',
         f'<text x="24" y="62" font-size="18" font-weight="700" fill="{TXT}">{esc(repo)}</text>',
         f'<text x="24" y="88" font-size="13.5" fill="{DIM}">{esc(desc)}</text>',
         f'<circle cx="30" cy="110" r="5" fill="{color}"/>',
         f'<text class="m" x="42" y="114" font-size="12" fill="{DIM}">{lang}</text>',
         f'<text class="m" x="{W-24}" y="114" text-anchor="end" font-size="12" fill="{PINK}">ver repo →</text>']
    defs = (f'<linearGradient id="gv" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{AMBER}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>')
    write(f"project-{i+1}.svg", svg(W, H, "".join(b), defs=defs))


# ───────────────────────── CONTACTO ─────────────────────────
ICONS = {
    "web": ('<circle cx="0" cy="0" r="11"/><ellipse cx="0" cy="0" rx="4.8" ry="11"/>'
            '<path d="M-11 0h22M-9.5 -5.5h19M-9.5 5.5h19"/>'),
    "mail": ('<rect x="-12" y="-8.5" width="24" height="17" rx="2.5"/>'
             '<path d="M-11 -7l11 8.5 11-8.5"/>'),
}


def contact_card(fname, icon, label, text, action, _url):
    W, H = 490, 112
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{PANEL}" stroke="{LINE}"/>',
         f'<rect class="glow" x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="url(#g)" stroke-width="1.5"/>',
         # mosaico del ícono
         f'<rect x="22" y="24" width="64" height="64" rx="14" fill="#171d2b" stroke="url(#g)" stroke-width="1.5"/>',
         f'<g transform="translate(54 56)" fill="none" stroke="url(#gi)" stroke-width="2" '
         f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>',
         f'<text class="m" x="106" y="40" font-size="12" fill="{PINK}">// {label}</text>',
         f'<text x="106" y="66" font-size="{17 if len(text) > 26 else 18}" font-weight="700" fill="{TXT}">{esc(text)}</text>',
         # botón
         f'<rect x="{W-50}" y="{H/2-16}" width="32" height="32" rx="16" fill="url(#g)" opacity=".16"/>',
         f'<text class="m" x="{W-34}" y="{H/2+5}" text-anchor="middle" font-size="15" fill="{AMBER}">→</text>',
         f'<text class="m" x="106" y="94" font-size="11.5" fill="{DIM}">{action}</text>']
    defs = (f'<linearGradient id="gi" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{AMBER}"/><stop offset=".5" stop-color="{PINK}"/>'
            f'<stop offset="1" stop-color="{BLUE}"/></linearGradient>')
    style = (" .glow{animation:glow 3s ease-in-out infinite}"
             " @keyframes glow{0%,100%{opacity:.15}50%{opacity:.7}}")
    write(f"{fname}.svg", svg(W, H, "".join(b), style, defs))


# ───────────────────────── README ─────────────────────────
def readme():
    cards = "\n".join(
        f'  <a href="https://github.com/{USER}/{r}"><img src="project-{i+1}.svg" width="49%" alt="{r}" /></a>'
        for i, (r, *_) in enumerate(PROJECTS))
    connect = "\n".join(
        f'  <a href="{url}"><img src="{f}.svg" width="49%" alt="{txt}" /></a>'
        for f, _, _, txt, _, url in CONNECT)
    md = f"""<p align="center"><img src="hero.svg" width="100%" alt="Oscar Angucho · Full-Stack Developer Jr." /></p>

<p align="center"><img src="editor.svg" width="100%" alt="perfil.ts" /></p>

<p align="center"><img src="sec-stack.svg" width="100%" alt="Stack" /></p>

<p align="center">
  <img src="stack.svg" width="80%" alt="TypeScript, JavaScript, HTML, CSS, React, Tailwind, Vite, Node.js, Express, Python, Flutter, Dart, Kotlin, PostgreSQL, MySQL, Supabase, Firebase, ESP32 / Arduino, Vercel, Netlify, Cloudflare, Render, VPS (InterServer)" />
</p>

<p align="center"><img src="tools.svg" height="32" alt="{', '.join(t.title() for t in TOOLS)}" /></p>

<p align="center"><img src="sec-skills.svg" width="100%" alt="Habilidades" /></p>

<p align="center"><img src="habilidades.svg" width="100%" alt="Habilidades y lenguajes" /></p>

<p align="center"><img src="sec-projects.svg" width="100%" alt="Proyectos" /></p>

<p align="center">
{cards}
</p>

<p align="center"><img src="sec-contact.svg" width="100%" alt="Contacto" /></p>

<p align="center">
{connect}
</p>
"""
    # Huella del contenido en cada imagen (?v=...): si un SVG cambia, cambia
    # su enlace y GitHub/el navegador no muestran la versión vieja en caché.
    import hashlib, re
    def huella(m):
        f = OUT / m.group(1)
        v = hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
        return f'src="{m.group(1)}?v={v}"' if v else m.group(0)
    md = re.sub(r'src="([\w.-]+\.svg)"', huella, md)
    write("README.md", md)


if __name__ == "__main__":
    hero()
    editor()
    for n, (k, t) in enumerate([("stack", "Stack"), ("skills", "Habilidades"),
                                ("projects", "Proyectos"), ("contact", "Contacto")], 1):
        section(f"sec-{k}.svg", n, t)
    bars()
    chips("tools.svg", TOOLS)
    for c in CONNECT:
        contact_card(*c)
    for i, p in enumerate(PROJECTS):
        project_card(i, *p)
    readme()
