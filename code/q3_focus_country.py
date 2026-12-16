"""Question 3: one country (Qatar), four views of GDP per capita, 1950-2022. Figure 3."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from common import *

BASE_YEAR = 1950          # my chosen base year (start of the sample); change here if you prefer another
LAMBDA = 100


def hp_filter(y, lam=LAMBDA):
    """Hodrick-Prescott trend: solves (I + lam*D'D) tau = y (no statsmodels needed)."""
    n = len(y)
    D = sp.diags([1.0, -2.0, 1.0], [0, 1, 2], shape=(n - 2, n))
    A = sp.eye(n) + lam * (D.T @ D)
    return spsolve(A.tocsc(), np.asarray(y, dtype=float))


def make_figure(y):
    logy = np.log(y)
    ma = logy.rolling(5, center=True).mean()                 # centred 5-year MA (NaN at both ends)
    hp = pd.Series(hp_filter(logy.values), index=logy.index)
    idx = 100 * y / y.loc[BASE_YEAR]
    col = COLORS[FOCUS]
    fig, ax = plt.subplots(2, 2, figsize=(11, 7.5))
    a, b, c, d = ax.ravel()
    a.plot(y.index, y.values, color=col); a.set_title("(a) Level, linear axis")
    a.set_ylabel("GDP per capita (2011 US$)")
    b.semilogy(y.index, y.values, color=col); b.set_title("(b) Level, log axis")
    c.plot(idx.index, idx.values, color=col); c.axhline(100, color="grey", lw=.8, ls="--")
    c.axvline(BASE_YEAR, color="grey", lw=.8, ls=":")
    c.set_title(f"(c) Index, {BASE_YEAR} = 100")
    d.plot(logy.index, logy.values, color="lightgrey", lw=1.5, label="log GDP pc")
    d.plot(ma.index, ma.values, color="#1f77b4", lw=2, label="Centred 5-yr moving average")
    d.plot(hp.index, hp.values, color=col, lw=2, ls="--", label=r"HP trend ($\lambda$=100)")
    d.set_title("(d) Log GDP per capita with smoothers"); d.legend(frameon=False, fontsize=8)
    for x in (a, b, c, d):
        x.grid(alpha=.2); x.set_xlabel("Year")
    fig.suptitle(f"Figure 3. {NAMES[FOCUS]}: GDP per capita, 1950-2022 ({REG_NO})")
    fig.tight_layout()
    return fig, ma, hp


if __name__ == "__main__":
    y = load_panel()[FOCUS]
    fig, ma, hp = make_figure(y)
    save_svg(fig, "fig3_qatar_four_views.svg")
    g = 100 * (np.log(y.loc[2022]) - np.log(y.loc[1950])) / 72
    print("Base year:", BASE_YEAR)
    print(f"Index in 2022 (base {BASE_YEAR}=100): {100*y.loc[2022]/y.loc[BASE_YEAR]:.1f}")
    print(f"Average annual growth 1950-2022: {g:.2f}%")
    print("Peak:", y.idxmax(), round(y.max()), "| trough:", y.idxmin(), round(y.min()))
    print("\n2016-2022 log GDP pc, 5y MA, HP trend:")
    print(pd.DataFrame({"log_y": np.log(y), "MA5": ma, "HP": hp}).loc[2016:2022].round(3).to_string())
