import pandas as pd 

rivers = ["Dalälven", "Götaälv", "Indalsälven", "Ljungan", "Ljusnan", "Luleälven", "Skellefteälven", "Umeälven", "Ångermanälven"]
def read_results_from_csv():
    increased_discharge = [1408, 865, 1344, 144, 367, 2581, 270, 371, 496] 

    results_optimization = {}
    results_bottlenecks = {}
    results_no_expansion = {}

    for river, discharge in zip(rivers, increased_discharge):
        base_path = f"{river}/scenarios/Dagens miljövillkor/results"

        opt_2016 = pd.read_csv(f"{base_path}/{river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2017 = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_2020 = pd.read_csv(f"{base_path}/{river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        opt_nuclear = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        opt_renewable = pd.read_csv(f"{base_path}/{river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        results_optimization[("2016", river)] = opt_2016
        results_optimization[("2017", river)] = opt_2017
        results_optimization[("2020", river)] = opt_2020
        results_optimization[("nuclear", river)] = opt_nuclear
        results_optimization[("renewable", river)] = opt_renewable

        bottleneck_2016 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2017 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_2020 = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_nuclear = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        bottleneck_renewable = pd.read_csv(f"{base_path}/Bottlenecks {river} {discharge} 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        results_bottlenecks[("2016", river)] = bottleneck_2016
        results_bottlenecks[("2017", river)] = bottleneck_2017
        results_bottlenecks[("2020", river)] = bottleneck_2020
        results_bottlenecks[("nuclear", river)] = bottleneck_nuclear
        results_bottlenecks[("renewable", river)] = bottleneck_renewable


        no_expansion_2016 = pd.read_csv(f"{base_path}/No expansions {river} 0 2016-01-01T08 2016-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2017 = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_2020 = pd.read_csv(f"{base_path}/No expansions {river} 0 2020-01-01T08 2020-12-31T08  NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_nuclear = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Nuclear NonLinear Profit Dagens miljövillkor.csv")
        no_expansion_renewable = pd.read_csv(f"{base_path}/No expansions {river} 0 2017-01-01T08 2017-12-31T08 Renewable NonLinear Profit Dagens miljövillkor.csv")

        results_no_expansion[("2016", river)] = no_expansion_2016
        results_no_expansion[("2017", river)] = no_expansion_2017
        results_no_expansion[("2020", river)] = no_expansion_2020
        results_no_expansion[("nuclear", river)] = no_expansion_nuclear
        results_no_expansion[("renewable", river)] = no_expansion_renewable

    return results_optimization, results_bottlenecks, results_no_expansion

def check():
    scenarios = ["2016", "2017", "2020", "nuclear", "renewable"]
    results_optimization, results_bottlenecks, results_no_expansion = read_results_from_csv()

    tot_profit = 0
    tot_capacity = 0 
    for river in rivers:
        tot_profit += sum(results_no_expansion[("2020", river)]["profit"])
        tot_capacity += sum(results_no_expansion[("2020", river)]["max_power"])

    print(f"Profit: {tot_profit}")
    print(f"Capacity: {tot_capacity}")

