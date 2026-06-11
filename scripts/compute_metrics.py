
import pandas as pd
import numpy as np
from pathlib import Path

# -----------------------------------
# Load Data
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

nav = pd.read_csv(
    BASE_DIR / "data" / "processed" / "nav_history_cleaned.csv"
)

fund_master = pd.read_csv(
    BASE_DIR / "data" / "raw" / "01_fund_master.csv"
)

# -----------------------------------
# Data Preparation
# -----------------------------------

nav['date'] = pd.to_datetime(nav['date'])

nav = nav.sort_values(
    ['amfi_code', 'date']
)

nav['daily_return'] = (
    nav.groupby('amfi_code')['nav']
    .pct_change()
)

# -----------------------------------
# CAGR Function
# -----------------------------------

def calculate_cagr(nav_series):

    if len(nav_series) < 2:
        return np.nan

    years = len(nav_series) / 252

    return (
        (
            nav_series.iloc[-1]
            /
            nav_series.iloc[0]
        ) ** (1 / years)
        - 1
    ) * 100

# -----------------------------------
# Sharpe Ratio Function
# -----------------------------------

def calculate_sharpe(returns):

    returns = returns.dropna()

    if returns.std() == 0:
        return np.nan

    return (
        returns.mean()
        /
        returns.std()
    ) * np.sqrt(252)

# -----------------------------------
# Max Drawdown Function
# -----------------------------------

def calculate_max_drawdown(nav_series):

    rolling_max = nav_series.cummax()

    drawdown = (
        nav_series
        -
        rolling_max
    ) / rolling_max

    return drawdown.min() * 100

# -----------------------------------
# Metric Calculation
# -----------------------------------

metrics = []

for amfi_code, group in nav.groupby('amfi_code'):

    group = group.sort_values('date')

    cagr = calculate_cagr(
        group['nav']
    )

    sharpe = calculate_sharpe(
        group['daily_return']
    )

    volatility = (
        group['daily_return']
        .std()
        * np.sqrt(252)
        * 100
    )

    max_drawdown = calculate_max_drawdown(
        group['nav']
    )

    metrics.append({
        'amfi_code': amfi_code,
        'cagr_pct': round(cagr, 2),
        'sharpe_ratio': round(sharpe, 2),
        'volatility_pct': round(volatility, 2),
        'max_drawdown_pct': round(max_drawdown, 2)
    })

# -----------------------------------
# Create Metrics DataFrame
# -----------------------------------

metrics_df = pd.DataFrame(metrics)

# Merge Fund Names

metrics_df = metrics_df.merge(
    fund_master[
        [
            'amfi_code',
            'scheme_name',
            'fund_house',
            'category'
        ]
    ],
    on='amfi_code',
    how='left'
)

# -----------------------------------
# Save Output
# -----------------------------------

output_path = (
    BASE_DIR
    / "data"
    / "processed"
    / "fund_metrics.csv"
)

metrics_df.to_csv(
    output_path,
    index=False
)


