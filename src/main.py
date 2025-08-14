import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np


def plot_river(river, discharge):
    base_path = f"{river}/scenarios/Dagens miljövillkor/results"
    file_name_2016 = f"{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv"
    file_name_2017 = f"{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv"
    file_name_2020 = f"{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv"
    file_name_nuclear = f"{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv"
    file_name_renewable = f"{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv"

    data_2016 = pd.read_csv(f"{base_path}/{file_name_2016}")
    data_2017 = pd.read_csv(f"{base_path}/{file_name_2017}")
    data_2020 = pd.read_csv(f"{base_path}/{file_name_2020}")
    data_nuclear = pd.read_csv(f"{base_path}/{file_name_nuclear}")
    data_renewable = pd.read_csv(f"{base_path}/{file_name_renewable}")
    data_bottlenecks = pd.read_csv(f"{river} Bottlenecks - plants.csv")

    discharge_label = 'increased_discharge'

    new_data_bottlenecks = []
    for p in data_2016['plant'].values:
        if p in data_bottlenecks['plant'].values:
            new_data_bottlenecks.append(data_bottlenecks.loc[data_bottlenecks['plant'] == p,'increased_discharge'].iloc[0])
        else:
            new_data_bottlenecks.append(0)
    
    discharges = [
        data_2016[discharge_label],
        data_2017[discharge_label],
        data_2020[discharge_label],
        data_nuclear[discharge_label],
        data_renewable[discharge_label],
        pd.Series(new_data_bottlenecks) 
    ]

    width = 0.1
    x = np.arange(len(data_2016['plant'].values))

    fig, ax = plt.subplots()
    bars1 = ax.bar(x - 2.5*width, discharges[0], width, label='2016')
    bars2 = ax.bar(x - 1.5*width, discharges[1], width, label=f'2017')
    bars3 = ax.bar(x - 0.5*width, discharges[2], width, label='2020')
    bars4 = ax.bar(x + 0.5*width, discharges[3], width, label=f'Nuclear')
    bars5 = ax.bar(x + 1.5*width, discharges[4], width, label=f'Renewable')
    bars6 = ax.bar(x + 2.5*width, discharges[5], width, label=f'Bottlenecks')

    plt.legend()
    plt.title(f"{river} plant-wise expansions")
    ax.set_xticks(x)
    ax.set_xticklabels(data_2016['plant'].values, rotation=90)
    plt.ylabel("Increased discharge")
    plt.tight_layout()
    plt.show()

rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
increased = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 
for river, discharge in zip(rivers, increased): 
    plot_river(river, discharge)