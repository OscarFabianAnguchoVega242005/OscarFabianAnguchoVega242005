"""Genera los SVG y el README del perfil de GitHub (diseño "terminal", sobrio).
Uso:  python src/build.py   (desde la raíz del repo; requiere `pip install fonttools`)
Edita la sección DATOS y vuelve a ejecutar. Todo es SVG animado con CSS (sin JS).

Reglas de diseño
- Un solo color de acento (verde) + grises; la misma ventana en todos los bloques.
- El texto se dibuja como trazos vectoriales con JetBrains Mono (src/fonts, licencia OFL):
  GitHub bloquea fuentes dentro de los SVG, así que así se ve idéntico y nítido en
  cualquier equipo, y los anchos cuadran exacto.
- Ancho de diseño 880 px = ancho real del README en el perfil: no se escala, no se ve borroso.
"""
import base64
import hashlib
import math
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
USER = "OscarFabianAnguchoVega242005"

# ───────────────────────── DATOS ─────────────────────────
NAME = "Oscar Angucho"
HOST = "oscar@kali"
TAGLINE = "ciberseguridad · full-stack · iot"
MAIL = "oscarfabianangucho@gmail.com"
WEB = "devpro-solutions.pages.dev"

INFO = [  # bloque tipo neofetch del encabezado
    ("rol", "full-stack developer"),
    ("foco", "ciberseguridad"),
    ("base", "colombia · utc-5"),
    ("stack", "ts · node · flutter · sql"),
    ("modo", "white hat"),
    ("estado", "aprendiendo siempre"),
]

# Salida de "nmap": cada puerto es un área de trabajo.  (puerto, servicio, tecnologías)
PORTS = [
    ("22/tcp", "devops", "VPS · Cloudflare · Vercel · Render · Actions"),
    ("443/tcp", "frontend", "React · TypeScript · Tailwind · Vite"),
    ("1883/tcp", "iot", "ESP32 · C/C++ · PlatformIO"),
    ("3000/tcp", "backend", "Node.js · Express · Python"),
    ("5432/tcp", "databases", "PostgreSQL · MySQL · Supabase · Firebase"),
    ("5555/tcp", "mobile", "Flutter · Dart · Kotlin"),
    ("8443/tcp", "hardening", "Helmet · CSP · JWT · CORS · rate-limit"),
    ("11434/tcp", "ai-agents", "Gemini · MCP · voz"),
]

SKILLS = [("Seguridad", 85), ("Frontend", 85), ("Mobile", 80), ("Backend", 75),
          ("Bases de datos", 75), ("IA / Agentes", 70), ("DevOps", 70), ("IoT", 55)]
# % real del código en los 29 repos (API de GitHub, 12/2026). Sin contar este repo ni el código
# que Flutter genera solo (C/C++/CMake/Swift/Obj-C de windows/linux/ios); C/C++ es el firmware ESP32.
USAGE = [("TypeScript", 31.6), ("Dart", 23.1), ("JavaScript", 20.5), ("HTML", 11.7), ("CSS", 5.5),
         ("Python", 4.6), ("Kotlin", 1.4), ("C / C++", 1.0), ("Shell", 0.3)]
# SQL no se cuenta: nunca se sube a GitHub por seguridad (se aclara en la tarjeta).

PROJECTS = [
    ("Mi-Portafolio", "Mi portafolio web personal · React + Vite", "TypeScript"),
    ("Agente-AI-Frontend", "Interfaz web para un agente de IA", "TypeScript"),
    ("Nexo-AI-apks", "Descargas de la app Nexo AI (Android)", "HTML"),
    ("mis-aplicaciones-apk", "APKs: Lector QR Pro, Gestor Dinero, Rápido Cobro", "Flutter · APK"),
]

# + hecho · * en curso · - pendiente
MISSION = [
    ("+", "Endurecer mis apps: cabeceras, CSP, CORS cerrado, rate-limit"),
    ("+", "Cero secretos en los repos: .env fuera y llaves rotadas"),
    ("*", "OWASP Top 10 a fondo, atacando y defendiendo mis proyectos"),
    ("*", "Pentesting web en laboratorios y retos CTF"),
    ("-", "Certificación en ciberseguridad"),
]

SECRET = f"Si decodificaste esto, ya piensas como hacker. Escríbeme: {MAIL}"

# ───────────────────────── ESTILO ─────────────────────────
BG, BAR, LINE = "#0b100e", "#111815", "#1f2a25"
TXT, DIM, MUTED, FAINT = "#dce5e0", "#8a9a93", "#5d6d66", "#3a4842"
ACC = "#4ade80"          # único color de acento
TRACK = "#18221e"
W = 880                  # ancho de los bloques anchos
CARD = W // 2            # cada tarjeta ocupa medio ancho exacto (dos por fila, sin espacios)
GAP = 6                  # media separación entre tarjetas, dibujada dentro del SVG
ADV = 600                # avance de JetBrains Mono (unidades de 1000 por em)

STYLE = (
    " .ln{opacity:0;animation:on .4s ease-out forwards}"
    " .tp{transform-box:fill-box;transform-origin:right;animation:tp linear both}"
    " .blink{animation:blink 1.1s steps(2) infinite}"
    " @keyframes on{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:none}}"
    " @keyframes tp{from{transform:scaleX(1)}to{transform:scaleX(0)}}"
    " @keyframes blink{50%{opacity:0}}"
)


# ───────────────────────── TEXTO COMO TRAZOS ─────────────────────────
class Glyphs:
    def __init__(self):
        self.fonts = {False: TTFont(SRC / "fonts/JetBrainsMono-Regular.ttf"),
                      True: TTFont(SRC / "fonts/JetBrainsMono-Bold.ttf")}
        self.cache, self.used = {}, {}

    def ref(self, ch, bold):
        key = (ch, bold)
        if key not in self.cache:
            f = self.fonts[bold]
            name = f.getBestCmap().get(ord(ch))
            if name is None:
                raise SystemExit(f"La fuente no tiene el carácter {ch!r} (U+{ord(ch):04X})")
            gs = f.getGlyphSet()
            pen = SVGPathPen(gs)
            gs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            self.cache[key] = (f"{'b' if bold else 'r'}{ord(ch):x}", pen.getCommands())
        gid, d = self.cache[key]
        self.used[gid] = d
        return gid

    def take_defs(self):
        out = "".join(f'<path id="{g}" d="{d}"/>' for g, d in self.used.items() if d)
        self.used = {}
        return out


GL = Glyphs()


def T(x, y, segs, size=14, color=TXT, bold=False, anchor="start", attrs=""):
    """Texto. segs: str o lista de (texto, color[, negrita])."""
    if isinstance(segs, str):
        segs = [(segs, color, bold)]
    segs = [(s[0], s[1], s[2] if len(s) > 2 else bold) for s in segs]
    width = sum(len(s[0]) for s in segs) * ADV * size / 1000
    if anchor == "end":
        x -= width
    elif anchor == "middle":
        x -= width / 2
    out, i = [f'<g transform="translate({x:.1f} {y:.1f}) scale({size/1000:.4f})"{attrs}>'], 0
    for text, col, b in segs:
        uses = []
        for ch in text:
            if ch != " ":
                uses.append(f'<use xlink:href="#{GL.ref(ch, b)}" x="{i*ADV}"/>')
            i += 1
        if uses:
            out.append(f'<g fill="{col}">{"".join(uses)}</g>')
    return "".join(out) + "</g>"


def tw(text, size):
    return len(text) * ADV * size / 1000


def svg(w, h, body, style="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{GL.take_defs()}{defs}</defs><style>{STYLE}{style}</style>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:20s} {len(content.encode()) / 1024:6.1f} KB")


# ───────────────────────── PIEZAS ─────────────────────────
def window(w, h, title, right="", dx=0):
    """Ventana idéntica para todos los bloques (dx: desplazamiento horizontal)."""
    return f'<g transform="translate({dx} 0)">{_window(w, h, title, right)}</g>' if dx else _window(w, h, title, right)


def _window(w, h, title, right=""):
    b = (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="{LINE}"/>'
         f'<path d="M.5 10.5a10 10 0 0 1 10-10h{w-21}a10 10 0 0 1 10 10v22H.5z" fill="{BAR}"/>'
         f'<path d="M.5 32.5H{w-.5}" stroke="{LINE}"/>')
    for i in range(3):
        b += f'<circle cx="{18+i*15}" cy="16.5" r="4.5" fill="{FAINT}"/>'
    b += T(w / 2, 21, title, 12.5, DIM, anchor="middle")
    if right:
        b += T(w - 16, 21, right, 12, MUTED, anchor="end")
    return b


def typed(x, y, text, size, color, delay, cps=0.04, bold=False):
    """Texto que se escribe letra por letra (un rectángulo lo va destapando)."""
    n = max(len(text), 1)
    return (T(x, y, text, size, color, bold) +
            f'<rect class="tp" x="{x-1:.1f}" y="{y-size:.1f}" width="{tw(text, size)+3:.1f}" '
            f'height="{size*1.35:.1f}" fill="{BG}" style="animation-duration:{n*cps:.2f}s;'
            f'animation-delay:{delay:.2f}s;animation-timing-function:steps({n})"/>'), n * cps


def appear(content, delay):
    return f'<g class="ln" style="animation-delay:{delay:.2f}s">{content}</g>'


def prompt(x, y, size=14):
    return T(x, y, [(HOST, ACC), (":~$ ", DIM)], size)


PW = tw(f"{HOST}:~$ ", 14)


def cursor(x, y, size=14):
    return f'<rect x="{x:.1f}" y="{y-size*0.78:.1f}" width="{size*0.6:.1f}" height="{size*0.95:.1f}" fill="{ACC}" class="blink"/>'


# ───────────────────────── 1. ENCABEZADO ─────────────────────────
def hero():
    H = 284
    b = [window(W, H, f"{HOST}: ~", "tty1")]
    b.append(prompt(32, 74))
    s, d = typed(32 + PW, 74, "./presentar --verbose", 14, TXT, 0.3)
    b.append(s)
    t = 0.3 + d + 0.2
    b.append(appear(T(30, 144, [(NAME, TXT, True), ("_", ACC, True)], 46), t))
    t += 0.3
    s, d = typed(32, 182, TAGLINE, 16, ACC, t, cps=0.035)
    b.append(s)
    t += d
    b.append(appear(T(32, 220, "Construyo software y después intento", 14, DIM) +
                    T(32, 242, "romperlo, para que nadie más pueda.", 14, DIM), t + 0.1))
    b.append(appear(T(32, 268, "// hacking ético · siempre con autorización", 12.5, MUTED), t + 0.3))

    x0 = 540
    b.append(f'<path d="M{x0-30}.5 58V{H-24}" stroke="{LINE}"/>')
    b.append(appear(T(x0, 74, [("oscar", ACC), ("@", MUTED), ("kali", ACC)], 14) +
                    f'<path d="M{x0} 88.5H{x0+tw("oscar@kali", 14):.0f}" stroke="{FAINT}"/>', 0.2))
    for i, (k, v) in enumerate(INFO):
        segs = [(f"{k:<8}", MUTED)]
        if k == "estado":
            segs.append(("● ", ACC))
        segs.append((v, TXT))
        b.append(appear(T(x0, 118 + i * 25, segs, 14), 0.3 + i * 0.08))
    write("hero.svg", svg(W, H, "".join(b)))


# ───────────────────────── 2. RECONOCIMIENTO (nmap) ─────────────────────────
def terminal():
    lh, y0 = 23, 66
    rows = [("cmd", "sudo nmap -sV --open oscar.local"),
            ("out", [("Nmap scan report for oscar.local (127.0.0.1) · host is up", MUTED)]),
            ("gap", None),
            ("out", [(f'{"PORT":<11}{"STATE":<7}{"SERVICE":<12}VERSION', MUTED)])]
    for port, svc, ver in PORTS:
        rows.append(("out", [(f"{port:<11}", ACC), (f'{"open":<7}', MUTED), (f"{svc:<12}", TXT), (ver, DIM)]))
    rows += [("gap", None),
             ("out", [("Nmap done: 1 host up · ", MUTED), ("0 secretos expuestos", ACC)]),
             ("end", None)]
    H = y0 + (len(rows) - 1) * lh + 22
    b = [window(W, H, "01 · reconocimiento", "nmap")]
    t = 0.3
    for i, (k, c) in enumerate(rows):
        y = y0 + i * lh
        if k == "cmd":
            b.append(prompt(24, y))
            s, d = typed(24 + PW, y, c, 14, TXT, t)
            b.append(s)
            t += d + 0.3
        elif k == "out":
            b.append(appear(T(24, y, c, 14), t))
            t += 0.08
        elif k == "end":
            b.append(appear(prompt(24, y) + cursor(24 + PW, y), t + 0.2))
    write("terminal.svg", svg(W, H, "".join(b)))


# ───────────────────────── 3. HABILIDADES ─────────────────────────
def pt(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def skills():
    H = 535
    b = [window(W, H, "02 · habilidades", "sysmon")]
    cx, cy, R, T_ = 190, 205, 108, 6.0
    n = len(SKILLS)
    g = []
    for k in (1, .75, .5, .25):
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(R*k, -90 + j*360/n) for j in range(n)))
        g.append(f'<polygon points="{poly}" fill="none" stroke="{FAINT if k == 1 else LINE}"/>')
    for j in range(n):
        x, y = pt(R, -90 + j*360/n)
        g.append(f'<line x1="0" y1="0" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}"/>')
    sweep = "".join(f'<path d="M0 0L{R} 0A{R} {R} 0 0 0 {pt(R, -(k+1)*3)[0]:.1f} {pt(R, -(k+1)*3)[1]:.1f}Z" '
                    f'fill="{ACC}" opacity="{0.09*(1-k/12):.3f}" transform="rotate({-k*3})"/>' for k in range(12))
    g.append(f'<g class="sweep">{sweep}</g>')
    pts = [pt(R*lvl/100, -90 + j*360/n) for j, (_, lvl) in enumerate(SKILLS)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    g.append(f'<polygon class="shape" points="{poly}" fill="{ACC}" fill-opacity=".12" stroke="{ACC}" stroke-width="1.5"/>')
    for j, ((x, y), (lab, _)) in enumerate(zip(pts, SKILLS)):
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{ACC}"/>')
        lx, ly = pt(R + 12, -90 + j*360/n)
        anc = "middle" if abs(lx) < 5 else ("start" if lx > 0 else "end")
        ly += 4 + (-4 if ly < -R*0.9 else 8 if ly > R*0.9 else 0)
        g.append(T(lx, ly, lab, 12.5, ACC if j == 0 else DIM, anchor=anc))
    b.append(f'<g transform="translate({cx} {cy})">{"".join(g)}</g>')

    # barras
    x0, bx, bw = 410, 545, 230
    b.append(T(x0, 68, "ÁREA", 12, MUTED) + T(bx, 68, "NIVEL", 12, MUTED))
    for i, (lab, lvl) in enumerate(SKILLS):
        y = 102 + i * 29
        b.append(T(x0, y, lab, 14, ACC if i == 0 else TXT) +
                 f'<rect x="{bx}" y="{y-7}" width="{bw}" height="5" rx="2.5" fill="{TRACK}"/>'
                 f'<rect class="bar" style="animation-delay:{0.2+i*0.07:.2f}s" x="{bx}" y="{y-7}" '
                 f'width="{bw*lvl/100:.0f}" height="5" rx="2.5" fill="{ACC}"/>' +
                 T(W - 24, y, f"{lvl}%", 14, DIM, anchor="end"))

    # reparto real de lenguajes: una barra por lenguaje, en dos columnas
    uy = 372
    b.append(f'<path d="M24 {uy-22}.5H{W-24}" stroke="{LINE}"/>')
    b.append(T(24, uy, "CÓDIGO REAL EN 29 REPOS", 12, MUTED))
    b.append(T(W - 24, uy, "* SQL no se publica en GitHub, por seguridad", 12, MUTED, anchor="end"))
    top = max(p for _, p in USAGE)
    per_col = math.ceil(len(USAGE) / 2)
    colw, sep = (W - 48 - 48) / 2, 48
    for k, (lab, p) in enumerate(USAGE):
        x = 24 + (k // per_col) * (colw + sep)
        y = uy + 34 + (k % per_col) * 27
        lb, lw = x + 118, colw - 118 - 64
        b.append(T(x, y, lab, 14, TXT) +
                 f'<rect x="{lb:.1f}" y="{y-7}" width="{lw:.1f}" height="5" rx="2.5" fill="{TRACK}"/>'
                 f'<rect class="bar" style="animation-delay:{0.9+k*0.07:.2f}s" x="{lb:.1f}" y="{y-7}" '
                 f'width="{max(lw*p/top, 5):.1f}" height="5" rx="2.5" fill="{ACC}"/>' +
                 T(x + colw, y, f"{p}%", 14, DIM, anchor="end"))
    style = (f" .sweep{{animation:spin {T_}s linear infinite}} @keyframes spin{{to{{transform:rotate(360deg)}}}}"
             " .shape{transform-box:fill-box;transform-origin:center;animation:pop 1s cubic-bezier(.2,.8,.2,1) .2s both}"
             " @keyframes pop{from{transform:scale(0);opacity:0}}"
             " .bar,.grow{transform-box:fill-box;transform-origin:left;animation:grow 1s cubic-bezier(.2,.8,.2,1) both}"
             " .grow{animation-delay:.8s} @keyframes grow{from{transform:scaleX(0)}}")
    write("skills.svg", svg(W, H, "".join(b), style))


# ───────────────────────── 4. PROYECTOS ─────────────────────────
def card_box(i):
    """Tarjeta izquierda (i par) o derecha: devuelve (desplazamiento, ancho interior)."""
    return (0 if i % 2 == 0 else GAP), CARD - GAP


def project_card(i, repo, desc, lang):
    H = 140
    dx, w = card_box(i)
    b = [window(w, H, f"~/proyectos/0{i+1}", dx=dx),
         f'<g transform="translate({dx} 0)">',
         T(22, 74, repo, 16 if len(repo) < 25 else 15, TXT, True),
         T(22, 99, desc, 13, DIM),
         f'<circle cx="26.5" cy="120.5" r="4" fill="{ACC}"/>',
         T(37, 125, lang, 12.5, MUTED),
         T(w - 22, 125, "ver repo →", 12.5, ACC, anchor="end"), "</g>"]
    write(f"project-{i+1}.svg", svg(CARD, H, "".join(b)))


# ───────────────────────── 5. MISIÓN ─────────────────────────
def mission():
    lh = 27
    H = 68 + len(MISSION) * lh + 24
    b = [window(W, H, "03 · misión", "ops")]
    b.append(prompt(24, 68))
    s, d = typed(24 + PW, 68, "cat mision.log", 14, TXT, 0.3)
    b.append(s)
    t = 0.3 + d + 0.2
    sty = {"+": (ACC, TXT, "hecho"), "*": (TXT, TXT, "en curso"), "-": (MUTED, MUTED, "pendiente")}
    for i, (k, txt) in enumerate(MISSION):
        y = 68 + (i + 1) * lh
        mc, tc, lab = sty[k]
        b.append(appear(T(24, y, [(f"[{k}] ", mc), (txt, tc)], 14) +
                        T(W - 24, y, lab, 12.5, ACC if k == "+" else MUTED, anchor="end"), t))
        t += 0.15
    write("mission.svg", svg(W, H, "".join(b)))


# ───────────────────────── 6. CONTACTO ─────────────────────────
def contact_card(i, fname, title, text, cmd, action):
    H = 124
    dx, w = card_box(i)
    b = [window(w, H, title, dx=dx), f'<g transform="translate({dx} 0)">',
         T(22, 74, text, 16 if len(text) < 25 else 15, TXT, True),
         T(22, 104, [("$ ", ACC), (cmd, MUTED)], 12.5),
         T(w - 22, 104, f"{action} →", 12.5, ACC, anchor="end"), "</g>"]
    write(f"{fname}.svg", svg(CARD, H, "".join(b)))


def footer():
    H = 50
    s, d = typed(24 + PW, 30, "exit", 14, TXT, 0.4)
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{BG}" stroke="{LINE}"/>',
         prompt(24, 30), s,
         appear(T(W - 24, 30, [("conexión cerrada · ", MUTED), ("hack the planet, con permiso", ACC)], 13,
                  anchor="end"), 0.4 + d + 0.2)]
    write("footer.svg", svg(W, H, "".join(b)))


# ───────────────────────── README ─────────────────────────
def readme():
    links = [f'<a href="https://github.com/{USER}/{r}"><img src="project-{i+1}.svg" width="50%" alt="{r}: {d}" /></a>'
             for i, (r, d, _) in enumerate(PROJECTS)]
    # Sin espacios entre las dos imágenes: 50% + 50% llenan el ancho exacto.
    cards = "\n\n".join(f'<p align="center">{a}{b}</p>' for a, b in zip(links[::2], links[1::2]))
    b64 = base64.b64encode(SECRET.encode()).decode()
    ports = ", ".join(f"{s}: {v}" for _, s, v in PORTS)
    md = f"""<!--
  ¿Leyendo el código fuente? Buen instinto.
  {b64}
-->
<p align="center"><img src="hero.svg" width="100%" alt="{NAME} · {TAGLINE}" /></p>

<p align="center"><img src="terminal.svg" width="100%" alt="Áreas — {ports}" /></p>

<p align="center"><img src="skills.svg" width="100%" alt="Habilidades: {', '.join(f'{s} {v}%' for s, v in SKILLS)}" /></p>

{cards}

<p align="center"><img src="mission.svg" width="100%" alt="Misión en ciberseguridad" /></p>

<p align="center"><a href="https://{WEB}/"><img src="contact-web.svg" width="50%" alt="{WEB}" /></a><a href="mailto:{MAIL}"><img src="contact-mail.svg" width="50%" alt="{MAIL}" /></a></p>

<p align="center"><img src="footer.svg" width="100%" alt="exit" /></p>

<details>
<summary><code>{HOST}:~$ cat .secreto</code></summary>

```text
{b64}
```
pista: no está cifrado, es base64.

</details>
"""
    # Huella del contenido en cada imagen (?v=...) para que GitHub no sirva una versión vieja en caché.
    def huella(m):
        f = OUT / m.group(1)
        v = hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
        return f'src="{m.group(1)}?v={v}"' if v else m.group(0)
    md = re.sub(r'src="([\w.-]+\.svg)"', huella, md)
    write("README.md", md)


if __name__ == "__main__":
    hero()
    terminal()
    skills()
    for i, p in enumerate(PROJECTS):
        project_card(i, *p)
    mission()
    contact_card(0, "contact-web", "~/contacto/web", WEB, f"curl -sL {WEB}", "visitar")
    contact_card(1, "contact-mail", "~/contacto/correo", MAIL, 'mail -s "hola" oscar', "escribir")
    footer()
    readme()
