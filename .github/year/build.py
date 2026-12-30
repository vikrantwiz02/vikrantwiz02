"""Draws assets/year.svg from the pull requests you had merged in the last 52 weeks.

Each column is one day, and its height is the number of pull requests merged that day.
The last seven days are green. Run by .github/workflows/year.yml. Standard library only.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent.parent / "assets" / "year.svg"
WEEKS = 52
X0, Y0 = 266, 462        # front left corner of the grid
A, B = (15.6, -4.5), (9.4, 6.3)  # one week along, one day down
TALL = 205               # height of the busiest day
STEEL = ["#a9b6ff", "#c6cfff", "#e3e8ff", "#ffffff", "#ffe98a", "#ffd60a"]

QUERY = """query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest { mergedAt } }
  }
}"""


def search(q, token):
    dates, after = [], None
    while True:
        body = json.dumps({"query": QUERY, "variables": {"q": q, "after": after}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql", body,
            {"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "year"},
        )
        with urllib.request.urlopen(req, timeout=30) as res:
            data = json.load(res)
        if data.get("errors"):
            sys.exit(f"GitHub returned an error: {data['errors']}")
        page = data["data"]["search"]
        dates += [n["mergedAt"][:10] for n in page["nodes"] if n.get("mergedAt")]
        if not page["pageInfo"]["hasNextPage"]:
            return dates
        after = page["pageInfo"]["endCursor"]


def fetch(user, token, start, today):
    """GitHub search stops at 1,000 results, so ask for four weeks at a time."""
    dates, a = [], start
    while a <= today:
        b = min(a + dt.timedelta(days=27), today)
        dates += search(f"is:pr is:merged is:public author:{user} merged:{a}..{b}", token)
        a = b + dt.timedelta(days=1)
    return dates


def write(s, x, y, font, fill):
    out = []
    for c in s:
        g = font[c]
        if g["d"]:
            out.append(f'<path transform="translate({x:.1f} {y})" fill="{fill}" d="{g["d"]}"/>')
        x += g["w"]
    return "".join(out)


def shade(c, k):
    v = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * k + b * (1 - k)):02x}" for x, b in zip(v, (22, 12, 84)))  # shadows lean indigo


def poly(pts, fill, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}Z" fill="{fill}"{extra}/>'


def column(i, j, h, colour):
    """A box at week i, day j. The gap leaves the board visible between boxes."""
    g = .13
    at = lambda u, v, z: (X0 + (i + u) * A[0] + (j + v) * B[0], Y0 + (i + u) * A[1] + (j + v) * B[1] - z)
    lo, hi = g, 1 - g
    top = [at(lo, lo, h), at(hi, lo, h), at(hi, hi, h), at(lo, hi, h)]
    out = ""
    if h > 2:
        out += poly([at(lo, lo, h), at(lo, hi, h), at(lo, hi, 0), at(lo, lo, 0)], shade(colour, .46))
        out += poly([at(lo, hi, h), at(hi, hi, h), at(hi, hi, 0), at(lo, hi, 0)], shade(colour, .7))
    return out + poly(top, colour), top


def draw(dates, today):
    start = today - dt.timedelta(days=WEEKS * 7 - 1)
    count = {}
    for d in dates:
        k = (dt.date.fromisoformat(d) - start).days
        if 0 <= k < WEEKS * 7:
            count[k] = count.get(k, 0) + 1
    total, peak = sum(count.values()), max(count.values(), default=1)
    week = sum(v for k, v in count.items() if k >= WEEKS * 7 - 7)
    grid = ""
    for i in reversed(range(WEEKS)):  # far to near
        cells, tops = "", ""
        for j in range(7):
            k = i * 7 + j
            n = count.get(k, 0)
            if not n:
                cells += column(i, j, 0, "#2a1b7a")[0]
                continue
            f = (n / peak) ** .72
            c = "#3dffd0" if k >= WEEKS * 7 - 7 else STEEL[min(5, int(f * 6))]
            box, top = column(i, j, 7 + f * (TALL - 7), c)
            cells += f'<g class="up" style="animation-delay:{i * 26 + j * 18}ms">{box}</g>'
            tops += poly(top, "#ffffff")
        grid += f"<g>{cells}" + (f'<g class="scan" style="animation-delay:{1900 + i * 45}ms">{tops}</g>' if tops else "") + "</g>"
    months, seen = "", None
    font = json.loads((HERE / "glyphs.json").read_text())
    for i in range(WEEKS - 1):
        d = start + dt.timedelta(days=i * 7)
        if d.month != seen:
            if seen is not None or d.day <= 7:
                x, y = X0 + i * A[0] + 9.1 * B[0], Y0 + i * A[1] + 9.1 * B[1] + 6
                months += f'<g transform="matrix(.961 -.277 .5 .87 {x:.1f} {y:.1f})">{write(d.strftime("%b"), 0, 0, font["small"], "#d6ccff")}</g>'
            seen = d.month
    many = lambda n: f"{n:,} pull request" + ("" if n == 1 else "s")
    svg = (HERE / "template.svg").read_text()
    for key, val in {
        "GRID": grid, "MONTHS": months, "TOTAL": f"{total:,}",
        "LINE1": write(f"{many(total)} merged in 12 months", 58, 262, font["text"], "#ffffff"),
        "LINE2": write(f"{week} this week", 80, 294, font["text"], "#7dffe0"),
    }.items():
        svg = svg.replace("{{" + key + "}}", val)
    OUT.write_text(svg)
    print(f"Drew {total} merged pull requests, {week} from this week, busiest day {peak}")


if __name__ == "__main__":
    now = dt.datetime.now(dt.timezone.utc).date()
    draw(fetch(os.environ["PROFILE_USER"], os.environ["GITHUB_TOKEN"], now - dt.timedelta(days=WEEKS * 7 - 1), now), now)
