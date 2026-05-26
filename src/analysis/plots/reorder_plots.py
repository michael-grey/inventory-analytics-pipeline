import matplotlib.pyplot as plt
import pandas as pd

priority_map = {
    "LOW": "steelblue",
    "MEDIUM": "gold",
    "HIGH": "orange",
    "CRITICAL": "red",
}

def plot_candidate_positioning(
        reorder_scores: pd.DataFrame
) -> None:
    
    plot_df = reorder_scores[
        reorder_scores["reorder_priority"] != "UNRANKED"
    ]

    fig, ax = plt.subplots(figsize=(10,6))

    for priority in priority_map.keys():

        subset = plot_df[
            plot_df["reorder_priority"] == priority
        ]

        ax.scatter(
            subset["coverage_months"],
            subset["avg_usage_rolling_5"],
            label=priority,
            alpha=0.6,
            color=priority_map.get(priority)
        )

    ax.set_xlabel("Coverage Months")
    ax.set_ylabel("Average Usage (Rolling 5)")
    ax.set_yscale("log")
    ax.set_yticks([1, 10, 100, 1000, 10000, 100000])
    ax.set_yticklabels(["1", "10", "100", "1K", "10K", "100K"])
    ax.set_title("Reorder Candidate Positioning")

    plt.legend()
    plt.show()

def plot_positioning_distribution(
        reorder_scores: pd.DataFrame,
) -> None:

    priority_dist = (
        reorder_scores[
            reorder_scores["reorder_priority"] != "UNRANKED"
        ]["reorder_priority"]
        .value_counts()
        .reindex(priority_map.keys())
    )

    priority_dist.plot(
        kind="bar",
        color=priority_map.values()
    )

    plt.title("Reorder Priority Distribution")
    plt.xlabel("Priority")
    plt.ylabel("Count")
    plt.xticks(rotation=0)

    plt.show()

def plot_top_candidates(
        top_candidates: pd.DataFrame,
        top_n: int = 15,
) -> None:
    plot_df = (
        top_candidates
        .head(top_n)
        .copy()
    )

    plot_df["label"] = (
        plot_df["region"]
        + " "
        + plot_df["department"]
        + " | "
        + plot_df["sku"]
    )
    
    plot_df = plot_df.sort_values(
        "reorder_score",
        ascending=True
    )

    region_colors = {
        "REG_01": "tab:blue",
        "REG_02": "tab:gray",
        "REG_03": "tab:green",
        "REG_04": "tab:olive",
        "REG_05": "tab:purple",
        "REG_06": "tab:cyan",
        "REG_07": "tab:pink",
        "REG_08": "tab:orange",
        "REG_09": "tab:red",
    }

    plot_df["color"] = plot_df["region"].map(region_colors)

    plt.figure(figsize=(12, 8))

    plt.barh(
        plot_df["label"],
        plot_df["reorder_score"],
        color=plot_df["color"]
    )

    plt.title("Top Reorder Candidates")
    plt.xlabel("Reorder Score")
    plt.ylabel("Region Department | SKU")

    plt.tight_layout()
    plt.show()