"""Functions shared by the notebooks."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "customers.csv"
DATA_URL = (
    "https://raw.githubusercontent.com/nailson/ifood-data-business-analyst-test/"
    "master/ml_project1_data.csv"
)

# Campaign values given in the case, in monetary units (MU)
CONTACT_COST = 3
REVENUE_PER_SALE = 11
BREAK_EVEN = CONTACT_COST / REVENUE_PER_SALE

RANDOM_STATE = 42
FEATURES = ["recency", "purchases", "log_spend"]
SEGMENTS = ["Recent, high value", "Cooling, high value", "Recent, low value", "Cooling, low value"]

BLUE, ORANGE, GRAY, MUTED = "#257de0", "#e07b25", "#c2c2c2", "#666666"
SEGMENT_COLORS = dict(zip(SEGMENTS, [BLUE, ORANGE, "#8dbdf0", "#f0c39b"]))


# Data


def load_raw():
    """Read the data, downloading it the first time."""
    if not DATA_FILE.exists():
        pd.read_csv(DATA_URL).to_csv(DATA_FILE, index=False)
    return pd.read_csv(DATA_FILE)


def load_customers():
    """One row per customer, with readable names."""
    raw = load_raw()
    products = {
        "MntWines": "wine",
        "MntFruits": "fruit",
        "MntMeatProducts": "meat",
        "MntFishProducts": "fish",
        "MntSweetProducts": "sweets",
    }
    channels = {
        "NumWebPurchases": "web",
        "NumCatalogPurchases": "catalog",
        "NumStorePurchases": "store",
    }
    past_campaigns = [f"AcceptedCmp{i}" for i in range(1, 6)]

    df = raw.rename(columns=products | channels)[[*products.values(), *channels.values()]]
    df["customer_id"] = raw["ID"]
    df["income"] = raw["Income"]
    df["has_children"] = (raw["Kidhome"] + raw["Teenhome"] > 0).astype(int)
    df["recency"] = raw["Recency"]
    df["purchases"] = raw[list(channels)].sum(axis=1)
    df["spend"] = raw[list(products)].sum(axis=1)
    df["log_spend"] = np.log1p(df["spend"])
    df["discount_purchases"] = raw["NumDealsPurchases"]
    df["bought_before"] = raw[past_campaigns].any(axis=1).astype(int)
    df["bought"] = raw["Response"]
    return df


# Segments


def fit_segments(df, k=4, features=FEATURES, seed=RANDOM_STATE):
    model = make_pipeline(StandardScaler(), KMeans(k, n_init=10, random_state=seed))
    return model.fit(df[features])


def assign_segments(model, df):
    """Name of the segment of each customer."""
    groups = model.predict(df[FEATURES])
    average = df.groupby(groups)[["recency", "log_spend"]].mean()

    names = {}
    for group, row in average.iterrows():
        when = "Recent" if row["recency"] < df["recency"].mean() else "Cooling"
        value = "high" if row["log_spend"] > df["log_spend"].mean() else "low"
        names[group] = f"{when}, {value} value"
    return pd.Categorical([names[group] for group in groups], categories=SEGMENTS)


def compare_k(df, k_values=range(2, 9), features=FEATURES, repeats=20):
    """Inertia, silhouette and stability for each number of groups.

    Stability: agreement (adjusted Rand index) between the groups created with all
    customers and with random samples of 80% of them. 1 means identical groups.
    """
    rows = []
    for k in k_values:
        model = fit_segments(df, k, features)
        labels = model[-1].labels_
        agreement = []
        for i in range(repeats):
            other = fit_segments(df.sample(frac=0.8, random_state=i), k, features, seed=i)
            agreement.append(adjusted_rand_score(labels, other.predict(df[features])))
        rows.append(
            {
                "k": k,
                "inertia": model[-1].inertia_,
                "silhouette": silhouette_score(model[0].transform(df[features]), labels),
                "stability": np.mean(agreement),
                "worst_stability": min(agreement),
            }
        )
    return pd.DataFrame(rows).set_index("k")


# Campaign


def campaign_result(bought):
    """Result of calling a group of customers. `bought` has 1 for each sale."""
    contacts, sales = len(bought), int(bought.sum())
    return pd.Series(
        {
            "contacts": contacts,
            "sales": sales,
            "conversion": sales / contacts if contacts else np.nan,
            "profit": sales * REVENUE_PER_SALE - contacts * CONTACT_COST,
        }
    )


# Charts


def set_style():
    plt.rcParams.update(
        {
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.axisbelow": True,
            "axes.labelcolor": MUTED,
            "grid.color": "#e7e7e7",
        }
    )


def conversion_bars(ax, conversion, title):
    """Horizontal bars, blue when the group pays for its own calls."""
    colors = [BLUE if rate > BREAK_EVEN else GRAY for rate in conversion]
    bars = ax.barh(conversion.index.astype(str), conversion * 100, color=colors, height=0.6)
    ax.bar_label(bars, fmt="%.0f%%", padding=6, backgroundcolor="white", fontsize=9)
    ax.axvline(BREAK_EVEN * 100, color=MUTED, linewidth=1, linestyle="--", zorder=0)
    ax.set(title=title, xticks=[], xlabel=f"Dashed line: break-even, {BREAK_EVEN:.0%}")
    ax.invert_yaxis()
    ax.margins(x=0.12)


def save(fig, name):
    fig.savefig(ROOT / "images" / f"{name}.png", dpi=150, bbox_inches="tight")
