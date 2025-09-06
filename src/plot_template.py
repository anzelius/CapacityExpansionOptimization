import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Example setup — replace this with your actual data loading
years = [2018, 2019, 2020, 2021, 2022]
rivers = [f"River{i}" for i in range(1, 10)]
runs = ["bottleneck", "optimization"]

# Simulate data: 5 years * 9 rivers * 2 runs = 90 data points
np.random.seed(0)
data = {
    "Year": [],
    "River": [],
    "Run": [],
    "Value": []
}

for year in years:
    for river in rivers:
        for run in runs:
            # Simulated value, replace with your real data
            val = np.random.normal(loc=100, scale=10)
            data["Year"].append(year)
            data["River"].append(river)
            data["Run"].append(run)
            data["Value"].append(val)

df = pd.DataFrame(data)

# Compute mean and std per River and Run over all years
summary = df.groupby(["River", "Run"])["Value"].agg(["mean", "std"]).reset_index()

# Prepare for plotting
categories = runs  # ["bottleneck", "optimization"]
labels = rivers
x = np.arange(len(labels))  # x locations for the groups
width = 0.35  # bar width

# Color mapping for runs
colors = {
    "bottleneck": "#F26C65",   # orangey
    "optimization": "#31C3C6"  # cyan
}

fig, ax = plt.subplots(figsize=(10, 6))

# Plot bars
for i, run in enumerate(categories):
    subset = summary[summary["Run"] == run]
    ax.bar(
        x + i*width - width/2,
        subset["mean"],
        width,
        yerr=subset["std"],
        capsize=5,
        label=run.capitalize(),
        color=colors[run],
        alpha=0.95,
        edgecolor=None  # no border
    )

# Labels, legend, and grid
ax.set_ylabel("Average Value")
ax.set_title("Average Value per River and Run (mean ± std over years)")
ax.set_xticks(x)
ax.set_xticklabels(labels, rotation=45)
ax.legend(title="Run")

# Light horizontal grid behind bars
ax.yaxis.grid(True, linestyle=":", color="lightgrey", linewidth=1)
ax.xaxis.grid(False)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()


########################
# Suggestion #2
########################

# Sample data
data = {
    "Year": [2018, 2019, 2020, 2021, 2022]*6,
    "Revenue": [
        100, 120, 90, 110, 105,    # Product A, Category X
        95, 115, 85, 100, 102,     # Product A, Category Y
        80, 95, 85, 70, 100,       # Product B, Category X
        75, 85, 90, 78, 88,        # Product B, Category Y
        60, 65, 70, 72, 68,        # Product C, Category X
        55, 58, 62, 60, 59         # Product C, Category Y
    ],
    "Product": ["A"]*10 + ["B"]*10 + ["C"]*10,
    "Category": ["X"]*5 + ["Y"]*5 + ["X"]*5 + ["Y"]*5 + ["X"]*5 + ["Y"]*5
}
df = pd.DataFrame(data)

# Compute summary statistics
summary = df.groupby(["Product", "Category"])["Revenue"].agg(["mean", "std"]).reset_index()

# Setup
categories = summary["Category"].unique()
products = summary["Product"].unique()
x = np.arange(len(products))
width = 0.35

# 🌸 Prettier pastel colors (handpicked or use seaborn/ColorBrewer inspiration)
colors = {
    #"X": "#A6CEE3",  # soft blue
    #"Y": "#FB9A99",  # soft pink
    "X": "#F26C65",
    "Y": "#31C3C6"
}

fig, ax = plt.subplots(figsize=(8, 6))

# Plot bars without edgecolor
for i, cat in enumerate(categories):
    subset = summary[summary["Category"] == cat]
    ax.bar(
        x + i * width - width / 2,
        subset["mean"],
        width,
        yerr=subset["std"],
        capsize=5,
        label=f"Category {cat}",
        color=colors[cat],
        alpha=0.95
    )

# Labels and title
ax.set_ylabel("Average Revenue")
ax.set_title("Average Revenue by Product and Category")
ax.set_xticks(x)
ax.set_xticklabels(products)
ax.legend(title="Category")

# Horizontal grid only — behind bars
ax.yaxis.grid(True, linestyle=":", color="lightgrey", linewidth=1)
ax.xaxis.grid(False)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()
