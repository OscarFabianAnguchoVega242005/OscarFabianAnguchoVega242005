"""Genera los SVG y el README del perfil de GitHub (diseño "terminal hacker / CRT").
Uso:  python src/build.py   (desde la raíz del repo)
Edita la sección DATOS y vuelve a ejecutar. Todo es SVG animado con CSS (sin JS),
que GitHub muestra dentro de <img>.
"""
import base64
import hashlib
import random
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
USER = "OscarFabianAnguchoVega242005"
random.seed(1337)

# ───────────────────────── DATOS ─────────────────────────
NAME = "OSCAR ANGUCHO"
HOST = "oscar@kali"
TAGLINE = "ciberseguridad · full-stack · iot · colombia"
MOTTO = "Construyo software... y después intento romperlo."
MAIL = "oscarfabianangucho@gmail.com"
WEB = "devpro-solutions.pages.dev"

BOOT = [
    ("OK", "Cargando kernel 6.6.6-whitehat"),
    ("OK", "Montando /dev/cafe y /dev/codigo"),
    ("OK", "Módulos: recon · web · mobile · iot · ia"),
    ("OK", "Túnel cifrado establecido — AES-256-GCM"),
    ("WARN", "Intruso detectado: tú. Acceso concedido."),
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
    ("31337/tcp", "filtered", "elite", "[ clasificado ]"),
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

# [+] hecho · [*] en curso · [-] pendiente
MISSION = [
    ("+", "Endurecer mis propias apps: cabeceras, CSP, CORS cerrado, rate-limit"),
    ("+", "Cero secretos en los repos: .env fuera y llaves rotadas"),
    ("*", "OWASP Top 10 a fondo, atacando y defendiendo mis propios proyectos"),
    ("*", "Pentesting web en laboratorios y retos CTF"),
    ("-", "Certificación en ciberseguridad"),
]

# Mensaje escondido en el volcado hexadecimal (solo ASCII).
HEX_MSG = ("OSCAR ANGUCHO // WHITE HAT // CONSTRUIR > ROMPER > ASEGURAR // COLOMBIA // "
           "SI LEES ESTO EN HEX, YA PIENSAS COMO UNO DE NOSOTROS. ESCRIBEME. // ")
SECRET = f"Si decodificaste esto, ya piensas como hacker. Escríbeme: {MAIL}"

# ───────────────────────── ESTILO ─────────────────────────
BG, PANEL, LINE = "#020805", "#04120b", "#0f3a23"
G, GD, FAINT = "#00ff9c", "#14a865", "#1f6b45"
TXT, DIM = "#d4ffe9", "#5fae86"
CY, RED, AMB = "#00e5ff", "#ff2e63", "#ffcc00"
LANG_COL = ["#00ff9c", "#00e5ff", "#ffcc00", "#ff2e63", "#b388ff", "#7dffb0", "#ff9f43"]
MONO = "font-family:'JetBrains Mono','Fira Code','Cascadia Code','SF Mono',Menlo,Consolas,'Courier New',monospace"
CW = 0.61  # ancho de un carácter monoespaciado / tamaño de letra (con algo de holgura)

BASE_DEFS = (
    '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
    '<rect width="4" height="2" fill="#000" opacity=".38"/></pattern>'
    '<linearGradient id="band" x1="0" y1="0" x2="0" y2="1">'
    f'<stop offset="0" stop-color="{G}" stop-opacity="0"/><stop offset=".85" stop-color="{G}" stop-opacity=".07"/>'
    f'<stop offset="1" stop-color="{G}" stop-opacity="0"/></linearGradient>'
    '<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="2.4" result="b"/>'
    '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
)
BASE_STYLE = (
    f"text{{{MONO}}}"
    " .ln{opacity:0;animation:on 0s linear forwards}"
    " .tp{transform-box:fill-box;transform-origin:right;animation:tp linear both}"
    " .blink{animation:blink 1s steps(2) infinite}"
    " .band{animation:band 7s linear infinite}"
    " .flick{animation:flick 6s infinite}"
    " @keyframes on{to{opacity:1}}"
    " @keyframes tp{from{transform:scaleX(1)}to{transform:scaleX(0)}}"
    " @keyframes blink{50%{opacity:0}}"
    " @keyframes flick{0%,96%,100%{opacity:1}97%{opacity:.82}98%{opacity:1}99%{opacity:.9}}"
)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tw(text, fs):
    return len(text) * fs * CW


def svg(w, h, body, style="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{BASE_DEFS}{defs}</defs><style>{BASE_STYLE}{style}'
            f' @keyframes band{{from{{transform:translateY(-90px)}}to{{transform:translateY({h + 90}px)}}}}'
            f'</style>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:20s} {len(content.encode()) / 1024:6.1f} KB")


def frame(W, H, title, right="[ CIFRADO ]", rx=12):
    """Ventana de terminal: devuelve (inicio, cierre). El cierre agrega las líneas CRT."""
    cid = f"fr{W}x{H}"
    top = (f'<clipPath id="{cid}"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{rx}"/></clipPath>'
           f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{rx}" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
           f'<g clip-path="url(#{cid})" class="flick">'
           f'<rect x="0" y="0" width="{W}" height="30" fill="{PANEL}"/>'
           f'<line x1="0" y1="30" x2="{W}" y2="30" stroke="{LINE}"/>')
    for i, c in enumerate([RED, AMB, G]):
        top += f'<rect x="{16+i*16}" y="10" width="9" height="9" fill="{c}" opacity=".75"/>'
    top += (f'<text x="{W/2}" y="20" text-anchor="middle" font-size="12" fill="{DIM}">{esc(title)}</text>'
            f'<text x="{W-16}" y="20" text-anchor="end" font-size="11" fill="{G}" class="blink">{esc(right)}</text>')
    end = (f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#scan)"/>'
           f'<rect class="band" x="0" y="0" width="{W}" height="90" fill="url(#band)"/></g>')
    return top, end


def typed(x, y, text, fs, color, delay, cps=0.045, cover=BG, bold=False):
    """Texto que se escribe letra por letra (un rectángulo lo va destapando)."""
    n = max(len(text), 1)
    w = tw(text, fs) + 6
    fw = ' font-weight="700"' if bold else ""
    return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{color}"{fw} xml:space="preserve">{esc(text)}</text>'
            f'<rect class="tp" x="{x-1}" y="{y-fs}" width="{w:.0f}" height="{fs*1.35:.0f}" fill="{cover}" '
            f'style="animation-duration:{n*cps:.2f}s;animation-delay:{delay:.2f}s;animation-timing-function:steps({n})"/>'), n * cps


def appear(content, delay):
    return f'<g class="ln" style="animation-delay:{delay:.2f}s">{content}</g>'


def corners(x, y, w, h, s=12, c=G):
    p = (f"M{x} {y+s}V{y}H{x+s} M{x+w-s} {y}H{x+w}V{y+s} "
         f"M{x+w} {y+h-s}V{y+h}H{x+w-s} M{x+s} {y+h}H{x}V{y+h-s}")
    return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="2"/>'


def prompt_spans(cmd=""):
    return (f'<tspan fill="{G}" font-weight="700">{HOST}</tspan><tspan fill="{TXT}">:</tspan>'
            f'<tspan fill="{CY}">~</tspan><tspan fill="{TXT}">$ </tspan>{cmd}')


# ───────────────────────── HERO ─────────────────────────
def hero():
    W, H = 1000, 340
    top, end = frame(W, H, "tty1 · oscar@kali · /dev/pts/0", "● REC")
    b = [top]

    # lluvia de caracteres
    chars = "0123456789ABCDEF<>/\\|{}[]#$%&*+=;:"
    rain = []
    for i in range(50):
        x = 8 + i * 20
        n = 20
        col = [random.choice(chars) for _ in range(n)]
        sp = "".join(f'<tspan x="{x}" dy="17"{f" fill={chr(34)}{G}{chr(34)}" if k == n-1 else ""}>{esc(c)}</tspan>'
                     for k, c in enumerate(col))
        d = random.uniform(5, 12)
        rain.append(f'<text class="rain" font-size="14" fill="#0d6b3f" '
                    f'style="animation-duration:{d:.1f}s;animation-delay:-{random.uniform(0, d):.1f}s">{sp}</text>')
    b.append(f'<g opacity=".55">{"".join(rain)}</g>')
    b.append(f'<rect x="0" y="30" width="{W}" height="{H-30}" fill="url(#fade)"/>')

    # secuencia de arranque
    t = 0.3
    for i, (lvl, msg) in enumerate(BOOT):
        c = G if lvl == "OK" else AMB
        tag = f"[{lvl:^6}]"
        b.append(appear(f'<text x="40" y="{62+i*18}" font-size="12.5" fill="{DIM}" xml:space="preserve">'
                        f'<tspan fill="{c}">{tag}</tspan> {esc(msg)}</text>', t))
        t += 0.32
    t += 0.2

    # nombre con glitch RGB
    ny, fs = 208, 60
    name = esc(NAME)
    common = f'x="38" y="{ny}" font-size="{fs}" font-weight="800" letter-spacing="2"'
    b.append(appear(
        f'<text {common} fill="{RED}" opacity=".75" class="g1">{name}</text>'
        f'<text {common} fill="{CY}" opacity=".75" class="g2">{name}</text>'
        f'<text {common} fill="{G}" filter="url(#glow)">{name}</text>'
        f'<g clip-path="url(#slice)"><text {common} fill="{TXT}" class="g3">{name}</text></g>', t))
    t += 0.4
    tl = "> " + TAGLINE
    s, dur = typed(40, 250, tl, 17, TXT, t, cps=0.04)
    b.append(s)
    t += dur
    cx = 40 + tw(tl, 17) + 4
    b.append(appear(f'<rect x="{cx:.0f}" y="236" width="10" height="18" fill="{G}" class="blink"/>', t))
    b.append(appear(f'<text x="40" y="282" font-size="12.5" fill="{DIM}">'
                    f'// white hat · hacking ético · siempre con autorización</text>', t + 0.3))

    # retícula con candado
    rx, ry = 840, 168
    b.append(f'<g transform="translate({rx} {ry})">'
             f'<circle r="100" fill="none" stroke="{FAINT}" stroke-dasharray="3 7" class="spin" style="animation-duration:40s"/>'
             f'<g class="spin" style="animation-duration:14s;animation-direction:reverse">'
             f'<circle r="78" fill="none" stroke="{GD}" stroke-width="1.2" stroke-dasharray="60 18 8 18"/></g>'
             f'<g class="spin" style="animation-duration:6s"><path d="M0 -58A58 58 0 0 1 58 0" fill="none" stroke="{G}" stroke-width="2.5"/>'
             f'<path d="M0 58A58 58 0 0 1 -58 0" fill="none" stroke="{CY}" stroke-width="2.5"/></g>'
             f'<path d="M-112 0H-88M88 0H112M0 -112V-88M0 88V112" stroke="{GD}"/>'
             f'<g filter="url(#glow)" class="pulse"><path d="M-13 -6V-16A13 13 0 0 1 13 -16V-6" fill="none" stroke="{G}" stroke-width="4"/>'
             f'<rect x="-20" y="-7" width="40" height="30" rx="4" fill="{G}"/>'
             f'<circle cx="0" cy="5" r="4" fill="{BG}"/><rect x="-1.5" y="6" width="3" height="9" fill="{BG}"/></g>'
             f'<text x="0" y="-122" text-anchor="middle" font-size="10" fill="{DIM}">0x7E9 · TARGET: SELF</text></g>')
    b.append(appear(f'<text x="{rx}" y="295" text-anchor="middle" font-size="11" fill="{G}" letter-spacing="3" class="blink">'
                    f'ACCESO CONCEDIDO</text>', t))

    # barra de estado
    b.append(f'<rect x="0" y="{H-30}" width="{W}" height="30" fill="{PANEL}"/>'
             f'<line x1="0" y1="{H-30}" x2="{W}" y2="{H-30}" stroke="{LINE}"/>'
             f'<text x="16" y="{H-11}" font-size="11.5" fill="{DIM}" xml:space="preserve">'
             f'<tspan fill="{G}" class="blink">●</tspan> SYS ONLINE   │   UPLINK: CO · UTC-5   │   '
             f'ENC: AES-256-GCM   │   MODO: <tspan fill="{G}">WHITE HAT</tspan>   │   NIVEL: '
             f'<tspan fill="{G}">████████</tspan><tspan fill="{FAINT}">░░</tspan></text>')
    b.append(end)

    defs = (f'<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{BG}" stop-opacity=".97"/><stop offset=".5" stop-color="{BG}" stop-opacity=".9"/>'
            f'<stop offset=".72" stop-color="{BG}" stop-opacity=".45"/><stop offset="1" stop-color="{BG}" stop-opacity=".2"/>'
            f'</linearGradient>'
            f'<clipPath id="slice"><rect class="sl" x="0" y="{ny-40}" width="{W}" height="9"/></clipPath>')
    style = (" .rain{animation:rain linear infinite}"
             f" @keyframes rain{{from{{transform:translateY(-360px)}}to{{transform:translateY({H}px)}}}}"
             " .spin{animation:spin linear infinite}"
             " @keyframes spin{to{transform:rotate(360deg)}}"
             " .pulse{animation:pulse 2.4s ease-in-out infinite}"
             " @keyframes pulse{50%{opacity:.55}}"
             " .g1{animation:g1 3.2s infinite} .g2{animation:g2 3.2s infinite}"
             " .g3{opacity:0;animation:g3 3.2s infinite} .sl{animation:sl 3.2s infinite}"
             " @keyframes g1{0%,84%,100%{transform:translate(-2px,0)}86%{transform:translate(-8px,2px)}"
             "88%{transform:translate(5px,-2px)}90%{transform:translate(-4px,1px)}92%{transform:translate(-2px,0)}}"
             " @keyframes g2{0%,84%,100%{transform:translate(2px,0)}86%{transform:translate(8px,-2px)}"
             "88%{transform:translate(-5px,2px)}90%{transform:translate(4px,-1px)}92%{transform:translate(2px,0)}}"
             " @keyframes g3{0%,85%,93%,100%{opacity:0;transform:none}86%{opacity:1;transform:translateX(14px)}"
             "89%{opacity:1;transform:translateX(-10px)}91%{opacity:1;transform:translateX(6px)}}"
             " @keyframes sl{0%,85%{transform:none}87%{transform:translateY(22px)}89%{transform:translateY(8px)}"
             "91%{transform:translateY(34px)}100%{transform:none}}")
    write("hero.svg", svg(W, H, "".join(b), style, defs))


# ───────────────────────── TERMINAL: whoami + nmap ─────────────────────────
def terminal():
    W, lh, y0 = 1000, 20, 60
    lines = []  # (tipo, contenido)
    lines.append(("cmd", "whoami"))
    lines.append(("out", f'<tspan fill="{TXT}">oscar angucho</tspan>  <tspan fill="{FAINT}">::</tspan>  '
                         f'full-stack developer  <tspan fill="{G}">→</tspan>  <tspan fill="{G}">ciberseguridad</tspan>'))
    lines.append(("cmd", "cat /etc/motd"))
    lines.append(("out", f'<tspan fill="{AMB}">"{esc(MOTTO)}"</tspan>'))
    lines.append(("cmd", "sudo nmap -sV -p- --open oscar.local"))
    lines.append(("out", "Starting Nmap 7.95 ( https://nmap.org )"))
    lines.append(("out", "Nmap scan report for oscar.local (127.0.0.1)"))
    lines.append(("out", f'Host is up <tspan fill="{FAINT}">(0.0002s latency)</tspan>.'))
    hdr = f'{"PORT":<11}{"STATE":<10}{"SERVICE":<12}VERSION'
    lines.append(("out", f'<tspan fill="{TXT}" font-weight="700">{hdr}</tspan>'))
    for port, state, svc, ver in PORTS:
        sc = G if state == "open" else AMB
        lines.append(("out", f'<tspan fill="{CY}">{port:<11}</tspan><tspan fill="{sc}">{state:<10}</tspan>'
                             f'<tspan fill="{TXT}">{svc:<12}</tspan>{esc(ver)}'))
    lines.append(("out", f'Service Info: OS: <tspan fill="{TXT}">café + código</tspan>; Device: humano'))
    lines.append(("out", f'Nmap done: 1 IP address (1 host up) — <tspan fill="{G}">0 secretos expuestos</tspan>'))
    lines.append(("end", ""))

    H = y0 + len(lines) * lh + 20
    top, end = frame(W, H, f"{HOST}: ~ — zsh — 0x01 reconocimiento")
    b = [top]
    t = 0.4
    for i, (k, c) in enumerate(lines):
        y = y0 + i * lh
        if k == "cmd":
            b.append(appear(f'<text x="24" y="{y}" font-size="13" xml:space="preserve">{prompt_spans()}</text>', t))
            px = 24 + tw(f"{HOST}:~$ ", 13)
            s, dur = typed(px, y, c, 13, TXT, t + 0.3)
            b.append(s)
            t += 0.3 + dur + 0.2
        elif k == "out":
            b.append(appear(f'<text x="24" y="{y}" font-size="13" fill="{DIM}" xml:space="preserve">{c}</text>', t))
            t += 0.07
        else:
            px = 24 + tw(f"{HOST}:~$ ", 13)
            b.append(appear(f'<text x="24" y="{y}" font-size="13" xml:space="preserve">{prompt_spans()}</text>'
                            f'<rect x="{px:.0f}" y="{y-12}" width="8" height="15" fill="{G}" class="blink"/>', t + 0.2))

    # volcado hexadecimal con mensaje oculto, desplazándose
    hx = 735
    b.append(f'<line x1="{hx-18}" y1="44" x2="{hx-18}" y2="{H-14}" stroke="{LINE}" stroke-dasharray="2 4"/>')
    b.append(f'<text x="{hx}" y="50" font-size="10.5" fill="{FAINT}">// volcado de memoria · 0x0000</text>')
    data = HEX_MSG.encode("ascii")
    rows = [data[i:i+8] for i in range(0, len(data), 8)]
    rh = 15
    block = len(rows) * rh
    txt = []
    for rep in range(2):
        for j, r in enumerate(rows):
            yy = 74 + (rep * len(rows) + j) * rh
            hexs = " ".join(f"{c:02x}" for c in r).ljust(23)
            asc = esc(r.decode().ljust(8))
            txt.append(f'<text x="{hx}" y="{yy}" font-size="10.5" fill="{GD}" xml:space="preserve">'
                       f'<tspan fill="{FAINT}">{(j*8):04x}</tspan>  {hexs}  <tspan fill="{G}">{asc}</tspan></text>')
    b.append(f'<clipPath id="hexc"><rect x="{hx-4}" y="58" width="{W-hx}" height="{H-76}"/></clipPath>'
             f'<g clip-path="url(#hexc)" opacity=".85"><g class="hexs">{"".join(txt)}</g></g>')
    b.append(end)
    style = (" .hexs{animation:hexs %.0fs linear infinite}"
             " @keyframes hexs{to{transform:translateY(-%dpx)}}" % (len(rows) * 0.9, block))
    write("terminal.svg", svg(W, H, "".join(b), style))


# ───────────────────────── MONITOR: radar + htop ─────────────────────────
def monitor():
    W, H = 1000, 445
    top, end = frame(W, H, "sysmon — radar de habilidades — 0x02")
    b = [top]
    cx, cy, R, T = 205, 240, 150, 5.0
    # radar
    g = [f'<circle r="{R}" fill="#03140c" stroke="{GD}" stroke-width="1.5"/>']
    for k in (0.25, 0.5, 0.75):
        g.append(f'<circle r="{R*k}" fill="none" stroke="{FAINT}" stroke-dasharray="2 4"/>')
    g.append(f'<path d="M-{R} 0H{R}M0 -{R}V{R}" stroke="{FAINT}"/>')
    for a in range(0, 360, 10):
        ln = 8 if a % 30 == 0 else 4
        g.append(f'<line x1="{R-ln}" y1="0" x2="{R}" y2="0" stroke="{GD}" transform="rotate({a})"/>')
    sweep = "".join(
        f'<path d="M0 0L{R} 0A{R} {R} 0 0 0 {R*cos_(-(k+1)*2.5):.1f} {R*sin_(-(k+1)*2.5):.1f}Z" fill="{G}" '
        f'opacity="{0.32*(1-k/18):.3f}" transform="rotate({-k*2.5})"/>' for k in range(18))
    g.append(f'<g class="sweep">{sweep}<line x1="0" y1="0" x2="{R}" y2="0" stroke="{G}" stroke-width="2"/></g>')
    n = len(SKILLS)
    for i, (lab, lvl, _) in enumerate(SKILLS):
        ang = -90 + i * 360 / n
        r = R * (0.2 + 0.75 * lvl / 100)
        x, y = r * cos_(ang), r * sin_(ang)
        dl = ((ang % 360) / 360) * T
        main = i == 0
        col = RED if main else G
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if main else 4.5}" fill="{col}" class="blip" '
                 f'style="animation-delay:{dl:.2f}s" filter="url(#glow)"/>')
        if main:
            g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="{RED}" class="lock"/>')
        anc = "start" if x >= 0 else "end"
        dx = 10 if x >= 0 else -10
        g.append(f'<text x="{x+dx:.1f}" y="{y+4:.1f}" text-anchor="{anc}" font-size="10.5" '
                 f'fill="{RED if main else TXT}">{esc(lab)}</text>')
    g.append(f'<circle r="3" fill="{G}"/>')
    b.append(f'<g transform="translate({cx} {cy})">{"".join(g)}</g>')
    b.append(f'<text x="{cx}" y="62" text-anchor="middle" font-size="11" fill="{DIM}">'
             f'objetivo prioritario: <tspan fill="{RED}">SEGURIDAD</tspan></text>')

    # htop
    x0 = 430
    b.append(f'<text x="{x0}" y="66" font-size="12" fill="{DIM}" xml:space="preserve">'
             f'Tasks: <tspan fill="{G}">{len(SKILLS)}</tspan> habilidades, <tspan fill="{G}">29</tspan> repos   '
             f'Load: <tspan fill="{AMB}">alto</tspan>   Uptime: <tspan fill="{CY}">siempre aprendiendo</tspan></text>')
    b.append(f'<rect x="{x0-6}" y="80" width="{W-x0-20}" height="18" fill="{G}" opacity=".9"/>'
             f'<text x="{x0}" y="93" font-size="11.5" fill="{BG}" font-weight="700" xml:space="preserve">'
             f'{"PROCESO":<15}{"USO":<28}{"%":<5}RESPALDO</text>')
    NB = 25
    for i, (lab, lvl, why) in enumerate(SKILLS):
        y = 122 + i * 29
        k = round(NB * lvl / 100)
        pipes = "".join(f'<tspan fill="{G if j < 14 else CY if j < 20 else AMB}">|</tspan>' for j in range(k))
        bar_x = x0 + tw(" " * 15, 12)
        b.append(f'<text x="{x0}" y="{y}" font-size="12" fill="{RED if i == 0 else TXT}">{esc(lab)}</text>'
                 f'<text x="{bar_x:.0f}" y="{y}" font-size="12" fill="{FAINT}" xml:space="preserve">'
                 f'[{pipes}{" " * (NB-k)}]</text>')
        cover_x = bar_x + tw("[", 12)
        cw = tw("|" * k, 12) + 2
        d = 0.4 + i * 0.12
        b.append(f'<rect class="tp" x="{cover_x:.0f}" y="{y-12}" width="{cw:.0f}" height="16" fill="{BG}" '
                 f'style="animation-duration:.9s;animation-delay:{d:.2f}s;animation-timing-function:steps({k})"/>')
        b.append(f'<text x="{bar_x + tw(" " * 28, 12):.0f}" y="{y}" font-size="12" fill="{G}">{lvl}</text>'
                 f'<text x="{bar_x + tw(" " * 33, 12):.0f}" y="{y}" font-size="11" fill="{DIM}">{esc(why)}</text>')

    # memoria = reparto real de lenguajes
    uy = 122 + len(SKILLS) * 29 + 12
    full = W - x0 - 26
    b.append(f'<text x="{x0}" y="{uy}" font-size="12" fill="{TXT}" xml:space="preserve">Mem'
             f'<tspan fill="{DIM}">  // reparto real del código en 29 repos</tspan></text>')
    tot = sum(p for _, p in USAGE)
    x = x0
    segs = []
    for (lab, p), c in zip(USAGE, LANG_COL):
        w = full * p / tot
        segs.append(f'<rect x="{x:.1f}" y="{uy+10}" width="{w+0.4:.1f}" height="9" fill="{c}"/>')
        x += w
    b.append(f'<g class="grow">{"".join(segs)}</g>')
    x = x0
    lx, ly = x0, uy + 38
    for (lab, p), c in zip(USAGE, LANG_COL):
        t = f"{lab} {p}%"
        wdt = tw(t, 11) + 22
        if lx + wdt > W - 20:
            lx, ly = x0, ly + 18
        b.append(f'<rect x="{lx}" y="{ly-8}" width="8" height="8" fill="{c}"/>'
                 f'<text x="{lx+13}" y="{ly}" font-size="11" fill="{DIM}"><tspan fill="{TXT}">{lab}</tspan> {p}%</text>')
        lx += wdt
    b.append(end)
    style = (f" .sweep{{animation:spin {T}s linear infinite}}"
             " @keyframes spin{to{transform:rotate(360deg)}}"
             f" .blip{{opacity:.25;animation:blip {T}s linear infinite}}"
             " @keyframes blip{0%{opacity:1}55%{opacity:.25}100%{opacity:.25}}"
             " .lock{transform-box:fill-box;transform-origin:center;animation:lock 1.6s ease-out infinite}"
             " @keyframes lock{from{transform:scale(.6);opacity:1}to{transform:scale(1.6);opacity:0}}"
             " .grow{transform-box:fill-box;transform-origin:left;transform:scaleX(0);"
             "animation:grow 1.4s cubic-bezier(.2,.8,.2,1) 1.4s forwards}"
             " @keyframes grow{to{transform:scaleX(1)}}")
    write("monitor.svg", svg(W, H, "".join(b), style))


def cos_(deg):
    import math
    return math.cos(math.radians(deg))


def sin_(deg):
    import math
    return math.sin(math.radians(deg))


# ───────────────────────── TÍTULOS DE SECCIÓN ─────────────────────────
def section(name, num, text):
    W, H = 1000, 50
    label = f"[ {text} ]"
    lw = tw(label, 17)
    body = (f'<text x="2" y="32" font-size="14" fill="{DIM}">// 0x{num:02X}</text>'
            f'<text x="78" y="33" font-size="17" font-weight="700" fill="{G}" filter="url(#glow)">{esc(label)}</text>'
            f'<rect x="{90+lw:.0f}" y="25" width="{W-100-lw:.0f}" height="1.5" fill="{LINE}"/>'
            f'<rect x="{W-14}" y="19" width="10" height="13" fill="{G}" class="blink"/>')
    write(name, svg(W, H, body))


# ───────────────────────── OBJETIVOS (proyectos) ─────────────────────────
def target_card(i, repo, desc, lang):
    W, H = 490, 150
    sig = hashlib.sha1(repo.encode()).hexdigest()[:10]
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="4" fill="{BG}" stroke="{LINE}"/>',
         corners(6, 6, W-12, H-12),
         f'<text x="22" y="34" font-size="12" fill="{DIM}" xml:space="preserve">'
         f'<tspan fill="{CY}">[0x{i+1:02X}]</tspan> OBJETIVO // repo</text>',
         f'<text x="{W-22}" y="34" text-anchor="end" font-size="11.5" fill="{G}">'
         f'<tspan class="blink">●</tspan> ONLINE</text>',
         f'<text x="22" y="68" font-size="{18 if len(repo) < 26 else 16.5}" font-weight="700" fill="{TXT}">{esc(repo)}</text>',
         f'<text x="22" y="94" font-size="12.5" fill="{DIM}">{esc(desc)}</text>',
         f'<line x1="22" y1="110" x2="{W-22}" y2="110" stroke="{LINE}" stroke-dasharray="2 4"/>',
         f'<text x="22" y="132" font-size="11.5" fill="{FAINT}" xml:space="preserve">'
         f'lang:<tspan fill="{G}">{lang}</tspan>  sig:<tspan fill="{GD}">{sig}</tspan></text>',
         f'<text x="{W-22}" y="132" text-anchor="end" font-size="11.5" fill="{AMB}">$ git clone ↵</text>',
         f'<rect class="scanx" x="0" y="8" width="2" height="{H-16}" fill="{G}" opacity=".35" '
         f'style="animation-delay:{i*0.7:.1f}s"/>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#scan)" opacity=".45"/>']
    style = (" .scanx{animation:scanx 4s ease-in-out infinite}"
             f" @keyframes scanx{{0%{{transform:translateX(8px)}}50%{{transform:translateX({W-10}px)}}"
             "100%{transform:translateX(8px)}}")
    write(f"target-{i+1}.svg", svg(W, H, "".join(b), style))


# ───────────────────────── MISIÓN ─────────────────────────
def mission():
    W, lh = 1000, 26
    H = 60 + (len(MISSION) + 2) * lh + 8
    top, end = frame(W, H, f"{HOST}: ~/ops — 0x04 misión")
    b = [top]
    s, dur = typed(24 + tw(f"{HOST}:~$ ", 13), 58, "cat mision.log", 13, TXT, 0.5)
    b.append(f'<text x="24" y="58" font-size="13" xml:space="preserve">{prompt_spans()}</text>{s}')
    t = 0.5 + dur + 0.3
    sty = {"+": (G, "hecho"), "*": (CY, "en curso"), "-": (FAINT, "pendiente")}
    for i, (k, txt) in enumerate(MISSION):
        y = 58 + (i + 1) * lh
        c, lab = sty[k]
        b.append(appear(f'<text x="24" y="{y}" font-size="13" fill="{TXT if k != "-" else DIM}" xml:space="preserve">'
                        f'<tspan fill="{c}" font-weight="700">[{k}]</tspan> {esc(txt)}</text>'
                        f'<text x="{W-24}" y="{y}" text-anchor="end" font-size="11" fill="{c}">{lab}</text>', t))
        t += 0.25
    y = 58 + (len(MISSION) + 1) * lh
    b.append(appear(f'<text x="24" y="{y}" font-size="12.5" fill="{AMB}">'
                    f'// regla #1: sin autorización no hay prueba. white hat, siempre.</text>', t + 0.2))
    b.append(end)
    write("mission.svg", svg(W, H, "".join(b)))


# ───────────────────────── CANAL SEGURO (contacto) ─────────────────────────
def contact_card(fname, label, text, cmd):
    W, H = 490, 124
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="4" fill="{BG}" stroke="{LINE}"/>',
         corners(6, 6, W-12, H-12, c=CY),
         f'<text x="22" y="34" font-size="12" fill="{CY}">{esc(label)}</text>',
         f'<text x="22" y="64" font-size="{17 if len(text) > 26 else 18}" font-weight="700" fill="{G}">{esc(text)}</text>',
         f'<text x="22" y="96" font-size="11.5" fill="{DIM}" xml:space="preserve"><tspan fill="{TXT}">$</tspan> {esc(cmd)}</text>',
         f'<rect x="{W-96}" y="{H/2-15}" width="74" height="28" fill="none" stroke="{G}" class="pulse"/>',
         f'<text x="{W-59}" y="{H/2+3}" text-anchor="middle" font-size="11.5" fill="{G}">ENTER ↵</text>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#scan)" opacity=".45"/>']
    style = " .pulse{animation:pulse 2s ease-in-out infinite} @keyframes pulse{50%{opacity:.25}}"
    write(f"{fname}.svg", svg(W, H, "".join(b), style))


# ───────────────────────── PIE ─────────────────────────
def footer():
    W, H = 1000, 96
    s, dur = typed(24 + tw(f"{HOST}:~$ ", 13), 32, "exit", 13, TXT, 0.6, cover=BG)
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="10" fill="{BG}" stroke="{LINE}"/>',
         f'<text x="24" y="32" font-size="13" xml:space="preserve">{prompt_spans()}</text>', s,
         appear(f'<text x="24" y="56" font-size="12.5" fill="{DIM}">logout</text>', 0.6 + dur + 0.2),
         appear(f'<text x="24" y="78" font-size="12.5" fill="{AMB}">[ conexión cerrada por el host remoto ]</text>',
                0.6 + dur + 0.5),
         appear(f'<text x="{W-24}" y="78" text-anchor="end" font-size="12.5" fill="{G}" filter="url(#glow)">'
                f'hack the planet — con permiso.</text>', 0.6 + dur + 0.9),
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#scan)" opacity=".45"/>']
    write("footer.svg", svg(W, H, "".join(b)))


# ───────────────────────── README ─────────────────────────
def readme():
    targets = "\n".join(
        f'  <a href="https://github.com/{USER}/{r}"><img src="target-{i+1}.svg" width="49%" alt="{r}" /></a>'
        for i, (r, *_) in enumerate(PROJECTS))
    b64 = base64.b64encode(SECRET.encode()).decode()
    alt_ports = ", ".join(f"{s}: {v}" for _, st, s, v in PORTS if st == "open")
    md = f"""<!--
  ¿Leyendo el código fuente? Buen instinto.
  {b64}
-->
<p align="center"><img src="hero.svg" width="100%" alt="{NAME} · {TAGLINE}" /></p>

<p align="center"><img src="sec-1.svg" width="100%" alt="Reconocimiento" /></p>
<p align="center"><img src="terminal.svg" width="100%" alt="whoami / nmap — {alt_ports}" /></p>

<p align="center"><img src="sec-2.svg" width="100%" alt="Monitor del sistema" /></p>
<p align="center"><img src="monitor.svg" width="100%" alt="Habilidades: {', '.join(f'{s} {v}%' for s, v, _ in SKILLS)}" /></p>

<p align="center"><img src="sec-3.svg" width="100%" alt="Objetivos" /></p>
<p align="center">
{targets}
</p>

<p align="center"><img src="sec-4.svg" width="100%" alt="Misión" /></p>
<p align="center"><img src="mission.svg" width="100%" alt="Misión en ciberseguridad" /></p>

<p align="center"><img src="sec-5.svg" width="100%" alt="Canal seguro" /></p>
<p align="center">
  <a href="https://{WEB}/"><img src="contact-web.svg" width="49%" alt="{WEB}" /></a>
  <a href="mailto:{MAIL}"><img src="contact-mail.svg" width="49%" alt="{MAIL}" /></a>
</p>

<details>
<summary><code>oscar@kali:~$ cat .secreto</code></summary>

```text
-----BEGIN TRANSMISIÓN CIFRADA-----
{b64}
-----END TRANSMISIÓN CIFRADA-----
pista: no es cifrado, es base64.
```

</details>

<p align="center"><img src="footer.svg" width="100%" alt="exit — hack the planet, con permiso." /></p>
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
    monitor()
    for n, t in enumerate(["RECONOCIMIENTO", "MONITOR DEL SISTEMA", "OBJETIVOS ACTIVOS",
                           "MISIÓN", "CANAL SEGURO"], 1):
        section(f"sec-{n}.svg", n, t)
    for i, p in enumerate(PROJECTS):
        target_card(i, *p)
    mission()
    contact_card("contact-web", "// sitio web · DevPro Solutions", WEB, f"curl -sL https://{WEB}")
    contact_card("contact-mail", "// correo · canal directo", MAIL, 'echo "hola" | gpg -e -r oscar | mail')
    footer()
    readme()
