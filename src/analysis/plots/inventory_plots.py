import matplotlib.pyplot as plt
import pandas as pd

def plot_inventory_trends(inventory_monthly: pd.DataFrame) -> None:
    """
    Plots key inventory trends over time:
    - Total quantity on hand
    - Total inventory value
    - Average unit cost
    """

    df = inventory_monthly.copy()

    # Ensure correct ordering
    df["year_month"] = pd.to_datetime(df["year_month"])
    df = df.sort_values("year_month")

    # --- Quantity ---
    plt.figure()
    plt.plot(df["year_month"], df["quantity_on_hand"])
    plt.title("Total Quantity on Hand Over Time")
    plt.xlabel("Month")
    plt.ylabel("Quantity on Hand")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # --- Inventory Value ---
    plt.figure()
    plt.plot(df["year_month"], df["inventory_value"])
    plt.title("Total Inventory Value Over Time")
    plt.xlabel("Month")
    plt.ylabel("Inventory Value")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # --- Avg Unit Cost ---
    plt.figure()
    plt.plot(df["year_month"], df["avg_unit_cost"])
    plt.title("Average Unit Cost Over Time")
    plt.xlabel("Month")
    plt.ylabel("Avg Unit Cost")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_top_skus_latest(top_skus: pd.DataFrame, top_n: int=10) -> None:
    """
    Plots top SKUs by inventory value from the latest snapshot.
    """

    top_skus.plot(kind="barh")
    plt.title(f"Top {top_n} SKUs by Inventory Value (Latest Snapshot)")
    plt.xlabel("Inventory Value")
    plt.ylabel("SKU")
    plt.show()

def plot_top_sku_concentration(df: pd.DataFrame) -> None:
    """
    Plots SKU inventory value concentration by location.
    """

    plot_df = df.copy()

    # Create display label
    plot_df["location"] = (
        plot_df["region"] + " | " + plot_df["department"]
    )

    plot_df = plot_df.sort_values("value_share_pct")

    fig, ax = plt.subplots(figsize=(10,10))

    ax.barh(
        plot_df["location"],
        plot_df["value_share_pct"]
    )

    ax.set_title("Top SKU Concentration by Location")
    ax.set_xlabel(r"% of Inventory Value")
    ax.set_ylabel("Location")

    # Add SKU labels
    for i, (_, row) in enumerate(plot_df.iterrows()):
        ax.text(
            row["value_share_pct"] + 0.5,
            i,
            row["sku"],
            va="center"
        )

    # Add padding so labels fit
    max_val = plot_df["value_share_pct"].max()
    ax.set_xlim(0, max_val * 1.15)

    plt.tight_layout()
    plt.show()

def plot_inventory_value_pareto(sku_concentration: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))

    plt.plot(sku_concentration["cumulative_pct"], label="Cumulative Value Share")

    plt.axhline(0.8, linestyle="--", color="red", label="80% threshold")

    plt.title("SKU Inventory Value Pareto Curve")
    plt.xlabel("SKUs (ranked)")
    plt.ylabel(r"Cumulative % of Inventory Value")

    plt.legend()
    plt.tight_layout()
    plt.show()