import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np

def revenue_diff_rivers():
    rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 
    totals = [] 
    tot_2016 = 0
    tot_2020 = 0
    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        diff_2016 = opt_2016['profit'] - bottleneck_2016['profit']
        diff_2017 = opt_2017['profit'] - bottleneck_2017['profit']
        diff_2020 = opt_2020['profit'] - bottleneck_2020['profit']
        diff_nuclear = opt_nuclear['profit'] - bottleneck_nuclear['profit']
        diff_renewable = opt_renewable['profit'] - bottleneck_renewable['profit']

        print(f"{river}: Bottlenecks 2016: {sum(bottleneck_2016['profit'])}")
        print(f"{river}: Bottlenecks 2020: {sum(bottleneck_2020['profit'])}")
        tot_2016 += sum(bottleneck_2016['profit'])
        tot_2020 += sum(bottleneck_2020['profit'])
        width = 0.2
        x = np.arange(len(opt_2016['plant'].values)) * width * 6

        fig, ax = plt.subplots()
        bars1 = ax.bar(x, diff_2016, width, label='2016')
        bars2 = ax.bar(x - 1.5*width, diff_2017, width, label=f'2017')
        bars3 = ax.bar(x - 0.5*width, diff_2020, width, label='2020')
        bars4 = ax.bar(x + 0.5*width, diff_nuclear, width, label=f'Nuclear')
        bars5 = ax.bar(x + 1.5*width, diff_renewable, width, label=f'Renewable')

        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        total_river_revenue_avg = (sum(diff_2016) + sum(diff_2017) + sum(diff_2020) + sum(diff_nuclear) + sum(diff_renewable)) / 5 
        totals.append(total_river_revenue_avg)

        plt.legend()
        plt.title(f"{river} Revenue difference optimiaztion model vs. bottlenecks per plant")
        ax.set_xticks(x)
        ax.set_xticklabels(opt_2016['plant'].values, rotation=90)
        plt.ylabel("Revenue diff")
        plt.tight_layout()
        #plt.show()
    print(f"tot 2016: {tot_2016}")
    print(f"tot 2020: {tot_2020}")
    plt.bar(rivers, totals)
    plt.title("Total revenue diff per river")
    plt.ylabel("Revenue diff")
    plt.xticks(rotation=45)
    plt.tight_layout()
    print(f"total revenue diff all rivers: {sum(totals)}")
    #plt.show()


def expansions_rivers(river, discharge):
    base_path = f"{river}/scenarios/Dagens miljövillkor/results"
    file_name_2016 = f"{river} {discharge} 2016-01-01T08 2016-12-31T08 NonLinear Profit Dagens miljövillkor.csv"
    file_name_2017 = f"{river} {discharge} 2017-01-01T08 2017-12-31T08 NonLinear Profit Dagens miljövillkor.csv"
    file_name_2020 = f"{river} {discharge} 2020-01-01T08 2020-12-31T08 NonLinear Profit Dagens miljövillkor.csv"
    file_name_nuclear = f"{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv"
    file_name_renewable = f"{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv"

    data_2016 = pd.read_csv(f"{base_path}/{file_name_2016}")
    data_2017 = pd.read_csv(f"{base_path}/{file_name_2017}")
    data_2020 = pd.read_csv(f"{base_path}/{file_name_2020}")
    data_nuclear = pd.read_csv(f"{base_path}/{file_name_nuclear}")
    data_renewable = pd.read_csv(f"{base_path}/{file_name_renewable}")
    #data_bottlenecks = pd.read_csv(f"{river} Bottlenecks - plants.csv")

    no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
    no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
    no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
    no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
    no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

    discharge_label = 'max_power'
    
    #new_data_bottlenecks = []
    #for p in data_2016['plant'].values:
    #    if p in data_bottlenecks['plant'].values:
    #        new_data_bottlenecks.append(data_bottlenecks.loc[data_bottlenecks['plant'] == p,'increased_discharge'].iloc[0])
    #    else:
    #        new_data_bottlenecks.append(0)
    
    discharges = [
        data_2016[discharge_label] - no_expansion_2016[discharge_label],
        data_2017[discharge_label] - no_expansion_2017[discharge_label],
        data_2020[discharge_label] - no_expansion_2020[discharge_label],
        data_nuclear[discharge_label] - no_expansion_nuclear[discharge_label],
        data_renewable[discharge_label] - no_expansion_renewable[discharge_label],
        #pd.Series(new_data_bottlenecks) 
    ]

    width = 0.2
    x = np.arange(len(data_2016['plant'].values)) * width * 7


    fig, ax = plt.subplots()
    bars1 = ax.bar(x - 2.5*width, discharges[0], width, label='2016')
    bars2 = ax.bar(x - 1.5*width, discharges[1], width, label=f'2017')
    bars3 = ax.bar(x - 0.5*width, discharges[2], width, label='2020')
    bars4 = ax.bar(x + 0.5*width, discharges[3], width, label=f'Nuclear')
    bars5 = ax.bar(x + 1.5*width, discharges[4], width, label=f'Renewable')
   # bars6 = ax.bar(x + 2.5*width, discharges[5], width, label=f'Bottlenecks')

    plt.legend()
    plt.title(f"{river} plant-wise expansions")
    ax.set_xticks(x)
    ax.set_xticklabels(data_2016['plant'].values, rotation=90)
    plt.ylabel("Increased capacity")
    plt.tight_layout()
    plt.show()

def revenue_plants():
    rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 

    river_averages_opt = [] 
    river_averages_btl = []
    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        opts = [opt_2016, opt_2017, opt_2020, opt_nuclear, opt_renewable]
        bottlenecks = [bottleneck_2016, bottleneck_2017,bottleneck_2020, bottleneck_nuclear, bottleneck_renewable]
        no_expansion = [no_expansion_2016, no_expansion_2017, no_expansion_2020, no_expansion_nuclear, no_expansion_renewable]

        # average profit per plant in each river, optmodel
        avg_opt = 0 
        for opt, noexp in zip(opts, no_expansion):
            avg_opt += opt['profit'] - noexp['profit']
        avg_opt /= 5 

        # average profit per plant in each river, bottlenecks 
        avg_btl = 0 
        for btl, noexp in zip(bottlenecks, no_expansion):
            avg_btl += btl['profit'] - noexp['profit']
        avg_btl /= 5 

        #append average profit of all plants in each river 
        river_averages_opt.append(sum(avg_opt))
        river_averages_btl.append(sum(avg_btl)) 
        
        width = 0.2
        x = np.arange(len(opt_2016['plant'].values)) 

        fig, ax = plt.subplots()
        bars1 = ax.bar(x - width/2, avg_opt, width, label='Optimization')
        bars2 = ax.bar(x + width/2, avg_btl, width, label=f'Bottlenecks')

        plt.legend()
        plt.title(f"{river} Average increased revenue")
        ax.set_xticks(x)
        ax.set_xticklabels(opt_2016['plant'].values, rotation=90)
        plt.ylabel("Average increased revenue")
        plt.tight_layout()
        plt.show()
        
    avg_increased_revenue_diff = (np.array(river_averages_opt) - np.array(river_averages_btl)) 
    avg_increased_revenue_diff_per_increased_discharge = avg_increased_revenue_diff / np.array(increased_discharge)

    plt.bar(rivers, avg_increased_revenue_diff_per_increased_discharge)
    plt.title("Average increased revenue difference (opt vs. bottlenecks) per increased discharge")
    plt.ylabel("Avg increased revenue diff per increased discharge")
    plt.xticks(rotation=45)
    plt.tight_layout()
    print(f"total revenue diff all rivers: {sum(avg_increased_revenue_diff)}")
    plt.show()


def revenue_increase_percentage():
    rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 

    river_averages_opt_increase = [] 
    river_averages_btl_increase = []
    river_averages_np_exp = []
    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        opts = [opt_2016, opt_2017, opt_2020, opt_nuclear, opt_renewable]
        bottlenecks = [bottleneck_2016, bottleneck_2017,bottleneck_2020, bottleneck_nuclear, bottleneck_renewable]
        no_expansion = [no_expansion_2016, no_expansion_2017, no_expansion_2020, no_expansion_nuclear, no_expansion_renewable]

        # average profit per plant in each river, optmodel
        avg_opt = 0 
        for opt, noexp in zip(opts, no_expansion):
            avg_opt += opt['profit'] - noexp['profit']
        avg_opt /= 5 

        # average profit per plant in each river, bottlenecks 
        avg_btl = 0 
        avg_no_exp = 0
        for btl, noexp in zip(bottlenecks, no_expansion):
            avg_btl += btl['profit'] - noexp['profit']
            avg_no_exp += noexp['profit']
        avg_btl /= 5 
        avg_no_exp /= 5 

        #append average profit of all plants in each river 
        river_averages_opt_increase.append(sum(avg_opt))
        river_averages_btl_increase.append(sum(avg_btl)) 
        river_averages_np_exp.append(sum(avg_no_exp))
        
        """ 
        width = 0.2
        x = np.arange(len(opt_2016['plant'].values)) 

        fig, ax = plt.subplots()
        bars1 = ax.bar(x - width/2, avg_opt, width, label='Optimization')
        bars2 = ax.bar(x + width/2, avg_btl, width, label=f'Bottlenecks')

        plt.legend()
        plt.title(f"{river} Average profit")
        ax.set_xticks(x)
        ax.set_xticklabels(opt_2016['plant'].values, rotation=90)
        plt.ylabel("Average profit")
        plt.tight_layout()
        plt.show()
        """
    avg_increased_revenue_as_percent_opt = (np.array(river_averages_opt_increase) / np.array(river_averages_np_exp)) 
    avg_increased_revenue_as_percent_btl = (np.array(river_averages_btl_increase) / np.array(river_averages_np_exp)) 
    
    width = 0.2
    x = np.arange(len(rivers)) 
    print(f"Optimization: {sum(avg_increased_revenue_as_percent_opt)}")
    print(f"Bottlenecks: {sum(avg_increased_revenue_as_percent_btl)}")

    fig, ax = plt.subplots()
    bars1 = ax.bar(x - width/2, avg_increased_revenue_as_percent_opt, width, label='Optimization')
    bars2 = ax.bar(x + width/2, avg_increased_revenue_as_percent_btl, width, label=f'Bottlenecks')

    plt.legend()
    plt.title(f"Average percentage increased revenue")
    ax.set_xticks(x)
    ax.set_xticklabels(rivers, rotation=90)
    plt.ylabel("Increased revenue percent")
    plt.tight_layout()
    plt.show()


def max_capacity_increase_percentage():
    rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 

    river_averages_opt_increase = [] 
    river_averages_btl_increase = []
    river_averages_np_exp = []
    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        opts = [opt_2016, opt_2017, opt_2020, opt_nuclear, opt_renewable]
        bottlenecks = [bottleneck_2016, bottleneck_2017,bottleneck_2020, bottleneck_nuclear, bottleneck_renewable]
        no_expansion = [no_expansion_2016, no_expansion_2017, no_expansion_2020, no_expansion_nuclear, no_expansion_renewable]

        # average max capacity per plant in each river, optmodel
        avg_opt = 0 
        for opt, noexp in zip(opts, no_expansion):
            avg_opt += opt['max_power'] - noexp['max_power']
        avg_opt /= 5 

        # average max capacity per plant in each river, bottlenecks 
        avg_btl = 0 
        avg_no_exp = 0
        for btl, noexp in zip(bottlenecks, no_expansion):
            avg_btl += btl['max_power'] - noexp['max_power']
            avg_no_exp += noexp['max_power']
        avg_btl /= 5 
        avg_no_exp /= 5 

        #append average profit of all plants in each river 
        river_averages_opt_increase.append(sum(avg_opt))
        river_averages_btl_increase.append(sum(avg_btl)) 
        river_averages_np_exp.append(sum(avg_no_exp))
        
        """ 
        width = 0.2
        x = np.arange(len(opt_2016['plant'].values)) 

        fig, ax = plt.subplots()
        bars1 = ax.bar(x - width/2, avg_opt, width, label='Optimization')
        bars2 = ax.bar(x + width/2, avg_btl, width, label=f'Bottlenecks')

        plt.legend()
        plt.title(f"{river} Average profit")
        ax.set_xticks(x)
        ax.set_xticklabels(opt_2016['plant'].values, rotation=90)
        plt.ylabel("Average profit")
        plt.tight_layout()
        plt.show()
        """
    avg_increased_revenue_as_percent_opt = (np.array(river_averages_opt_increase) / np.array(river_averages_np_exp)) 
    avg_increased_revenue_as_percent_btl = (np.array(river_averages_btl_increase) / np.array(river_averages_np_exp)) 
    
    width = 0.2
    x = np.arange(len(rivers)) 
    print(f"Optimization: {sum(avg_increased_revenue_as_percent_opt)}")
    print(f"Bottlenecks: {sum(avg_increased_revenue_as_percent_btl)}")

    fig, ax = plt.subplots()
    bars1 = ax.bar(x - width/2, avg_increased_revenue_as_percent_opt, width, label='Optimization')
    bars2 = ax.bar(x + width/2, avg_increased_revenue_as_percent_btl, width, label=f'Bottlenecks')

    plt.legend()
    plt.title(f"Average percentual increased capacity")
    ax.set_xticks(x)
    ax.set_xticklabels(rivers, rotation=90)
    plt.ylabel("Increased capacity percent")
    plt.tight_layout()
    plt.show()
#rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
#increased = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 
#for river, discharge in zip(rivers, increased): 
#    expansions_rivers(river, discharge)
#revenue_diff_rivers()
#revenue_plants()
#revenue_increase_percentage()
#max_capacity_increase_percentage()



def revenue_increase_percentage_per_year():
    rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 

    opt_rivers_2016 = []
    opt_rivers_2017 = []
    opt_rivers_2020 = []
    opt_rivers_nuclear = []
    opt_rivers_renewable = []

    btl_rivers_2016 = []
    btl_rivers_2017 = []
    btl_rivers_2020 = []
    btl_rivers_nuclear = []
    btl_rivers_renewable = []

    river_averages_np_exp = []
    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        
        opt_rivers_2016.append(sum(opt_2016['profit'] - no_expansion_2016['profit'])/sum(no_expansion_2016['profit']))
        opt_rivers_2017.append(sum(opt_2017['profit'] - no_expansion_2017['profit'])/sum(no_expansion_2017['profit']))
        opt_rivers_2020.append(sum(opt_2020['profit'] - no_expansion_2020['profit'])/sum(no_expansion_2020['profit']))
        opt_rivers_nuclear.append(sum(opt_nuclear['profit'] - no_expansion_nuclear['profit'])/sum(no_expansion_nuclear['profit']))
        opt_rivers_renewable.append(sum(opt_renewable['profit'] - no_expansion_renewable['profit'])/sum(no_expansion_renewable['profit']))

        btl_rivers_2016.append(sum(bottleneck_2016['profit'] - no_expansion_2016['profit'])/sum(no_expansion_2016['profit']))
        btl_rivers_2017.append(sum(bottleneck_2017['profit'] - no_expansion_2017['profit'])/sum(no_expansion_2017['profit']))
        btl_rivers_2020.append(sum(bottleneck_2020['profit'] - no_expansion_2020['profit'])/sum(no_expansion_2020['profit']))
        btl_rivers_nuclear.append(sum(bottleneck_nuclear['profit'] - no_expansion_nuclear['profit'])/sum(no_expansion_nuclear['profit']))
        btl_rivers_renewable.append(sum(bottleneck_renewable['profit'] - no_expansion_renewable['profit'])/sum(no_expansion_renewable['profit']))


    width = 0.2
    x = np.arange(len(rivers)) * width * 6

    fig, ax = plt.subplots()
    bars1 = ax.bar(x - 2*width, btl_rivers_2016, width, label='2016')
    bars2 = ax.bar(x - 1*width, btl_rivers_2017, width, label=f'2017')
    bars3 = ax.bar(x, btl_rivers_2020, width, label='2020')
    bars4 = ax.bar(x + 1*width, btl_rivers_nuclear, width, label=f'Nuclear')
    bars5 = ax.bar(x + 2*width, btl_rivers_renewable, width, label=f'Renewable')

    plt.legend()
    plt.title(f"Percentage increase revenue per year - Bottlenecks")
    ax.set_xticks(x)
    ax.set_xticklabels(rivers, rotation=90)
    plt.ylabel("Increased revenue percent")
    plt.tight_layout()
    plt.show()
    ########################
    fig, ax = plt.subplots()
    bars1 = ax.bar(x - 2*width, opt_rivers_2016, width, label='2016')
    bars2 = ax.bar(x - 1*width, opt_rivers_2017, width, label=f'2017')
    bars3 = ax.bar(x, opt_rivers_2020, width, label='2020')
    bars4 = ax.bar(x + 1*width, opt_rivers_nuclear, width, label=f'Nuclear')
    bars5 = ax.bar(x + 2*width, opt_rivers_renewable, width, label=f'Renewable')

    plt.legend()
    plt.title(f"Percentage increase revenue per year - Optimization")
    ax.set_xticks(x)
    ax.set_xticklabels(rivers, rotation=90)
    plt.ylabel("Increased revenue percent")
    plt.tight_layout()
    plt.show()


    opt_data = np.array([opt_rivers_2016, opt_rivers_2017, opt_rivers_2020, opt_rivers_nuclear, opt_rivers_renewable])
    opt_river_variances = np.var(opt_data, axis=0)
    print(f"Opt: {opt_river_variances}")

    btl_data = np.array([btl_rivers_2016, btl_rivers_2017, btl_rivers_2020, btl_rivers_nuclear, btl_rivers_renewable])
    btl_river_variances = np.var(btl_data, axis=0)
    print(f"Btl: {btl_river_variances}")

    print(f"Average opt: {sum(opt_river_variances) / len(opt_river_variances)}")
    print(f"Average btl: {sum(btl_river_variances) / len(btl_river_variances)}")

    print(f"Average both: {(sum(opt_river_variances) + sum(btl_river_variances)) / (len(opt_river_variances) + len(btl_river_variances))}")

#revenue_increase_percentage_per_year()
#expansions_rivers("Skellefteälven", 935)
revenue_plants()