import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FormatStrFormatter

# =========================
# CONFIG
# =========================
contribution = 200
contribution_every_x_days = 14
started_investing_date = np.datetime64('2005-01-01')

# =========================
# LOAD DATA
# =========================
spy = pd.read_csv("spy.csv", parse_dates=["Date"])

# Google Trends
google_trend_fear = pd.read_csv("googleTrendsFear.csv")
google_trend_fear["Month"] = pd.PeriodIndex(google_trend_fear["Month"], freq="M")
google_trend_fear.set_index("Month", inplace=True)

# Sahm Rule
sahm_df = pd.read_csv(
    "US_unemployment_rate_with_Sahm_rule.csv",
    parse_dates=["date"]
)
sahm_df["Month"] = sahm_df["date"].dt.to_period("M")
sahm_df.set_index("Month", inplace=True)

# =========================
# INVEST DECISION FUNCTIONS
# =========================
def alwaysInvest(date):
    return True

def googleTrendBoolean(date):
    month = pd.to_datetime(date).to_period("M")
    try:
        return google_trend_fear.loc[month, "recession"] < 20
    except KeyError:
        return True

def sahmBoolean(date):
    month = pd.to_datetime(date).to_period("M")
    try:
        return sahm_df.loc[month, "recession_sahm_flag"] == "NO"
    except KeyError:
        return True

# =========================
# CORE BACKTEST ENGINE
# =========================
def evolve_portfolio(should_invest_fn, track_mask=False):
    portfolio_value = 0.0
    portfolio_value_no_return = 0.0
    last_investment_date = None
    value_to_invest = 0.0

    dates = spy["Date"]
    idx_start = 1 + (dates - pd.to_datetime(started_investing_date)).abs().argmin()

    x, y, y_contrib, mask = [], [], [], []

    for i in range(idx_start, len(dates)):
        portfolio_value *= spy["Value"][i] / spy["Value"][i - 1]

        allow = should_invest_fn(dates[i])
        mask.append(allow if track_mask else True)

        if (
            last_investment_date is None or
            (dates[i] - last_investment_date).days >= contribution_every_x_days
        ):
            if allow:
                portfolio_value += value_to_invest + contribution
                portfolio_value_no_return += contribution
                value_to_invest = 0
            else:
                value_to_invest += contribution

            last_investment_date = dates[i]

        x.append(dates[i])
        y.append(portfolio_value)
        y_contrib.append(portfolio_value_no_return)

    return x, y, y_contrib, mask

# =========================
# RUN STRATEGIES
# =========================
x_base, y_base, y_contrib, _ = evolve_portfolio(alwaysInvest)

x_google, y_google, _, google_mask = evolve_portfolio(
    googleTrendBoolean, track_mask=True
)

x_sahm, y_sahm, _, sahm_mask = evolve_portfolio(
    sahmBoolean, track_mask=True
)

# =========================
# GENERIC PLOTTING FUNCTION
# =========================
def plot_strategy(
    x,
    y_base,
    y_strategy,
    y_contrib,
    mask,
    title,
    strategy_label
):
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.yaxis.set_major_formatter(FormatStrFormatter("$%d"))

    ax.plot(x, y_base, label="Always Invest (DCA)", linewidth=2)
    ax.plot(x, y_strategy, label=strategy_label, linewidth=2)
    ax.plot(x, y_contrib, label="Total Contributions", linestyle="--")

    # Shade no-invest periods
    in_block = False
    start = None
    for i, allowed in enumerate(mask):
        if not allowed and not in_block:
            start = x[i]
            in_block = True
        elif allowed and in_block:
            ax.axvspan(start, x[i], color="red", alpha=0.18)
            in_block = False
    if in_block:
        ax.axvspan(start, x[-1], color="red", alpha=0.18)

    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel("Portfolio Value")
    ax.legend()
    fig.tight_layout()
    plt.show()

# =========================
# PLOTS
# =========================
plot_strategy(
    x_base,
    y_base,
    y_google,
    y_contrib,
    google_mask,
    title="Google Trends Recession Fear",
    strategy_label="Google Trends Filtered Investing",
)

plot_strategy(
    x_base,
    y_base,
    y_sahm,
    y_contrib,
    sahm_mask,
    title="Sahm Rule Recession Indicator",
    strategy_label="Sahm Rule Filtered Investing",
)
