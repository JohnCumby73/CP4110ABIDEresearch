import matplotlib.pyplot as plt

# ==========================================
# 1. FILL IN YOUR VALUES HERE
# ==========================================
MAIN_TITLE = "Comparison of Accuracy and AUC Scores"
SUBTITLE = "Difference Between Weighted and Unweighted Metrics"
SOURCE_NOTE = ""

# Bar Colors (Hex codes)
BAR_COLORS = ["#2B5B84", "#E07A5F"]

# Chart Data (Each chart defines its own independent Y-axis scale)
CHARTS = [
    {
        "title": "Unweighted Metrics",
        "x_labels": ["Accuracy", "AUC"],
        "values": [0.6595, 0.7188],
        "bar_labels": ["65.95%", "0.7188"],  # Custom text displayed above each bar
        "y_min": 0.0,
        "y_max": 1.0,
        "y_ticks": [0.0, 0.25, 0.5, 0.75, 1],
        "value_suffix": "",
    },
    {
        "title": "Weighted Metrics",
        "x_labels": ["Accuracy", "AUC"],
        "values": [0.6624, 0.7188],
        "bar_labels": ["66.24%", "0.7188"],  # Custom text displayed above each bar
        "y_min": 0.0,
        "y_max": 1.0,
        "y_ticks": [0.0, 0.25, 0.50, 0.75, 1.0],
        "value_suffix": "",
    },
]

# ==========================================
# 2. RENDER ENGINE (Presentation-Scaled)
# ==========================================
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]

fig, axes = plt.subplots(1, 2, figsize=(12.8, 7.2), dpi=100)
fig.patch.set_facecolor("white")

fig.text(0.06, 0.90, MAIN_TITLE, fontsize=24, fontweight="bold", color="#1A1A1A")
fig.text(0.06, 0.84, SUBTITLE, fontsize=16, color="#555555")
if SOURCE_NOTE:
    fig.text(0.06, 0.03, SOURCE_NOTE, fontsize=12, color="#777777")

x_positions = [0, 1]
bar_width = 0.46

for ax, chart in zip(axes, CHARTS):
    y_min = chart["y_min"]
    y_max = chart["y_max"]
    y_ticks = chart["y_ticks"]
    suffix = chart["value_suffix"]

    bars = ax.bar(
        x_positions,
        chart["values"],
        width=bar_width,
        color=BAR_COLORS,
        zorder=3,
    )

    # Independent Y-Scale & Horizontal Gridlines
    ax.set_ylim(y_min, y_max)
    ax.set_yticks(y_ticks)
    ax.set_yticklabels([f"{t:g}{suffix}" for t in y_ticks])
    ax.yaxis.grid(True, color="#E0E0E0", linewidth=1.1, zorder=0)
    ax.set_axisbelow(True)

    # X-Axis Labels & Padding
    ax.set_xlim(-0.6, 1.6)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(
        chart["x_labels"],
        fontsize=16,
        fontweight="bold",
        color="#1A1A1A",
    )
    ax.tick_params(axis="x", length=0, pad=14)
    # Visible Y-Axis Tick Marks
    ax.tick_params(
        axis="y",
        length=6,
        width=1.4,
        color="#333333",
        pad=8,
        labelsize=14,
        labelcolor="#555555",
    )

    # Clean Spines (Keep bottom and left axes visible)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["bottom", "left"]:
        ax.spines[spine].set_color("#333333")
        ax.spines[spine].set_linewidth(1.6)

    # Chart Sub-Title
    ax.set_title(
        chart["title"],
        loc="left",
        fontsize=19,
        fontweight="bold",
        color="#1A1A1A",
        pad=22,
    )

    # Custom Direct Bar Value Labels
    for bar, label_text in zip(bars, chart["bar_labels"]):
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + (y_max - y_min) * 0.025,
            label_text,
            ha="center",
            va="bottom",
            fontsize=16,
            fontweight="bold",
            color="#1A1A1A",
        )

bottom_margin = 0.14 if SOURCE_NOTE else 0.11
plt.subplots_adjust(left=0.08, right=0.96, top=0.71, bottom=bottom_margin, wspace=0.26)

plt.savefig("dual_bar_chart.png", dpi=300, bbox_inches="tight", pad_inches=0.35)
plt.savefig("dual_bar_chart.svg", bbox_inches="tight", pad_inches=0.35)
plt.show()