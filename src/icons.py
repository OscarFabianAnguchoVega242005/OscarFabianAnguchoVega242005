"""Compone stack.svg: íconos de skillicons + Render (Simple Icons) + VPS propio, mismo estilo."""
import re, urllib.request
from pathlib import Path

IDS = ("ts,js,html,css,react,tailwind,vite,nodejs,express,py,flutter,dart,kotlin,"
       "postgres,mysql,supabase,firebase,arduino,vercel,netlify,cloudflare")
PER_LINE = 12
OUT = Path(__file__).resolve().parent.parent / "stack.svg"

req = urllib.request.Request(f"https://skillicons.dev/icons?i={IDS}&perline=21", headers={"User-Agent": "Mozilla/5.0"})
raw = urllib.request.urlopen(req).read().decode()
tiles = re.findall(r'<g transform="translate\([^)]*\)">\s*(<svg.*?</svg>)\s*</g>', raw, re.S)
assert len(tiles) == len(IDS.split(",")), len(tiles)

render_path = re.search(r' d="([^"]+)"', (Path(__file__).parent / "render.svg").read_text()).group(1)
tiles.append('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
             '<rect width="256" height="256" fill="#242938" rx="60"/>'
             f'<path fill="#fff" transform="translate(52 52) scale(6.333)" d="{render_path}"/></svg>')
# servidor VPS (InterServer)
rows = "".join(
    f'<rect x="50" y="{y}" width="156" height="42" rx="10" fill="#323a4f" stroke="#58d5e8" stroke-width="5"/>'
    f'<circle cx="78" cy="{y+21}" r="7" fill="#3fb950"/><circle cx="102" cy="{y+21}" r="7" fill="#febc2e"/>'
    f'<rect x="130" y="{y+17}" width="56" height="8" rx="4" fill="#58d5e8"/>'
    for y in (54, 107, 160))
tiles.append('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
             f'<rect width="256" height="256" fill="#242938" rx="60"/>{rows}</svg>')

n = len(tiles)
cols = min(PER_LINE, n)
nrows = -(-n // PER_LINE)
W, H = cols * 300 - 44, nrows * 300 - 44
body = []
for i, t in enumerate(tiles):
    r, c = divmod(i, PER_LINE)
    in_row = min(PER_LINE, n - r * PER_LINE)
    off = (cols - in_row) * 150  # centra la última fila
    body.append(f'<g transform="translate({c*300+off}, {r*300})">{t}</g>')
OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*48/256:.0f}" height="{H*48/256:.0f}" '
               f'viewBox="0 0 {W} {H}" fill="none">{"".join(body)}</svg>\n', encoding="utf-8")
print("stack.svg", n, "íconos", round(OUT.stat().st_size / 1024, 1), "KB")
