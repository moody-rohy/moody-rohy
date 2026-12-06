"""Builds the animated SVGs used in the profile README.
Run:  python3 assets/build_svgs.py   (writes header.svg and card-*.svg next to this file)
Edit the PROJECT_CARDS / TERMINAL lists below to change the content.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
BG, CARD, BORDER, TEXT, MUTED, ACCENT = "#0b0f17", "#111827", "#243047", "#e6ebf5", "#9aa6bd", "#4ade80"
CHAR_W = 8.4  # approx width of one 14px monospace character

# ---------------- Header ----------------
TERMINAL = [
    ("$ ", "whoami"),
    ("", "Mohamed Dewidar, BSc Computer Science @ APU"),
    ("$ ", "cat stack.txt"),
    ("", "C  Python  Java  TypeScript  SQL  x86-64 asm"),
    ("$ ", "ls projects/"),
    ("", "orderbot/  slidecram/  booking-site/  hospital/"),
    ("$ ", "echo $STATUS"),
    ("", "Open to internships & freelance work"),
]


def header():
    W, H = 1200, 340
    tx, ty, tw, th = 610, 30, 550, 282  # terminal box
    # network dots
    import random
    random.seed(2028)
    dots = [(random.randint(10, W - 10), random.randint(10, H - 10)) for _ in range(46)]
    lines = []
    for i, (x1, y1) in enumerate(dots):
        for x2, y2 in dots[i + 1:]:
            d = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** .5
            if d < 115:
                lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ACCENT}" stroke-opacity="{(1 - d / 115) * .25:.2f}"/>')
    dot_svg = ''.join(
        f'<circle cx="{x}" cy="{y}" r="1.7" fill="{ACCENT}" class="tw" style="animation-delay:{(i * 0.37) % 4:.2f}s"/>'
        for i, (x, y) in enumerate(dots))

    # terminal lines typed one after another
    t = 0.6
    rows = []
    for i, (prompt, text) in enumerate(TERMINAL):
        y = ty + 66 + i * 23
        full = prompt + text
        dur = max(.35, len(text) * .045) if prompt else .25
        width = len(full) * CHAR_W + 6
        steps = len(text) if prompt else 1
        cls_txt = f'<tspan fill="{ACCENT}">{escape(prompt)}</tspan><tspan fill="#f1f5fb">{escape(text)}</tspan>' if prompt \
            else f'<tspan fill="#93a3bd">{escape(text)}</tspan>'
        rows.append(
            f'<clipPath id="c{i}"><rect x="{tx + 24}" y="{y - 16}" height="22" width="0">'
            f'<animate attributeName="width" from="0" to="{width:.0f}" begin="{t:.2f}s" dur="{dur:.2f}s" '
            f'calcMode="discrete" fill="freeze" keyTimes="{";".join(f"{k / steps:.3f}" for k in range(steps + 1))}" '
            f'values="{";".join(f"{(len(prompt) + k) * CHAR_W if prompt else width:.0f}" for k in range(steps + 1))}"/></rect></clipPath>'
            f'<text xml:space="preserve" x="{tx + 24}" y="{y}" font-family="{MONO}" font-size="14" clip-path="url(#c{i})">{cls_txt}</text>')
        t += dur + (.35 if prompt else .15)
    caret_y = ty + 66 + len(TERMINAL) * 23
    caret = (f'<text x="{tx + 24}" y="{caret_y}" font-family="{MONO}" font-size="14" fill="{ACCENT}" opacity="0">$ '
             f'<animate attributeName="opacity" to="1" begin="{t:.2f}s" dur=".01s" fill="freeze"/></text>'
             f'<rect x="{tx + 24 + 2 * CHAR_W:.0f}" y="{caret_y - 13}" width="8" height="16" fill="{ACCENT}" opacity="0">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Mohamed Dewidar, Computer Science student at APU, Kuala Lumpur. Open to internships and freelance work.">
<style>
  .tw {{ animation: tw 4s ease-in-out infinite; }}
  @keyframes tw {{ 0%,100% {{ opacity: .35 }} 50% {{ opacity: 1 }} }}
  .fade {{ opacity: 0; animation: up .8s cubic-bezier(.2,.7,.2,1) forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(10px) }} to {{ opacity: 1; transform: none }} }}
  .pulse {{ animation: pulse 2s ease-out infinite; transform-origin: 74px 98px; }}
  @keyframes pulse {{ 0% {{ transform: scale(.6); opacity: .9 }} 100% {{ transform: scale(2.2); opacity: 0 }} }}
  @media (prefers-reduced-motion: reduce) {{ .tw, .fade, .pulse {{ animation: none; opacity: 1 }} }}
</style>
<defs>
  <radialGradient id="glow" cx="78%" cy="20%" r="60%"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{BORDER}" stroke-opacity=".45"/></pattern>
  <linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".55" stop-color="{BG}" stop-opacity=".2"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" rx="18" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>
<g>{''.join(lines)}{dot_svg}</g>
<rect width="{W}" height="{H}" rx="18" fill="url(#fadeL)"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/>

<g class="fade" style="animation-delay:.1s">
  <circle cx="74" cy="98" r="5" fill="{ACCENT}"/><circle cx="74" cy="98" r="5" fill="none" stroke="{ACCENT}" stroke-width="2" class="pulse"/>
  <text x="90" y="103" font-family="{MONO}" font-size="15" fill="{MUTED}">Open to internships &amp; freelance work</text>
</g>
<g class="fade" style="animation-delay:.25s">
  <text x="64" y="170" font-family="{SANS}" font-size="52" font-weight="800" fill="{TEXT}" letter-spacing="-1.5">Mohamed</text>
  <text x="64" y="228" font-family="{SANS}" font-size="52" font-weight="800" fill="{ACCENT}" letter-spacing="-1.5">Dewidar<tspan fill="{TEXT}">.</tspan></text>
</g>
<g class="fade" style="animation-delay:.45s">
  <text x="66" y="270" font-family="{SANS}" font-size="19" fill="{MUTED}">Computer Science @ APU · Kuala Lumpur · 2028</text>
</g>

<g class="fade" style="animation-delay:.3s">
  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="#0a0e14" stroke="{BORDER}"/>
  <path d="M{tx} {ty + 14}a14 14 0 0 1 14-14h{tw - 28}a14 14 0 0 1 14 14v22H{tx}z" fill="#121823"/>
  <line x1="{tx}" y1="{ty + 36}" x2="{tx + tw}" y2="{ty + 36}" stroke="#1f2836"/>
  <circle cx="{tx + 22}" cy="{ty + 18}" r="5.5" fill="#ff5f57"/><circle cx="{tx + 40}" cy="{ty + 18}" r="5.5" fill="#febc2e"/><circle cx="{tx + 58}" cy="{ty + 18}" r="5.5" fill="#28c840"/>
  <text x="{tx + tw / 2}" y="{ty + 23}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#7d8aa3">moody@apu: ~</text>
</g>
{''.join(rows)}
{caret}
</svg>'''
    (OUT / 'header.svg').write_text(svg, encoding='utf-8')


# ---------------- Project cards ----------------
PROJECT_CARDS = [
    ('orderbot', 'OrderBot', 'Solo product · live',
     ['Telegram ordering bot for Malaysian food shops,', 'in English or Bahasa Melayu, with a live order', 'board for owners. Multi-tenant, 40+ tests.'],
     ['Next.js', 'TypeScript', 'Supabase', 'Telegram']),
    ('slidecram', 'SlideCram', 'Solo AI app · live',
     ['Turns lecture slide PDFs into exam-ready', 'flashcards with RAG over pgvector. Spaced', 'repetition and Anki / Quizlet export.'],
     ['Next.js', 'Gemini API', 'RAG', 'pgvector']),
    ('booking', 'Barbershop Booking', 'Solo project · live demo',
     ['Online booking and an owner admin panel.', 'A PostgreSQL exclusion constraint makes', 'double bookings impossible.'],
     ['Next.js', 'Supabase', 'PostgreSQL', 'Tailwind']),
    ('hospital', 'Hospital Management', 'Team project · ANSI C',
     ['Hospital management system in ANSI C.', 'I built the Patient module: appointment', 'booking, payments and complaints.'],
     ['C', 'ANSI C', 'Team project']),
]


def card(key, title, kicker, desc, tech, idx):
    W, H = 600, 300
    pills, x = [], 32
    for t in tech:
        w = len(t) * 8.2 + 24
        pills.append(f'<rect x="{x:.0f}" y="222" width="{w:.0f}" height="30" rx="15" fill="{ACCENT}" fill-opacity=".1" stroke="{ACCENT}" stroke-opacity=".35"/>'
                     f'<text x="{x + w / 2:.0f}" y="242" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{TEXT}">{escape(t)}</text>')
        x += w + 10
    desc_svg = ''.join(f'<text x="32" y="{128 + i * 26}" font-family="{SANS}" font-size="17" fill="{MUTED}">{escape(l)}</text>' for i, l in enumerate(desc))
    per = 2 * (W + H - 4 * 18) + 2 * 3.1416 * 18
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}: {escape(' '.join(desc))}">
<style>
  .run {{ stroke-dasharray: 120 {per - 120:.0f}; animation: run 6s linear infinite; animation-delay: {-idx * 1.5}s; }}
  @keyframes run {{ to {{ stroke-dashoffset: -{per:.0f}; }} }}
  .fade {{ opacity: 0; animation: up .7s cubic-bezier(.2,.7,.2,1) forwards; animation-delay: {.1 + idx * .12:.2f}s; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .run {{ animation: none; stroke-opacity: 0 }} .fade {{ animation: none; opacity: 1 }} }}
</style>
<defs><radialGradient id="g{key}" cx="100%" cy="0%" r="75%"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".14"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{CARD}" stroke="{BORDER}" stroke-width="2"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#g{key})"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{ACCENT}" stroke-width="2.5" stroke-linecap="round" class="run"/>
<g class="fade">
  <path d="M34 38a4 4 0 0 1 4-4h11l5 5h18a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H38a4 4 0 0 1-4-4z" fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-linejoin="round"/>
  <text x="{W - 32}" y="58" text-anchor="end" font-family="{MONO}" font-size="14" fill="{ACCENT}">{escape(kicker)}</text>
  <text x="32" y="96" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{escape(title)}</text>
  {desc_svg}
  {''.join(pills)}
</g>
</svg>'''
    (OUT / f'card-{key}.svg').write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    header()
    for i, c in enumerate(PROJECT_CARDS):
        card(*c, i)
    print('written:', sorted(p.name for p in OUT.glob('*.svg')))
