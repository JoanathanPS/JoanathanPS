"""Draws the README cards. Standard library only.

    python studio/build.py            # uses GITHUB_TOKEN when it is set

Each card is a self-contained SVG in cards/. Language, stars and last push come
from the GitHub API, so the daily workflow keeps them current.
"""
import base64, json, math, os, pathlib, random, urllib.request
from datetime import datetime
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "studio/src", ROOT / "cards"
USER = "JoanathanPS"


def b64(name):
    return base64.b64encode((SRC / name).read_bytes()).decode()


FONTS = "".join(
    f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}"
    for fam, f in (("InstSerif", "serif.woff2"), ("InstSans", "sans.woff2"))
)
BASE = FONTS + (
    ".s{font-family:InstSerif,Georgia,serif}.t{font-family:InstSans,Helvetica,Arial,sans-serif;font-weight:500}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
)


def repo(name):
    req = urllib.request.Request(f"https://api.github.com/repos/{USER}/{name}")
    req.add_header("User-Agent", "readme-cards")
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def svg(w, h, label, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, quote=True)}">'
        f"<style>{BASE}{css}</style>"
        f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath><g clip-path="url(#frame)">{body}</g></svg>'
    )


# ---------------------------------------------------------------- scenes, 420x300

def lorebook():
    css = """
.hl{transform-origin:62px 0;animation:hl 7s ease-in-out infinite}
@keyframes hl{0%,8%{transform:scaleX(0)}24%,92%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.th{stroke-dasharray:190;animation:th 7s ease-in-out infinite}
@keyframes th{0%,24%{stroke-dashoffset:190}42%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:190}}
.an{animation:an 7s ease-in-out infinite}
@keyframes an{0%,38%{opacity:0;transform:translateY(10px)}48%,92%{opacity:1;transform:none}100%{opacity:0;transform:none}}
"""
    w = [150, 132, 146, 120, 150, 138, 96]
    lines = "".join(f'<rect x="62" y="{96+i*22}" width="{x}" height="5" rx="2.5" fill="#26323d" opacity=".28"/>' for i, x in enumerate(w))
    return css, f"""
<rect x="50" y="46" width="182" height="222" rx="4" fill="#d9ceb8" transform="rotate(-4 140 157)"/>
<rect x="42" y="40" width="190" height="226" rx="4" fill="#fffdf8"/>
<text class="s" x="62" y="76" font-size="21" fill="#26323d">Chapter 4</text>
<rect class="hl" x="58" y="153" width="156" height="17" rx="3" fill="#f0c36a"/>{lines}
<text class="t" x="212" y="256" font-size="11" fill="#6d6a62" text-anchor="end">42</text>
<path class="th" d="M216 162C262 162 238 96 286 96" fill="none" stroke="#8a2f36" stroke-width="2"/>
<g class="an"><rect x="256" y="66" width="140" height="112" rx="14" fill="#8a2f36"/>
<text class="s" x="272" y="96" font-size="21" fill="#fff">Found it.</text>
<rect x="272" y="110" width="106" height="5" rx="2.5" fill="#fff" opacity=".5"/><rect x="272" y="123" width="82" height="5" rx="2.5" fill="#fff" opacity=".5"/>
<rect x="272" y="143" width="62" height="22" rx="11" fill="#f0c36a"/><text class="t" x="303" y="158" font-size="12" fill="#26323d" text-anchor="middle">page 42</text></g>"""


def clindex():
    css = """
.pa{animation:pa 6s ease-in-out infinite}.pb{animation:pb 6s ease-in-out infinite}
@keyframes pa{0%,10%{transform:translateX(-34px)}40%,90%{transform:none}100%{transform:translateX(-34px)}}
@keyframes pb{0%,10%{transform:translateX(34px)}40%,90%{transform:none}100%{transform:translateX(34px)}}
.wa{animation:wa 6s steps(1) infinite}@keyframes wa{0%{opacity:0}42%{opacity:1}92%{opacity:0}}
.ck{opacity:0;animation:ck 6s steps(1) infinite}@keyframes ck{0%{opacity:1}42%{opacity:0}92%{opacity:1}}
.ld{animation:ld 1.5s steps(2) infinite}@keyframes ld{50%{opacity:.35}}
"""
    pill = lambda x, a, b: f'<g transform="translate({x} 108) rotate(-32)"><rect x="-29" y="-13" width="58" height="26" rx="13" fill="{b}" stroke="#16324a" stroke-width="3"/><path d="M0-13h-16a13 13 0 0 0 0 26h16z" fill="{a}" stroke="#16324a" stroke-width="3"/></g>'
    return css, f"""
<rect x="52" y="30" width="316" height="246" rx="26" fill="#8f1420"/><rect x="52" y="22" width="316" height="246" rx="26" fill="#dd2a35"/>
<circle cx="86" cy="50" r="15" fill="#fff"/><circle class="ld" cx="86" cy="50" r="11" fill="#38b6ff"/>
<circle cx="116" cy="44" r="5" fill="#ffd23c"/><circle cx="132" cy="44" r="5" fill="#59d86c"/>
<rect x="80" y="74" width="260" height="140" rx="10" fill="#16324a"/><rect x="88" y="82" width="244" height="124" rx="5" fill="#d5ebc8"/>
<g class="pa">{pill(183,"#ffd23c","#fff")}</g><g class="pb">{pill(237,"#38b6ff","#fff")}</g>
<g class="ck"><text class="t" x="210" y="181" font-size="16" fill="#16324a" text-anchor="middle">Checking the pair</text></g>
<g class="wa"><rect x="100" y="156" width="220" height="38" rx="6" fill="#ffd23c"/><text class="t" x="210" y="181" font-size="16" fill="#16324a" text-anchor="middle">Caution: they interact</text></g>
<path d="M98 226h12v10h10v12h-10v10h-12v-10h-10v-12h10z" fill="#16324a"/><circle cx="318" cy="240" r="13" fill="#16324a"/><circle cx="284" cy="246" r="10" fill="#8f1420"/>"""


def alienbuster():
    rnd = random.Random(7)
    cells, s, cx, cy = [], 26, 6, 4
    for y in range(9):
        for x in range(12):
            d = math.hypot(x - cx, y - cy) + rnd.random() * 0.9
            px, py = 54 + x * s, 33 + y * s
            cells.append(f'<rect x="{px}" y="{py}" width="24" height="24" fill="{rnd.choice(["#1f7a3d","#2a9449","#176332","#35a957"])}"/>')
            if d < 3.4:
                cells.append(f'<rect class="v" style="animation-delay:{d*0.55:.2f}s" x="{px}" y="{py}" width="24" height="24" fill="{"#111" if d<1.6 else "#ff8a1f"}"/>')
    css = """
.v{animation:v 8s ease-out infinite both}@keyframes v{0%{opacity:0}5%,72%{opacity:1}80%,100%{opacity:0}}
.sc{animation:sc 8s linear infinite}@keyframes sc{0%{transform:translateX(-160px)}100%{transform:translateX(200px)}}
.lk{animation:lk 8s ease-out infinite}@keyframes lk{0%,28%{opacity:0;transform:scale(1.5)}36%,74%{opacity:1;transform:none}82%,100%{opacity:0;transform:none}}
.lk{transform-origin:223px 149px}
"""
    return css, f"""
<rect x="44" y="22" width="334" height="256" fill="#111" transform="rotate(-2 210 150)"/><rect x="46" y="25" width="328" height="250" fill="#fff"/>
<clipPath id="g"><rect x="54" y="33" width="310" height="232"/></clipPath><g clip-path="url(#g)">{"".join(cells)}
<g class="sc"><rect x="170" y="33" width="44" height="232" fill="#fff" opacity=".22"/><rect x="212" y="33" width="3" height="232" fill="#fff"/></g></g>
<g class="lk"><path d="M130 82V62h20M296 62h20v20M316 216v20h-20M150 236h-20v-20" fill="none" stroke="#fff" stroke-width="5"/>
<rect x="222" y="224" width="136" height="32" fill="#111"/><text class="t" x="290" y="245" font-size="14" fill="#fff" text-anchor="middle">Anomaly found</text></g>"""


def battleroyale():
    rnd = random.Random(3)
    bots, css = [], """
.z{transform-origin:226px 150px;animation:z 10s ease-in-out infinite}@keyframes z{0%,8%{transform:scale(1.75)}45%,55%{transform:scale(1.1)}88%,96%{transform:scale(.62)}100%{transform:scale(1.75)}}
.p{animation:p 5s ease-in-out infinite alternate}@keyframes p{to{transform:translate(26px,-14px)}}
.sh{stroke-dasharray:14 200;animation:sh 1.6s linear infinite}@keyframes sh{from{stroke-dashoffset:14}to{stroke-dashoffset:-110}}
"""
    for i in range(15):
        a, r = i * 2.4, 26 + i * 6.4
        x, y = 210 + math.cos(a) * r * 1.25, 150 + math.sin(a) * r * 0.85
        out = r > 62
        dx, dy = (226 - x) * 0.45, (150 - y) * 0.45
        css += f"@keyframes b{i}{{0%,10%{{transform:none;opacity:1}}" + (f"{40+i*2}%{{transform:translate({dx:.0f}px,{dy:.0f}px);opacity:1}}{43+i*2}%,97%{{transform:translate({dx:.0f}px,{dy:.0f}px);opacity:0}}" if out else f"60%{{transform:translate({rnd.randint(-14,14)}px,{rnd.randint(-12,12)}px)}}") + "100%{transform:none;opacity:1}}"
        bots.append(f'<g style="animation:b{i} 10s ease-in-out infinite"><circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#d8392f" stroke="#3b1512" stroke-width="2"/></g>')
    return css, f"""
<path d="M62 92C86 34 168 46 214 30s138 6 158 62-4 86-18 122-88 60-146 50S74 268 50 210s-2-86 12-118z" fill="#e9d79a"/>
<path d="M74 98C96 48 170 58 216 42s122 8 142 56-4 76-18 110-80 52-132 42-116 4-138-46-6-76 4-106z" fill="#5f9d3b"/>
<path d="M66 176C140 150 190 190 226 150S300 96 362 118M226 150C222 200 250 226 244 254" fill="none" stroke="#cdbb79" stroke-width="7"/>
<g fill="#3f7527"><circle cx="118" cy="104" r="13"/><circle cx="136" cy="112" r="10"/><circle cx="312" cy="190" r="14"/><circle cx="296" cy="202" r="10"/><circle cx="152" cy="222" r="11"/><circle cx="286" cy="76" r="10"/></g>
<rect x="196" y="98" width="34" height="24" fill="#8c4f36"/><rect x="262" y="140" width="28" height="22" fill="#a7a69a"/>
<path class="z" fill-rule="evenodd" d="M-2000-2000H2500V2300H-2000zM226 72a78 78 0 1 0 .1 0z" fill="#3a49c9" opacity=".42"/><circle class="z" cx="226" cy="150" r="78" fill="none" stroke="#fff" stroke-width="3"/>
{"".join(bots)}
<g class="p"><path class="sh" d="M232 156L300 214" stroke="#ffe066" stroke-width="3" fill="none"/><circle cx="226" cy="151" r="8" fill="#fff" stroke="#16324a" stroke-width="3"/></g>"""


def farmzy():
    css = """
.o{offset-rotate:0deg;animation:o 6s ease-in infinite both}@keyframes o{0%,10%{offset-distance:0%;opacity:1}48%{offset-distance:100%;opacity:1}50%,96%{offset-distance:100%;opacity:0}100%{offset-distance:0%;opacity:0}}
.bk{transform-origin:318px 150px;animation:bk 6s ease-out infinite}@keyframes bk{0%,46%{transform:scale(.9)}54%{transform:scale(1.08)}60%,94%{transform:none}100%{transform:scale(.9)}}
.t0{opacity:0;animation:t0 6s steps(1) infinite}@keyframes t0{0%{opacity:1}50%{opacity:0}96%{opacity:1}}
.t1{animation:t1 6s steps(1) infinite}@keyframes t1{0%{opacity:0}50%{opacity:1}96%{opacity:0}}
"""
    rows = [("Hostel", "12 kg", 62, 0), ("Hotel", "8 kg", 150, 0.25), ("Shop", "5 kg", 238, 0.5)]
    b = ""
    for n, kg, y, dl in rows:
        path = f"M92 {y}C190 {y} 196 150 268 150"
        b += f'<path d="{path}" fill="none" stroke="#c9a66b" stroke-width="12" opacity=".45" stroke-linecap="round"/><path d="{path}" fill="none" stroke="#f4ecd0" stroke-width="1.5" stroke-dasharray="7 8" opacity=".7"/>'
    for n, kg, y, dl in rows:
        path = f"M92 {y}C190 {y} 196 150 268 150"
        b += f"<g class=\"o\" style=\"offset-path:path('{path}');animation-delay:{dl}s\"><circle r=\"11\" fill=\"#ffb62e\"/><path d=\"M0-10q3-9 10-8q-1 8-10 8\" fill=\"#8fd14f\"/></g>"
        b += f'<rect x="24" y="{y-26}" width="88" height="52" rx="12" fill="#f4ecd0"/><text class="s" x="68" y="{y-1}" font-size="20" fill="#143d22" text-anchor="middle">{n}</text><text class="t" x="68" y="{y+16}" font-size="12" fill="#4b6b45" text-anchor="middle">{kg}</text>'
    return css, b + """
<g class="bk"><path d="M262 116L318 76L374 116V206H262z" fill="#b8402a"/><path d="M252 122L318 74L384 122" fill="none" stroke="#f4ecd0" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><rect x="276" y="132" width="84" height="74" rx="4" fill="#f4ecd0"/></g>
<g class="t0"><text class="s" x="318" y="165" font-size="22" fill="#143d22" text-anchor="middle">3 small</text><text class="t" x="318" y="186" font-size="13" fill="#4b6b45" text-anchor="middle">orders</text></g>
<g class="t1"><text class="s" x="318" y="169" font-size="32" fill="#143d22" text-anchor="middle">25 kg</text><text class="t" x="318" y="190" font-size="13" fill="#4b6b45" text-anchor="middle">one order</text></g>"""


def fundmeup():
    css = """
.c{animation:c 8s ease-in-out infinite}@keyframes c{0%,8%{transform:translateX(-280px)}26%,34%{transform:translateX(-187px)}52%,60%{transform:translateX(-93px)}78%,95%{transform:none}100%{transform:translateX(-280px)}}
.cap{transform-origin:350px 90px;animation:cap 8s ease-in-out infinite}@keyframes cap{0%,76%{transform:none}84%{transform:translateY(-30px) rotate(-14deg)}92%,100%{transform:none}}
""" + "".join(f".k{i}{{animation:k{i} 8s steps(1) infinite}}@keyframes k{i}{{0%{{opacity:0}}{p}%{{opacity:1}}97%{{opacity:0}}}}" for i, p in enumerate((26, 52, 78)))
    b = '<path d="M70 176H350" stroke="#111" stroke-width="3" opacity=".2"/><rect x="38" y="142" width="64" height="68" rx="10" fill="#111"/><circle cx="70" cy="170" r="8" fill="#d9a441"/><path d="M67 172h6l3 18h-12z" fill="#d9a441"/><text class="t" x="70" y="236" font-size="13" fill="#4a4335" text-anchor="middle">Escrow</text>'
    for i, (x, l) in enumerate(((163, "Fee paid"), (257, "Term passed"), (350, "Released"))):
        b += f'<circle cx="{x}" cy="176" r="21" fill="#fff" stroke="#111" stroke-width="3"/><g class="k{i}"><circle cx="{x}" cy="176" r="21" fill="#1f7a4d" stroke="#111" stroke-width="3"/></g><text class="t" x="{x}" y="236" font-size="13" fill="#4a4335" text-anchor="middle">{l}</text>'
    b += '<g class="c"><circle cx="350" cy="176" r="15" fill="#d9a441" stroke="#7d5a14" stroke-width="2.5"/><path d="M343 176l5 5l9-10" fill="none" stroke="#fff" stroke-width="3"/></g>'
    b += '<g class="cap"><path d="M328 96v22q22 13 44 0V96z" fill="#2a2a2a"/><path d="M350 64L404 88L350 112L296 88z" fill="#111"/><path d="M350 88L392 96V122" fill="none" stroke="#d9a441" stroke-width="3"/><circle cx="392" cy="125" r="5" fill="#d9a441"/></g>'
    return css, b


# ---------------------------------------------------------------- cards

# repo, title, lines, tech, call to action, bg, text, muted, button, button text, scene
CARDS = [
    ("LoreBook", "LoreBook", ["Upload a chapter, a lecture or a photo", "of your notes. Ask it anything. Every", "answer cites the page it came from."], "RAG, Gemini, Supabase", "Visit website", "#efe6d3", "#26323d", "#6a6353", "#8a2f36", "#fff", lorebook),
    ("Clindex", "ClinDex", ["Checks a prescription against the patient,", "asks for what's missing, and flags drugs", "that shouldn't be taken together."], "Next.js, Python, RxNorm", "Visit website", "#1d5c9e", "#fff", "#cfe3f7", "#ffd23c", "#16324a", clindex),
    ("alienbuster", "AlienBuster", ["Spots invasive species early by matching", "people's photos with Sentinel-2 satellite", "data. First built in 24 hours."], "Python, NDVI, computer vision", "Visit website", "#ff5fb4", "#111", "#4a0f30", "#111", "#fff", alienbuster),
    ("BattleRoyale", "Battle Royale", ["Dozens of bots, one island, a safe zone", "that keeps shrinking. A Java game I", "extended, playable in your browser."], "Java, LibGDX, game AI", "Play it", "#0c7f86", "#fff", "#c4eeee", "#ffe066", "#123", battleroyale),
    ("Farmzy", "Farmzy", ["Small orders from hostels, hotels and", "shops join into one bulk order, so the", "buyers come to the farm."], "Next.js, Postgres", "Visit website", "#143d22", "#f4ecd0", "#a9c79b", "#ffb62e", "#143d22", farmzy),
    ("FundMeUp", "FundMeUp", ["Scholarships held in on-chain escrow and", "released one milestone at a time, as the", "student gets there."], "Solidity, TypeScript, Base Sepolia", "Visit website", "#f6efdf", "#111", "#665c48", "#d9a441", "#111", fundmeup),
]


def card(i, spec):
    name, title, lines, tech, cta, bg, fg, mute, btn, btnfg, scene = spec
    r = repo(name)
    css, art = scene()
    left = i % 2 == 0  # text side alternates down the page
    x, sx = (44, 430) if left else (468, 10)
    pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
    facts = [r["language"] or "", f"updated {pushed.day} {pushed:%b %Y}"]
    if r["stargazers_count"]:
        n = r["stargazers_count"]
        facts.append(f"{n} star{'s' * (n != 1)}")
    if r["forks_count"]:
        n = r["forks_count"]
        facts.append(f"{n} fork{'s' * (n != 1)}")
    bw = 24 + len(cta) * 8 + 30
    body = f'<rect width="860" height="300" fill="{bg}"/><g transform="translate({sx} 0)">{art}</g>'
    body += f'<text class="s" x="{x}" y="84" font-size="58" fill="{fg}">{title}</text>'
    body += "".join(f'<text class="t" x="{x}" y="{120+k*24}" font-size="17" fill="{fg}">{escape(l)}</text>' for k, l in enumerate(lines))
    body += f'<text class="t" x="{x}" y="200" font-size="13.5" fill="{mute}">{escape(tech)}</text>'
    body += f'<rect x="{x}" y="217" width="{bw}" height="36" rx="18" fill="{btn}"/><text class="t" x="{x+18}" y="240" font-size="15" fill="{btnfg}">{cta}</text><path d="M{x+bw-27} 240l9-9m-7 0h7v7" fill="none" stroke="{btnfg}" stroke-width="2"/>'
    body += f'<text class="t" x="{x}" y="278" font-size="13" fill="{mute}">{escape(" · ".join(f for f in facts if f))}</text>'
    (OUT / f"{name.lower()}.svg").write_text(svg(860, 300, f"{title}. {' '.join(lines)}", css, body))


# ---------------------------------------------------------------- hero

def hero():
    says = [("Building one side quest at a time.", W[0]), ("Interning at Zoho, on Site24x7.", W[1]), ("Studying CS (AI) at SIMATS, Chennai.", W[2])]
    css = """
.g1{animation:g 14s ease-in-out infinite alternate}.g2{animation:g 18s ease-in-out infinite alternate-reverse}
@keyframes g{from{transform:translate(-30px,-10px)}to{transform:translate(50px,30px)}}
.cu{animation:cu 1s steps(1) infinite}@keyframes cu{50%{opacity:0}}
"""
    typed = ""
    for i, (s, w) in enumerate(says):
        a = i * 100 / 3
        n = len(s)
        kf = lambda prop: f"0%,{a:.2f}%{{{prop(0)};animation-timing-function:steps({n})}}{a+10:.2f}%,{a+28:.2f}%{{{prop(1)};animation-timing-function:steps({n})}}{a+32.5:.2f}%,100%{{{prop(0)}}}"
        css += f"@keyframes w{i}{{{kf(lambda v: f'transform:scaleX({v})')}}}@keyframes m{i}{{{kf(lambda v, w=w: f'transform:translateX({v*w}px)')}}}"
        css += f"@keyframes o{i}{{0%{{opacity:0}}{a:.2f}%{{opacity:1}}{min(a+33.33,100):.2f}%{{opacity:0}}}}"
        rest = "" if i == 0 else ' opacity="0"'
        typed += f'<g{rest} style="animation:o{i} 15s steps(1) infinite"><clipPath id="c{i}"><rect x="372" y="244" width="{w+2}" height="50" style="transform-origin:372px 0;animation:w{i} 15s infinite"/></clipPath><text class="s" x="372" y="276" font-size="28" fill="#d8d3cb" clip-path="url(#c{i})">{escape(s)}</text><g style="animation:m{i} 15s infinite"><rect class="cu" x="376" y="252" width="2" height="30" fill="#e8662f"/></g></g>'
    body = f"""<defs><radialGradient id="a"><stop stop-color="#d95927" stop-opacity=".6"/><stop offset="1" stop-color="#d95927" stop-opacity="0"/></radialGradient>
<radialGradient id="b"><stop stop-color="#aa131f" stop-opacity=".55"/><stop offset="1" stop-color="#aa131f" stop-opacity="0"/></radialGradient>
<linearGradient id="f" x2="0" y2="1"><stop offset=".78" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect x="0" y="0" width="360" height="400" fill="url(#f)"/></mask></defs>
<rect width="860" height="400" fill="#0b0b0b"/><circle class="g1" cx="130" cy="90" r="270" fill="url(#a)"/><circle class="g2" cx="800" cy="210" r="250" fill="url(#b)"/>
<g mask="url(#m)"><image x="20" y="50" width="330" height="350" preserveAspectRatio="xMidYMax meet" href="data:image/webp;base64,{b64('portrait.webp')}"/></g>
<text class="s" x="374" y="132" font-size="82" fill="#fff">Joanathan</text><text class="s" x="370" y="212" font-size="82" fill="#fff">Packia Singh</text>
{typed}
<text class="t" x="372" y="326" font-size="16" fill="#a9a29a">Full-stack developer and AI engineer</text>
<text class="t" x="372" y="350" font-size="16" fill="#e98a5f">joanathan.in</text>"""
    (OUT / "hero.svg").write_text(svg(860, 400, "Joanathan Packia Singh, full-stack developer and AI engineer. joanathan.in", css, body))


W = [313, 291, 359]  # drawn widths of the three hero lines at 28px

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    for i, spec in enumerate(CARDS):
        card(i, spec)
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
