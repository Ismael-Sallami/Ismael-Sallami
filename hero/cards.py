#!/usr/bin/env python3
"""Draw one small animated card per project, in a dark and a light version.

    python3 hero/cards.py
"""
import math
from pathlib import Path

W, H = 480, 230
THEMES = {
    "dark": dict(bg="#151b23", edge="#39424e", ink="#f0ede6", soft="#9aa4b0", red="#f0526d", gold="#f3b562", blue="#6cb6ff"),
    "light": dict(bg="#fbfaf7", edge="#d0d5db", ink="#1c2128", soft="#59636e", red="#c02643", gold="#b86e00", blue="#0969da"),
}


def metaheuristics(c):
    def curve(f):
        return " ".join(f"{30 + i * 7},{f(i / 60):.1f}" for i in range(61))
    slow = curve(lambda t: 26 + 24 * (1 - math.exp(-5 * t)))
    fast = curve(lambda t: 26 + 88 * (1 - math.exp(-3 * t)) + 3 * math.sin(14 * t) * (1 - t))
    css = "@keyframes a{0%{stroke-dashoffset:1}55%,100%{stroke-dashoffset:0}}.l{fill:none;stroke-width:4;stroke-linecap:round;stroke-dasharray:1;animation:a 9s ease-out infinite}"
    return css, (f'<path d="M30 14V124H450" fill="none" stroke="{c["edge"]}" stroke-width="1.5"/>'
                 f'<polyline class="l" pathLength="1" stroke="{c["soft"]}" points="{slow}"/>'
                 f'<polyline class="l" pathLength="1" stroke="{c["red"]}" points="{fast}"/>'
                 f'<text class="s" x="450" y="40" text-anchor="end">original</text>'
                 f'<text class="s" x="450" y="100" text-anchor="end">hybrid</text>')


def finance(c):
    heights = [34, 52, 44, 70, 38, 60, 26, 48]
    css = "@keyframes b{0%{transform:scaleY(.08)}30%,85%{transform:scaleY(1)}100%{transform:scaleY(.08)}}.b{transform-box:fill-box;transform-origin:bottom;animation:b 9s ease-in-out infinite}"
    bars = "".join(f'<rect class="b" x="{152 + i * 23}" y="{118 - h}" width="15" height="{h}" rx="3" '
                   f'fill="{c["red"] if i == 3 else c["gold"]}" style="animation-delay:{i * .15:.2f}s"/>'
                   for i, h in enumerate(heights))
    return css, (f'<path d="M112 124V54L240 10L368 54V124Z" fill="none" stroke="{c["ink"]}" '
                 f'stroke-width="3" stroke-linejoin="round"/>{bars}')


def parchis(c):
    css = "@keyframes c{0%,25%{opacity:1}45%,90%{opacity:.13}100%{opacity:1}}.c{animation:c 8s ease-in-out infinite}@keyframes d{0%,45%{stroke-dashoffset:1}75%,100%{stroke-dashoffset:0}}.d{stroke-dasharray:1;animation:d 8s ease-in-out infinite}"
    levels = [[100, 240, 380], [54, 100, 146, 194, 240, 286, 334, 380, 426]]
    out = []
    for i, x in enumerate(levels[0]):
        group = [f'<path d="M240 18L{x} 66" stroke="{c["soft"]}" stroke-width="2"/>']
        for x2 in levels[1][i * 3:i * 3 + 3]:
            group.append(f'<path d="M{x} 66L{x2} 116" stroke="{c["soft"]}" stroke-width="2"/>'
                         f'<circle cx="{x2}" cy="116" r="7" fill="{c["gold"]}"/>')
        group.append(f'<circle cx="{x}" cy="66" r="9" fill="{c["gold"]}"/>')
        attribute = ' class="c"' if i == 2 else ""
        out.append(f"<g{attribute}>{''.join(group)}</g>")
    out.append(f'<path class="d" pathLength="1" d="M240 18L240 66L286 116" fill="none" stroke="{c["red"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(f'<circle cx="240" cy="18" r="10" fill="{c["red"]}"/>')
    return css, "".join(out)


def desktop(c):
    css = ("@keyframes e{0%,100%{transform:translate(70px,40px)}30%{transform:translate(160px,84px)}60%{transform:translate(110px,58px)}}"
           "@keyframes f{0%,100%{transform:translate(390px,92px)}25%{transform:translate(300px,44px)}50%{transform:translate(402px,50px)}75%{transform:translate(310px,90px)}}"
           ".e{animation:e 10s ease-in-out infinite}.f{animation:f 10s ease-in-out infinite}")
    arrow = "M0 0L0 25L7 19L12 30L17 28L12 17L21 17Z"

    def window(x, label):
        return (f'<rect x="{x}" y="12" width="200" height="112" rx="9" fill="none" stroke="{c["edge"]}" stroke-width="2.5"/>'
                f'<path d="M{x} 34H{x + 200}" stroke="{c["edge"]}" stroke-width="2"/>'
                f'<text class="s" x="{x + 100}" y="29" text-anchor="middle">{label}</text>')
    return css, (window(30, "you") + window(250, "the agent") +
                 f'<path class="e" d="{arrow}" fill="{c["ink"]}" style="transform:translate(110px,58px)"/>'
                 f'<path class="f" d="{arrow}" fill="{c["red"]}" style="transform:translate(310px,70px)"/>')


def quiz(c):
    css = "@keyframes q{0%,20%{stroke-dashoffset:1}35%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}.q{stroke-dasharray:1;animation:q 8s ease-out infinite}"
    out = [f'<text class="m" x="36" y="{36 + i * 36}">{t}</text>' for i, t in enumerate(["- [ ] Paris", "- [x] Granada", "- [ ] Rome"])]
    out.append(f'<path d="M208 68H262M250 56L262 68L250 80" fill="none" stroke="{c["soft"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    for i, t in enumerate(["Paris", "Granada", "Rome"]):
        y = 14 + i * 36
        out.append(f'<rect x="300" y="{y}" width="26" height="26" rx="6" fill="none" stroke="{c["gold"] if i == 1 else c["edge"]}" stroke-width="2.5"/>'
                   f'<text class="o" x="340" y="{y + 20}">{t}</text>')
    out.append(f'<path class="q" pathLength="1" d="M306 63L312 70L322 55" fill="none" stroke="{c["red"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    return css, "".join(out)


def sorting(c):
    values = [7, 3, 10, 1, 8, 5, 11, 2, 9, 4, 6, 12]
    states, a = [values[:]], values[:]
    for i in range(1, len(a)):  # insertion sort, one frame per element
        v, j = a[i], i
        while j and a[j - 1] > v:
            a[j], j = a[j - 1], j - 1
        a[j] = v
        states.append(a[:])
    css, out = [], []
    for v in values:
        frames = "".join(f"{4 + 74 * k / (len(states) - 1):.1f}%{{transform:translateX({s.index(v) * 34}px)}}" for k, s in enumerate(states))
        css.append(f"@keyframes s{v}{{0%{{transform:translateX({values.index(v) * 34}px)}}{frames}94%{{transform:translateX({(v - 1) * 34}px)}}100%{{transform:translateX({values.index(v) * 34}px)}}}}")
        out.append(f'<rect class="v" x="38" y="{124 - v * 9}" width="24" height="{v * 9}" rx="4" fill="{c["red"] if v == 12 else c["gold"]}" '
                   f'style="transform:translateX({(v - 1) * 34}px);animation-name:s{v}"/>')
    return "".join(css) + ".v{animation:11s ease-in-out infinite}", "".join(out)


CARDS = {
    "metaheuristics": ("metaheuristics", "Better answer, same budget", "15 algorithms from scratch, 17,000 runs. C++", metaheuristics),
    "finance": ("personal-finance-manager", "Know your money, keep your data", "Self-hosted, with a Telegram bot. Python", finance),
    "parchis": ("parchis-ai", "Look further, answer in time", "Alpha-beta to depth 8, with pruning. C++", parchis),
    "desktop": ("agent-desktop-linux-cursor", "Lend your PC, keep your mouse", "A private desktop for AI agents. Python", desktop),
    "quiz": ("md2html", "Quizzes that mark themselves", "One HTML file, no server. JavaScript", quiz),
    "sorting": ("algorithms-and-patterns", "Learn it once, find it again", "Almost 200 implementations. C++", sorting),
}


def banner(c):
    """The wide card that opens the game: ten coins landing on eight companies."""
    piles, coins, k = [0] * 8, [], 0
    for column in (3, 4, 5, 4, 6, 3, 4, 5, 7, 4):
        x, y = 494 + column * 44, 136 - piles[column] * 15
        piles[column] += 1
        coins.append(f'<ellipse class="k" cx="{x}" cy="{y}" rx="16" ry="7" fill="{c["gold"]}" '
                     f'stroke="{c["bg"]}" stroke-width="2" style="animation-delay:{k * .3:.1f}s"/>')
        k += 1
    plates = "".join(f'<path d="M{476 + i * 44} 146h36" stroke="{c["soft"]}" stroke-width="3" stroke-linecap="round"/>'
                     f'<text class="s" x="{494 + i * 44}" y="168" text-anchor="middle">{letter}</text>'
                     for i, letter in enumerate("ABCDEFGH"))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 190" role="img" aria-label="Play: ten coins, eight companies">
<style>
text{{font-family:ui-sans-serif,-apple-system,"Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:{c["ink"]}}}
.t{{font:600 31px ui-serif,Georgia,"Times New Roman",serif}}.s{{font-size:15px;fill:{c["soft"]}}}.o{{font-size:18px;font-weight:600;fill:{c["bg"]}}}
.k{{animation:k 9s ease-in infinite both}}@keyframes k{{0%{{transform:translateY(-150px);opacity:0}}5%,88%{{transform:none;opacity:1}}94%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.k{{animation:none}}}}
</style>
<rect x="1" y="1" width="844" height="188" rx="14" fill="{c["bg"]}" stroke="{c["edge"]}" stroke-width="1.5"/>
<text class="t" x="32" y="58">Ten coins, eight companies</text>
<text class="s" x="32" y="86">Can you do better than a genetic algorithm?</text>
<rect x="32" y="112" width="150" height="46" rx="10" fill="{c["red"]}"/><text class="o" x="107" y="141" text-anchor="middle">Play now</text>
{plates}{"".join(coins)}
</svg>
'''


def payment(c):
    """A subsidy crossing the four systems of the Google Summer of Code project."""
    stops = [("OpenSPP", "who gets paid"), ("Payment Hub EE", "orchestration"),
             ("Mojaloop", "transfer"), ("Apache Fineract", "bank account")]
    xs = [110, 319, 527, 736]
    boxes = "".join(
        f'<rect class="x" x="{x - 82}" y="62" width="164" height="70" rx="12" fill="{c["bg"]}" stroke="{c["edge"]}" '
        f'stroke-width="2" style="animation-delay:{i * 2}s"/>'
        f'<text class="o" x="{x}" y="93" text-anchor="middle">{name}</text>'
        f'<text class="s" x="{x}" y="116" text-anchor="middle">{role}</text>'
        for i, (x, (name, role)) in enumerate(zip(xs, stops)))
    moves = "".join(f"{a}%{{transform:translateX({x - xs[0]}px)}}" for a, x in
                    (("0%,8", xs[0]), ("20%,28", xs[1]), ("40%,48", xs[2]), ("60%,92", xs[3])))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 156" role="img" aria-label="A subsidy goes from OpenSPP to Payment Hub EE, then Mojaloop, then a bank account in Apache Fineract">
<style>
text{{font-family:ui-sans-serif,-apple-system,"Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:{c["ink"]}}}
.o{{font-size:18px;font-weight:600}}.s{{font-size:15px;fill:{c["soft"]}}}
.x{{animation:x 10s linear infinite}}@keyframes x{{0%,9%{{stroke:{c["gold"]}}}14%,100%{{stroke:{c["edge"]}}}}}
.m{{transform:translateX({xs[3] - xs[0]}px);animation:m 10s ease-in-out infinite}}
@keyframes m{{{moves}93%{{opacity:1}}96%{{opacity:0;transform:translateX({xs[3] - xs[0]}px)}}97%{{opacity:0;transform:none}}100%{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.x,.m{{animation:none}}}}
</style>
<path d="M110 40H736" stroke="{c["edge"]}" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>
{"".join(f'<path d="M{x} 40V62" stroke="{c["edge"]}" stroke-width="2"/><circle cx="{x}" cy="40" r="4" fill="{c["edge"]}"/>' for x in xs)}
{boxes}
<g class="m"><circle cx="110" cy="40" r="16" fill="{c["gold"]}" stroke="{c["bg"]}" stroke-width="3"/><text x="110" y="46" text-anchor="middle" style="font-size:17px;font-weight:700;fill:{c["bg"]}">€</text></g>
</svg>
'''


def main():
    folder = Path(__file__).with_name("cards")
    folder.mkdir(exist_ok=True)
    for key, (repo, line, detail, art) in CARDS.items():
        for theme, c in THEMES.items():
            css, body = art(c)
            (folder / f"{key}-{theme}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{repo}. {line}. {detail}">
<style>
text{{font-family:ui-sans-serif,-apple-system,"Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:{c["ink"]}}}
.t{{font:600 24px ui-serif,Georgia,"Times New Roman",serif}}.s{{font-size:15px;fill:{c["soft"]}}}
.r{{font-size:15px;font-weight:600;fill:{c["red"]}}}.m{{font:18px ui-monospace,Menlo,Consolas,monospace;fill:{c["soft"]}}}.o{{font-size:18px}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{c["bg"]}" stroke="{c["edge"]}" stroke-width="1.5"/>
<g transform="translate(0 6)">{body}</g>
<text class="t" x="30" y="168">{line}</text>
<text class="r" x="30" y="190">{repo}</text>
<text class="s" x="30" y="211">{detail}</text>
</svg>
''')
    for theme, c in THEMES.items():
        (folder / f"play-{theme}.svg").write_text(banner(c))
        (folder / f"payment-{theme}.svg").write_text(payment(c))
    print(f"{len(CARDS) + 2} cards")


if __name__ == "__main__":
    main()
