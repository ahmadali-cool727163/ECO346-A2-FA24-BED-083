# ECO346-A2-FA24-BED-083

ECO346 Assignment 2 (Fall 2026, Section A), Registration No. **FA24-BED-083**, Python.

**My countries:** Qatar (QAT, focus), Iceland (ISL), West Bank and Gaza (PSE), United States (USA), St. Lucia (LCA), plus Pakistan (PAK).

All data are read directly from the course repository URLs (no local copies). Samples: **137** countries (Q1-2) and **141** countries (Q3-4), both checked with `assert` in `code/common.py`.

## Repository structure

```
code/common.py             settings, data loaders (137 / 141 checks), SVG saver
code/q1_rankings.py        Q1: I1, I2, I3 and ranks, Figure 1
code/q2_correlations.py    Q2: Spearman heatmap, profiles, Figures 2a and 2b
code/q3_focus_country.py   Q3: Qatar four panels, Figure 3
code/q4_trajectories.py    Q4: Figures 4a, 4b, 4c
figures/                   all seven figures (SVG)
requirements.txt
```

Run: `pip install -r requirements.txt`, then `cd code` and run `python q1_rankings.py`, `python q2_correlations.py`, `python q3_focus_country.py`, `python q4_trajectories.py`. Each script prints the numbers reported below and writes its SVG files to `figures/`.

## Key numbers

| Item | Value |
|---|---|
| Qatar world rank under I1 / I2 / I3 | **44 / 52 / 39** |
| Least correlated indicator | **lfp_female** (mean absolute Spearman rho about 0.04) |
| Base year (Q3) | **1950** |
| Average annual growth of Qatar GDP pc, 1950-2022 | **1.56%** |
| Doubling year of Qatar | **2007** |
| SD of log GDP pc, my six countries, 1950 / 2022 | **1.58 / 1.40** |

Standard deviations use the sample formula (n - 1). For the six countries the population formula gives 1.44 / 1.28.

---

## Question 1: Ranking the world three ways

![Figure 1](figures/fig1_rank_slopegraph.svg)

World ranks (of 137):

| Country | I1 | I2 | I3 |
|---|---|---|---|
| Qatar | 44 | 52 | 39 |
| Iceland | 17 | 17 | 7 |
| West Bank and Gaza | 98 | 94 | 110 |
| United States | 21 | 21 | 21 |
| St. Lucia | 100 | 108 | 90 |
| Pakistan | 116 | 117 | 128 |

**Written answer.** Changing the indicators mattered more than changing the formula. Across my six countries the average rank change was 3.5 places from I1 to I2 but 8.2 places from I1 to I3. The five original indicators are strongly correlated with each other (rank correlations roughly 0.7 to 0.9), so switching from an arithmetic to a geometric mean only matters for a country with one weak score, such as Qatar or St. Lucia on tertiary enrolment, which both fall 8 places under I2. Women's labour force participation is almost uncorrelated with the other five, so adding it brings genuinely new information and reshuffles the order: Iceland jumps 10 places and Pakistan drops 12. Caveat: a league table does not show how big the gaps are. Near-equal scores can sit many ranks apart, and the order depends on my chosen goalposts and weights.

## Question 2: How the indicators move together

![Figure 2a](figures/fig2a_correlation_heatmap.svg)
![Figure 2b](figures/fig2b_country_profiles.svg)

**Written answer.** (i) Women's labour force participation is the least correlated indicator: its rank correlation with every other indicator is between -0.07 and 0.13, while the other seven are linked at 0.5 to 0.9 in absolute value. An index that includes it therefore measures something different from the rest and does not just repeat the same development story, so its weight changes the rankings (as seen in Question 1). (ii) West Bank and Gaza breaks the pattern: it scores high on internet use (0.87) and under-5 survival (0.81), as the heatmap would predict for a middle-income country, but its women's participation score is only 0.19, far below Iceland (0.70) and the United States (0.57). (iii) I used small multiples because each country's own shape can be read against a common 0-1 scale without lines crossing. This makes it hard to compare one indicator across all six countries, which parallel coordinates would show more directly.

## Question 3: One country, four views (Qatar)

![Figure 3](figures/fig3_qatar_four_views.svg)

**Base year: 1950. Average annual growth rate 1950-2022: 1.56%.**

**Written answer.** (i) The log axis (b) gives the truer picture, because equal vertical distances mean equal percentage changes. On the linear axis (a) the high levels after 2000 dominate, and the 1980s collapse, when GDP per capita fell by more than three-quarters to a low of about 11,700 in 1990,. (ii) I chose 1950 because it is the start of the sample, so the index reads directly as cumulative change since then (308 in 2022). A base in the 1990 trough would make the later recovery look enormous (over 1,200), while a base near the 1970s peak would make Qatar look stagnant. (iii) The centred 5-year moving average needs two future observations, so it stops in 2020 and has no values for 2021-2022. The HP trend (lambda = 100) is defined at the end but is only weakly anchored there. It smooths the 2020 dip and keeps drifting down to 2022, while the raw data rebound in 2022, so it is less reliable at the end.

## Question 4: Your countries among the world's trajectories

![Figure 4a](figures/fig4a_all_trajectories.svg)
![Figure 4b](figures/fig4b_event_time.svg)
![Figure 4c](figures/fig4c_sigma_convergence.svg)

Doubling years (first year GDP pc is at least twice its 1950 value): Qatar **2007**, Iceland 1972, West Bank and Gaza 1971, United States 1984, St. Lucia 1976, Pakistan 1983. Qatar's doubling year is 2007, so its window runs from t = -10 to t = +15 only (data end in 2022).

SD of log GDP pc across my six countries: **1.58 in 1950, 1.40 in 2022**. Across all 141 countries: 0.94 in 1950, 1.27 in 2022.

**Written answer.** (i) My six countries converged modestly: dispersion fell from 1.58 to 1.40, with a low of about 1.19 around 2000, because the poorer members (Pakistan, St. Lucia, West Bank and Gaza) grew faster while Qatar fell back in the 1980s. The world as a whole did the opposite and diverged, with dispersion rising from 0.94 to 1.27. (ii) Figure 4b lines up countries by their own growth experience instead of the calendar, so it shows how fast each one doubled (21 to 34 years for five of them, 57 for Qatar) and that Qatar's rise was a late, steep surge. Figure 4a hides this because different start dates and levels overlap. (iii) Six countries are a hand-picked sample, not a random one, and one country such as Qatar can move the standard deviation by itself. Results for the group do not say anything about convergence in general.
