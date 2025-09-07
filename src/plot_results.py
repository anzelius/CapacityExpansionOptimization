import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from helper_analyze import read_results_from_csv 
import seaborn as sns


rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
years = ["2016", "2017", "2020", "nuclear", "renewable"]
runs = ["bottlenecks", "optimization"]


def plot_var(res):
    df = get_df(res) 
    sns.set(style="whitegrid")

    plt.figure(figsize=(12, 6))

    sns.boxplot(
        data=df,
        x="River",
        y="Value",
        hue="Run",
        palette={"bottlenecks": "#F26C65", "optimization": "#31C3C6"},
        width=0.6
    )

    title = "Revenue" if res == "profit" else "Capacity"
    plt.ylabel(f"Increased {title} (%)")
    plt.title(f"Variation in Increased {title}")
    plt.xticks(rotation=45)

    plt.xlabel("")            
    plt.ylabel("")         
    plt.legend(title=None) 

    plt.grid(axis='y', linestyle=':', color='lightgrey', linewidth=1)

    plt.tight_layout()
    plt.show()



def get_df(res):
    results_optimization, results_bottlenecks, results_no_expansion = read_results_from_csv()

    data = {
        "Year": [],
        "River": [],
        "Run": [],
        "Value": []
    }
    opt_increases = 0
    btl_increases = 0
    btl_no_exp = 0 
    opt_no_exp = 0
    for year in years:
        for river in rivers:
            for run in runs:
                if run == "bottlenecks":
                    data["Year"].append(year)
                    data["River"].append(river)
                    data["Run"].append(run)
                    increase = sum(results_bottlenecks[(year, river)][res])-sum(results_no_expansion[(year, river)][res])
                    increase_percent = (increase / sum(results_no_expansion[(year, river)][res])) * 100
                    data["Value"].append(increase_percent)
                    btl_increases = increase
                    btl_no_exp = sum(results_no_expansion[(year, river)][res])
                elif run =="optimization":
                    data["Year"].append(year)
                    data["River"].append(river)
                    data["Run"].append(run)
                    increase = sum(results_optimization[(year, river)][res])-sum(results_no_expansion[(year, river)][res])
                    increase_percent = (increase / sum(results_no_expansion[(year, river)][res])) * 100
                    data["Value"].append(increase_percent)
                    opt_increases += increase
                    opt_no_exp = sum(results_no_expansion[(year, river)][res])
                else:
                    print("ERRROR")
    df = pd.DataFrame(data)
    print(opt_increases / opt_no_exp )
    print(btl_increases / btl_no_exp )
    return df 



def plot_main_result(res):  # res = {"profit", "max_power"}
    df = get_df(res)    

    summary = df.groupby(["River", "Run"])["Value"].agg(["mean", "std"]).reset_index()

    categories = runs  
    labels = rivers
    x = np.arange(len(labels)) 
    width = 0.35  

    colors = {
        "bottlenecks": "#F26C65",   
        "optimization": "#31C3C6"  
    }

    fig, ax = plt.subplots(figsize=(10, 6))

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

    title = "Revenue" if res == "profit" else "Capacity"
    ax.set_ylabel(f"Increased {title} (%)")
    ax.set_title(f"Increased {title} for Investigated Rivers")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45)
    ax.legend()

    ax.yaxis.grid(True, linestyle=":", color="lightgrey", linewidth=1)
    ax.xaxis.grid(False)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()


plot_var("max_power")