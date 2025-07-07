import Pkg
Pkg.activate("C:/Users/tussa/.julia/environments/exjobb")
using JLD2
using CSV, DataFrames, Dates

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

    for (i, p) in enumerate(run.PPLANT)
        increased_discharge = run.added_discharge_capacity[i]
        max_power=maximum([run.power_production_added[t, i]+sum(run.power_turbines[d, p, j] for j in run.TURBINE[p]) for (t, d) in enumerate(run.date_TIME)])
        profit = sum(run.power_turbines[t, p, j]*run.spot_price[DateTime(t)] for j in run.TURBINE[p] for t in run.date_TIME) /1e6 +
                  sum(run.power_production_added[t,i]* run.spot_price[DateTime(d)] for (t, d) in enumerate(run.date_TIME)) / 1e6          
        
        push!(new_data, (plant = String(p), increased_discharge=increased_discharge, max_power = max_power, profit=profit))
    end 
    
    CSV.write("$river $model $added - plants.csv", new_data)
end

path_ = "Götaälv/scenarios/Dagens miljövillkor/results"
filename_ = "2016-01-01T08 to 2016-12-31T08 Profit Linear Dagens miljövillkor 500.jld2"
create_csv(path_, filename_)
