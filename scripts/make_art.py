"""Builds assets/*.svg for the profile README. Run: python3 scripts/make_art.py

Grid: banner is 1200 units wide, each card 600, so 100% / 50%+50% rows line up.
Every shape is inset 6 units, which leaves a 12-unit gutter between cards.
"""
from math import cos, sin, pi
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# --- KALOYAN in "ANSI Shadow" letters; only the █ cells are drawn, the shadow is an offset copy
LETTERS = {
    'K': ["██╗  ██╗", "██║ ██╔╝", "█████╔╝ ", "██╔═██╗ ", "██║  ██╗", "╚═╝  ╚═╝"],
    'A': [" █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
    'L': ["██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"],
    'O': [" ██████╗ ", "██╔═══██╗", "██║   ██║", "██║   ██║", "╚██████╔╝", " ╚═════╝ "],
    'Y': ["██╗   ██╗", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚██╔╝  ", "   ██║   ", "   ╚═╝   "],
    'N': ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║", "╚═╝  ╚═══╝"],
}


def name_path(x0, y0, w=11, h=20):
    rows = ["".join(LETTERS[c][i] for c in "KALOYAN") for i in range(6)]
    return "".join(f"M{x0+x*w} {y0+y*h}h{w}v{h}h-{w}z"
                   for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == "█")


# --- spinning ASCII donut (a1k0n's donut.c), one <g> per frame
def donut_frame(A, B, cols=46, rows=23):
    out = [[" "] * cols for _ in range(rows)]
    zbuf = [[0.0] * cols for _ in range(rows)]
    R1, R2, K2 = 1, 2, 5
    K1 = cols * K2 * 3 / (8 * (R1 + R2))
    cA, sA, cB, sB = cos(A), sin(A), cos(B), sin(B)
    for t in range(0, 90):
        th = t * 2 * pi / 90
        ct, st = cos(th), sin(th)
        for p in range(0, 260):
            ph = p * 2 * pi / 260
            cp, sp = cos(ph), sin(ph)
            cx, cy = R2 + R1 * ct, R1 * st
            x = cx * (cB * cp + sA * sB * sp) - cy * cA * sB
            y = cx * (sB * cp - sA * cB * sp) + cy * cA * cB
            ooz = 1 / (K2 + cA * cx * sp + cy * sA)
            xp, yp = int(cols / 2 + K1 * ooz * x), int(rows / 2 - K1 * ooz * y / 2)
            L = cp * ct * sB - cA * ct * sp - sA * st + cB * (cA * st - ct * sA * sp)
            if L > 0 and 0 <= xp < cols and 0 <= yp < rows and ooz > zbuf[yp][xp]:
                zbuf[yp][xp] = ooz
                out[yp][xp] = ".,-~:;=!*#$@"[min(11, int(L * 8))]
    return ["".join(r).rstrip() for r in out]


def donut(cx, cy, frames=60, dur=4.2, size=14, lh=15):
    cols, rows = 46, 23
    x0, y0 = cx - cols * size * 0.3, cy - rows * lh / 2 + size
    gs = []
    for i in range(frames):
        lines = donut_frame(2 * pi * i / frames, 4 * pi * i / frames)  # A: 1 turn, B: 2 turns -> seamless loop
        # leading spaces get trimmed by renderers, so indent with x instead
        txt = "".join(f'<text x="{x0+(len(l)-len(l.lstrip()))*size*0.6:.1f}" y="{y0+j*lh:.0f}">{l.lstrip()}</text>'
                      for j, l in enumerate(lines) if l.strip())
        a, b = i / frames, (i + 1) / frames
        if i == 0:
            anim = f'values="inline;none" keyTimes="0;{b:.4f}"'
        else:
            anim = f'values="none;inline;none" keyTimes="0;{a:.4f};{b:.4f}"'
        gs.append(f'<g display="{"inline" if i == 0 else "none"}">'
                  f'<animate attributeName="display" {anim} calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/>{txt}</g>')
    return (f'<g font-family="{MONO}" font-size="{size}" xml:space="preserve" style="white-space:pre" fill="url(#lit)">'
            + "".join(gs) + "</g>")


def banner():
    prompt = "kaloyan@sofia:~$ whoami"
    pw = len(prompt) * 12
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img" aria-label="Kaloyan — AI Engineer at Fadata, building production LLM systems">
<defs>
  <radialGradient id="glow" cx="990" cy="215" r="300" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#C10801" stop-opacity=".35"/><stop offset="1" stop-color="#C10801" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="lit" x1="840" y1="70" x2="1140" y2="370" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#D9C3AB"/><stop offset=".3" stop-color="#F16001"/><stop offset="1" stop-color="#E85002"/>
  </linearGradient>
  <linearGradient id="ink" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#F16001"/><stop offset="1" stop-color="#E85002"/></linearGradient>
</defs>
<rect x="6.5" y=".5" width="1187" height="419" rx="24" fill="#000" stroke="#333333"/>
<rect x="6" y="0" width="1188" height="420" rx="24" fill="url(#glow)"/>
<circle cx="44" cy="40" r="6" fill="#E85002"/><circle cx="64" cy="40" r="6" fill="#646464"/><circle cx="84" cy="40" r="6" fill="#333333"/>
<g font-family="{MONO}" font-size="20" xml:space="preserve">
  <text x="56" y="104" textLength="{pw}" lengthAdjust="spacingAndGlyphs"><tspan fill="#E85002">kaloyan@sofia</tspan><tspan fill="#646464">:~$ </tspan><tspan fill="#F9F9F9">whoami</tspan></text>
  <rect x="{56+pw+6}" y="88" width="11" height="20" fill="#E85002"><animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></rect>
</g>
<path transform="translate(5 5)" fill="#C10801" fill-opacity=".55" d="{name_path(56, 140)}"/>
<path fill="url(#ink)" d="{name_path(56, 140)}"/>
{donut(985, 205)}
<g font-family="{SANS}">
  <text x="56" y="324" font-size="26" fill="#F9F9F9">AI Engineer @ Fadata — building production LLM systems.</text>
  <text x="56" y="360" font-size="18" fill="#A7A7A7">RAG · agents · evals · AWS Bedrock · builder mindset</text>
</g>
</svg>
'''
    (OUT / "banner.svg").write_text(svg)


def card(name, fill, label, title, desc, cols):
    d = "".join(f'<text x="38" y="{132+i*24}" font-size="17" fill-opacity=".85">{t}</text>' for i, t in enumerate(desc))
    c = "".join(f'<text x="{38+i*270}" y="212" font-size="12" letter-spacing="1.5" fill-opacity=".7">{k}</text>'
                f'<text x="{38+i*270}" y="234" font-size="15">{v}</text>' for i, (k, v) in enumerate(cols))
    (OUT / f"{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="260" viewBox="0 0 600 260" role="img" aria-label="{title}: {' '.join(desc)}">
<rect x="6.5" y=".5" width="587" height="259" rx="24" fill="{fill}" stroke="#333333"/>
<g font-family="{SANS}" fill="#F9F9F9">
<text x="38" y="48" font-size="12" letter-spacing="1.5" fill-opacity=".7">{label}</text>
<text x="38" y="90" font-size="28">{title}</text>
{d}{c}
</g></svg>
''')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner()
    card("fnol-pipeline", "#E85002", "01 · GRADUATION PROJECT @ FADATA", "fnol-pipeline",
         ["Turns a customer's first damage report into", "facts a claims handler can check in seconds."],
         [("STACK", "Python · LLMs · Langfuse"), ("FOCUS", "redaction · grounding · evals")])
    card("retro-computer-website", "#333333", "02 · PERSONAL SITE", "retro-computer-website",
         ["A 3D retro computer you can type into: a UNIX", "shell, file system and markdown renderer."],
         [("STACK", "TypeScript · Three.js"), ("FOCUS", "shell · fs · text layout")])
    for f in sorted(OUT.glob("*.svg")):
        print(f.name, f.stat().st_size // 1024, "KB")
