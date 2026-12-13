"""Graphical abstract of the paper, drawn from the numbers of the run.

Usage: python p5_graphical_abstract.py <P5_numbers_for_the_paper.txt> [output folder]

<P5_numbers_for_the_paper.txt> is the file that step 9 of the run notebook writes into P5_v2_outputs. The script reads
six medians over the 100 data-consistent scenarios from it and types none of them itself:
  the change in crashes against the traditional rule under up 1 / up 2, the discount of equal strength, up 2 for
  everyone and the band at random; and, under up 1 / up 2, the share of drivers and the change in premium of the
  three groups of drivers (nearly always in the good band, in between, nearly always in the poor band).
It writes P5_graphical_abstract.pdf: 13 cm x 5.2 cm, the publisher's proportion of 500 x 200, with no text under 7 pt.
The font is Arial where it is installed, otherwise Liberation Sans, which has the same letter widths.
It reads no driving data.
"""
import os
import re
import sys

import matplotlib

if __name__ == "__main__":
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

W, H = 13.0 / 2.54, 5.2 / 2.54                      # inches
WP, HP = W * 72.0, H * 72.0                         # points
GOOD, POOR, GREY, FOCAL, DARK, META = "#2C7BB6", "#E08214", "#9A9A9A", "#5E3C99", "#333333", "#555555"
MINUS = chr(0x2212)
LEFT, RIGHT = chr(0x2190), chr(0x2192)
RULES = [("Up 1 / up 2", "Up 1 / up 2"), ("Discount of equal strength", "Discount of equal strength"),
         ("Control: up 2 for everyone", "Up 2 for everyone"), ("Control: band at random", "Band at random")]
GROUPS = [("nearly always in the good band", "Nearly always in the good band", GOOD), ("in between", "In between", GREY),
          ("nearly always in the poor band", "Nearly always in the poor band", POOR)]
SIGNED = r"([-+]\d+\.\d+)"


def read_numbers(path):
    """The medians over the 100 data-consistent scenarios, from the numbers file of the run."""
    text = open(path, encoding="utf-8").read()
    crashes = {}
    for key, _ in RULES:
        found = re.search(r"^\s+" + re.escape(key) + r"\s+100\s+" + SIGNED + r"\s", text, re.M)
        if not found:
            sys.exit("not found in the numbers file: the row of '%s' for the 100 data-consistent scenarios" % key)
        crashes[key] = float(found.group(1))
    groups = {}
    for key, _, _ in GROUPS:
        found = re.search(r"^\s+Up 1 / up 2\s+" + re.escape(key) + r"\s+100\s+(\d\.\d+)\s+" + SIGNED + r"\s+" + SIGNED + r"\s+" + SIGNED,
                          text, re.M)
        if not found:
            sys.exit("not found in the numbers file: the group '%s' under up 1 / up 2" % key)
        groups[key] = {"share": float(found.group(1)), "premium": float(found.group(4))}
    return {"crashes": crashes, "groups": groups}


def pct(value, digits=1, sign=False):
    text = f"{abs(value):.{digits}f}%"
    return (MINUS if value < 0 else "+" if sign else "") + text


def draw(numbers):
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "Helvetica", "DejaVu Sans"],
                         "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "xtick.major.size": 2.5, "xtick.direction": "out",
                         "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "standard", "savefig.dpi": 400})
    fig = plt.figure(figsize=(W, H))
    fx, fy = (lambda p: p / WP), (lambda p: p / HP)
    HEAD = HP - 18.0                                                    # top of the three panel headings
    fig.text(fx(5), fy(HP - 4), "Grading the crash penalty by harsh braking lowers crashes", fontsize=8, fontweight="bold",
             va="top", ha="left", color="black")

    # ---------------------------------------------------------------- panel 1: the rule (a diagram; one unit is one point)
    X1, W1 = 5.0, 108.0
    fig.text(fx(X1), fy(HEAD), "The up 1 / up 2 rule", fontsize=8, va="top", ha="left", color="black")
    ax = fig.add_axes([fx(X1), fy(12), fx(W1), fy(106)])
    ax.set_xlim(0, W1)
    ax.set_ylim(0, 106)
    ax.axis("off")
    centers = [9.5 + 17.8 * k for k in range(6)]
    y0, half = 77.0, 6.3
    ax.text(centers[0] - half - 0.7, 95.5, LEFT + " cheaper", fontsize=7, color=META, ha="left", va="bottom")
    ax.text(centers[5] + half + 0.7, 95.5, "more expensive " + RIGHT, fontsize=7, color=META, ha="right", va="bottom")
    for level, x in enumerate(centers, 1):
        start = level == 3
        ax.add_patch(FancyBboxPatch((x - half, y0 - half), 2 * half, 2 * half, boxstyle="round,pad=0.5,rounding_size=1.4",
                                    fc="white" if start else "#EFEFEF", ec=DARK if start else "#BBBBBB", lw=1.1 if start else 0.6))
        ax.text(x, y0 - 0.2, str(level), ha="center", va="center", fontsize=7, color="black", fontweight="bold" if start else "normal")

    def arc(a, b, color, rad, above, shift=0.0, order=3):
        y = y0 + half + 1.6 if above else y0 - half - 1.6
        ax.add_patch(FancyArrowPatch((centers[a - 1] + shift, y), (centers[b - 1], y), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>",
                                     mutation_scale=7, color=color, lw=1.3, shrinkA=0.5, shrinkB=0.5, zorder=order))

    arc(3, 2, GREY, 0.8, True)
    arc(3, 5, POOR, 0.6, False, shift=-2.6)                           # the two crash arrows leave the box side by side
    arc(3, 4, GOOD, 0.9, False, shift=2.6, order=4)
    for k, (color, label) in enumerate([(GREY, "No crash: down 1 level"), (GOOD, "Crash, good band: up 1"), (POOR, "Crash, poor band: up 2")]):
        y = 46.5 - 9.6 * k
        ax.plot([2.5, 14.5], [y, y], color=color, lw=1.8, solid_capstyle="butt")
        ax.text(18.5, y - 0.2, label, fontsize=7, va="center", ha="left", color=DARK)
    ax.text(2.5, 16.0, "Band: the year's harsh braking", fontsize=7, va="center", ha="left", color=META)
    ax.text(2.5, 6.4, "Traditional rule: up 1 per crash", fontsize=7, va="center", ha="left", color=META)

    # ---------------------------------------------------------------- panel 2: change in crashes by rule
    X2, W2 = 127.0, 104.0
    fig.text(fx(X2), fy(HEAD), "The band cuts crashes", fontsize=8, va="top", ha="left", color="black")
    ax = fig.add_axes([fx(X2), fy(35), fx(W2), fy(78)])
    n = len(RULES)
    ax.axvline(0, color=DARK, lw=0.6, zorder=1)
    lowest = min(numbers["crashes"].values())
    left = -2.75 if lowest > -2.6 else 1.12 * lowest - 0.3
    for k, (key, label) in enumerate(RULES):
        y, value, focal = n - 1 - k, numbers["crashes"][key], k == 0
        color = FOCAL if focal else GREY
        ax.plot([0, value], [y, y], color=color, lw=1.6 if focal else 1.0, zorder=2, solid_capstyle="butt")
        ax.plot(value, y, "o", color=color, ms=5 if focal else 4, zorder=3)
        ax.text(left + 0.03, y + 0.28, label + ("   " + pct(value) if focal else ""), fontsize=7, va="bottom", ha="left",
                color=FOCAL if focal else DARK, fontweight="bold" if focal else "normal", zorder=4)
    ax.set_xlim(left, 0.12)
    ax.set_ylim(-0.38, n - 0.22)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ticks = [t for t in (-4, -3, -2, -1, 0) if t >= left + 0.5]
    ax.set_xticks(ticks)
    ax.set_xticklabels([(MINUS if t < 0 else "") + str(abs(t)) for t in ticks])
    ax.set_xlabel("Change in crashes (%)", labelpad=2)
    panel2 = ax

    # ---------------------------------------------------------------- panel 3: who pays under up 1 / up 2
    X3, W3 = 246.0, 117.5
    fig.text(fx(X3), fy(HEAD), "Most pay the same or less", fontsize=8, va="top", ha="left", color="black")
    fig.text(fx(X3), fy(HEAD - 10.2), "under up 1 / up 2", fontsize=7, va="top", ha="left", color=FOCAL, fontweight="bold")
    ax = fig.add_axes([fx(X3), fy(35), fx(W3), fy(72)])
    m = len(GROUPS)
    span = max(17.0, 1.25 * max(abs(numbers["groups"][key]["premium"]) for key, _, _ in GROUPS))
    for k, (key, label, color) in enumerate(GROUPS):
        y, value, share = m - 1 - k, numbers["groups"][key]["premium"], numbers["groups"][key]["share"]
        ax.barh(y - 0.10, value, height=0.30, color=color, zorder=2)
        ax.plot([0, 0], [y - 0.32, y + 0.12], color=DARK, lw=0.6, zorder=3, solid_capstyle="butt")   # zero, at the bar only
        ax.text(-span + 0.2, y + 0.17, label, fontsize=7, va="bottom", ha="left", color=DARK, zorder=4)
        side = -1 if value > 1 else 1                               # the share goes on the side of zero that the bar leaves empty
        ax.text(side * 0.07 * span, y - 0.11, f"{100 * share:.0f}% of drivers", fontsize=7, va="center",
                ha="left" if side > 0 else "right", color=META, zorder=4)
    ax.set_xlim(-span, span)
    ax.set_ylim(-0.44, m - 0.40)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    step = 10 if span < 26 else 20
    ticks = [-step, 0, step]
    ax.set_xticks(ticks)
    ax.set_xticklabels([(MINUS if t < 0 else "+" if t > 0 else "") + str(abs(t)) for t in ticks])
    ax.set_xlabel("Change in premium (%)", labelpad=2)
    panel3 = ax

    fig.text(fx(5), fy(3.2), "Medians over 100 scenarios consistent with SHRP 2 naturalistic driving data, against the traditional rule.",
             fontsize=7, color=META, ha="left", va="bottom")
    return fig, (panel2, panel3)


def report(numbers):
    lines = ["change in crashes against the traditional rule, median over the 100 data-consistent scenarios:"]
    lines += ["  %-28s %+.3f%%" % (label, numbers["crashes"][key]) for key, label in RULES]
    lines += ["under up 1 / up 2, by group of drivers: share of drivers and change in premium"]
    lines += ["  %-32s %.4f  %+.3f%%" % (label, numbers["groups"][key]["share"], numbers["groups"][key]["premium"]) for key, label, _ in GROUPS]
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    numbers = read_numbers(sys.argv[1])
    folder = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(folder, exist_ok=True)
    figure, _ = draw(numbers)
    target = os.path.join(folder, "P5_graphical_abstract.pdf")
    figure.savefig(target)
    plt.close(figure)
    print(report(numbers))
    print("written: %s (13.0 x 5.2 cm; %d x %d pixels at 300 dpi)" % (target, round(W * 300), round(H * 300)))
