"""Generate the animated SVG assets in assets/ for the profile README.

Run from the repo root: python .github/scripts/build_assets.py
"""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"  # run from the repo root
os.makedirs(OUT, exist_ok=True)

INK, BG, BLUE, PINK, LIME, WHITE = "#141414", "#EEF0FF", "#4B4BF5", "#E5489A", "#B6E36B", "#FFFFFF"
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"

BASE_CSS = f"""
    .f {{ font-family: {SANS}; }}
    .m {{ font-family: {MONO}; font-variant-ligatures: none; }}
    .up {{ animation: up .8s cubic-bezier(.22,1,.36,1) backwards; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(16px); }} to {{ opacity: 1; transform: none; }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 1.8s ease-out infinite; }}
    @keyframes ping {{ from {{ transform: scale(.6); opacity: .8; }} to {{ transform: scale(2.6); opacity: 0; }} }}
    .spin {{ transform-box: fill-box; transform-origin: center; animation: spin 14s linear infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .flow {{ animation: flow 1.2s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -24; }} }}
"""
REDUCED = "    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }\n"


def svg(name, w, h, label, css, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img" aria-label="{label}">\n<title>{label}</title>\n<style>{BASE_CSS}{css}\n{REDUCED}</style>\n{body}\n</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(doc)


def card(x, y, w, h, fill=WHITE, shadow=INK, off=8, rx=20, sw=3, extra=""):
    """A flat card with a hard offset shadow."""
    return (f'<rect x="{x+off}" y="{y+off}" width="{w}" height="{h}" rx="{rx}" fill="{shadow}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>')


def pill(x, y, text, fill, color=INK, size=14, pad=14, h=30, mono=True, cls="", off=3):
    cw = (0.6 if mono else 0.56) * size
    w = round(len(text) * cw + pad * 2)
    fam = "m" if mono else "f"
    s = f'<g class="{cls}">' if cls else "<g>"
    if off:
        s += f'<rect x="{x+off}" y="{y+off}" width="{w}" height="{h}" rx="{h/2}" fill="{INK}"/>'
    s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
          f'<text x="{x+w/2}" y="{y+h/2+size*0.36}" text-anchor="middle" class="{fam}" font-size="{size}" font-weight="700" fill="{color}">{text}</text></g>')
    return s, w


def dots(w, h, rx=28):
    return (f'<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.3" fill="{INK}" fill-opacity=".13"/></pattern></defs>'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{rx}" fill="{BG}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{rx}" fill="url(#dots)"/>')


def star(cx, cy, r, fill, cls="spin"):
    import math
    pts = []
    for i in range(16):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.pi * i / 8
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon class="{cls}" points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1200, 470
    lines = ["building agents that think...", "engineering systems that scale...",
             "turning data into intelligence...", "agentic AI | RAG | MLOps | LangChain"]
    css = """
    .w1 { animation-delay: .15s; } .w2 { animation-delay: .35s; } .w3 { animation-delay: .6s; } .w4 { animation-delay: .8s; }
    .squig { stroke-dasharray: 520; animation: squig 1.4s cubic-bezier(.65,0,.35,1) .7s backwards; }
    @keyframes squig { from { stroke-dashoffset: 520; } to { stroke-dashoffset: 0; } }
    .bar { transform-box: fill-box; transform-origin: 50% 100%; animation: breathe 2.8s ease-in-out infinite; }
    .b2 { animation-delay: .25s; } .b3 { animation-delay: .5s; } .b4 { animation-delay: .75s; } .b5 { animation-delay: 1s; }
    @keyframes breathe { 0%,100% { transform: scaleY(1); } 45% { transform: scaleY(.45); } 70% { transform: scaleY(1.1); } }
    .runner { animation: loop 6s cubic-bezier(.65,0,.35,1) infinite; }
    @keyframes loop { 0%,4% { transform: translate(0,0); } 25%,29% { transform: translate(242px,0); }
      50%,54% { transform: translate(242px,140px); } 75%,79% { transform: translate(0,140px); } 100% { transform: translate(0,0); } }
    .node { transform-box: fill-box; transform-origin: center; animation: hit 6s ease-out infinite; }
    .n2 { animation-delay: 1.5s; } .n3 { animation-delay: 3s; } .n4 { animation-delay: 4.5s; }
    @keyframes hit { 0% { transform: scale(1.12); } 12%,100% { transform: scale(1); } }
    .tok { animation: drift 8s ease-in-out infinite alternate; }
    .t2 { animation-duration: 10s; animation-delay: -4s; } .t3 { animation-duration: 9s; animation-delay: -2s; }
    @keyframes drift { to { transform: translate(16px,-10px); } }
    .tilt { transform-box: fill-box; transform-origin: center; animation: wob 4s ease-in-out infinite; transform: rotate(-3deg); }
    @keyframes wob { 0%,100% { transform: rotate(-3deg); } 50% { transform: rotate(-1deg) translateY(-4px); } }
"""
    # typing lines: each line owns a 3s slot of a 12s loop
    for k, ln in enumerate(lines):
        a, b = k * 25, k * 25 + 24.9
        wpx = len(ln) * 12 + 6
        t_end = a + 11
        if a:
            css += f"    .s{k} {{ opacity: 0; animation: s{k} 12s linear infinite; }}\n"
            css += f"    @keyframes s{k} {{ 0%, {a - 0.01}% {{ opacity: 0; }} {a}%, {b}% {{ opacity: 1; }} {b + 0.01}%, 100% {{ opacity: 0; }} }}\n"
        else:
            css += f"    .s{k} {{ animation: s{k} 12s linear infinite; }}\n"
            css += f"    @keyframes s{k} {{ 0%, {b}% {{ opacity: 1; }} {b + 0.01}%, 100% {{ opacity: 0; }} }}\n"
        css += f"    .c{k} {{ transform: translateX({wpx}px); animation: c{k} 12s infinite; }}\n"
        css += (f"    @keyframes c{k} {{ 0%{', ' + str(a) + '%' if a else ''} {{ transform: translateX(0); animation-timing-function: steps({len(ln)}, end); }} "
                f"{t_end}%, 100% {{ transform: translateX({wpx}px); }} }}\n")

    b = [dots(W, H)]
    # faint floating code tokens
    b.append(f'<g class="m" font-size="13" fill="{INK}" fill-opacity=".28">'
             f'<text class="tok" x="420" y="58">kafka.consume()</text>'
             f'<text class="tok t2" x="66" y="448">rag.retrieve(k=5)</text>'
             f'<text class="tok t3" x="430" y="448">SELECT * FROM insights</text></g>')
    # status pill
    p, pw = pill(64, 44, "OPEN TO WORK · VARANASI, IN", LIME, size=14, pad=18, h=34)
    b.append(f'<g class="up">{p}</g>')
    # name
    b.append(f'<text class="f up w1" x="64" y="168" font-size="98" font-weight="800" fill="{INK}" letter-spacing="-3">Rohit</text>')
    b.append(f'<g class="up w2"><text class="f" x="69" y="263" font-size="98" font-weight="800" fill="{INK}" letter-spacing="-3">Maurya.</text>'
             f'<text class="f" x="64" y="258" font-size="98" font-weight="800" fill="{BLUE}" stroke="{INK}" stroke-width="2.5" letter-spacing="-3" paint-order="stroke">Maurya.</text></g>')
    b.append(f'<path class="squig" d="M70 286 q 25 -14 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0" fill="none" stroke="{PINK}" stroke-width="7" stroke-linecap="round"/>')
    b.append(f'<text class="f up w3" x="64" y="332" font-size="21" font-weight="600" fill="{INK}" fill-opacity=".82">AI Engineer  ·  Data Engineer  ·  Agentic AI Developer</text>')
    # terminal typing bar
    tx, ty, tw, th = 64, 356, 604, 58
    b.append(f'<g class="up w4"><rect x="{tx+7}" y="{ty+7}" width="{tw}" height="{th}" rx="14" fill="{BLUE}"/>'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{INK}" stroke="{INK}" stroke-width="3"/>'
             f'<text class="m" x="{tx+22}" y="{ty+37}" font-size="20" font-weight="700" fill="{LIME}">~$</text>'
             f'<clipPath id="term"><rect x="{tx+56}" y="{ty+4}" width="{tw-64}" height="{th-8}"/></clipPath><g clip-path="url(#term)">')
    for k, ln in enumerate(lines):
        wpx = len(ln) * 12 + 6
        b.append(f'<g class="s{k}"><text class="m" x="{tx+62}" y="{ty+37}" font-size="20" fill="{WHITE}">{ln}</text>'
                 f'<g class="c{k}"><rect x="{tx+60}" y="{ty+10}" width="{tw-62}" height="{th-20}" fill="{INK}"/>'
                 f'<rect class="blink" x="{tx+61}" y="{ty+16}" width="11" height="26" fill="{PINK}"/></g></g>')
    b.append('</g></g>')

    # right: agent loop card
    cx, cy, cw, ch = 716, 52, 410, 318
    b.append(f'<g class="up w2">{card(cx, cy, cw, ch)}')
    b.append(f'<line x1="{cx}" y1="{cy+44}" x2="{cx+cw}" y2="{cy+44}" stroke="{INK}" stroke-width="3"/>')
    for i, c in enumerate([PINK, LIME, BLUE]):
        b.append(f'<circle cx="{cx+24+i*22}" cy="{cy+22}" r="6.5" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<text class="m" x="{cx+100}" y="{cy+27}" font-size="15" font-weight="700" fill="{INK}">agent.loop()</text>')
    b.append(f'<circle class="ping" cx="{cx+cw-62}" cy="{cy+22}" r="5" fill="{PINK}"/><circle cx="{cx+cw-62}" cy="{cy+22}" r="5" fill="{PINK}"/>'
             f'<text class="m" x="{cx+cw-50}" y="{cy+27}" font-size="14" font-weight="700" fill="{INK}">live</text>')
    A, Bp, C, D = (800, 160), (1042, 160), (1042, 300), (800, 300)
    b.append(f'<rect class="flow" x="{A[0]}" y="{A[1]}" width="242" height="140" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 4" rx="2"/>')
    # mini bar chart in the middle of the loop
    hs = [34, 60, 44, 78, 58]
    for i, hh in enumerate(hs):
        col = [BLUE, PINK, LIME, BLUE, PINK][i]
        b.append(f'<rect class="bar b{i+1}" x="{872+i*20}" y="{272-hh}" width="14" height="{hh}" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<line x1="864" y1="273" x2="978" y2="273" stroke="{INK}" stroke-width="2.5"/>')
    nodes = [(A, "PLAN", BG, INK), (Bp, "SQL", LIME, INK), (C, "CHART", PINK, WHITE), (D, "LEARN", BLUE, WHITE)]
    for i, ((x, y), t, f, tc) in enumerate(nodes):
        b.append(f'<g class="node n{i+1}"><rect x="{x-56}" y="{y-19}" width="112" height="38" rx="19" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
                 f'<text class="m" x="{x}" y="{y+6}" text-anchor="middle" font-size="16" font-weight="700" fill="{tc}">{t}</text></g>')
    b.append(f'<g class="runner"><circle cx="{A[0]}" cy="{A[1]-28}" r="8" fill="{PINK}" stroke="{INK}" stroke-width="2.5"/></g>')
    b.append(f'<text class="m" x="{cx+cw/2}" y="{cy+ch-14}" text-anchor="middle" font-size="13" fill="{INK}" fill-opacity=".6">plan → query → chart → learn → repeat</text></g>')
    # sticker + star
    b.append(f'<g class="tilt">{card(800, 392, 318, 44, fill=LIME, off=5, rx=12, sw=2.5)}'
             f'<text class="m" x="959" y="420" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">Build it. Break it. Ship it.</text></g>')
    b.append(star(1160, 44, 24, PINK))
    b.append(star(700, 404, 16, BLUE, cls="spin"))
    svg("hero.svg", W, H, "Rohit Maurya: AI Engineer, Data Engineer and Agentic AI Developer. Open to work, based in Varanasi, India.", css, "\n".join(b))


# ---------------------------------------------------------------- section headers
def header(fname, num, title, sub, accent):
    W, H = 1200, 104
    css = """
    .grow { transform-box: fill-box; transform-origin: 0 50%; animation: grow 1s cubic-bezier(.22,1,.36,1) .2s backwards; }
    @keyframes grow { from { transform: scaleX(0); } }
    .pk { animation: pk 3.6s cubic-bezier(.65,0,.35,1) infinite; }
    .p2 { animation-delay: .6s; } .p3 { animation-delay: 1.2s; }
    @keyframes pk { 0% { transform: translateX(0); opacity: 1; } 85% { opacity: 1; } 100% { transform: translateX(370px); opacity: 0; } }
"""
    b = [dots(W, H, rx=22)]
    b.append(f'<rect x="28" y="24" width="72" height="56" rx="14" fill="{INK}"/>'
             f'<text class="m" x="64" y="62" text-anchor="middle" font-size="26" font-weight="800" fill="{accent}">{num}</text>')
    b.append(f'<text class="f up" x="124" y="58" font-size="40" font-weight="800" fill="{INK}" letter-spacing="-1">{title}</text>')
    b.append(f'<text class="m up" style="animation-delay:.15s" x="126" y="84" font-size="15" fill="{INK}" fill-opacity=".62">{sub}</text>')
    # data line with travelling packets
    b.append(f'<line class="grow" x1="760" y1="52" x2="1168" y2="52" stroke="{INK}" stroke-width="3" stroke-dasharray="10 6"/>')
    for i, c in enumerate([BLUE, PINK, LIME]):
        b.append(f'<rect class="pk p{i+1}" x="{768}" y="43" width="18" height="18" rx="4" fill="{c}" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<circle cx="1168" cy="52" r="9" fill="{accent}" stroke="{INK}" stroke-width="2.5"/>')
    svg(fname, W, H, f"{num} {title}: {sub}", css, "\n".join(b))


# ---------------------------------------------------------------- terminal
def terminal():
    W, H = 1200, 380
    rows = [("whoami", "Rohit Maurya: AI Engineer / Data Engineer / Builder"),
            ("cat focus.txt", "Agentic AI · RAG · MLOps · Multi-Agent Systems"),
            ("cat stack.txt", "Python · Kafka · LangChain · FastAPI · Docker · AWS"),
            ("./status --now", "[ OPEN_TO_WORK ]  Data Engineer · AI Engineer · MLOps roles")]
    css = ""
    b = [card(12, 10, W - 32, H - 30, fill=INK, shadow=BLUE, off=10, rx=22)]
    for i, c in enumerate([PINK, LIME, BLUE]):
        b.append(f'<circle cx="{46+i*24}" cy="42" r="7" fill="{c}"/>')
    b.append(f'<text class="m" x="{W/2-10}" y="47" text-anchor="middle" font-size="15" fill="{WHITE}" fill-opacity=".55">rohit@varanasi: ~</text>')
    b.append(f'<line x1="12" y1="70" x2="{W-20}" y2="70" stroke="{WHITE}" stroke-opacity=".15" stroke-width="2"/>')
    y = 108
    for i, (cmd, out) in enumerate(rows):
        d1, d2 = 0.3 + i * 0.9, 0.3 + i * 0.9 + 0.45
        b.append(f'<g class="up" style="animation-delay:{d1:.2f}s"><text class="m" x="44" y="{y}" font-size="19">'
                 f'<tspan fill="{LIME}" font-weight="700">➜ </tspan><tspan fill="{PINK}" font-weight="700">~ </tspan>'
                 f'<tspan fill="{WHITE}">{cmd}</tspan></text></g>')
        outc = LIME if i == 3 else WHITE
        b.append(f'<g class="up" style="animation-delay:{d2:.2f}s"><text class="m" x="72" y="{y+27}" font-size="19" fill="{outc}" fill-opacity="{1 if i == 3 else .78}">{out}</text></g>')
        y += 56
    b.append(f'<text class="m" x="44" y="{y+6}" font-size="19"><tspan fill="{LIME}" font-weight="700">➜ </tspan><tspan fill="{PINK}" font-weight="700">~ </tspan></text>'
             f'<rect class="blink" x="92" y="{y-12}" width="11" height="22" fill="{LIME}"/>')
    svg("terminal.svg", W, H, "Terminal: Rohit Maurya, AI Engineer / Data Engineer / Builder. Focus: Agentic AI, RAG, MLOps, Multi-Agent Systems. Stack: Python, Kafka, LangChain, FastAPI, Docker, AWS. Open to Data Engineer, AI Engineer and MLOps roles.", css, "\n".join(b))


# ---------------------------------------------------------------- EvolveAI feature card
def evolveai():
    W, H = 1200, 560
    css = """
    .bar { animation: bar 5s cubic-bezier(.65,0,.35,1) infinite; }
    .r2 { animation-delay: .2s; } .r3 { animation-delay: .4s; } .r4 { animation-delay: .6s; }
    .pkt { animation: pkt 4s cubic-bezier(.65,0,.35,1) infinite; }
    @keyframes pkt { 0% { transform: translateX(0); } 100% { transform: translateX(840px); } }
    .chip { transform-box: fill-box; transform-origin: center; animation: chip 4s ease-out infinite; }
    .h2 { animation-delay: .8s; } .h3 { animation-delay: 1.6s; } .h4 { animation-delay: 2.4s; } .h5 { animation-delay: 3.2s; }
    @keyframes chip { 0%,4% { transform: translateY(0); } 9% { transform: translateY(-6px); } 16%,100% { transform: translateY(0); } }
"""
    rows = [("Benchmark accuracy", "6/8", "8/8", 6 / 8, 1.0, LIME),
            ("Tool calls / question", "29", "8.4", 1.0, 8.4 / 29, BLUE),
            ("Minutes / question", "4.5", "1.7", 1.0, 1.7 / 4.5, PINK),
            ("Company-rules suite", "1/10", "10/10", .1, 1.0, LIME)]
    b = [dots(W, H)]
    b.append(card(36, 34, W - 84, H - 84))
    p, pw = pill(70, 66, "FEATURED · 01", PINK, color=WHITE, size=14, pad=16, h=32)
    b.append(p)
    p2, _ = pill(70 + pw + 14, 66, "124 OFFLINE TESTS ✓", LIME, size=14, pad=16, h=32)
    b.append(p2)
    b.append(f'<text class="f up" x="68" y="172" font-size="66" font-weight="800" fill="{INK}" letter-spacing="-2">EvolveAI</text>')
    b.append(f'<text class="f up" style="animation-delay:.15s" x="70" y="208" font-size="24" font-weight="700" fill="{BLUE}">A self-learning AI data analyst</text>')
    desc = ["LangGraph + Gemini agent that answers business",
            "questions with read-only SQL, streams live",
            "dashboards (15 chart types) over FastAPI SSE,",
            "and keeps what worked in ChromaDB memory."]
    for i, d in enumerate(desc):
        b.append(f'<text class="f up" style="animation-delay:{.25+i*.08:.2f}s" x="70" y="{254+i*30}" font-size="20" fill="{INK}" fill-opacity=".82">{d}</text>')
    x = 70
    for t, c, tc in [("LangGraph", BG, INK), ("Gemini", BG, INK), ("FastAPI SSE", BG, INK), ("ChromaDB", BG, INK)]:
        s, w = pill(x, 384, t, c, color=tc, size=14, pad=12, h=30, off=0)
        b.append(s)
        x += w + 10
    # benchmark panel
    px, py, pw_, ph = 610, 66, 516, 346
    b.append(f'<rect x="{px}" y="{py}" width="{pw_}" height="{ph}" rx="16" fill="{BG}" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<text class="m" x="{px+24}" y="{py+38}" font-size="15" font-weight="700" fill="{INK}">BENCHMARK · before → after learning</text>')
    bw = 300
    for i, (lab, v0, v1, r0, r1, col) in enumerate(rows):
        y = py + 82 + i * 68
        b.append(f'<text class="f" x="{px+24}" y="{y}" font-size="17" font-weight="600" fill="{INK}">{lab}</text>')
        b.append(f'<text class="m" x="{px+pw_-24}" y="{y}" text-anchor="end" font-size="17" font-weight="700" fill="{INK}">'
                 f'<tspan fill-opacity=".45">{v0}</tspan> → {v1}</text>')
        b.append(f'<rect x="{px+24}" y="{y+12}" width="{bw*r0:.0f}" height="12" rx="6" fill="{INK}" fill-opacity=".14"/>')
        d = bw * (r0 - r1)  # slide from the "before" length to the "after" length
        css += (f"    .k{i} {{ animation-name: k{i}; }}\n"
                f"    @keyframes k{i} {{ 0%,12% {{ transform: translateX({d:.1f}px); }} 45%,88% {{ transform: none; }} 100% {{ transform: translateX({d:.1f}px); }} }}\n")
        b.append(f'<clipPath id="tr{i}"><rect x="{px+22}" y="{y+6}" width="{bw+4}" height="24" rx="12"/></clipPath>'
                 f'<g clip-path="url(#tr{i})"><rect class="bar k{i} r{i+1}" x="{px+24 - bw + bw*r1:.1f}" y="{y+8}" width="{bw}" height="20" rx="10" '
                 f'fill="{col}" stroke="{INK}" stroke-width="2.5"/></g>')
    # pipeline strip
    steps = [("question", BG, INK), ("plan", LIME, INK), ("read-only SQL", BLUE, WHITE), ("live dashboard", PINK, WHITE), ("learn", INK, LIME)]
    sy = 446
    b.append(f'<line class="flow" x1="100" y1="{sy+17}" x2="1080" y2="{sy+17}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 4"/>')
    b.append(f'<g class="pkt"><circle cx="120" cy="{sy+17}" r="8" fill="{PINK}" stroke="{INK}" stroke-width="2.5"/></g>')
    xs = [70, 280, 480, 720, 960]
    for i, ((t, c, tc), x) in enumerate(zip(steps, xs)):
        s, w = pill(x, sy, t, c, color=tc, size=15, pad=16, h=34, off=4)
        b.append(f'<g class="chip h{i+1}">{s}</g>')
    svg("evolveai.svg", W, H, "EvolveAI, a self-learning AI data analyst: LangGraph + Gemini, read-only SQL, live dashboards with 15 chart types over FastAPI SSE, ChromaDB memory, 124 offline tests. Benchmark: accuracy 6/8 to 8/8, tool calls 29 to 8.4, minutes per question 4.5 to 1.7, company-rules suite 1/10 to 10/10.", css, "\n".join(b))


# ---------------------------------------------------------------- project cards
def project(fname, num, title, tagline, bullets, stack, accent, accent_text, visual, live, label, css_extra=""):
    W, H = 600, 420
    css = css_extra
    b = [card(10, 10, W - 30, H - 30, rx=22)]
    b.append(f'<path d="M10 32 a22 22 0 0 1 22 -22 h526 a22 22 0 0 1 22 22 v104 h-570 z" fill="{accent}" stroke="{INK}" stroke-width="3"/>')
    b.append(visual)
    b.append(f'<text class="m" x="38" y="50" font-size="15" font-weight="800" fill="{accent_text}">{num}</text>')
    if live:
        b.append(f'<g><rect x="{W-128}" y="30" width="80" height="28" rx="14" fill="{INK}"/>'
                 f'<circle class="ping" cx="{W-110}" cy="44" r="5" fill="{LIME}"/><circle cx="{W-110}" cy="44" r="5" fill="{LIME}"/>'
                 f'<text class="m" x="{W-98}" y="49" font-size="13" font-weight="700" fill="{WHITE}">LIVE</text></g>')
    b.append(f'<text class="f" x="38" y="186" font-size="38" font-weight="800" fill="{INK}" letter-spacing="-1">{title}</text>')
    b.append(f'<text class="f" x="38" y="216" font-size="18" font-weight="700" fill="{BLUE}">{tagline}</text>')
    for i, t in enumerate(bullets):
        b.append(f'<rect x="40" y="{240+i*30}" width="10" height="10" rx="2" fill="{accent}" stroke="{INK}" stroke-width="2"/>'
                 f'<text class="f" x="60" y="{250+i*30}" font-size="17" fill="{INK}" fill-opacity=".84">{t}</text>')
    x = 38
    for t in stack:
        s, w = pill(x, 340, t, BG, size=12, pad=10, h=26, off=0)
        b.append(s)
        x += w + 8
    svg(fname, W, H, label, css, "\n".join(b))


def projects():
    # HireGenie: voice waveform
    wave = []
    css_w = """
    .wv { transform-box: fill-box; transform-origin: center; animation: wv 1.1s ease-in-out infinite alternate; }
    @keyframes wv { from { transform: scaleY(.25); } to { transform: scaleY(1); } }
"""
    for i in range(22):
        h = [30, 50, 70, 44, 80, 60, 36, 66, 84, 50, 28][i % 11]
        x = 250 + i * 14
        css_w += f"    .v{i} {{ animation-delay: -{(i*0.13) % 1.1:.2f}s; }}\n"
        wave.append(f'<rect class="wv v{i}" x="{x}" y="{84-h*0.3:.0f}" width="8" height="{h*0.6:.0f}" rx="4" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>')
    wave.append(f'<circle cx="214" cy="84" r="22" fill="{PINK}" stroke="{INK}" stroke-width="2.5"/>'
                f'<rect x="208" y="72" width="12" height="18" rx="6" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>'
                f'<path d="M203 86 a11 11 0 0 0 22 0 M214 97 v5" fill="none" stroke="{INK}" stroke-width="2"/>')
    project("card-hiregenie.svg", "02 / AGENTS", "HireGenie AI", "Autonomous multi-agent hiring platform",
            ["JD intelligence + weighted scoring rubrics", "Voice AI interviews with Sarvam AI",
             "Live coding sandbox + AI proctoring"],
            ["FastAPI", "React", "TypeScript", "Docker"], BLUE, WHITE, "".join(wave), True,
            "HireGenie AI: autonomous multi-agent hiring platform with JD intelligence, voice AI interviews and a live coding sandbox with AI proctoring. FastAPI, React, TypeScript, Docker.", css_w)

    # RetailFlow: pipeline with moving packet
    css_r = """
    .rp { animation: rp 4.5s cubic-bezier(.65,0,.35,1) infinite; }
    @keyframes rp { 0% { transform: translateX(0); } 100% { transform: translateX(424px); } }
    .rn { transform-box: fill-box; transform-origin: center; animation: rn 4.5s ease-out infinite; }
    .q2 { animation-delay: 1.1s; } .q3 { animation-delay: 2.2s; } .q4 { animation-delay: 3.3s; } .q5 { animation-delay: 4.4s; }
    @keyframes rn { 0% { transform: scale(1.15); } 15%,100% { transform: scale(1); } }
"""
    vis = [f'<line class="flow" x1="70" y1="94" x2="500" y2="94" stroke="{INK}" stroke-width="3" stroke-dasharray="8 4"/>']
    for i, t in enumerate(["S3", "Airflow", "Snowflake", "MLflow", "Streamlit"]):
        x = 70 + i * 106
        vis.append(f'<g class="rn q{i+1}"><circle cx="{x}" cy="94" r="15" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/></g>'
                   f'<text class="m" x="{x}" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">{t}</text>')
    vis.append(f'<g class="rp"><rect x="62" y="86" width="16" height="16" rx="4" fill="{PINK}" stroke="{INK}" stroke-width="2.5"/></g>')
    project("card-retailflow.svg", "03 / DATA ENG", "RetailFlow", "End-to-end retail analytics pipeline",
            ["S3 → Airflow → Snowflake warehouse", "Random Forest models tracked in MLflow",
             "Streamlit KPI dashboard, CI on GitHub Actions"],
            ["Airflow", "Snowflake", "MLflow", "Docker", "Python"], LIME, INK, "".join(vis), False,
            "RetailFlow: end-to-end retail analytics pipeline. S3, Airflow, Snowflake, MLflow and a Streamlit dashboard, all in Docker.", css_r)

    # PulseIQ: sentiment line + ticker
    css_p = """
    .ln { stroke-dasharray: 560; animation: ln 4s cubic-bezier(.65,0,.35,1) infinite; }
    @keyframes ln { 0% { stroke-dashoffset: 560; } 55%,85% { stroke-dashoffset: 0; } 100% { stroke-dashoffset: -560; } }
    .tk { animation: tk 9s linear infinite; }
    @keyframes tk { to { transform: translateX(-300px); } }
"""
    vis = [f'<clipPath id="hc"><rect x="190" y="22" width="260" height="104" rx="10"/></clipPath>',
           f'<rect x="190" y="22" width="260" height="104" rx="10" fill="{INK}"/>',
           f'<g clip-path="url(#hc)">',
           f'<path class="ln" d="M196 96 L222 84 L244 90 L266 62 L288 72 L310 48 L334 58 L358 40 L382 66 L406 44 L444 36" fill="none" stroke="{LIME}" stroke-width="3.5" stroke-linejoin="round"/>',
           f'<g class="tk m" font-size="12" font-weight="700">']
    tick = [("NIFTY ▲", LIME), ("RBI ●", WHITE), ("OIL ▼", PINK), ("TECH ▲", LIME), ("FED ●", WHITE)]
    for rep in range(2):
        for i, (t, c) in enumerate(tick):
            vis.append(f'<text x="{200 + rep*300 + i*60}" y="118" fill="{c}">{t}</text>')
    vis.append('</g></g>')
    project("card-pulseiq.svg", "04 / STREAMING", "PulseIQ", "Real-time AI news intelligence",
            ["Kafka news stream → DistilBERT sentiment", "Entity threat web + temporal backtesting",
             "RAG chat with Gemini over ChromaDB"],
            ["Kafka", "FastAPI", "ChromaDB", "Gemini", "React"], PINK, WHITE, "".join(vis), True,
            "PulseIQ: real-time AI news intelligence. Kafka news stream, DistilBERT sentiment, entity threat web, and RAG chat with Gemini over ChromaDB.", css_p)

    # CTA card
    W, H = 600, 420
    css = """
    .bob { animation: bob 2.4s ease-in-out infinite alternate; }
    @keyframes bob { to { transform: translateY(-8px); } }
"""
    b = [card(10, 10, W - 30, H - 30, fill=INK, shadow=PINK, rx=22)]
    b.append(f'<text class="m" x="38" y="50" font-size="15" font-weight="800" fill="{LIME}">05 / NEXT</text>')
    b.append(star(500, 78, 34, LIME))
    b.append(f'<text class="f" x="38" y="176" font-size="44" font-weight="800" fill="{WHITE}" letter-spacing="-1">Your project</text>')
    b.append(f'<text class="f" x="38" y="228" font-size="44" font-weight="800" fill="{PINK}" letter-spacing="-1">could be next.</text>')
    b.append(f'<text class="f" x="38" y="276" font-size="18" fill="{WHITE}" fill-opacity=".8">Open to Data Engineer · AI Engineer · MLOps roles</text>')
    b.append(f'<g class="bob"><rect x="44" y="318" width="250" height="48" rx="24" fill="{PINK}"/>'
             f'<rect x="38" y="312" width="250" height="48" rx="24" fill="{LIME}" stroke="{WHITE}" stroke-width="2.5"/>'
             f'<text class="m" x="163" y="342" text-anchor="middle" font-size="16" font-weight="800" fill="{INK}">let\'s talk  →</text></g>')
    svg("card-hire-me.svg", W, H, "Your project could be next. Open to Data Engineer, AI Engineer and MLOps roles.", css, "\n".join(b))


# ---------------------------------------------------------------- tech stack marquee
def stack():
    W, H = 1200, 220
    rows = [
        [("Python", BLUE), ("SQL", LIME), ("LangChain", PINK), ("LangGraph", BLUE), ("Gemini API", LIME), ("OpenAI", PINK),
         ("HuggingFace", BLUE), ("ChromaDB", LIME), ("Scikit-Learn", PINK), ("XGBoost", BLUE), ("MLflow", LIME)],
        [("Apache Kafka", PINK), ("Airflow", BLUE), ("Apache Spark", LIME), ("Snowflake", PINK), ("PostgreSQL", BLUE),
         ("Power BI", LIME), ("AWS", PINK), ("Docker", BLUE), ("FastAPI", LIME), ("Git", PINK), ("HTML5", BLUE)],
    ]
    css = ""
    b = [dots(W, H, rx=22),
         f'<clipPath id="clip"><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="20"/></clipPath>',
         '<g clip-path="url(#clip)">']
    for r, items in enumerate(rows):
        y = 40 + r * 88
        x = 0
        parts = []
        for t, c in items:
            s, w = pill(x, 0, t, WHITE, size=18, pad=40, h=48, off=5)
            parts.append(f'<g>{s}<circle cx="{x+22}" cy="24" r="7" fill="{c}" stroke="{INK}" stroke-width="2"/></g>')
            x += w + 18
        total = x
        direction = "-" if r == 0 else ""
        start = 0 if r == 0 else -total
        css += (f"    .row{r} {{ animation: row{r} {total/40:.0f}s linear infinite; }}\n"
                f"    @keyframes row{r} {{ from {{ transform: translateX({start}px); }} to {{ transform: translateX({start - total if r == 0 else 0}px); }} }}\n")
        base = 24 if r == 0 else 24
        group = "".join(parts)
        # base position: row0 at x=24, row1 shifted so it also reads from the left edge when static
        b.append(f'<g transform="translate({24 if r == 0 else 24 - 0} {y})"><g class="row{r}">{group}'
                 f'<g transform="translate({total} 0)">{group}</g>'
                 f'<g transform="translate({-total} 0)">{group}</g></g></g>')
    b.append('</g>')
    svg("stack.svg", W, H, "Tech stack: " + ", ".join(t for row in rows for t, _ in row), css, "\n".join(b))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 250
    css = """
    .eq { transform-box: fill-box; transform-origin: 50% 100%; animation: eq 1.6s ease-in-out infinite alternate; }
    @keyframes eq { from { transform: scaleY(.3); } to { transform: scaleY(1); } }
"""
    b = [dots(W, H)]
    b.append(f'<text class="f up" x="{W/2}" y="104" text-anchor="middle" font-size="50" font-weight="800" fill="{INK}" letter-spacing="-1.5">'
             f'Let\'s build something that <tspan fill="{PINK}">matters.</tspan></text>')
    b.append(f'<text class="m up" style="animation-delay:.2s" x="{W/2}" y="146" text-anchor="middle" font-size="17" fill="{INK}" fill-opacity=".65">'
             f'thanks for visiting · open to Data Engineer | AI Engineer roles</text>')
    cols = [BLUE, PINK, LIME]
    n = 56
    for i in range(n):
        h = 18 + ((i * 37) % 40)
        x = 40 + i * 20
        css += f"    .e{i} {{ animation-delay: -{(i*0.29) % 1.6:.2f}s; }}\n"
        b.append(f'<rect class="eq e{i}" x="{x}" y="{H-24-h}" width="13" height="{h}" rx="3" fill="{cols[i%3]}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<line x1="24" y1="{H-23}" x2="{W-24}" y2="{H-23}" stroke="{INK}" stroke-width="3"/>')
    svg("footer.svg", W, H, "Let's build something that matters. Thanks for visiting.", css, "\n".join(b))


hero()
terminal()
evolveai()
projects()
stack()
footer()
header("h-about.svg", "01", "About me", "whoami · what I'm building · what I'm learning", LIME)
header("h-projects.svg", "02", "Featured builds", "shipped, tested, and running", PINK)
header("h-stack.svg", "03", "Tech arsenal", "the tools I reach for", BLUE)
header("h-stats.svg", "04", "GitHub activity", "contributions, streaks, languages", LIME)
header("h-roadmap.svg", "05", "Roadmap", "where I'm heading next", PINK)
print("ok", sorted(os.listdir(OUT)))
