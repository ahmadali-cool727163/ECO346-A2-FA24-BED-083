"""Shared settings and data loaders for ECO346 Assignment 2 (FA24-BED-083)."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

REG_NO = "FA24-BED-083"
BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
WDI_URL = BASE + "wdi_multi.csv"
CTRY_URL = BASE + "countries.csv"
MPD_URL = BASE + "mpd2023.csv"

FOCUS = "QAT"
MY_COUNTRIES = ["QAT", "ISL", "PSE", "USA", "LCA", "PAK"]   # focus first, Pakistan added
NAMES = {"QAT": "Qatar", "ISL": "Iceland", "PSE": "West Bank & Gaza",
         "USA": "United States", "LCA": "St. Lucia", "PAK": "Pakistan"}
COLORS = {"QAT": "#8A1538", "ISL": "#1f77b4", "PSE": "#2ca02c",
          "USA": "#ff7f0e", "LCA": "#9467bd", "PAK": "#17becf"}

INDICATORS = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross",
              "internet", "lfp_female", "fertility", "urban"]
FIG_DIR = Path(__file__).resolve().parent.parent / "figures"
FIG_DIR.mkdir(exist_ok=True)

plt.rcParams.update({"svg.fonttype": "none", "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False})


def load_cross_section():
    """Latest value in 2019-2024 for each of 8 indicators; keep complete cases."""
    wdi = pd.read_csv(WDI_URL)
    ctry = pd.read_csv(CTRY_URL)
    wdi = wdi[wdi["iso3"].isin(ctry["iso3"])]          # drop aggregates
    w = wdi[(wdi["year"] >= 2019) & (wdi["year"] <= 2024)].sort_values("year")
    latest = {}
    for ind in INDICATORS:
        s = w.dropna(subset=[ind]).groupby("iso3")[ind].last()   # latest non-missing
        latest[ind] = s
    df = pd.DataFrame(latest).dropna()
    names = ctry.set_index("iso3")["country"]
    df["country"] = names.reindex(df.index)
    assert len(df) == 137, f"Expected 137 countries, got {len(df)}"
    return df


def load_panel():
    """Maddison panel 1950-2022, complete gdppc, minus RUS/SUN/CSK/YUG -> wide."""
    m = pd.read_csv(MPD_URL)
    m = m[(m["year"] >= 1950) & (m["year"] <= 2022)]
    cnt = m.dropna(subset=["gdppc"]).groupby("countrycode")["year"].nunique()
    keep = cnt[cnt == 73].index.difference(["RUS", "SUN", "CSK", "YUG"])
    wide = (m[m["countrycode"].isin(keep)]
            .pivot(index="year", columns="countrycode", values="gdppc"))
    assert wide.shape[1] == 141, f"Expected 141 countries, got {wide.shape[1]}"
    return wide


def save_svg(fig, name):
    path = FIG_DIR / name
    fig.savefig(path, format="svg", bbox_inches="tight")
    plt.close(fig)
    print("saved", path)
