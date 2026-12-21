"""Build the three static figures for the README from the notebook data."""

from bisect import bisect_right
from collections import Counter, defaultdict
from html import escape
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent / "public_data"
INK = "#162f3b"
MUTED = "#4d6065"
TEAL = "#08675f"
OCHRE = "#edae57"
DC = "#276ca1"
MARVEL = "#bf4939"
PAPER = "#f8f7f2"


def load(filename):
    with (ROOT / filename).open(encoding="utf-8") as source:
        return json.load(source)


class Figure:
    def __init__(self, title, description, height):
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" '
            f'width="960" height="{height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="desc">{escape(description)}</desc>',
            f'<rect width="960" height="{height}" rx="12" fill="{PAPER}"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
        ]

    def text(self, x, y, content, size=18, color=INK, anchor="start", bold=False):
        weight = 700 if bold else 400
        self.lines.append(
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(content))}</text>'
        )

    def rect(self, x, y, w, h, color, alpha=1, radius=0):
        self.lines.append(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'fill="{color}" opacity="{alpha:.3f}" rx="{radius}"/>'
        )

    def save(self, name):
        (OUT / name).write_text("\n".join(self.lines + ["</g>", "</svg>", ""]), encoding="utf-8")


def county_map(fig, totals):
    # Preserve the county boundaries at preview scale. Use a standard parallel of 45°N.
    counties = load("visualization_2_geocounties.json")
    rings = {}
    for county in counties:
        g = county["geometry"]
        polygons = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        rings[county["NAME"]] = [ring for polygon in polygons for ring in polygon]
    assert set(rings) == set(totals)
    lon, lat = zip(*(p for shape in rings.values() for ring in shape for p in ring))
    mid_x, mid_y = (max(lon) + min(lon)) / 2, (max(lat) + min(lat)) / 2
    factor = math.cos(math.radians(45))
    scale = min(343 / ((max(lon) - min(lon)) * factor), 242 / (max(lat) - min(lat)))

    def project(x, y):
        return (round(215 + (x - mid_x) * scale * factor, 1),
                round(176 - (y - mid_y) * scale, 1))

    colors = ("#d4e6e1", "#91cabb", "#43998c", "#075751")
    fig.text(26, 35, "Vendor payments by county", 22, bold=True)
    for name, shape in sorted(rings.items()):
        commands = []
        for ring in shape:
            points = []
            for point in ring:
                x, y = project(*point)
                if not points or math.dist((x, y), points[-1]) >= 0.7:
                    points.append((x, y))
            if len(points) > 2:
                commands.append("M" + " ".join(f"{x},{y}" for x, y in points) + "Z")
        tone = colors[bisect_right((100_000, 1_000_000, 10_000_000), totals[name])]
        fig.lines.append(
            f'<path d="{"".join(commands)}" fill-rule="evenodd" fill="{tone}" '
            f'stroke="{PAPER}" stroke-width="0.75" stroke-linejoin="round">'
            f'<title>{escape(name)} · ${totals[name]:,.0f}</title></path>'
        )
    for i, label in enumerate(["Under $100K", "$100K to $1M", "$1M to $10M", "$10M or more"]):
        x, y = 28 + 193 * (i % 2), 309 + 26 * (i // 2)
        fig.rect(x, y, 20, 16, colors[i], radius=2)
        fig.text(x + 29, y + 14, label, 17, MUTED)


def spending():
    vendors = load("visualization_2_vendors.json")
    totals = Counter()
    for row in vendors:
        if row["Layer"] == "County":
            totals[row["Name"]] += row["Expenditures"]

    by_agency = defaultdict(Counter)
    for row in load("visualization_1_data.json"):
        by_agency[row["Agency"]][row["Contract"]] += round(row["PR Amt"] * 100)
    assert len(totals) == 83 and len(by_agency) == 30
    fig = Figure(
        "Two views of Michigan expenditures",
        "Payments to vendors in 83 counties and the contract mix of three agencies. "
        "The county and agency files cover different sets of payments.", 372
    )
    county_map(fig, totals)
    fig.rect(418, 27, 1, 318, "#c5d2cc")
    fig.text(454, 35, "Spending by agency", 22, bold=True)
    for x, shade, name in [(454, TEAL, "On contract"), (619, OCHRE, "Off contract")]:
        fig.rect(x, 57, 21, 16, shade, radius=2)
        fig.text(x + 30, 71, name, 17, MUTED)
    for i, label in enumerate(["Corrections", "Health and Human Services", "Transportation"]):
        parts = by_agency[label]
        amount = sum(parts.values())
        contract = parts["On-contract expenditures"]
        assert amount == contract + parts["Non-contract expenditures"]
        y = 119 + i * 90
        fig.text(454, y, label, 19)
        fig.text(929, y, f"${amount / 1e8:.1f}M", 19, anchor="end", bold=True)
        width = 475 * amount / 35_000_000_000  # common scale to $350 million, in cents
        on = width * contract / amount
        fig.rect(454, y + 11, on, 34, TEAL)
        fig.rect(454 + on, y + 11, width - on, 34, OCHRE)
        fig.text(466, y + 34, f"{contract / amount:.0%}", 18, "white", bold=True)
        fig.text(454 + (width + on) / 2, y + 34, f"{1 - contract / amount:.0%}",
                 17, INK, "middle", bold=True)
    fig.save("michigan.svg")


def palette():
    data = load("altair-data-724214a784ef45cf9a03eca5e57617a7.json")
    seasons = defaultdict(set)
    counts = Counter()
    colors = {}
    for row in data:
        season, paint = int(row["Season"]), row["Paint"]
        seasons[season].add(row["Thumbnail"])
        if row["Prevalence"] > 0:
            counts[season, paint] += 1
        colors[paint] = row["Color"]
    assert len(seasons) == 31 and sum(map(len, seasons.values())) == 381
    assert max(s for s in seasons if counts[s, "burnt umber"]) == 6
    assert min(s for s in seasons if counts[s, "dark sienna"]) == 7
    fig = Figure(
        "Bob Ross’s palette across 31 seasons",
        "For nine paints, a deeper color means a larger share of the paintings in a "
        "season used that paint. Burnt umber ends at season 6. Dark sienna starts at 7.", 365
    )
    fig.text(26, 35, "Paints in The Joy of Painting", 22, bold=True)
    fig.text(935, 35, "Share of paintings in each season", 17, MUTED, "end")
    paints = ["burnt umber", "dark sienna", "midnight black", "alizarin crimson",
              "bright red", "yellow ochre", "sap green", "phthalo green", "prussian blue"]
    for i, paint in enumerate(paints):
        y = 85 + 27 * i
        fig.text(26, y + 17, paint.capitalize(), 17, bold=i < 2)
        for season in range(1, 32):
            x = 177 + 24.5 * (season - 1)
            if i == 0 and season in [1, 6, 7, 10, 15, 20, 25, 31]:
                fig.text(x + 10.5, 69, season, 16, MUTED, "middle", season in (6, 7))
            fraction = counts[season, paint] / len(seasons[season])
            fig.rect(x, y, 21, 21, "#e5e5dd", radius=2)
            if fraction:
                fig.rect(x, y, 21, 21, colors[paint], fraction, radius=2)
    fig.text(26, 69, "Season", 16, MUTED)
    fig.text(26, 349, "Read across a row to follow one paint.", 17, MUTED)
    for i in range(5):
        x = 533 + i * 82
        fig.rect(x, 333, 19, 19, "#e5e5dd", radius=2)
        fig.rect(x, 333, 19, 19, colors["prussian blue"], i / 4, radius=2)
        fig.text(x + 25, 349, f"{i * 25}%", 16, MUTED)
    fig.save("palette.svg")


def debuts():
    data = load("altair-data-fb3f5fa205f4481ca029c6794db6019c.json")
    yearly = Counter((row["publisher"], int(row["YEAR"])) for row in data)
    assert len(data) == 22_388
    assert min(y for _, y in yearly) == 1935 and max(y for _, y in yearly) == 2013
    fig = Figure(
        "New comic book characters by year, 1935–2013",
        "DC peaks in 2006 with 303 debuts. Marvel peaks in 1993 with 554. "
        "The two plots use the same vertical scale.", 321
    )
    for offset, (publisher, color) in enumerate([("DC", DC), ("Marvel", MARVEL)]):
        x0 = 62 + 476 * offset
        fig.text(x0, 39, publisher, 24, color, bold=True)
        annual = {year: yearly[publisher, year] for year in range(1935, 2014)}
        peak = max(annual, key=annual.get)
        fig.text(x0 + 390, 38, f"{annual[peak]} debuts in {peak}", 19, anchor="end", bold=True)
        for val in range(0, 601, 200):
            y = 267 - val / 3
            fig.text(x0 - 12, y + 5, val, 16, MUTED, "end")
            fig.rect(x0, y, 395, 1, "#abbfbd" if not val else "#d7dfda")
        for year, n in annual.items():
            x = x0 + 5 * (year - 1935)
            if year in (1940, 1960, 1980, 2000, 2013):
                fig.text(x + 2, 297, year, 16, MUTED, "middle")
            if n:
                fig.rect(x, 267 - n / 3, 4, n / 3, color, 1 if year == peak else 0.8)
            if year == peak:
                fig.lines.append(f'<circle cx="{x+2}" cy="{267-n/3:.1f}" r="5" fill="{color}"/>')
    fig.save("comics.svg")


if __name__ == "__main__":
    if not ROOT.is_dir():
        raise SystemExit("Clone jqwhite/public_data next to this repository to rebuild the figures.")
    spending()
    palette()
    debuts()
