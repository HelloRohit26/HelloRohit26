"""Build an animated GitHub stats card (dist/github-stats.svg) in the profile's palette.

Runs in the snake workflow with GITHUB_TOKEN. No third-party packages.
Local test: python stats.py --fixture data.json
"""
import json, os, sys, urllib.request
from datetime import date

LOGIN = os.environ.get("GH_LOGIN", "HelloRohit26")
INK, BG, BLUE, PINK, LIME, WHITE = "#141414", "#EEF0FF", "#4B4BF5", "#E5489A", "#B6E36B", "#FFFFFF"
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { contributionCount } } }
    }
  }
}"""


def fetch():
    token = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"})
    out = json.load(urllib.request.urlopen(req))
    if out.get("errors"):
        raise SystemExit(f"GraphQL errors: {out['errors']}")
    return out["data"]["user"]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(u):
    repos = u["repositories"]
    cc = u["contributionsCollection"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]
    cal_weeks = cc["contributionCalendar"]["weeks"]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal_weeks][-52:]
    days = [d["contributionCount"] for w in cal_weeks for d in w["contributionDays"]]
    longest = run = 0
    for c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    tail = days[:-1] if days and days[-1] == 0 else days  # today may still be empty
    current = 0
    for c in reversed(tail):
        if not c:
            break
        current += 1

    tiles = [("contributions · last year", cc["contributionCalendar"]["totalContributions"], LIME),
             ("current streak · days", current, PINK),
             ("longest streak · days", longest, BLUE),
             ("public repos", repos["totalCount"], LIME)]

    W, H = 1200, 540
    css = f"""
    .f {{ font-family: {SANS}; }} .m {{ font-family: {MONO}; font-variant-ligatures: none; }}
    .up {{ animation: up .8s cubic-bezier(.22,1,.36,1) backwards; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} }}
    .wk {{ transform-box: fill-box; transform-origin: 50% 100%; animation: wk .9s cubic-bezier(.34,1.56,.64,1) backwards; }}
    @keyframes wk {{ from {{ transform: scaleY(0); }} }}
    .seg {{ transform-box: fill-box; transform-origin: 0 50%; animation: seg 1s cubic-bezier(.22,1,.36,1) backwards; }}
    @keyframes seg {{ from {{ transform: scaleX(0); }} }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 1.8s ease-out infinite; }}
    @keyframes ping {{ from {{ transform: scale(.6); opacity: .8; }} to {{ transform: scale(2.6); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
"""
    b = [f'<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{INK}" fill-opacity=".13"/></pattern></defs>',
         f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="28" fill="{BG}" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="28" fill="url(#dots)"/>']
    # tiles
    tw = 262
    for i, (label, val, col) in enumerate(tiles):
        x, y = 36 + i * (tw + 18), 32
        b.append(f'<g class="up" style="animation-delay:{i*.12:.2f}s">'
                 f'<rect x="{x+6}" y="{y+6}" width="{tw}" height="118" rx="18" fill="{INK}"/>'
                 f'<rect x="{x}" y="{y}" width="{tw}" height="118" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x}" y="{y}" width="14" height="118" rx="7" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                 f'<text class="f" x="{x+34}" y="{y+70}" font-size="50" font-weight="800" fill="{INK}" letter-spacing="-1">{val:,}</text>'
                 f'<text class="m" x="{x+36}" y="{y+98}" font-size="14" fill="{INK}" fill-opacity=".65">{label}</text></g>')
    # weekly contributions chart
    cx, cy, cw, ch = 36, 182, 740, 322
    b.append(f'<rect x="{cx+6}" y="{cy+6}" width="{cw}" height="{ch}" rx="18" fill="{INK}"/>'
             f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'
             f'<text class="m" x="{cx+24}" y="{cy+38}" font-size="15" font-weight="700" fill="{INK}">CONTRIBUTIONS · last 52 weeks</text>'
             f'<circle class="ping" cx="{cx+cw-74}" cy="{cy+33}" r="5" fill="{PINK}"/><circle cx="{cx+cw-74}" cy="{cy+33}" r="5" fill="{PINK}"/>'
             f'<text class="m" x="{cx+cw-62}" y="{cy+38}" font-size="14" font-weight="700" fill="{INK}">auto</text>')
    peak = max(weeks) if weeks and max(weeks) > 0 else 1
    base_y, top_y = cy + ch - 34, cy + 64
    bw = (cw - 48) / max(len(weeks), 1)
    for i, v in enumerate(weeks):
        h = max(3, (base_y - top_y) * v / peak)
        col = PINK if v == peak and v > 0 else (BLUE if v >= peak * .5 else LIME if v > 0 else BG)
        b.append(f'<rect class="wk" style="animation-delay:{.3 + i*.02:.2f}s" x="{cx+24+i*bw:.1f}" y="{base_y-h:.1f}" '
                 f'width="{bw-3:.1f}" height="{h:.1f}" rx="2" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
    b.append(f'<line x1="{cx+20}" y1="{base_y}" x2="{cx+cw-20}" y2="{base_y}" stroke="{INK}" stroke-width="2.5"/>'
             f'<text class="m" x="{cx+24}" y="{base_y+22}" font-size="12" fill="{INK}" fill-opacity=".55">52 weeks ago</text>'
             f'<text class="m" x="{cx+cw-24}" y="{base_y+22}" text-anchor="end" font-size="12" fill="{INK}" fill-opacity=".55">this week · peak {peak}/wk</text>')
    # languages
    lx, ly, lw, lh = 802, 182, 362, 322
    pal = [BLUE, PINK, LIME, INK, "#9C9CF8", "#F29BC6"]
    b.append(f'<rect x="{lx+6}" y="{ly+6}" width="{lw}" height="{lh}" rx="18" fill="{INK}"/>'
             f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'
             f'<text class="m" x="{lx+24}" y="{ly+38}" font-size="15" font-weight="700" fill="{INK}">TOP LANGUAGES · by code</text>'
             f'<clipPath id="lbar"><rect x="{lx+24}" y="{ly+58}" width="{lw-48}" height="22" rx="11"/></clipPath>'
             f'<g clip-path="url(#lbar)">')
    top_total = sum(v for _, v in top) or 1
    x = lx + 24
    for i, (name, v) in enumerate(top):
        w = (lw - 48) * v / top_total
        b.append(f'<rect class="seg" style="animation-delay:{.4 + i*.12:.2f}s" x="{x:.1f}" y="{ly+58}" width="{w+1:.1f}" height="22" fill="{pal[i]}"/>')
        x += w
    b.append(f'</g><rect x="{lx+24}" y="{ly+58}" width="{lw-48}" height="22" rx="11" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    for i, (name, v) in enumerate(top):
        y = ly + 118 + i * 33
        b.append(f'<g class="up" style="animation-delay:{.5 + i*.1:.2f}s">'
                 f'<rect x="{lx+24}" y="{y-12}" width="14" height="14" rx="3" fill="{pal[i]}" stroke="{INK}" stroke-width="2"/>'
                 f'<text class="f" x="{lx+48}" y="{y}" font-size="17" font-weight="600" fill="{INK}">{esc(name)}</text>'
                 f'<text class="m" x="{lx+lw-24}" y="{y}" text-anchor="end" font-size="15" fill="{INK}" fill-opacity=".7">{100*v/total:.1f}%</text></g>')
    label = (f"GitHub stats for {LOGIN}: {tiles[0][1]} contributions in the last year, current streak {current} days, "
             f"longest streak {longest} days, {repos['totalCount']} public repos. Top languages: " + ", ".join(n for n, _ in top))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(label)}">\n'
            f'<title>{esc(label)}</title>\n<style>{css}</style>\n' + "\n".join(b) +
            f'\n<text class="m" x="{W-36}" y="{H-12}" text-anchor="end" font-size="11" fill="{INK}" fill-opacity=".45">updated {date.today().isoformat()}</text>\n</svg>\n')


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--fixture":
        user = json.load(open(sys.argv[2], encoding="utf-8"))
        out = sys.argv[3] if len(sys.argv) > 3 else "github-stats.svg"
    else:
        user = fetch()
        out = "dist/github-stats.svg"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(render(user))
    print("wrote", out)
