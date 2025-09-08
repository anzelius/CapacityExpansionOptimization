import Pkg
Pkg.activate("C:/Users/TussAnzelius/.julia/environments/exjobb")
using JLD2
using CSV, DataFrames, Dates

function read_results_one_river_bottlenecks_lhq(path, filename)
    profit,                     # Float64
    power_turbines,             # OrderedCollections.OrderedDict{Tuple{DateTime, Symbol, Int64}, Float64}
    discharge,                  # OrderedCollections.OrderedDict{Tuple{DateTime, Symbol, Int64}, Float64}
    PLANT,                      # Vector{Symbol}
    PPLANT,                     # Vector{Symbol}
    TURBINE,                    # Dict{Symbol, Vector{Int64}}
    date_TIME,                  # Vector{DateTime}
    spot_price =                # Dict{Int64, Float64}                              
            load("$path/$filename", "profit", "power_production", "discharge", 
            "PLANT", "PPLANT", "TURBINE", "date_TIME","spot_price")


    return (; profit, power_turbines, discharge, PLANT, PPLANT, TURBINE, date_TIME, spot_price)    
end 


function read_results_one_river(path, filename)
    profit,                     # Float64
    power_turbines,             # OrderedCollections.OrderedDict{Tuple{DateTime, Symbol, Int64}, Float64}
    discharge,                  # OrderedCollections.OrderedDict{Tuple{DateTime, Symbol, Int64}, Float64}
    PLANT,                      # Vector{Symbol}
    PPLANT,                     # Vector{Symbol}
    TURBINE,                    # Dict{Symbol, Vector{Int64}}
    date_TIME,                  # Vector{DateTime}
    spot_price,                 # Dict{Int64, Float64}
    added_discharge_flow,
    power_production_added,
    added_discharge_capacity =                              
            load("$path/$filename", "profit", "power_production", "discharge", 
            "PLANT", "PPLANT", "TURBINE", "date_TIME","spot_price",
            "added_discharge_flow", "power_production_added", "added_discharge_capacity")


    return (; profit, power_turbines, discharge, power_production_added,
            added_discharge_flow, added_discharge_capacity, PLANT, PPLANT, TURBINE, date_TIME, spot_price)    
end 

#path_ = "$river/scenarios/Dagens miljövillkor/results"
# filename_ = "2016-01-01T08 to 2016-12-31T08 Profit Linear Dagens miljövillkor 0.jld2"
function create_csv(path, filename) 
    run = read_results_one_river(path, filename)
    river = split(path, '/')[1]
    _, _, _, _, model, _, _, added = split(filename, ' ')

    new_data = DataFrame(plant = [], increased_discharge = [], max_power = [], profit = [])
    is_dict = (run.added_discharge_capacity isa Dict) ? true : false 
    for (i, p) in enumerate(run.PPLANT)
        increased_discharge = run.added_discharge_capacity[is_dict ? p : i]
        max_power=maximum([run.power_production_added[is_dict ? DateTime(d) : t, is_dict ? p : i]+sum(run.power_turbines[d, p, j] for j in run.TURBINE[p]) for (t, d) in enumerate(run.date_TIME)])
        profit = sum(run.power_turbines[t, p, j]*run.spot_price[DateTime(t)] for j in run.TURBINE[p] for t in run.date_TIME) /1e6 +
                  sum(run.power_production_added[is_dict ? DateTime(d) : t, is_dict ? p : i]* run.spot_price[DateTime(d)] for (t, d) in enumerate(run.date_TIME)) / 1e6          
        
        push!(new_data, (plant = String(p), increased_discharge=increased_discharge, max_power = max_power, profit=profit))
    end 
    
    CSV.write("$river $model $(split(added, '.')[1]) - plants.csv", new_data)
end

function create_csv2(path, filename) 
    run = read_results_one_river(path, filename)
    river = split(path, '/')[1]
    _, _, _, _, model, _, _, added = split(filename, ' ')

    new_data = DataFrame(plant = [], increased_discharge = [], max_power = [], profit = [])

    added_discharge_capacity, power_production_added = (Dict() for _ in 1:2)
    [added_discharge_capacity[p] = run.added_discharge_capacity[ip] for (ip,p) in enumerate(run.PPLANT)]
    [power_production_added[t,p] = run.power_production_added[it, ip] for (it,t) in enumerate(run.date_TIME), (ip,p) in enumerate(run.PPLANT)]

    for p in run.PPLANT
        increased_discharge = added_discharge_capacity[p]
        max_power=maximum([power_production_added[d, p]+sum(run.power_turbines[d, p, j] for j in run.TURBINE[p]) for d in run.date_TIME])
        profit = sum(run.power_turbines[t, p, j]*run.spot_price[DateTime(t)] for j in run.TURBINE[p] for t in run.date_TIME) /1e6 +
                  sum(power_production_added[t, p]*run.spot_price[DateTime(t)] for t in run.date_TIME) / 1e6            
        
        push!(new_data, (plant = String(p), increased_discharge=increased_discharge, max_power = max_power, profit=profit))
    end 
    
    CSV.write("csv/$river $model $(split(added, '.')[1]) - plants.csv", new_data)
end


#path_ = "Skellefteälven/scenarios/Dagens miljövillkor/results"
#filename_ = "2016-01-01T08 to 2016-01-31T08 Profit Linear Dagens miljövillkor 100.jld2"
#create_csv2(path_, filename_)
#=
for river in ["Ångermanälven", "Luleälven", "Skellefteälven", "Umeälven"]
    for model in ["Linear", "NonLinear"]
        for increase in [0, 500, 1000] 
            path_ = "$river/scenarios/Dagens miljövillkor/results"
            filename_ = "2016-01-01T08 to 2016-12-31T08 Profit $model Dagens miljövillkor $increase.jld2"
            println("$path_ $filename_")
            create_csv(path_, filename_)
        end
    end 
end 
 =#

function create_csv_bottlenecks_lhq(path, filename) 
    run = read_results_one_river_bottlenecks_lhq(path, filename)
    river = split(path, '/')[1]
    method, _, _, _, _, model, _, _ = split(filename, ' ')

    new_data = DataFrame(plant = [], max_power = [], profit = [])

    for (i, p) in enumerate(run.PPLANT)
        max_power=maximum([sum(run.power_turbines[d, p, j] for j in run.TURBINE[p]) for (t, d) in enumerate(run.date_TIME)])
        profit = sum(run.power_turbines[t, p, j]*run.spot_price[DateTime(t)] for j in run.TURBINE[p] for t in run.date_TIME) /1e6           
        
        push!(new_data, (plant = String(p), max_power = max_power, profit=profit))
    end 
    
    CSV.write("$method $river $model - plants.csv", new_data)
end
