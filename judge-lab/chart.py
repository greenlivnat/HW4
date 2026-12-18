"""Plot measured accuracy and correction errors with a shared judge legend."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

COLORS = {"v1": "#266b8a", "v2": "#bb582b"}
STAGES = ("claim", "matched_correction", "end_to_end_correction")


def plot(metrics, path):
    overall = {(row["judge"], row["stage"]): row for row in metrics if row["category"] == "all"}
    by_category = {(row["judge"], row["category"]): row for row in metrics
                   if row["stage"] == "matched_correction" and row["category"] != "all" and row["n"]}
    categories = list(dict.fromkeys(category for _, category in by_category))
    fig, (left, right) = plt.subplots(1, 2, figsize=(11.5, 5.4), gridspec_kw={"width_ratios": [1, 1.15]})
    fig.patch.set_facecolor("#fafbfd")
    fig.suptitle("AI Judge Reliability Lab", x=0.07, y=0.95, ha="left", fontsize=20, fontweight="bold")
    fig.text(0.07, 0.88, "36 labeled submissions across four fictional records",
             color="#405567", fontsize=11)

    for axis in (left, right):
        axis.set_facecolor("#fafbfd")
        axis.spines[["top", "right", "left"]].set_visible(False)
        axis.tick_params(axis="y", length=0)
        axis.set_axisbelow(True)

    for judge, offset in (("v1", -0.18), ("v2", 0.18)):
        accuracy = [overall[judge, stage]["accuracy"] * 100 for stage in STAGES]
        bars = left.barh([i + offset for i in range(len(STAGES))], accuracy, height=0.31, color=COLORS[judge],
                         label={"v1": "v1 cosine", "v2": "v2 strict"}[judge])
        left.bar_label(bars, labels=[f"{value:.1f}%" for value in accuracy], padding=3, fontsize=9)
        rows = [by_category.get((judge, category), {"fp": 0, "fn": 0}) for category in categories]
        errors = [row["fp"] + row["fn"] for row in rows]
        bars = right.barh([i + offset for i in range(len(categories))], errors, height=0.31, color=COLORS[judge])
        right.bar_label(bars, labels=[str(value) for value in errors], padding=3, fontsize=8)

    left.set_yticks(range(len(STAGES)), ["Claim matching", "Matched corrections", "End-to-end corrections"])
    left.set(xlim=(0, 113), xticks=[0, 25, 50, 75, 100], xlabel="Accuracy (%)")
    left.set_title("Accuracy by decision stage", loc="left", fontweight="bold", fontsize=11)
    max_error = max(row["fp"] + row["fn"] for row in by_category.values())
    right.set_yticks(range(len(categories)), [label.replace("_", " ").capitalize() for label in categories])
    right.set(xlim=(0, max_error + 0.65), xticks=range(max_error + 1), xlabel="False accepts + false rejects")
    right.set_title("Errors on matched corrections", loc="left", fontweight="bold", fontsize=11)
    for axis in (left, right):
        axis.invert_yaxis()
        axis.grid(axis="x", color="#d9e1e9")
    handles, labels = left.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncols=2, frameon=False, bbox_to_anchor=(0.5, 0.015))
    fig.subplots_adjust(left=0.18, right=0.96, top=0.80, bottom=0.20, wspace=0.55)
    fig.savefig(path, dpi=160, metadata={"Software": "HW4 AI Judge Reliability Lab"})
    plt.close(fig)
