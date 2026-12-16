"""Question 1: ranking the world three ways (I1, I2, I3). Produces Figure 1."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from common import *

GOALPOSTS = {  # indicator: (min, max); u5mr reversed via min=200, max=0
    "gdppc_ppp": (np.log(100), np.log(75000)),
    "life_exp": (20, 85),
    "u5mr": (200, 0),
    "ter_gross": (0, 100),
    "internet": (0, 100),
    "lfp_female": (0, 100),
}
FIVE = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet"]
SIX = FIVE + ["lfp_female"]


def goalpost_scores(df):
    s = pd.DataFrame(index=df.index)
    for ind, (lo, hi) in GOALPOSTS.items():
        x = np.log(df[ind]) if ind == "gdppc_ppp" else df[ind]
        s[ind] = ((x - lo) / (hi - lo)).clip(0, 1)
    return s


def build_indices(df):
    s = goalpost_scores(df)
    out = pd.DataFrame(index=df.index)
    out["I1"] = s[FIVE].mean(axis=1)
    out["I2"] = np.exp(np.log(s[FIVE].replace(0, np.nan)).mean(axis=1)).fillna(0)  # geometric mean
    out["I3"] = s[SIX].mean(axis=1)
    ranks = out.rank(ascending=False, method="min").astype(int)
    ranks.columns = ["R1", "R2", "R3"]
    return s, out, ranks


def nudge(pos, gap=4.2):
    """Spread label positions (rank units) so direct labels do not overlap."""
    out, last = {}, -np.inf
    for k in sorted(pos, key=pos.get):
        out[k] = max(pos[k], last + gap)
        last = out[k]
    return out


def slopegraph(ranks):
    fig, ax = plt.subplots(figsize=(8, 7))
    xs = [0, 1, 2]
    left = nudge({c: ranks.loc[c, "R1"] for c in MY_COUNTRIES})
    right = nudge({c: ranks.loc[c, "R3"] for c in MY_COUNTRIES})
    for c in MY_COUNTRIES:
        y = ranks.loc[c, ["R1", "R2", "R3"]].values
        lw = 3 if c == FOCUS else 1.8
        ax.plot(xs, y, "-o", color=COLORS[c], lw=lw, ms=6)
        ax.text(-0.05, left[c], f"{NAMES[c]} ({y[0]})", ha="right", va="center",
                color=COLORS[c], fontsize=9, fontweight="bold" if c == FOCUS else "normal")
        ax.text(2.05, right[c], f"({y[2]}) {NAMES[c]}", ha="left", va="center",
                color=COLORS[c], fontsize=9, fontweight="bold" if c == FOCUS else "normal")
        ax.text(1, y[1] - 2.2, str(y[1]), ha="center", fontsize=8, color=COLORS[c])
    ax.invert_yaxis()
    ax.set_xticks(xs)
    ax.set_xticklabels(["I1\narithmetic mean\n(5 indicators)", "I2\ngeometric mean\n(5 indicators)",
                        "I3\narithmetic mean\n(6 indicators)"])
    ax.set_xlim(-1.1, 3.1)
    ax.set_ylabel("World rank (1 = highest, of 137)")
    ax.set_title(f"Figure 1. World ranks of six countries under three indices ({REG_NO})")
    ax.spines["left"].set_visible(True)
    ax.grid(axis="y", alpha=.2)
    return fig


if __name__ == "__main__":
    df = load_cross_section()
    scores, idx, ranks = build_indices(df)
    mine = pd.concat([idx, ranks], axis=1).loc[MY_COUNTRIES]
    print("N countries:", len(df))
    print(mine.round(4).to_string())
    print("\nFocus country (QAT) world ranks I1/I2/I3:", ranks.loc[FOCUS].tolist())
    d12 = (ranks.loc[MY_COUNTRIES, "R1"] - ranks.loc[MY_COUNTRIES, "R2"]).abs()
    d13 = (ranks.loc[MY_COUNTRIES, "R1"] - ranks.loc[MY_COUNTRIES, "R3"]).abs()
    print("\nAbs rank change I1->I2:", d12.to_dict(), "mean", round(d12.mean(), 2))
    print("Abs rank change I1->I3:", d13.to_dict(), "mean", round(d13.mean(), 2))
    print("World mean abs change I1->I2:", (ranks.R1 - ranks.R2).abs().mean().round(2),
          " I1->I3:", (ranks.R1 - ranks.R3).abs().mean().round(2))
    print("Corr(lfp_female, other 5 scores):\n", scores.corr(method="spearman")["lfp_female"].round(2).to_string())
    save_svg(slopegraph(ranks), "fig1_rank_slopegraph.svg")
