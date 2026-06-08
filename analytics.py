import numpy as np
import pandas as pd

LEAGUE_EV_AVG = 88.0
LEAGUE_LA_AVG = 12.0
LEAGUE_XWOBA_AVG = 0.320
LEAGUE_XBA_AVG = 0.250
LEAGUE_XSLG_AVG = 0.410

def percentile(series):
    return series.rank(pct=True) * 100

def run_analytics(df):
    df = df.copy()

    windows = [2, 3, 4]
    for w in windows:
        df[f"ev_roll_{w}"] = df["avg_ev"].rolling(w).mean()
        df[f"la_roll_{w}"] = df["avg_la"].rolling(w).mean()
        df[f"xwoba_roll_{w}"] = df["xwoba"].rolling(w).mean()
        df[f"xslg_roll_{w}"] = df["xslg"].rolling(w).mean()

    df["power_index"] = (
        (df["avg_ev"] - LEAGUE_EV_AVG) * 1.2 +
        (df["avg_la"] - LEAGUE_LA_AVG) * 0.8
    ).clip(0, 100)

    df["contact_index"] = (
        (df["xba"] - LEAGUE_XBA_AVG) * 300 +
        (df["xslg"] - LEAGUE_XSLG_AVG) * 150
    ).clip(0, 100)

    df["production_index"] = ((df["xwoba"] - LEAGUE_XWOBA_AVG) * 400).clip(0, 100)

    df["value_index"] = (
        df["power_index"] * 0.35 +
        df["contact_index"] * 0.25 +
        df["production_index"] * 0.40
    )

    df["ev_percentile"] = percentile(df["avg_ev"])
    df["la_percentile"] = percentile(df["avg_la"])
    df["xwoba_percentile"] = percentile(df["xwoba"])
    df["xba_percentile"] = percentile(df["xba"])
    df["xslg_percentile"] = percentile(df["xslg"])
    df["value_percentile"] = percentile(df["value_index"])

    if len(df) > 1:
        df["consistency_score"] = 100 - (df["value_index"].std() * 2)
    else:
        df["consistency_score"] = 50
    df["consistency_score"] = df["consistency_score"].clip(0, 100)

    df["peak_score"] = df["value_index"].max()

    if len(df) >= 2:
        x = np.arange(len(df))
        slope, _ = np.polyfit(x, df["value_index"], 1)
        df["trend_slope"] = slope
        df["trend_score"] = np.clip(50 + slope * 10, 0, 100)
    else:
        df["trend_slope"] = 0
        df["trend_score"] = 50

    return df
