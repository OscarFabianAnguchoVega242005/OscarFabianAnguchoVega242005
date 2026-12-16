"""Genera los SVG y el README del perfil de GitHub (diseño "terminal", sobrio).
Uso:  python src/build.py   (desde la raíz del repo)
Edita la sección DATOS y vuelve a ejecutar. Todo es SVG animado con CSS (sin JS).

Reglas de diseño: un solo color de acento (verde) + grises; misma ventana en todos
los bloques; sin brillos ni efectos pesados.
"""
import base64
import hashlib
import math
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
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

# Salida de "nmap": cada puerto es un área de trabajo.  (puerto, estado, servicio, versión)
PORTS = [
    ("22/tcp", "open", "devops", "VPS · Cloudflare · Vercel · Render · Actions"),
    ("443/tcp", "open", "frontend", "React · TypeScript · Tailwind · Vite"),
    ("1883/tcp", "open", "iot", "ESP32 · C/C++ · PlatformIO"),
    ("3000/tcp", "open", "backend", "Node.js · Express · Python"),
    ("5432/tcp", "open", "databases", "PostgreSQL · MySQL · Supabase · Firebase"),
    ("5555/tcp", "open", "mobile", "Flutter · Dart · Kotlin"),
    ("8443/tcp", "open", "hardening", "Helmet · CSP · JWT · CORS · rate-limit"),
    ("11434/tcp", "open", "ai-agents", "Gemini · MCP · voz"),
]

# (nombre, nivel 0-100, respaldo)
SKILLS = [("Seguridad", 85, "Helmet · CSP · JWT · rate-limit"), ("Frontend", 85, "React · Tailwind · Vite"),
          ("Mobile", 80, "Flutter · 8 apps"), ("Backend", 75, "Express · JWT · Zod"),
          ("Bases de datos", 75, "Postgres · MySQL · Firestore"), ("IA / Agentes", 70, "Gemini · MCP · voz"),
          ("DevOps", 70, "VPS · Workers · Actions"), ("IoT", 55, "ESP32 · sensores")]
# % real del código en los 29 repos (GitHub, sin código generado; 12/2026)
USAGE = [("TypeScript", 33.6), ("Dart", 23.9), ("JavaScript", 18.2), ("HTML", 11.9),
         ("Python", 4.9), ("CSS", 4.6), ("Kotlin", 1.6)]

PROJECTS = [
    ("Oil-Industry-Control-System", "Sistema de monitoreo y control industrial", "TypeScript"),
    ("Agente-AI-Frontend", "Interfaz web para un agente de IA", "TypeScript"),
    ("Nexo-AI-apks", "Descargas de la app Nexo AI para Android", "HTML"),
    ("Aura-Music-Player", "Reproductor de música local", "HTML"),
]

# + hecho · * en curso · - pendiente
MISSION = [
    ("+", "Endurecer mis propias apps: cabeceras, CSP, CORS cerrado, rate-limit"),
    ("+", "Cero secretos en los repos: .env fuera y llaves rotadas"),
    ("*", "OWASP Top 10 a fondo, atacando y defendiendo mis propios proyectos"),
    ("*", "Pentesting web en laboratorios y retos CTF"),
    ("-", "Certificación en ciberseguridad"),
]

SECRET = f"Si decodificaste esto, ya piensas como hacker. Escríbeme: {MAIL}"

# ───────────────────────── ESTILO ─────────────────────────
BG, BAR, LINE = "#0b100e", "#111815", "#1f2a25"
TXT, DIM, FAINT = "#dce5e0", "#7f8f88", "#3e4c46"
ACC = "#4ade80"          # único color de acento
TRACK = "#18221e"
MONO = "font-family:'JetBrains Mono','Fira Code','Cascadia Code','SF Mono',Menlo,Consolas,monospace"
CW = 0.61                # ancho de carácter / tamaño de letra (con holgura)
W = 1000

STYLE = (
    f"text{{{MONO}}}"
    " .ln{opacity:0;animation:on .35s ease-out forwards}"
    " .tp{transform-box:fill-box;transform-origin:right;animation:tp linear both}"
    " .blink{animation:blink 1.1s steps(2) infinite}"
    " @keyframes on{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:none}}"
    " @keyframes tp{from{transform:scaleX(1)}to{transform:scaleX(0)}}"
    " @keyframes blink{50%{opacity:0}}"
)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tw(text, fs):
    return len(text) * fs * CW


def svg(w, h, body, style="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}</defs><style>{STYLE}{style}</style>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:20s} {len(content.encode()) / 1024:6.1f} KB")


def window(w, h, title, right=""):
    """Ventana idéntica para todos los bloques."""
    b = (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="{LINE}"/>'
         f'<path d="M.5 10.5a10 10 0 0 1 10-10h{w-21}a10 10 0 0 1 10 10v20H.5z" fill="{BAR}"/>'
         f'<line x1=".5" y1="30.5" x2="{w-.5}" y2="30.5" stroke="{LINE}"/>')
    for i in range(3):
        b += f'<circle cx="{18+i*14}" cy="15.5" r="4" fill="{FAINT}"/>'
    b += f'<text x="{w/2}" y="20" text-anchor="middle" font-size="11.5" fill="{DIM}">{esc(title)}</text>'
    if right:
        b += f'<text x="{w-16}" y="20" text-anchor="end" font-size="11" fill="{DIM}">{right}</text>'
    return b


def typed(x, y, text, fs, color, delay, cps=0.04, weight=""):
    """Texto que se escribe letra por letra (un rectángulo lo va destapando)."""
    n = max(len(text), 1)
    fw = f' font-weight="{weight}"' if weight else ""
    return (f'<text x="{x:.0f}" y="{y}" font-size="{fs}" fill="{color}"{fw} xml:space="preserve">{esc(text)}</text>'
            f'<rect class="tp" x="{x-1:.0f}" y="{y-fs}" width="{tw(text, fs)+6:.0f}" height="{fs*1.4:.0f}" fill="{BG}" '
            f'style="animation-duration:{n*cps:.2f}s;animation-delay:{delay:.2f}s;animation-timing-function:steps({n})"/>'
            ), n * cps


def appear(content, delay):
    return f'<g class="ln" style="animation-delay:{delay:.2f}s">{content}</g>'


def prompt(x, y, fs=13):
    return (f'<text x="{x}" y="{y}" font-size="{fs}" xml:space="preserve">'
            f'<tspan fill="{ACC}">{HOST}</tspan><tspan fill="{DIM}">:~$ </tspan></text>')


PW = tw(f"{HOST}:~$ ", 13)  # ancho del prompt


# ───────────────────────── 1. ENCABEZADO ─────────────────────────
def hero():
    H = 300
    b = [window(W, H, f"{HOST}: ~", "tty1")]
    b.append(prompt(40, 76))
    s, d = typed(40 + PW, 76, "./presentar --verbose", 13, TXT, 0.3)
    b.append(s)
    t = 0.3 + d + 0.2
    b.append(appear(f'<text x="38" y="146" font-size="52" font-weight="700" fill="{TXT}" letter-spacing="-1">'
                    f'{esc(NAME)}<tspan fill="{ACC}">_</tspan></text>', t))
    t += 0.3
    s, d = typed(40, 186, TAGLINE, 16, ACC, t, cps=0.035)
    b.append(s)
    t += d
    b.append(appear(f'<text x="40" y="222" font-size="13" fill="{DIM}">'
                    f'Construyo software y después intento romperlo,</text>'
                    f'<text x="40" y="242" font-size="13" fill="{DIM}">'
                    f'para que nadie más pueda hacerlo.</text>', t + 0.1))
    b.append(appear(f'<text x="40" y="270" font-size="12" fill="{FAINT}">'
                    f'// hacking ético · siempre con autorización</text>', t + 0.3))

    # bloque tipo neofetch
    x0 = 640
    b.append(f'<line x1="{x0-36}" y1="56" x2="{x0-36}" y2="{H-26}" stroke="{LINE}"/>')
    b.append(appear(f'<text x="{x0}" y="78" font-size="13" fill="{ACC}">oscar<tspan fill="{DIM}">@</tspan>kali</text>'
                    f'<text x="{x0}" y="94" font-size="13" fill="{FAINT}">──────────</text>', 0.2))
    for i, (k, v) in enumerate(INFO):
        y = 120 + i * 24
        dot = f'<tspan fill="{ACC}">● </tspan>' if k == "estado" else ""
        b.append(appear(f'<text x="{x0}" y="{y}" font-size="13" fill="{DIM}" xml:space="preserve">'
                        f'{k:<8}<tspan fill="{TXT}">{dot}{esc(v)}</tspan></text>', 0.3 + i * 0.08))
    write("hero.svg", svg(W, H, "".join(b)))


# ───────────────────────── 2. RECONOCIMIENTO (nmap) ─────────────────────────
def terminal():
    lh, y0 = 21, 62
    lines = [("cmd", "sudo nmap -sV --open oscar.local"),
             ("out", f'<tspan fill="{DIM}">Nmap scan report for oscar.local (127.0.0.1) · host is up</tspan>'),
             ("gap", ""),
             ("out", f'<tspan fill="{FAINT}">{"PORT":<11}{"STATE":<8}{"SERVICE":<12}VERSION</tspan>')]
    for port, state, svc, ver in PORTS:
        lines.append(("out", f'<tspan fill="{ACC}">{port:<11}</tspan><tspan fill="{DIM}">{state:<8}</tspan>'
                             f'<tspan fill="{TXT}">{svc:<12}</tspan><tspan fill="{DIM}">{esc(ver)}</tspan>'))
    lines += [("gap", ""),
              ("out", f'<tspan fill="{DIM}">Nmap done: 1 host up · </tspan><tspan fill="{ACC}">0 secretos expuestos</tspan>'),
              ("end", "")]
    H = y0 + len(lines) * lh + 6
    b = [window(W, H, "01 · reconocimiento", "nmap")]
    t = 0.3
    for i, (k, c) in enumerate(lines):
        y = y0 + i * lh
        if k == "cmd":
            b.append(prompt(24, y))
            s, d = typed(24 + PW, y, c, 13, TXT, t)
            b.append(s)
            t += d + 0.3
        elif k == "out":
            b.append(appear(f'<text x="24" y="{y}" font-size="13" xml:space="preserve">{c}</text>', t))
            t += 0.08
        elif k == "end":
            b.append(appear(prompt(24, y) + f'<rect x="{24+PW:.0f}" y="{y-11}" width="8" height="14" fill="{ACC}" class="blink"/>', t + 0.2))
    write("terminal.svg", svg(W, H, "".join(b)))


# ───────────────────────── 3. HABILIDADES (radar + barras) ─────────────────────────
def pt(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def skills():
    H = 410
    b = [window(W, H, "02 · habilidades", "sysmon")]
    cx, cy, R, T = 215, 222, 128, 6.0
    n = len(SKILLS)
    g = []
    for k in (1, .75, .5, .25):
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(R*k, -90 + j*360/n) for j in range(n)))
        g.append(f'<polygon points="{poly}" fill="none" stroke="{LINE if k < 1 else FAINT}"/>')
    for j in range(n):
        x, y = pt(R, -90 + j*360/n)
        g.append(f'<line x1="0" y1="0" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}"/>')
    # polígono de nivel
    pts = [pt(R*lvl/100, -90 + j*360/n) for j, (_, lvl, _) in enumerate(SKILLS)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    g.append(f'<polygon class="shape" points="{poly}" fill="{ACC}" fill-opacity=".12" stroke="{ACC}" stroke-width="1.5"/>')
    for j, ((x, y), (lab, _, _)) in enumerate(zip(pts, SKILLS)):
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{ACC}"/>')
        lx, ly = pt(R + 14, -90 + j*360/n)
        anc = "middle" if abs(lx) < 5 else ("start" if lx > 0 else "end")
        g.append(f'<text x="{lx:.1f}" y="{ly+4:.1f}" text-anchor="{anc}" font-size="11" '
                 f'fill="{ACC if j == 0 else DIM}">{esc(lab)}</text>')
    # barrido
    sweep = "".join(f'<path d="M0 0L{R} 0A{R} {R} 0 0 0 {pt(R, -(k+1)*3)[0]:.1f} {pt(R, -(k+1)*3)[1]:.1f}Z" '
                    f'fill="{ACC}" opacity="{0.10*(1-k/12):.3f}" transform="rotate({-k*3})"/>' for k in range(12))
    g.append(f'<g clip-path="url(#rc)"><g class="sweep">{sweep}</g></g>')
    b.append(f'<g transform="translate({cx} {cy})">{"".join(g)}</g>')

    # barras
    x0, bw = 440, 190
    b.append(f'<text x="{x0}" y="64" font-size="11.5" fill="{FAINT}" xml:space="preserve">'
             f'{"ÁREA":<16}{"NIVEL":<28}RESPALDO</text>')
    bx = x0 + tw(" " * 16, 11.5)
    for i, (lab, lvl, why) in enumerate(SKILLS):
        y = 94 + i * 28
        b.append(f'<text x="{x0}" y="{y}" font-size="12.5" fill="{TXT}">{esc(lab)}</text>'
                 f'<rect x="{bx:.0f}" y="{y-6}" width="{bw}" height="4" rx="2" fill="{TRACK}"/>'
                 f'<rect class="bar" style="animation-delay:{0.2+i*0.07:.2f}s" x="{bx:.0f}" y="{y-6}" '
                 f'width="{bw*lvl/100:.0f}" height="4" rx="2" fill="{ACC}"/>'
                 f'<text x="{bx+bw+12:.0f}" y="{y}" font-size="12" fill="{TXT}">{lvl}</text>'
                 f'<text x="{bx+bw+44:.0f}" y="{y}" font-size="11" fill="{DIM}">{esc(why)}</text>')

    # reparto real de lenguajes, en tonos del acento
    uy = 94 + n * 28 + 16
    full = W - x0 - 24
    b.append(f'<line x1="{x0}" y1="{uy-18}" x2="{W-24}" y2="{uy-18}" stroke="{LINE}"/>')
    b.append(f'<text x="{x0}" y="{uy}" font-size="11.5" fill="{FAINT}">CÓDIGO REAL EN 29 REPOS</text>')
    tot = sum(p for _, p in USAGE)
    ops = [1, .75, .55, .4, .3, .22, .15]
    x, segs = float(x0), []
    for (lab, p), o in zip(USAGE, ops):
        w = full * p / tot
        segs.append(f'<rect x="{x:.1f}" y="{uy+12}" width="{max(w-2, 1):.1f}" height="6" rx="1.5" fill="{ACC}" fill-opacity="{o}"/>')
        x += w
    b.append(f'<g class="grow">{"".join(segs)}</g>')
    lx, ly = x0, uy + 42
    for (lab, p), o in zip(USAGE, ops):
        t = f"{lab} {p}%"
        wdt = tw(t, 11) + 24
        if lx + wdt > W - 24:
            lx, ly = x0, ly + 20
        b.append(f'<rect x="{lx}" y="{ly-8}" width="8" height="8" rx="1.5" fill="{ACC}" fill-opacity="{o}"/>'
                 f'<text x="{lx+13}" y="{ly}" font-size="11" fill="{TXT}">{lab} <tspan fill="{DIM}">{p}%</tspan></text>')
        lx += wdt
    defs = f'<clipPath id="rc"><circle r="{R}"/></clipPath>'
    style = (f" .sweep{{animation:spin {T}s linear infinite}} @keyframes spin{{to{{transform:rotate(360deg)}}}}"
             " .shape{transform-box:fill-box;transform-origin:center;animation:pop 1s cubic-bezier(.2,.8,.2,1) both .2s}"
             " @keyframes pop{from{transform:scale(0);opacity:0}}"
             " .bar,.grow{transform-box:fill-box;transform-origin:left;animation:grow 1s cubic-bezier(.2,.8,.2,1) both}"
             " .grow{animation-delay:.8s} @keyframes grow{from{transform:scaleX(0)}}")
    write("skills.svg", svg(W, H, "".join(b), style, defs))


# ───────────────────────── 4. PROYECTOS ─────────────────────────
def project_card(i, repo, desc, lang):
    w, H = 490, 140
    b = [window(w, H, f"~/proyectos/0{i+1}"),
         f'<text x="22" y="70" font-size="{16 if len(repo) > 24 else 17}" font-weight="700" fill="{TXT}">{esc(repo)}</text>',
         f'<text x="22" y="94" font-size="12" fill="{DIM}">{esc(desc)}</text>',
         f'<circle cx="26" cy="118" r="4" fill="{ACC}"/>',
         f'<text x="36" y="122" font-size="11.5" fill="{DIM}">{lang}</text>',
         f'<text x="{w-22}" y="122" text-anchor="end" font-size="11.5" fill="{ACC}">ver repo →</text>']
    write(f"project-{i+1}.svg", svg(w, H, "".join(b)))


# ───────────────────────── 5. MISIÓN ─────────────────────────
def mission():
    lh = 25
    H = 62 + len(MISSION) * lh + 26
    b = [window(W, H, "03 · misión", "ops")]
    b.append(prompt(24, 62))
    s, d = typed(24 + PW, 62, "cat mision.log", 13, TXT, 0.3)
    b.append(s)
    t = 0.3 + d + 0.2
    sty = {"+": (ACC, TXT, "hecho"), "*": (TXT, TXT, "en curso"), "-": (FAINT, DIM, "pendiente")}
    for i, (k, txt) in enumerate(MISSION):
        y = 62 + (i + 1) * lh
        mc, tc, lab = sty[k]
        b.append(appear(f'<text x="24" y="{y}" font-size="13" fill="{tc}" xml:space="preserve">'
                        f'<tspan fill="{mc}">[{k}]</tspan> {esc(txt)}</text>'
                        f'<text x="{W-24}" y="{y}" text-anchor="end" font-size="11" fill="{DIM}">{lab}</text>', t))
        t += 0.15
    write("mission.svg", svg(W, H, "".join(b)))


# ───────────────────────── 6. CONTACTO ─────────────────────────
def contact_card(fname, title, text, cmd, action):
    w, H = 490, 120
    b = [window(w, H, title),
         f'<text x="22" y="66" font-size="{15.5 if len(text) > 26 else 17}" font-weight="700" fill="{TXT}">{esc(text)}</text>',
         f'<text x="22" y="96" font-size="11.5" fill="{DIM}" xml:space="preserve"><tspan fill="{ACC}">$</tspan> {esc(cmd)}</text>',
         f'<text x="{w-22}" y="96" text-anchor="end" font-size="11.5" fill="{ACC}">{action} →</text>']
    write(f"{fname}.svg", svg(w, H, "".join(b)))


def footer():
    H = 44
    s, d = typed(24 + PW, 27, "exit", 13, TXT, 0.4)
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{BG}" stroke="{LINE}"/>',
         prompt(24, 27), s,
         appear(f'<text x="{W-24}" y="27" text-anchor="end" font-size="12" fill="{DIM}">'
                f'conexión cerrada · <tspan fill="{ACC}">hack the planet, con permiso</tspan></text>', 0.4 + d + 0.2)]
    write("footer.svg", svg(W, H, "".join(b)))


# ───────────────────────── README ─────────────────────────
def readme():
    cards = "\n".join(
        f'  <a href="https://github.com/{USER}/{r}"><img src="project-{i+1}.svg" width="49%" alt="{r}: {d}" /></a>'
        for i, (r, d, _) in enumerate(PROJECTS))
    b64 = base64.b64encode(SECRET.encode()).decode()
    ports = ", ".join(f"{s}: {v}" for _, _, s, v in PORTS)
    md = f"""<!--
  ¿Leyendo el código fuente? Buen instinto.
  {b64}
-->
<p align="center"><img src="hero.svg" width="100%" alt="{NAME} · {TAGLINE}" /></p>

<p align="center"><img src="terminal.svg" width="100%" alt="Áreas — {ports}" /></p>

<p align="center"><img src="skills.svg" width="100%" alt="Habilidades: {', '.join(f'{s} {v}%' for s, v, _ in SKILLS)}" /></p>

<p align="center">
{cards}
</p>

<p align="center"><img src="mission.svg" width="100%" alt="Misión en ciberseguridad" /></p>

<p align="center">
  <a href="https://{WEB}/"><img src="contact-web.svg" width="49%" alt="{WEB}" /></a>
  <a href="mailto:{MAIL}"><img src="contact-mail.svg" width="49%" alt="{MAIL}" /></a>
</p>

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
    contact_card("contact-web", "~/contacto/web", WEB, f"curl -sL {WEB}", "visitar")
    contact_card("contact-mail", "~/contacto/correo", MAIL, 'mail -s "hola" oscar', "escribir")
    footer()
    readme()
