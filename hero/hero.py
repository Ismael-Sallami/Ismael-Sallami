#!/usr/bin/env python3
"""Draw the header of the profile: NSGA-II looking for an efficient frontier.

Every point is a portfolio of eight made-up assets. The run minimises risk and
maximises return, and the SVG replays a few of its generations. The seed is the
ISO week, so the market and the run change every Monday. Standard library only.

    python3 hero/hero.py            this week's run
    python3 hero/hero.py 202652     any other seed
"""
import datetime
import math
import random
import sys
from pathlib import Path

ASSETS, POPULATION = 8, 64
SNAPSHOTS = [0, 2, 5, 10, 18, 30, 50, 90]
SECONDS = 9
W, H = 1000, 400
PLOT = (560, 48, 964, 330)  # left, top, right, bottom
THEMES = {
    "dark": dict(ink="#f0ede6", soft="#9aa4b0", line="#39424e", seed="#f0526d", front="#f3b562"),
    "light": dict(ink="#1c2128", soft="#59636e", line="#d0d5db", seed="#c02643", front="#b86e00"),
}


def market(rng):
    """Expected returns and a one-factor covariance matrix."""
    vol = [0.05 + 0.25 * i / (ASSETS - 1) + rng.uniform(-0.015, 0.015) for i in range(ASSETS)]
    mu = [0.02 + 0.3 * v + rng.uniform(-0.045, 0.045) for v in vol]
    beta = [rng.uniform(0.25, 0.65) for _ in range(ASSETS)]
    cov = [[vol[i] * vol[j] * (1 if i == j else beta[i] * beta[j]) for j in range(ASSETS)]
           for i in range(ASSETS)]
    return mu, cov


def normalise(w):
    w = [max(0.0, x) for x in w]
    total = sum(w)
    return [x / total for x in w] if total else [1 / len(w)] * len(w)


def evaluate(w, mu, cov):
    """Both objectives to minimise: risk and minus the return."""
    var = sum(w[i] * w[j] * cov[i][j] for i in range(ASSETS) for j in range(ASSETS))
    return math.sqrt(var), -sum(a * b for a, b in zip(w, mu))


def dominates(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a != b


def fronts(objs):
    beats = [[j for j, b in enumerate(objs) if dominates(a, b)] for a in objs]
    beaten_by = [0] * len(objs)
    for row in beats:
        for j in row:
            beaten_by[j] += 1
    current = [i for i, n in enumerate(beaten_by) if n == 0]
    while current:
        yield current
        following = []
        for i in current:
            for j in beats[i]:
                beaten_by[j] -= 1
                if beaten_by[j] == 0:
                    following.append(j)
        current = following


def crowding(front, objs):
    distance = dict.fromkeys(front, 0.0)
    for m in (0, 1):
        order = sorted(front, key=lambda i: objs[i][m])
        spread = objs[order[-1]][m] - objs[order[0]][m] or 1
        distance[order[0]] = distance[order[-1]] = math.inf
        for a, b, c in zip(order, order[1:], order[2:]):
            distance[b] += (objs[c][m] - objs[a][m]) / spread
    return distance


def nsga2(rng, mu, cov):
    """Return the objectives of the population at each snapshot."""
    pop = [normalise([rng.expovariate(1) ** 2 for _ in range(ASSETS)]) for _ in range(POPULATION)]
    objs = [evaluate(w, mu, cov) for w in pop]
    rank = {i: (r, 0) for r, front in enumerate(fronts(objs)) for i in front}
    history = [objs]
    for generation in range(1, SNAPSHOTS[-1] + 1):
        def pick():
            return pop[min(rng.sample(range(POPULATION), 2), key=lambda i: rank[i])]

        children = []
        for _ in range(POPULATION):
            a, b, mix = pick(), pick(), rng.uniform(-0.25, 1.25)
            child = [mix * x + (1 - mix) * y for x, y in zip(a, b)]
            children.append(normalise(
                [x + rng.gauss(0, 0.07) if rng.random() < 0.25 else x for x in child]))
        everyone = pop + children
        scores = objs + [evaluate(w, mu, cov) for w in children]
        chosen, rank = [], {}
        for r, front in enumerate(fronts(scores)):
            distance = crowding(front, scores)
            front.sort(key=lambda i: -distance[i])
            for i in front[:POPULATION - len(chosen)]:
                rank[len(chosen)] = (r, -distance[i])
                chosen.append(i)
            if len(chosen) == POPULATION:
                break
        pop, objs = [everyone[i] for i in chosen], [scores[i] for i in chosen]
        if generation in SNAPSHOTS:
            history.append(objs)
    return history


def draw(history, seed, c):
    points = [p for snap in history for p in snap]
    x0, x1 = min(p[0] for p in points), max(p[0] for p in points)
    y0, y1 = min(-p[1] for p in points), max(-p[1] for p in points)
    left, top, right, bottom = PLOT

    def place(p):
        x = left + 18 + (p[0] - x0) / (x1 - x0) * (right - left - 36)
        y = bottom - 18 - (-p[1] - y0) / (y1 - y0) * (bottom - top - 36)
        return round(x, 1), round(y, 1)

    # Sorting by risk keeps each dot close to its previous place between snapshots.
    paths = [[place(p) for p in sorted(snap)] for snap in history]
    # The run takes the first 88 % of the animation; the frontier is drawn at the end.
    stops = [round(6 + 82 * i / (len(SNAPSHOTS) - 1), 1) for i in range(len(SNAPSHOTS))]
    css, dots, counter = [], [], []
    for k in range(POPULATION):
        frames = "".join(f"{s}%{{transform:translate({x}px,{y}px)}}"
                         for s, (x, y) in zip(stops, (p[k] for p in paths)))
        x, y = paths[-1][k]
        css.append(f"@keyframes p{k}{{0%{{transform:translate({paths[0][k][0]}px,"
                   f"{paths[0][k][1]}px)}}{frames}}}")
        dots.append(f'<circle class="p" r="4.6" style="transform:translate({x}px,{y}px);'
                    f'animation-name:p{k}"/>')
    for i, generation in enumerate(SNAPSHOTS):
        start = 0 if i == 0 else stops[i]
        end = stops[i + 1] if i + 1 < len(stops) else 100
        last = i + 1 == len(stops)
        if last:
            css.append(f"@keyframes g{i}{{0%,{start - .1:.1f}%{{opacity:0}}{start}%,100%{{opacity:1}}}}")
        else:
            before = "" if i == 0 else f"0%,{start - .1:.1f}%{{opacity:0}}"
            css.append(f"@keyframes g{i}{{{before}{start}%,{end - .1:.1f}%{{opacity:1}}"
                       f"{end}%,100%{{opacity:0}}}}")
        counter.append(f'<text class="s g" x="{right}" y="{top - 14}" text-anchor="end" '
                       f'style="opacity:{int(last)};animation-name:g{i}">generation {generation}</text>')
    frontier = " ".join(f"{x},{y}" for x, y in paths[-1])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Ismael Sallami Moreno. Two degrees, one habit: finding the best trade-off.</title>
<desc id="d">A cloud of random portfolios evolves with NSGA-II until it settles on the efficient frontier between risk and return.</desc>
<style>
text{{font-family:ui-sans-serif,-apple-system,"Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:{c["ink"]}}}
.n{{font:600 54px/1 ui-serif,Georgia,"Times New Roman",serif;letter-spacing:-1px}}
.b{{font-size:25px}}.s{{font-size:15px;fill:{c["soft"]}}}
.a{{stroke:{c["line"]};stroke-width:1.5;fill:none}}
.p{{fill:{c["seed"]};fill-opacity:.85;animation:{SECONDS}s ease-in-out both}}
.g{{animation:{SECONDS}s linear both}}
.f{{fill:none;stroke:{c["front"]};stroke-width:16;stroke-opacity:.38;stroke-linejoin:round;stroke-linecap:round;animation:f {SECONDS}s linear both}}
@keyframes f{{0%,88%{{opacity:0}}100%{{opacity:1}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{.p,.g,.f{{animation:none!important}}}}
</style>
<text class="n" x="36" y="146">Ismael</text>
<text class="n" x="36" y="206">Sallami Moreno</text>
<text class="b" x="38" y="262">Two degrees, one habit:</text>
<text class="b" x="38" y="295">finding the best trade-off.</text>
<path class="a" d="M{left} {top}V{bottom}H{right}"/>
<text class="s" x="{left}" y="{top - 14}">return</text>
<text class="s" x="{right}" y="{bottom + 24}" text-anchor="end">risk</text>
<text class="s" x="{left}" y="{bottom + 24}">NSGA-II, run {seed}</text>
{"".join(counter)}
<polyline class="f" points="{frontier}"/>
{"".join(dots)}
</svg>
'''


def main():
    year, week, _ = datetime.date.today().isocalendar()
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else year * 100 + week
    rng = random.Random(seed)
    history = nsga2(rng, *market(rng))
    for name, colours in THEMES.items():
        Path(__file__).with_name(f"{name}.svg").write_text(draw(history, seed, colours))
    print(f"seed {seed}: {len(history)} snapshots")


if __name__ == "__main__":
    main()
