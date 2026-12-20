"""Paired pressure drops in eight fictional filters. Run with Matplotlib."""

from pathlib import Path
from statistics import median

import matplotlib as mpl
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

# Each row retains its identity throughout sorting and subtraction.
# Filter ID, before cleaning (kPa), after cleaning (kPa).
PAIRS = [
    ("F01", 26, 21),
    ("F02", 18, 15),
    ("F03", 27, 18),
    ("F04", 21, 24),
    ("F05", 30, 29),
    ("F06", 34, 24),
    ("F07", 32, 25),
    ("F08", 23, 19),
]

INK, GRAY, BLUE, RUST = "#152B40", "#475D71", "#006D86", "#AC421B"


def signed(value):
    return f"{value:+d}".replace("-", "−") if value else "0"


def make_figure():
    rows = sorted(PAIRS, key=lambda row: row[2] - row[1])
    ids, before, after = zip(*rows)
    changes = [end - start for _, start, end in rows]
    assert len(set(ids)) == len(rows) == 8
    assert median(changes) == -4.5
    assert (median(before), median(after)) == (26.5, 22.5)
    assert set(zip(ids, changes)) == {
        ("F01", -5),
        ("F02", -3),
        ("F03", -9),
        ("F04", 3),
        ("F05", -1),
        ("F06", -10),
        ("F07", -7),
        ("F08", -4),
    }

    fig = Figure(figsize=(9, 5.25), facecolor="white")
    # Equal lengths represent equal differences in kPa across the two panels.
    left, right = fig.subplots(1, 2, sharey=True, width_ratios=(24, 18))
    fig.subplots_adjust(left=0.103, right=0.956, bottom=0.102, top=0.682, wspace=0.18)

    reduced = sum(delta < 0 for delta in changes)
    fig.text(
        0.046,
        0.895,
        f"Pressure drop fell in {reduced} of {len(rows)} filters after cleaning",
        size=17,
        weight="bold",
        color=INK,
    )
    fig.text(
        0.046,
        0.827,
        "Synthetic data   ·   Water at 20 °C   ·   Flow rate held at 2.0 L/min",
        size=11,
        color=GRAY,
    )

    y = range(len(rows))
    left.set_yticks(y, ids, color=INK)
    left.set_ylim(len(rows) - 0.5, -0.5)
    for ax, limits in ((left, (12, 36)), (right, (-12, 6))):
        ax.set_xlim(limits)
        ax.set_xticks(range(limits[0], limits[1] + 1, 6))
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DCE3E9", linewidth=0.75)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=7, labelsize=10)
        ax.tick_params(axis="x", labelcolor=GRAY)

    left.set_title(
        "Pressure drop (kPa)", loc="left", size=11, weight="bold", color=INK, pad=12
    )
    right.set_title(
        "After − before (kPa)", loc="left", size=11, weight="bold", color=INK, pad=12
    )

    start_style = {
        "marker": "o",
        "ms": 8,
        "mec": GRAY,
        "mew": 1.65,
        "mfc": "white",
        "ls": "none",
    }
    end_style = {
        "marker": "s",
        "ms": 7.5,
        "mec": "white",
        "mew": 0.8,
        "mfc": BLUE,
        "ls": "none",
    }
    left.hlines(y, before, after, color="#91A2AE", linewidth=2)
    left.plot(before, y, **start_style)
    left.plot(after, y, **end_style)
    left.legend(
        handles=[
            Line2D([], [], label="Before", **start_style),
            Line2D([], [], label="After", **end_style),
        ],
        loc="lower right",
        bbox_to_anchor=(1.03, 1.006),
        frameon=False,
        handlelength=1,
        handletextpad=0.35,
        columnspacing=1,
        labelcolor=GRAY,
        ncols=2,
        fontsize=10,
    )

    right.axvline(0, color=INK, linewidth=1.1)
    for i, delta in enumerate(changes):
        color = RUST if delta > 0 else BLUE
        right.plot([0, delta], [i, i], color=color, lw=2, solid_capstyle="butt")
        right.plot(delta, i, "o", ms=6.5, color=color)
        right.annotate(
            signed(delta),
            (delta, i),
            xytext=(8 if delta > 0 else -8, 0),
            textcoords="offset points",
            va="center",
            ha="left" if delta > 0 else "right",
            size=10,
            weight="bold",
            color=color,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.2},
        )
    return fig


if __name__ == "__main__":
    mpl.rcdefaults()
    make_figure().savefig(Path(__file__).with_name("paired.png"), dpi=200)
