import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import pandas as pd
import os
import sys

sys.path.append(os.path.dirname(__file__))
from load_data import load_all

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_PATH, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
COLORS = sns.color_palette("muted", 10)


def save(name):
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_PATH, name), dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {name}")


def plot_top_bottom(df):
    df19 = df[df["Year"] == 2019].sort_values("Score", ascending=False)
    top10 = df19.head(10)
    bot10 = df19.tail(10)

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle(
        "Top 10 vs Bottom 10 Happiest Countries (2019)", fontsize=15, fontweight="bold"
    )

    axes[0].barh(top10["Country"][::-1], top10["Score"][::-1], color=COLORS[0])
    axes[0].set_title("Top 10 Happiest")
    axes[0].set_xlabel("Happiness Score")

    axes[1].barh(bot10["Country"][::-1], bot10["Score"][::-1], color=COLORS[3])
    axes[1].set_title("Bottom 10 Happiest")
    axes[1].set_xlabel("Happiness Score")

    save("top_bottom_10.png")


def plot_correlation(df):
    df19 = df[df["Year"] == 2019]
    cols = ["Score", "GDP", "Social", "Health", "Freedom", "Generosity", "Corruption"]
    corr = df19[cols].dropna().corr()

    plt.figure(figsize=(9, 7))
    sns.heatmap(
        corr, annot=True, fmt=".2f", cmap="coolwarm", linewidths=0.5, square=True
    )
    plt.title("Correlation Heatmap (2019)", fontsize=14, fontweight="bold")
    save("correlation_heatmap.png")


def plot_scatter(df):
    df19 = df[df["Year"] == 2019].dropna(subset=["GDP", "Freedom", "Score"])

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Factors vs Happiness Score (2019)", fontsize=14, fontweight="bold")

    axes[0].scatter(df19["GDP"], df19["Score"], alpha=0.7, color=COLORS[0])
    axes[0].set_xlabel("GDP per Capita")
    axes[0].set_ylabel("Happiness Score")
    axes[0].set_title("GDP vs Happiness")

    axes[1].scatter(df19["Freedom"], df19["Score"], alpha=0.7, color=COLORS[2])
    axes[1].set_xlabel("Freedom Score")
    axes[1].set_ylabel("Happiness Score")
    axes[1].set_title("Freedom vs Happiness")

    save("scatter_factors.png")


def plot_trend(df):
    top5 = df[df["Year"] == 2019].nlargest(5, "Score")["Country"].tolist()
    trend = df[df["Country"].isin(top5)]

    plt.figure(figsize=(11, 6))
    for i, country in enumerate(top5):
        data = trend[trend["Country"] == country].sort_values("Year")
        plt.plot(
            data["Year"],
            data["Score"],
            marker="o",
            label=country,
            color=COLORS[i],
            linewidth=2,
        )

    plt.title(
        "Happiness Score Trend (2015–2019) — Top 5 Countries",
        fontsize=14,
        fontweight="bold",
    )
    plt.xlabel("Year")
    plt.ylabel("Happiness Score")
    plt.legend()
    plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(1))
    save("trend_top5.png")


if __name__ == "__main__":
    df = load_all()
    print("Generating visualizations...")
    plot_top_bottom(df)
    plot_correlation(df)
    plot_scatter(df)
    plot_trend(df)
    print("All charts saved to outputs/")
