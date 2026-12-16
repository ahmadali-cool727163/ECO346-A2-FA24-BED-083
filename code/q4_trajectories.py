"""Question 4: my countries among the world's trajectories. Figures 4a, 4b, 4c."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from common import *


def spread_labels(ypos, min_gap):
    """Nudge label y-positions (in log units) apart so right-hand labels do not overlap."""
    order = sorted(ypos, key=ypos.get)
    out, last = {}, -np.inf
    for k in order:
        out[k] = max(ypos[k], last + min_gap)
        last = out[k]
    return out


def fig4a(w):
    fig, ax = plt.subplots(figsize=(10, 7))
    for c in w.columns:
        if c not in MY_COUNTRIES:
            ax.plot(w.index, w[c], color="lightgrey", lw=.6, zorder=1)
    for c in MY_COUNTRIES:
        ax.plot(w.index, w[c], color=COLORS[c], lw=2.8 if c == FOCUS else 2, zorder=3)
    ax.set_yscale("log")
    end = {c: np.log10(w.loc[2022, c]) for c in MY_COUNTRIES}
    lab = spread_labels(end, 0.07)
    for c in MY_COUNTRIES:
        ax.text(2023, 10 ** lab[c], NAMES[c], color=COLORS[c], va="center", fontsize=9,
                fontweight="bold" if c == FOCUS else "normal")
    ax.set_xlim(1950, 2036)
    ax.set_xlabel("Year"); ax.set_ylabel("GDP per capita, log scale (2011 US$)")
    ax.set_title("Figure 4a. GDP per capita, 141 countries (grey) and my six (colour), 1950-2022")
    return fig


def doubling_years(w):
    res = {}
    for c in MY_COUNTRIES:
        hit = w.index[w[c] >= 2 * w.loc[1950, c]]
        res[c] = int(hit[0]) if len(hit) else None
    return res


def fig4b(w, dy):
    fig, ax = plt.subplots(figsize=(9, 6))
    for c in MY_COUNTRIES:
        if dy[c] is None:
            continue
        t0 = dy[c]
        lo, hi = max(t0 - 10, w.index.min()), min(t0 + 25, w.index.max())
        s = w.loc[lo:hi, c] / w.loc[t0, c] * 100
        ax.plot(s.index - t0, s.values, color=COLORS[c], lw=2.8 if c == FOCUS else 2,
                label=f"{NAMES[c]} (t=0: {t0})")
    ax.axvline(0, color="grey", ls=":", lw=1); ax.axhline(100, color="grey", ls=":", lw=1)
    ax.set_xlabel("Years relative to doubling year (t = 0)")
    ax.set_ylabel("GDP per capita index (t = 0 -> 100)")
    ax.set_title("Figure 4b. Event time: GDP per capita around each country's doubling year")
    ax.legend(frameon=False, fontsize=8)
    return fig


def sigma(w):
    lw = np.log(w)
    mine = lw[MY_COUNTRIES].std(axis=1, ddof=1)       # sample SD (ddof=1), as in R sd()/Stata/pandas
    world = lw.std(axis=1, ddof=1)
    return mine, world


def fig4c(mine, world):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(mine.index, mine.values, color=COLORS[FOCUS], lw=2.5, label="My six countries")
    ax.plot(world.index, world.values, color="black", lw=2, ls="--", label="All 141 countries")
    ax.set_xlabel("Year"); ax.set_ylabel("Standard deviation of log GDP per capita")
    ax.set_title("Figure 4c. Sigma convergence: dispersion of log GDP per capita, 1950-2022")
    ax.legend(frameon=False); ax.grid(alpha=.2)
    return fig


if __name__ == "__main__":
    w = load_panel()
    save_svg(fig4a(w), "fig4a_all_trajectories.svg")
    dy = doubling_years(w)
    print("Doubling years:", dy)
    save_svg(fig4b(w, dy), "fig4b_event_time.svg")
    mine, world = sigma(w)
    save_svg(fig4c(mine, world), "fig4c_sigma_convergence.svg")
    print(f"\nSD log GDPpc, my six: 1950 = {mine[1950]:.2f}, 2022 = {mine[2022]:.2f}")
    print(f"SD log GDPpc, world (141): 1950 = {world[1950]:.2f}, 2022 = {world[2022]:.2f}")
    print(f"(population SD, ddof=0, my six: {np.log(w[MY_COUNTRIES]).std(axis=1, ddof=0)[[1950, 2022]].round(2).tolist()})")
    print("Doubling year of focus country (QAT):", dy[FOCUS])
    print("\nGDP pc 1950 and 2022 (my six):")
    print(w.loc[[1950, 2022], MY_COUNTRIES].round(0).to_string())
    print("\nMy-six SD at 1950,1975,2000,2022:", mine[[1950, 1975, 2000, 2022]].round(2).tolist())
