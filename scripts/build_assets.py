# -*- coding: utf-8 -*-
"""Generate custom SVG assets for the ErnestW2019 GitHub profile README."""
import json, os, datetime, html
from collections import Counter

ROOT = "/home/ernest/github-profile"
ASSETS = os.path.join(ROOT, "assets")
DATA = os.path.join(ROOT, "scripts", "data")
os.makedirs(ASSETS, exist_ok=True)
os.makedirs(DATA, exist_ok=True)

# copy source data into repo for reproducibility
import shutil
for u in ["ErnestW2019", "EeroEternal"]:
    src = f"/tmp/opencode/gh/contrib_{u}.json"
    if os.path.exists(src):
        shutil.copy(src, os.path.join(DATA, f"contrib_{u}.json"))

users = ["ErnestW2019", "EeroEternal"]
daily = {}
for u in users:
    for x in json.load(open(os.path.join(DATA, f"contrib_{u}.json")))["contributions"]:
        daily[x["date"]] = daily.get(x["date"], 0) + x["count"]

# ---- derived stats ----
dates = sorted(daily)
active = [d for d in dates if daily[d] > 0]
total_contrib = sum(daily.values())
peak_day = max(daily, key=lambda d: daily[d])
peak_val = daily[peak_day]
# longest streak
start = datetime.date(2026, 1, 1); end = datetime.date(2026, 12, 31)
cur = best = 0; best_range = None; rs = None
d = start
while d <= end:
    if daily.get(d.isoformat(), 0) > 0:
        cur += 1
        if cur == 1: rs = d
        if cur > best:
            best = cur; best_range = (rs, d)
    else:
        cur = 0
    d += datetime.timedelta(days=1)
print("total", total_contrib, "active", len(active), "peak", peak_val, peak_day, "streak", best, best_range)

# ---- palette ----
GREEN = "#3fb950"; CYAN = "#58a6ff"; VIOLET = "#a371f7"; AMBER = "#f0883e"; PINK = "#f778ba"
TEXT = "#e8f1ff"; MUTED = "#9fb3d9"; DIM = "#7f93b8"; FAINT = "#5f7194"
CARD = "#0b1222"; CARD2 = "#101a30"; BORDER = "#1f2c4a"; BORDER2 = "#2a3a5e"

COMMON_DEFS = f'''
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b16"/>
      <stop offset="0.55" stop-color="#0c1630"/>
      <stop offset="1" stop-color="#0b1226"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#e8f1ff"/>
      <stop offset="0.55" stop-color="#8fd0ff"/>
      <stop offset="1" stop-color="#b79bff"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#2e82c8" stop-opacity="0.42"/>
      <stop offset="1" stop-color="#2e82c8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#7a46c8" stop-opacity="0.40"/>
      <stop offset="1" stop-color="#7a46c8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowGreen" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#28965a" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#28965a" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#ffffff" stroke-opacity="0.028" stroke-width="1"/>
    </pattern>
    <style>
      @keyframes twinkle {{ 0%,100% {{ opacity: 0.15; }} 50% {{ opacity: 0.85; }} }}
      .tw {{ animation: twinkle 3.4s ease-in-out infinite; }}
      @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      .pulse {{ animation: pulse 1.8s ease-in-out infinite; }}
      @keyframes blink {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: 0; }} }}
      .cursor {{ animation: blink 1.05s step-end infinite; }}
      @keyframes floaty {{ 0%,100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-6px); }} }}
      .floaty {{ animation: floaty 5s ease-in-out infinite; }}
    </style>
  </defs>'''

FONT = "'Segoe UI', 'Helvetica Neue', Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif"
MONO = "'Fira Code', 'JetBrains Mono', 'SFMono-Regular', Consolas, 'DejaVu Sans Mono', monospace"

def esc(s):
    return html.escape(s, quote=True)

# ============================================================
# 1. hero.svg
# ============================================================
def make_hero():
    W, H = 1280, 340
    particles = []
    import random
    rng = random.Random(11)
    for i in range(26):
        x = rng.randint(20, 1260); y = rng.randint(15, 325)
        r = rng.choice([1.1, 1.4, 1.8, 2.2])
        col = rng.choice(["#7cc4ff", "#8fe0c8", "#c8b4ff"])
        dur = round(rng.uniform(2.4, 5.0), 2)
        delay = round(rng.uniform(0, 4), 2)
        op = round(rng.uniform(0.25, 0.65), 2)
        particles.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" class="tw" style="animation-duration:{dur}s;animation-delay:{delay}s" opacity="{op}"/>')
    particles = "\n    ".join(particles)

    chips = [("vLLM", 66), ("Cache-DiT", 138), ("Ascend NPU", 248), ("Speculative Decoding", 374)]
    chip_svg = []
    for label, x in chips:
        w = {"vLLM": 62, "Cache-DiT": 98, "Ascend NPU": 114, "Speculative Decoding": 174}[label]
        chip_svg.append(f'<rect x="{x}" y="246" width="{w}" height="30" rx="15" fill="{CARD2}" stroke="{BORDER2}" stroke-width="1"/>')
        chip_svg.append(f'<text x="{x + w/2}" y="266" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{MUTED}">{esc(label)}</text>')
    chip_svg = "\n    ".join(chip_svg)

    term = [
        (112, '<tspan fill="#3fb950">$</tspan> <tspan fill="#e8f1ff">whoami</tspan>'),
        (137, '<tspan fill="#9fb3d9">AI Infra Engineer · Chengdu, China</tspan>'),
        (166, '<tspan fill="#3fb950">$</tspan> <tspan fill="#e8f1ff">cat focus.txt</tspan>'),
        (191, '<tspan fill="#9fb3d9">Ascend NPU · vLLM · Cache-DiT · SpecDec</tspan>'),
        (220, '<tspan fill="#3fb950">$</tspan> <tspan fill="#e8f1ff">./2026 --stats</tspan>'),
        (245, '<tspan fill="#3fb950">11,401</tspan> <tspan fill="#9fb3d9">contributions</tspan> <tspan fill="#5f7194">·</tspan> <tspan fill="#58a6ff">1,205</tspan> <tspan fill="#9fb3d9">merged PRs</tspan>'),
        (271, '<tspan fill="#f0883e">&gt; building in public</tspan>'),
    ]
    term_svg = "\n      ".join(f'<text x="792" y="{y}" font-family="{MONO}" font-size="14" xml:space="preserve">{s}</text>' for y, s in term)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="heroTitle heroDesc">
  <title id="heroTitle">ErnestW2019 — AI Infra · LLM Inference · Ascend NPU</title>
  <desc id="heroDesc">Animated banner for ErnestW2019's GitHub profile</desc>
  {COMMON_DEFS}
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#bg)"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#grid)"/>
  <g>
    <circle cx="170" cy="70" r="250" fill="url(#glowCyan)"/>
    <animateTransform attributeName="transform" type="translate" values="0 0; 46 -18; 0 0" dur="13s" repeatCount="indefinite"/>
  </g>
  <g>
    <circle cx="1080" cy="280" r="280" fill="url(#glowViolet)"/>
    <animateTransform attributeName="transform" type="translate" values="0 0; -50 16; 0 0" dur="16s" repeatCount="indefinite"/>
  </g>
  <g>
    <circle cx="660" cy="320" r="210" fill="url(#glowGreen)"/>
    <animateTransform attributeName="transform" type="translate" values="0 0; 24 -22; 0 0" dur="11s" repeatCount="indefinite"/>
  </g>
  <g>
    {particles}
  </g>

  <!-- left -->
  <g>
    <rect x="64" y="50" width="372" height="34" rx="17" fill="{CARD2}" fill-opacity="0.85" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1"/>
    <circle cx="86" cy="67" r="4.5" fill="{GREEN}" class="pulse"/>
    <text x="100" y="72" font-family="{MONO}" font-size="12.5" letter-spacing="1.2" fill="#9fd0ff">AI INFRA · LLM INFERENCE · ASCEND NPU</text>

    <text x="62" y="170" font-family="{FONT}" font-size="76" font-weight="800" letter-spacing="-1.5" fill="url(#titleGrad)">ErnestW2019</text>
    <text x="66" y="212" font-family="{FONT}" font-size="21" fill="#b9c8e6">Building faster LLM inference on Ascend NPU &amp; GPUs.</text>

    {chip_svg}

    <text x="66" y="312" font-family="{MONO}" font-size="12" fill="{FAINT}">2026 · 11,401 contributions · 4,454 commits · 1,205 merged PRs</text>
  </g>

  <!-- right terminal -->
  <g>
    <rect x="770" y="44" width="450" height="252" rx="16" fill="#0a1122" fill-opacity="0.92" stroke="{BORDER2}" stroke-width="1.5"/>
    <line x1="770" y1="82" x2="1220" y2="82" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="792" cy="63" r="5" fill="#ff5f56"/>
    <circle cx="810" cy="63" r="5" fill="#ffbd2e"/>
    <circle cx="828" cy="63" r="5" fill="#27c93f"/>
    <text x="848" y="68" font-family="{MONO}" font-size="12" fill="{FAINT}">ernest@github — zsh</text>
    <g>
      {term_svg}
      <rect x="972" y="259" width="8" height="15" rx="1.5" fill="#58a6ff" class="cursor"/>
    </g>
  </g>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>'''
    open(os.path.join(ASSETS, "hero.svg"), "w").write(svg)

# ============================================================
# 2. wrapped-2026.svg
# ============================================================
def make_wrapped():
    W, H = 1280, 300
    cards = [
        ("11,401", "Contributions", "two accounts · peak 268", GREEN),
        ("4,454", "Commits", "public commits · 2026", CYAN),
        ("1,284", "Pull Requests", "1,205 merged · 93.8%", VIOLET),
        ("116", "Issues", "opened across repos", AMBER),
        ("278", "Active Days", "108-day longest streak", PINK),
    ]
    parts = []
    for i, (val, label, sub, col) in enumerate(cards):
        x = 48 + i * 240
        parts.append(f'''<g>
      <rect x="{x}" y="110" width="224" height="164" rx="18" fill="{CARD2}" stroke="#223252" stroke-width="1.2"/>
      <rect x="{x+26}" y="110" width="56" height="4" rx="2" fill="{col}"/>
      <text x="{x+26}" y="190" font-family="{FONT}" font-size="46" font-weight="800" fill="{col}">{esc(val)}</text>
      <text x="{x+26}" y="224" font-family="{FONT}" font-size="15" font-weight="600" fill="{TEXT}">{esc(label)}</text>
      <text x="{x+26}" y="250" font-family="{MONO}" font-size="11.5" fill="{DIM}">{esc(sub)}</text>
    </g>''')
    cards_svg = "\n    ".join(parts)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="2026 Wrapped">
  {COMMON_DEFS}
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#bg)"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#grid)"/>
  <circle cx="120" cy="30" r="200" fill="url(#glowCyan)" opacity="0.7"/>
  <circle cx="1160" cy="290" r="220" fill="url(#glowViolet)" opacity="0.7"/>
  <text x="48" y="58" font-family="{MONO}" font-size="24" font-weight="700" fill="url(#titleGrad)">2026 WRAPPED</text>
  <text x="48" y="84" font-family="{FONT}" font-size="13.5" fill="{DIM}">Open source year in review · ErnestW2019 × EeroEternal</text>
  <rect x="1006" y="36" width="226" height="34" rx="17" fill="{CARD2}" stroke="{BORDER2}" stroke-width="1"/>
  <text x="1119" y="58" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{CYAN}">2026.01.01 — 2026.12.31</text>
  {cards_svg}
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>'''
    open(os.path.join(ASSETS, "wrapped-2026.svg"), "w").write(svg)

# ============================================================
# 3. heatmap-2026.svg
# ============================================================
def make_heatmap():
    W, H = 1280, 360
    # grid geometry
    cell, gap, step = 16, 4, 20
    grid_x, grid_y = 112, 142
    start = datetime.date(2025, 12, 28)  # Sunday before Jan 1 2026
    end = datetime.date(2026, 12, 31)
    weeks = 53
    # levels (combined counts up to 264)
    def color(v):
        if v <= 0: return "#141f36"
        if v <= 9: return "#0e4429"
        if v <= 34: return "#006d32"
        if v <= 89: return "#26a641"
        return "#39d353"
    cells = []
    d = start
    while d <= end:
        if d.year == 2026:
            idx = (d - start).days
            col = idx // 7
            row = idx % 7
            v = daily.get(d.isoformat(), 0)
            x = grid_x + col * step
            y = grid_y + row * step
            fill = color(v)
            stroke = f' stroke="#e8f1ff" stroke-width="1.6"' if d.isoformat() == peak_day else ""
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{fill}"{stroke}><title>{d.isoformat()} · {v} contributions</title></rect>')
        d += datetime.timedelta(days=1)
    cells_svg = "\n    ".join(cells)

    # weekday labels (Mon/Wed/Fri)
    wd = []
    for row, name in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        y = grid_y + row * step + 12
        wd.append(f'<text x="{grid_x-12}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{FAINT}">{name}</text>')
    wd_svg = "\n    ".join(wd)

    # month labels
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ml = []
    last_col = -2
    for m in range(1, 13):
        first = datetime.date(2026, m, 1)
        col = (first - start).days // 7
        if col == last_col:
            continue
        last_col = col
        x = grid_x + col * step
        ml.append(f'<text x="{x}" y="{grid_y-16}" font-family="{MONO}" font-size="11" fill="{DIM}">{months[m-1]}</text>')
    ml_svg = "\n    ".join(ml)

    # legend
    leg_colors = ["#141f36", "#0e4429", "#006d32", "#26a641", "#39d353"]
    legend = []
    lx = 1020
    legend.append(f'<text x="{lx-10}" y="324" text-anchor="end" font-family="{MONO}" font-size="11" fill="{FAINT}">Less</text>')
    for i, col in enumerate(leg_colors):
        legend.append(f'<rect x="{lx + i*16}" y="313" width="12" height="12" rx="3" fill="{col}"/>')
    legend.append(f'<text x="{lx + 5*16 + 2}" y="324" font-family="{MONO}" font-size="11" fill="{FAINT}">More</text>')
    legend_svg = "\n    ".join(legend)

    chips = [
        (f"{total_contrib:,}", "CONTRIBUTIONS", GREEN),
        (f"{len(active)}", "ACTIVE DAYS", CYAN),
        (f"{peak_val}", "PEAK · SEP 24", AMBER),
        (f"{best}", "DAY STREAK", VIOLET),
    ]
    chip_svg = []
    for i, (val, lab, col) in enumerate(chips):
        x = 664 + i * 142
        chip_svg.append(f'''<g>
      <rect x="{x}" y="30" width="134" height="62" rx="14" fill="{CARD2}" stroke="#223252" stroke-width="1"/>
      <text x="{x+67}" y="60" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="{col}">{esc(val)}</text>
      <text x="{x+67}" y="80" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="0.6" fill="{DIM}">{esc(lab)}</text>
    </g>''')
    chip_svg = "\n    ".join(chip_svg)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="2026 Contribution Heatmap">
  {COMMON_DEFS}
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="{CARD}"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#grid)"/>
  <circle cx="140" cy="60" r="200" fill="url(#glowGreen)" opacity="0.55"/>
  <text x="56" y="58" font-family="{MONO}" font-size="23" font-weight="700" fill="url(#titleGrad)">2026 CONTRIBUTION HEATMAP</text>
  <text x="56" y="84" font-family="{FONT}" font-size="13.5" fill="{DIM}">Combined daily contributions · ErnestW2019 × EeroEternal</text>
  {chip_svg}
  {ml_svg}
  {wd_svg}
  {cells_svg}
  <text x="56" y="336" font-family="{MONO}" font-size="11" fill="{FAINT}">Data: GitHub public contribution calendar · 2026.01.01 — 2026.12.31</text>
  {legend_svg}
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>'''
    open(os.path.join(ASSETS, "heatmap-2026.svg"), "w").write(svg)

# ============================================================
# 4. footprint.svg
# ============================================================
UPSTREAM = [
    ("lobehub/awesome-rsi", 15, 13),
    ("caomaolufei/AIInfraGuide", 11, 6),
    ("lightseekorg/tokenspeed", 10, 1),
    ("vllm-project/vllm-ascend", 5, 0),
    ("bojieli/ai-infra-book", 4, 2),
    ("vipshop/cache-dit", 3, 3),
    ("vllm-project/vllm-omni", 3, 0),
]

def make_footprint():
    W, H = 1280, 360
    # left panel
    rows = []
    max_pr = 15
    bx0, bx1 = 330, 566
    for i, (repo, prs, merged) in enumerate(UPSTREAM):
        cy = 176 + i * 22
        ty = cy + 4.5
        total_w = (bx1 - bx0) * prs / max_pr
        merged_w = (bx1 - bx0) * merged / max_pr
        rows.append(f'<text x="72" y="{ty}" font-family="{MONO}" font-size="12.5" fill="#d7e2f5">{esc(repo)}</text>')
        rows.append(f'<rect x="{bx0}" y="{cy-4.5}" width="{bx1-bx0}" height="9" rx="4.5" fill="#ffffff" fill-opacity="0.06"/>')
        rows.append(f'<rect x="{bx0}" y="{cy-4.5}" width="{total_w:.1f}" height="9" rx="4.5" fill="{CYAN}" fill-opacity="0.75"/>')
        if merged > 0:
            rows.append(f'<rect x="{bx0}" y="{cy-4.5}" width="{merged_w:.1f}" height="9" rx="4.5" fill="{GREEN}"/>')
        rows.append(f'<text x="612" y="{ty}" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="700" fill="{TEXT}">{prs}</text>')
        mcol = GREEN if merged else FAINT
        rows.append(f'<text x="724" y="{ty}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{mcol}">{merged} merged</text>')
    rows_svg = "\n    ".join(rows)

    # right panel stats
    stats = [
        ("10,700", "CONTRIBUTIONS", GREEN, 796, 204),
        ("1,172", "MERGED PRs", CYAN, 1016, 204),
        ("75", "PUBLIC REPOS", VIOLET, 796, 272),
        ("143", "STARS", AMBER, 1016, 272),
    ]
    st = []
    for val, lab, col, x, y in stats:
        st.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="32" font-weight="800" fill="{col}">{esc(val)}</text>')
        st.append(f'<text x="{x}" y="{y+18}" font-family="{MONO}" font-size="10.5" letter-spacing="0.6" fill="{DIM}">{esc(lab)}</text>')
    st_svg = "\n    ".join(st)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Open Source Footprint">
  {COMMON_DEFS}
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#bg)"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#grid)"/>
  <circle cx="120" cy="40" r="220" fill="url(#glowCyan)" opacity="0.55"/>
  <circle cx="1180" cy="320" r="240" fill="url(#glowViolet)" opacity="0.55"/>
  <text x="48" y="56" font-family="{MONO}" font-size="23" font-weight="700" fill="url(#titleGrad)">OPEN SOURCE FOOTPRINT</text>
  <text x="48" y="82" font-family="{FONT}" font-size="13.5" fill="{DIM}">Upstream contributions &amp; the EeroEternal ecosystem · 2026</text>

  <!-- left panel -->
  <rect x="48" y="108" width="700" height="226" rx="18" fill="{CARD2}" stroke="#223252" stroke-width="1.2"/>
  <text x="72" y="138" font-family="{MONO}" font-size="12" letter-spacing="0.8" fill="{CYAN}">UPSTREAM · PRs BY REPOSITORY</text>
  <text x="724" y="138" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{DIM}">68 PRs · 33 merged · 15 repos</text>
  {rows_svg}

  <!-- right panel -->
  <rect x="772" y="108" width="460" height="226" rx="18" fill="{CARD2}" stroke="#223252" stroke-width="1.2"/>
  <text x="796" y="138" font-family="{MONO}" font-size="12" letter-spacing="0.8" fill="{VIOLET}">ECOSYSTEM · EeroEternal</text>
  <text x="1208" y="138" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{DIM}">second account</text>
  {st_svg}
  <line x1="796" y1="296" x2="1208" y2="296" stroke="{BORDER2}" stroke-width="1"/>
  <text x="796" y="318" font-family="{MONO}" font-size="10.5" fill="{DIM}">XEngine · Evolith · Realizer · EvoKernels · Nebula · xlb 132 stars</text>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>'''
    open(os.path.join(ASSETS, "footprint.svg"), "w").write(svg)

# ============================================================
# 5. footer.svg
# ============================================================
def make_footer():
    W, H = 1280, 96
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Measure first, optimize what matters, ship in the open.">
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#3fb950" stop-opacity="0"/>
      <stop offset="0.25" stop-color="#3fb950"/>
      <stop offset="0.55" stop-color="#58a6ff"/>
      <stop offset="0.8" stop-color="#a371f7"/>
      <stop offset="1" stop-color="#a371f7" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b16"/>
      <stop offset="1" stop-color="#0c1630"/>
    </linearGradient>
    <style>
      @keyframes pulse2 {{ 0%,100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
      .p2 {{ animation: pulse2 3s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="url(#bg)"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="22" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="240" y="26" width="800" height="2" rx="1" fill="url(#line)" class="p2"/>
  <text x="640" y="60" text-anchor="middle" font-family="{MONO}" font-size="16" fill="{MUTED}" letter-spacing="1.2">MEASURE FIRST · OPTIMIZE WHAT MATTERS · SHIP IN THE OPEN</text>
  <text x="640" y="82" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{FAINT}" letter-spacing="1">ErnestW2019 · AI Infra · Chengdu</text>
</svg>'''
    open(os.path.join(ASSETS, "footer.svg"), "w").write(svg)

make_hero()
make_wrapped()
make_heatmap()
make_footprint()
make_footer()
print("assets written to", ASSETS)
