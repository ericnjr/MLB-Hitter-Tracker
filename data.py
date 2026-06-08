from pybaseball import playerid_lookup, statcast_batter
import pandas as pd
from app.analytics import run_analytics


# ---------------------------------------------------------
# Player Lookup
# ---------------------------------------------------------

def find_player(name):
    parts = name.strip().split()
    if len(parts) < 2:
        return None

    first, last = parts[0], parts[1]
    df = playerid_lookup(last, first)
    if df.empty:
        return None

    return {
        "id": int(df.iloc[0]["key_mlbam"]),
        "name": df.iloc[0]["name_first"] + " " + df.iloc[0]["name_last"]
    }


# ---------------------------------------------------------
# Statcast Fetch + Season Summary + Analytics + Clean Output
# ---------------------------------------------------------

def get_stats(player):
    player_id = player["id"]
    print(f"\nFetching Statcast data for: {player['name']}")

    df = statcast_batter("2015-04-01", "2024-10-31", player_id)
    if df is None or df.empty:
        print("No Statcast data found.")
        return None

    # Clean date column
    df["game_date"] = pd.to_datetime(df["game_date"], errors="coerce")
    df = df[df["game_date"].notna()]
    df["season"] = df["game_date"].dt.year

    # Required columns
    core_cols = [
        "launch_speed",
        "launch_angle",
        "estimated_woba_using_speedangle",
        "estimated_ba_using_speedangle",
        "estimated_slg_using_speedangle",
        "events",
    ]
    df = df.dropna(subset=core_cols)

    # ---- Season-level summary ----
    summary = df.groupby("season").agg({
        "launch_speed": "mean",
        "launch_angle": "mean",
        "estimated_woba_using_speedangle": "mean",
        "estimated_ba_using_speedangle": "mean",
        "estimated_slg_using_speedangle": "mean",
        "events": "count"
    }).reset_index()

    summary.rename(columns={
        "launch_speed": "avg_ev",
        "launch_angle": "avg_la",
        "estimated_woba_using_speedangle": "xwoba",
        "estimated_ba_using_speedangle": "xba",
        "estimated_slg_using_speedangle": "xslg",
        "events": "batted_balls"
    }, inplace=True)

    # ---- Run analytics (adds all indices + percentiles) ----
    summary = run_analytics(summary)

    # ---------------------------------------------------------
    # Clean, readable terminal output with clear labels
    # ---------------------------------------------------------
    print("\n==============================")
    print(f"  {player['name']} — Season Summary")
    print("==============================")

    for _, row in summary.iterrows():
        print(
            f"Season {int(row['season'])}:  "
            f"Season Avg EV = {row['avg_ev']:.1f} mph   "
            f"Season Avg LA = {row['avg_la']:.1f}°   "
            f"xwOBA = {row['xwoba']:.3f}   "
            f"xBA = {row['xba']:.3f}   "
            f"xSLG = {row['xslg']:.3f}   "
            f"Value Index = {row['value_index']:.1f}"
        )

    print("==============================\n")

    return summary
