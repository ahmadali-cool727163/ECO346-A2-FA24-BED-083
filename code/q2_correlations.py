"""Question 2: Spearman correlation heatmap (Fig 2a) and country profiles (Fig 2b)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, leaves_list, optimal_leaf_ordering
from scipy.spatial.distance import squareform
from common import *
from q1_rankings import goalpost_scores, SIX

LABELS = {"gdppc_ppp": "GDP pc (log)", "life_exp": "Life expectancy", "u5mr": "Under-5 mortality",
          "ter_gross": "Tertiary enrol.", "internet": "Internet use", "lfp_female": "Women's LFP",
          "fertility": "Fertility", "urban": "Urbanisation"}


def corr_matrix(df):
    x = df[INDICATORS].copy()
    x["gdppc_ppp"] = np.log(x["gdppc_ppp"])      # log GDP per capita (Spearman is rank-based anyway)
    return x.corr(method="spearman")


def order_by_clustering(c):
    d = 1 - np.abs(c.values)                      # strength-based distance: related indicators cluster, unrelated one goes to the edge
    d = (d + d.T) / 2
    np.fill_diagonal(d, 0)
    z = linkage(squareform(d, checks=False), method="average")
    z = optimal_leaf_ordering(z, squareform(d, checks=False))
    return [c.index[i] for i in leaves_list(z)]


def fig_heatmap(c):
    order = order_by_clustering(c)
    cc = c.loc[order, order]
    fig, ax = plt.subplots(figsize=(7.5, 6.5))
    im = ax.imshow(cc.values, cmap="RdBu_r", vmin=-1, vmax=1)   # diverging, centred on 0
    ax.set_xticks(range(8)); ax.set_yticks(range(8))
    ax.set_xticklabels([LABELS[i] for i in order], rotation=45, ha="right")
    ax.set_yticklabels([LABELS[i] for i in order])
    for i in range(8):
        for j in range(8):
            v = cc.values[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8,
                    color="white" if abs(v) > .6 else "black")
    cb = fig.colorbar(im, ax=ax, fraction=.046, pad=.04)
    cb.set_label("Spearman rank correlation")
    ax.set_title("Figure 2a. Rank correlations among eight indicators (137 countries)")
    for s in ax.spines.values():
        s.set_visible(False)
    return fig, order


def fig_profiles(scores):
    labs = ["GDP pc\n(log)", "Life\nexp.", "U5MR\n(rev.)", "Tertiary", "Internet", "Women\nLFP"]
    fig, axes = plt.subplots(2, 3, figsize=(11, 6.5), sharey=True)
    for ax, c in zip(axes.ravel(), MY_COUNTRIES):
        ax.bar(range(6), scores.loc[c, SIX].values, color=COLORS[c])
        ax.set_title(NAMES[c], fontweight="bold" if c == FOCUS else "normal", color=COLORS[c])
        ax.set_xticks(range(6)); ax.set_xticklabels(labs, fontsize=7)
        ax.set_ylim(0, 1); ax.grid(axis="y", alpha=.25)
        for k, v in enumerate(scores.loc[c, SIX].values):
            ax.text(k, v + .02, f"{v:.2f}", ha="center", fontsize=7)
    for ax in axes[:, 0]:
        ax.set_ylabel("Goalpost score (0-1)")
    fig.suptitle("Figure 2b. Profiles on the six goalpost scores (small multiples, common axis)")
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    df = load_cross_section()
    c = corr_matrix(df)
    print(c.round(2).to_string())
    off = c.abs().where(~np.eye(8, dtype=bool)).mean().sort_values()
    print("\nMean |rho| with the other seven indicators (ascending):\n", off.round(3).to_string())
    print("Least correlated indicator:", off.index[0])
    fig, order = fig_heatmap(c)
    print("Heatmap order:", order)
    save_svg(fig, "fig2a_correlation_heatmap.svg")
    scores = goalpost_scores(df)
    print("\nProfiles (goalpost scores):\n", scores.loc[MY_COUNTRIES, SIX].round(2).to_string())
    save_svg(fig_profiles(scores), "fig2b_country_profiles.svg")
