#!/usr/bin/env python3
"""Draw the header of the profile: NSGA-II looking for an efficient frontier.

Every point is a portfolio of eight made-up assets. The run minimises risk and
maximises return, and the SVG replays a few of its generations. The seed is the
ISO week, so the market and the run change every Monday. Standard library only.

Visitors can play against it on the page in docs/, which reads docs/market.json. To
get on the ranking they open an issue: one titled "play A40 C60" is a portfolio, and
it is scored by its return per unit of risk against the best one the run found.

    python3 hero/hero.py                          redraw this week
    PLAYER=ada PLAY="play A40 C60" python3 hero/hero.py    add a play first
"""
import datetime
import json
import math
import os
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
NAMES = ["Alhambra Tiles", "Broadband Goats", "Churros Overnight", "Darro Submarines",
         "Elvira Umbrellas", "Flamenco Cloud", "Granada Fruit", "Haunted Hostels"]
LETTERS = "ABCDEFGH"
ASSETS, POPULATION = len(NAMES), 64
SNAPSHOTS = [0, 2, 5, 10, 18, 30, 50, 90]
SECONDS = 9
W, H = 1000, 400
PLOT = (560, 48, 964, 330)  # left, top, right, bottom
THEMES = {
    "dark": dict(ink="#f0ede6", soft="#9aa4b0", line="#39424e", seed="#f0526d", front="#f3b562", you="#6cb6ff"),
    "light": dict(ink="#1c2128", soft="#59636e", line="#d0d5db", seed="#c02643", front="#b86e00", you="#0969da"),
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
    """Return the objectives at each snapshot, and the last population."""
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
    return history, pop


def draw(history, seed, c, plays):
    points = [p for snap in history for p in snap] + [p["at"] for p in plays]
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
    players, labels = [], []
    for i, play in enumerate(plays[:12]):
        x, y = place(play["at"])
        players.append(f'<circle class="u" cx="{x}" cy="{y}" r="6"/>')
        if i < 3:
            end = x > right - 130
            line = y + 16
            while any(abs(line - other) < 17 for other in labels):
                line += 4
            labels.append(line)
            players.append(f'<text class="h" x="{x + (-11 if end else 11)}" y="{line}" '
                           f'text-anchor="{"end" if end else "start"}">{play["player"][:16]}</text>')
    frontier = " ".join(f"{x},{y}" for x, y in paths[-1])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Ismael Sallami Moreno. Two degrees, one habit: finding the best trade-off.</title>
<desc id="d">A cloud of random portfolios evolves with NSGA-II until it settles on the efficient frontier between risk and return.</desc>
<style>
text{{font-family:ui-sans-serif,-apple-system,"Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:{c["ink"]}}}
.n{{font:600 54px/1 ui-serif,Georgia,"Times New Roman",serif;letter-spacing:-1px}}
.b{{font-size:25px}}.s{{font-size:15px;fill:{c["soft"]}}}
.u{{fill:none;stroke:{c["you"]};stroke-width:3}}.h{{font-size:15px;font-weight:600;fill:{c["you"]}}}
.a{{stroke:{c["line"]};stroke-width:1.5;fill:none}}
.p{{fill:{c["seed"]};fill-opacity:.85;animation:{SECONDS}s ease-in-out both}}
.g{{animation:{SECONDS}s linear both}}
.f{{fill:none;stroke:{c["front"]};stroke-width:16;stroke-opacity:.38;stroke-linejoin:round;stroke-linecap:round;animation:f {SECONDS}s linear both}}
.w{{animation:f {SECONDS}s linear both}}
@keyframes f{{0%,88%{{opacity:0}}100%{{opacity:1}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{.p,.g,.f,.w{{animation:none!important}}}}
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
<g class="w">{"".join(players)}</g>
</svg>
'''


def ratio(point):
    """Return per unit of risk."""
    return -point[1] / point[0]


def ten_coins(w):
    """Round a portfolio to ten coins, giving the spare ones to the largest remainders."""
    exact = [10 * x for x in normalise(w)]
    coins = [int(x + 1e-9) for x in exact]
    for i in sorted(range(ASSETS), key=lambda i: coins[i] - exact[i])[:10 - sum(coins)]:
        coins[i] += 1
    return [c / 10 for c in coins]


def fair(best, mu, cov):
    """A good market: mixing is worth it, and moving one coin can beat the run."""
    target = ratio(evaluate(best, mu, cov))
    alone = [ratio(evaluate([float(i == j) for j in range(ASSETS)], mu, cov)) for i in range(ASSETS)]
    moved = [[w + (j == b) / 10 - (j == a) / 10 for j, w in enumerate(best)]
             for a in range(ASSETS) if best[a] for b in range(ASSETS) if a != b]
    return max(alone) < 0.9 * target and max(ratio(evaluate(w, mu, cov)) for w in moved) > 1.001 * target


def this_week(seed):
    """Draw markets until one is fair, and run NSGA-II on it."""
    for attempt in range(500):
        rng = random.Random(f"{seed}.{attempt}")
        mu, cov = market(rng)
        history, population = nsga2(rng, mu, cov)
        # Visitors play with ten coins, so the best portfolio of the run does too.
        best = ten_coins(population[max(range(POPULATION), key=lambda i: ratio(history[-1][i]))])
        if fair(best, mu, cov):
            break
    return mu, cov, history, best


def read_play(text, mu, cov):
    """Turn "play A40 C60" into a scored portfolio, or None if there is nothing to read."""
    weights = [0.0] * ASSETS
    for letter, amount in re.findall(r"\b([A-Ha-h])\s*[:=]?\s*(\d{1,3})\b", text[:200]):
        weights[LETTERS.index(letter.upper())] += int(amount)
    if not sum(weights):
        return None
    weights = ten_coins(weights)
    mix = " ".join(f"{a}{w * 100:.0f}" for a, w in zip(LETTERS, weights) if w)
    return {"mix": mix, "at": evaluate(weights, mu, cov)}


def replace_block(text, name, block):
    start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
    head, rest = text.split(start, 1)
    return f"{head}{start}\n{block}\n{end}{rest.split(end, 1)[1]}"


def main():
    year, week, _ = datetime.date.today().isocalendar()
    seed = year * 100 + week
    mu, cov, history, best = this_week(seed)
    target = ratio(evaluate(best, mu, cov))

    board = HERE / "plays.json"
    state = json.loads(board.read_text()) if board.exists() else {}
    if state.get("seed") != seed:
        champions = state.get("champions", [])
        if state.get("plays"):
            top = state["plays"][0]
            champions.append({"seed": state["seed"], "player": top["player"], "score": top["score"]})
        state = {"seed": seed, "plays": [], "champions": champions}

    player, text = os.environ.get("PLAYER", ""), os.environ.get("PLAY", "")
    if re.fullmatch(r"[A-Za-z0-9-]{1,39}", player):
        play = read_play(text, mu, cov)
        if play is None:
            reply = ("I could not read a portfolio in that title. Try something like "
                     "`play A40 C60`: a letter from A to H and how much goes there.")
        else:
            play |= {"player": player, "score": round(100 * ratio(play["at"]) / target, 1)}
            old = next((p for p in state["plays"] if p["player"] == player), None)
            if old is None or play["score"] > old["score"]:
                state["plays"] = [p for p in state["plays"] if p is not old] + [play]
            state["plays"].sort(key=lambda p: -p["score"])
            place = [p["player"] for p in state["plays"]].index(player) + 1
            verdict = ("You beat the algorithm." if ratio(play["at"]) > target * 1.000001 else
                       "You tied with the algorithm." if ratio(play["at"]) > target * 0.999999 else
                       "The algorithm is still ahead.")
            reply = (f"**{play['score']}%** with `{play['mix']}`. {verdict}\n\n"
                     f"Expected return {-play['at'][1]:.1%}, risk {play['at'][0]:.1%}. "
                     f"Your best play is number {place} this week, and it will show up on "
                     f"[the chart](https://github.com/Ismael-Sallami) in a few minutes. "
                     f"Play as often as you like, only your best one counts.")
        if os.environ.get("REPLY"):
            Path(os.environ["REPLY"]).write_text(reply)
    board.write_text(json.dumps(state, indent=1) + "\n")

    for name, colours in THEMES.items():
        (HERE / f"{name}.svg").write_text(draw(history, seed, colours, state["plays"]))
    (HERE.parent / "docs" / "market.json").write_text(json.dumps({
        "seed": seed, "names": NAMES, "mu": mu, "cov": cov, "front": sorted(history[-1]),
        "best": best, "plays": state["plays"][:5]}) + "\n")
    if state["plays"]:
        ranking = "\n".join(["| | Player | Portfolio | Score |", "|--:|:--|:--|--:|"] + [
            f"| {i} | [{p['player']}](https://github.com/{p['player']}) | `{p['mix']}` | {p['score']}% |"
            for i, p in enumerate(state["plays"][:5], 1)])
    else:
        ranking = "Nobody has played this week yet. First place is free."
    if state["champions"]:
        last = state["champions"][-1]
        ranking += f"\n\nLast champion: [{last['player']}](https://github.com/{last['player']}), {last['score']}%."
    readme = HERE.parent / "README.md"
    page = readme.read_text()
    readme.write_text(replace_block(page, "ranking", ranking))
    print(f"seed {seed}: {len(state['plays'])} plays")


if __name__ == "__main__":
    main()
