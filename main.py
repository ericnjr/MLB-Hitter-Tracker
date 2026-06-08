import tkinter as tk
from app.data import get_stats, find_player
from app.ui import launch_app
from app.visuals import create_dashboard


def on_search(name):
    # Look up player
    player = find_player(name)
    if not player:
        print("Player not found.")
        return

    print(f"Found player: {player['name']}")

    # Pull season summary
    summary_df = get_stats(player)

    if summary_df is None or summary_df.empty:
        print("No Statcast data available for this player.")
        return

    # Launch the dashboard
    create_dashboard(summary_df, player["name"])


if __name__ == "__main__":
    launch_app(on_search)
