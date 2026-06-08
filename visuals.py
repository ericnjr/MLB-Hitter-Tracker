import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.comparison import compare_players


# ---------------------------------------------------------
# Modern MLB-style color palette
# ---------------------------------------------------------
COLORS = {
    "value": "#6A1B9A",       # deep purple
    "production": "#2E7D32",  # green
    "power": "#C62828",       # red
    "contact": "#1565C0",     # blue
    "ev": "#8E24AA",
    "xwoba": "#1B5E20",
    "xslg": "#0D47A1",
    "value_pct": "#4A148C"
}


# ---------------------------------------------------------
# Improved Axis Styling
# ---------------------------------------------------------
def _style_axis(ax, title, ylabel="Index (0–100)"):
    ax.set_title(title, fontsize=13, fontweight="bold", pad=10)

    ax.set_xlabel("Season", fontsize=10)
    ax.set_ylabel(ylabel, fontsize=10)

    ax.set_ylim(0, 100)

    # Softer, cleaner grid
    ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.3)

    # Rotate x labels for readability
    for label in ax.get_xticklabels():
        label.set_rotation(45)
        label.set_fontsize(9)


# ---------------------------------------------------------
# Improved Peak Annotation
# ---------------------------------------------------------
def _annotate_peak(ax, x, y, label):
    if len(y) == 0:
        return

    peak_idx = y.idxmax()
    peak_x = x.iloc[peak_idx]
    peak_y = y.iloc[peak_idx]

    ax.scatter([peak_x], [peak_y], color="black", s=45, zorder=5)

    ax.annotate(
        f"{label} {peak_x}",
        xy=(peak_x, peak_y),
        xytext=(peak_x, peak_y + 8),
        fontsize=9,
        ha="center",
        va="bottom",
        arrowprops=dict(
            arrowstyle="->",
            color="black",
            lw=0.8,
            shrinkA=0,
            shrinkB=0
        )
    )


# ---------------------------------------------------------
# Dashboard Tab
# ---------------------------------------------------------
def _build_dashboard_tab(parent, df, player_name):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.suptitle(f"{player_name} – Statcast Performance Dashboard",
                 fontsize=18, fontweight="bold", y=0.98)

    seasons = df["season"]

    # Overall Value Index
    ax = axes[0, 0]
    ax.plot(seasons, df["value_index"], marker="o",
            color=COLORS["value"], linewidth=3)
    _style_axis(ax, "Overall Value Index")
    _annotate_peak(ax, seasons, df["value_index"], "Peak")

    # Expected Production Index
    ax = axes[0, 1]
    ax.plot(seasons, df["production_index"], marker="o",
            color=COLORS["production"], linewidth=3)
    _style_axis(ax, "Expected Production Index (xwOBA)")
    _annotate_peak(ax, seasons, df["production_index"], "Peak")

    # Power Index
    ax = axes[1, 0]
    ax.plot(seasons, df["power_index"], marker="o",
            color=COLORS["power"], linewidth=3)
    _style_axis(ax, "Power Index (EV + LA)")
    _annotate_peak(ax, seasons, df["power_index"], "Peak")

    # Contact Quality Index
    ax = axes[1, 1]
    ax.plot(seasons, df["contact_index"], marker="o",
            color=COLORS["contact"], linewidth=3)
    _style_axis(ax, "Contact Quality Index (xBA + xSLG)")
    _annotate_peak(ax, seasons, df["contact_index"], "Peak")

    fig.tight_layout(rect=[0, 0, 1, 0.95])

    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


# ---------------------------------------------------------
# Trends Tab
# ---------------------------------------------------------
def _build_trends_tab(parent, df, player_name):
    fig, ax = plt.subplots(figsize=(14, 7))
    fig.suptitle(f"{player_name} – Percentile Trends",
                 fontsize=18, fontweight="bold", y=0.98)

    seasons = df["season"]

    ax.plot(seasons, df["ev_percentile"], marker="o",
            linewidth=2.5, color=COLORS["ev"], label="EV %ile")
    ax.plot(seasons, df["xwoba_percentile"], marker="o",
            linewidth=2.5, color=COLORS["xwoba"], label="xwOBA %ile")
    ax.plot(seasons, df["xslg_percentile"], marker="o",
            linewidth=2.5, color=COLORS["xslg"], label="xSLG %ile")
    ax.plot(seasons, df["value_percentile"], marker="o",
            linewidth=3, color=COLORS["value_pct"], label="Value %ile")

    _style_axis(ax, "Percentile Trends", ylabel="Percentile (0–100)")
    ax.legend(fontsize=10, frameon=False)

    fig.tight_layout(rect=[0, 0, 1, 0.95])

    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


# ---------------------------------------------------------
# Comparison Tab
# ---------------------------------------------------------
def _build_comparison_tab(parent):
    frame = tk.Frame(parent)
    frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

    tk.Label(frame, text="Player 1:", font=("Segoe UI", 11)).grid(row=0, column=0, sticky="w")
    p1_entry = tk.Entry(frame, font=("Segoe UI", 11), width=25)
    p1_entry.grid(row=0, column=1, padx=5)

    tk.Label(frame, text="Player 2:", font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w")
    p2_entry = tk.Entry(frame, font=("Segoe UI", 11), width=25)
    p2_entry.grid(row=1, column=1, padx=5)

    output_frame = tk.Frame(frame)
    output_frame.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=10)

    def run_compare():
        for widget in output_frame.winfo_children():
            widget.destroy()

        name1 = p1_entry.get().strip()
        name2 = p2_entry.get().strip()

        df1, df2, n1, n2 = compare_players(name1, name2)
        if df1 is None or df2 is None:
            tk.Label(output_frame, text="Error: Could not fetch both hitters.",
                     font=("Segoe UI", 12), fg="red").pack()
            return

        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        seasons1 = df1["season"]
        seasons2 = df2["season"]

        # Percentile comparison
        ax = axes[0]
        ax.plot(seasons1, df1["value_percentile"], marker="o",
                linewidth=2.5, color=COLORS["value"], label=f"{n1} Value %ile")
        ax.plot(seasons2, df2["value_percentile"], marker="o",
                linewidth=2.5, color=COLORS["contact"], label=f"{n2} Value %ile")
        _style_axis(ax, "Value Percentile Comparison", ylabel="Percentile (0–100)")
        ax.legend(fontsize=10, frameon=False)

        # Value Index comparison
        ax2 = axes[1]
        ax2.plot(seasons1, df1["value_index"], marker="o",
                 linewidth=2.5, color=COLORS["value"], label=f"{n1} Value Index")
        ax2.plot(seasons2, df2["value_index"], marker="o",
                 linewidth=2.5, color=COLORS["contact"], label=f"{n2} Value Index")
        _style_axis(ax2, "Value Index Comparison")
        ax2.legend(fontsize=10, frameon=False)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=output_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    tk.Button(frame, text="Compare Hitters", font=("Segoe UI", 11),
              command=run_compare).grid(row=2, column=0, columnspan=2, pady=10)


# ---------------------------------------------------------
# Main Dashboard Window
# ---------------------------------------------------------
def create_dashboard(df, player_name):
    win = tk.Toplevel()
    win.title(f"{player_name} – Statcast Hitter Analytics")
    win.geometry("1300x950")

    notebook = ttk.Notebook(win)
    notebook.pack(fill=tk.BOTH, expand=True)

    dashboard_frame = tk.Frame(notebook)
    trends_frame = tk.Frame(notebook)
    comparison_frame = tk.Frame(notebook)

    notebook.add(dashboard_frame, text="Dashboard")
    notebook.add(trends_frame, text="Trends")
    notebook.add(comparison_frame, text="Comparison")

    _build_dashboard_tab(dashboard_frame, df, player_name)
    _build_trends_tab(trends_frame, df, player_name)
    _build_comparison_tab(comparison_frame)
