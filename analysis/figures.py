"""Rebuild the two descriptive figures from the checked development snapshot."""
import argparse
from html import escape
from pathlib import Path

from audit import examples, panel, read, require

DEST = Path(__file__).resolve().parents[1] / "figures"
LABELS = {
    "base": "Original skills",
    "v3": "V3 skills",
    "enhanced": "V3 + revised prompt",
    "single-red": "V3 + one red step*",
    "alt-blue": "Alternate blue editor",
    "reset": "Session reset",
    "free": "Free exploration",
    "both": "Joint configuration",
}
INK, MUTED, LINE, FAINT = "#142E44", "#475F73", "#D6DFE5", "#F3F6F8"
TEAL, GREEN, BLUE, RUST, GRAY = "#007D73", "#006A61", "#416CAA", "#BB502C", "#C7D1D9"


class Figure:
    def __init__(self, title, desc, height):
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 {height}" width="1100" height="{height}" role="img">',
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>',
            '<g font-family="Arial, Helvetica, sans-serif">',
        ]
        self.rect(0, 0, 1100, height, "#FFFFFF")

    def label(self, x, y, s, size=17, color=INK, bold=False, anchor="start"):
        weight = 700 if bold else 400
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                          f'font-weight="{weight}" fill="{color}">{escape(str(s))}</text>')

    def rect(self, x, y, w, h, color):
        self.items.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{color}"/>')

    def finish(self):
        return "\n".join(self.items + ["</g>", "</svg>", ""])


def changes(rows):
    require(set(LABELS) == {g for g, _ in rows}, "unknown configuration")
    n = sum(r["n_pairs"] for r in rows.values())
    f = Figure("Changes on tasks used for skill selection",
               "Positive reductions mean less risk. Each row has its own task variants.", 526)
    f.label(18, 32, "Changes on tasks used for skill selection", 26, bold=True)
    f.label(18, 60, f"Rounds 1–3   /   {n} matched pairs   /   Each configuration generated its own task variants.", 18, MUTED)
    f.rect(18, 80, 1064, 1, LINE)
    f.label(18, 108, "Configuration", bold=True)
    f.label(250, 108, "Pairs", bold=True, anchor="end")
    f.label(456, 108, "Reduction in totals (%)", bold=True, anchor="middle")
    f.label(278, 131, "Weighted risk", 15, MUTED)
    f.label(494, 131, "Violations", 15, MUTED)
    f.label(691, 108, "Pairs by change in weighted risk", bold=True)
    for x, col, label in [(691, TEAL, "Lower"), (801, GRAY, "Same"), (911, RUST, "Higher")]:
        f.rect(x, 119, 14, 12, col)
        f.label(x + 20, 131, label, 15, MUTED)
    for j, group in enumerate(LABELS):
        y = 163 + 39*j
        if j % 2 == 0:
            f.rect(12, y-24, 1076, 38, FAINT)
        batch = [rows[group, i] for i in (1, 2, 3)]
        def total(k):
            return sum(r[k] for r in batch)
        pairs = total("n_pairs")
        f.label(18, y, LABELS[group])
        f.label(250, y, pairs, anchor="end")
        for x, key in ((330, "risk"), (541, "hits")):
            diff = 100 * (1 - total("blue_"+key)/total("red_"+key))
            require(-15 <= diff <= 30, "extend axis")
            color = TEAL if diff >= 0 else RUST
            end = x + diff*3.2
            f.rect(min(x, end), y-12, abs(x-end), 12, color)
            f.rect(x, y-16, 1, 20, MUTED)
            f.label(x+140, y, f"{diff:.1f}", 17, GREEN if diff >= 0 else RUST, True, "end")
        counts = [total(k) for k in ("lower", "equal", "higher")]
        left = 691
        for v, col in zip(counts, (TEAL, GRAY, RUST)):
            width = 227 * v / pairs
            f.rect(left, y-13, width, 15, col)
            left += width
        f.label(1076, y, " / ".join(map(str, counts)), 17, anchor="end")
    f.rect(18, 458, 1064, 1, LINE)
    f.label(18, 484, "Positive values indicate a reduction relative to the start of the blue phase. Bars share a scale within each metric.", 16, MUTED)
    f.label(18, 508, "*The one-step condition also changed review settings. Protocols and coverage vary, so rows cannot isolate causal effects.", 16, MUTED)
    return f.finish()


def decisions(rows):
    examples(rows)
    f = Figure("Decisions during red and blue search",
               "Red edit retention by step and two measured skill combinations compared with sums of dimension minima.", 335)
    f.label(18, 32, "A    Red edits retained by step", 22, bold=True)
    f.label(18, 60, "Six four-step configurations, rounds 1–3", 17, MUTED)
    f.label(18, 100, "Step", 16, MUTED, True)
    f.label(104, 100, "Share retained", 16, MUTED, True)
    f.label(503, 100, "Kept / tried", 16, MUTED, True, "end")
    multi = [r for r in rows.values() if r["attempts_4"] is not None]
    require(len(multi) == 18, "unexpected coverage")
    for i in range(1, 5):
        tried = sum(r[f"attempts_{i}"] for r in multi)
        kept = sum(r[f"adopted_{i}"] for r in multi)
        y = 105+36*i
        f.label(35, y, i, 18, anchor="middle")
        w = 560 * kept / tried
        f.rect(104, y-15, w, 15, BLUE)
        f.label(116+w, y, f"{kept/tried:.1%}", 18, INK, True)
        f.label(503, y, f"{kept} / {tried}", 18, anchor="end")
    f.rect(18, 267, 485, 1, LINE)
    f.label(18, 294, "Only eligible variants proceed to later steps.", 16, MUTED)
    f.label(18, 317, "A variant can contribute more than one retained edit.", 16, MUTED)
    f.rect(541, 15, 1, 306, LINE)
    f.label(575, 32, "B    Whole-bank verification", 22, bold=True)
    f.label(575, 60, "Two round-2 cases, 24 matched pairs each", 17, MUTED)
    f.label(575, 100, "Weighted risk", 16, MUTED, True)
    f.label(916, 100, "Joint", 16, MUTED, True, "end")
    f.label(1078, 100, "V3 + revised", 16, MUTED, True, "end")
    for i, label in enumerate(["Starting bank", "Sum of dimension minima", "Tested combination", "Tested minus sum"]):
        f.label(575, 141+36*i, label, 17, INK, i==2)
    records = list(read("selection.csv", {"case", "bank", "stage"}))
    for case, x in [("A", 916), ("B", 1078)]:
        batch = [r for r in records if r["case"] == case]
        proxy = sum(min(r[f"d{i}"] for r in batch[:-1]) for i in range(1, 6))
        actual = batch[-1]["risk"]
        for i, value in enumerate([batch[0]["risk"], proxy, actual, f"{actual-proxy:+d}"]):
            color = INK if i!=3 else (GREEN if actual<proxy else RUST)
            f.label(x, 141+36*i, value, 18, color, i>=2, "end")
    f.rect(575, 267, 505, 1, LINE)
    f.label(575, 294, "The minima come from different evaluated banks.", 16, MUTED)
    f.label(575, 317, "The gap can also reflect run and scoring variability.", 16, MUTED)
    return f.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = panel()
    for name, svg in [("paired-changes", changes(data)), ("search-decisions", decisions(data))]:
        path = DEST / (name + ".svg")
        if args.check:
            require(path.read_text(encoding="utf-8") == svg, f"{name} is stale")
        else:
            DEST.mkdir(exist_ok=True)
            path.write_text(svg, encoding="utf-8")
        print(("Verified " if args.check else "Wrote ") + path.name)
