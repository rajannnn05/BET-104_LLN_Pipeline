"""
boxplot.py
Reads the combined CSV and draws a boxplot grouped by k.
Uses seaborn for a slightly cleaner look.
The dashed line marks the true population mean = (n+1)/2.
"""

import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

n = snakemake.params.n
true_mean = (n + 1) / 2

df = pd.read_csv(snakemake.input[0])

# keep k as string for x-axis labels
df["k_label"] = df["k"].apply(lambda x: f"k={x}")

# preserve order
ordered = [f"k={k}" for k in sorted(df["k"].unique())]

fig, ax = plt.subplots(figsize=(11, 5))

sns.boxplot(
    data=df,
    x="k_label",
    y="mean",
    order=ordered,
    color="steelblue",
    width=0.5,
    linewidth=1.2,
    flierprops={"marker": "x", "markersize": 5, "markeredgecolor": "grey"},
    ax=ax
)

# true mean reference line
ax.axhline(true_mean, linestyle="--", color="tomato", linewidth=1.5,
           label=f"true mean = {true_mean:.1f}")

ax.set_title(f"Law of Large Numbers  (n = {n})", fontsize=13)
ax.set_xlabel("sample size k", fontsize=11)
ax.set_ylabel("sample mean", fontsize=11)
ax.legend(fontsize=10)
ax.grid(axis="y", alpha=0.4)

sns.despine()

os.makedirs(os.path.dirname(snakemake.output[0]), exist_ok=True)
fig.tight_layout()
fig.savefig(snakemake.output[0], dpi=200)
print(f"saved: {snakemake.output[0]}")
