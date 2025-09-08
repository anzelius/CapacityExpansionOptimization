include("model/FORSA.jl") 

river         = Symbol(ARGS[1])
start_date    = ARGS[2]
end_date = ARGS[3]
year_scenario = ARGS[4] 
max_add_discharge = ARGS[5]


# max_add_discharge : {Dict(Plant : Val), "bottlenecks", "int"}

if max_add_discharge == "bottlenecks"
    include("model/bottlenecks.jl")
    connections, river_bottlenecks = create_connection_graph()
    max_add_discharge = get_river_bottlenecks(connections, river_bottlenecks)
end 

if !(max_add_discharge isa Dict)
    max_add_discharge = parse(Int, max_add_discharge)
end 

runmodel(river, start_date, end_date, "Profit", "Linear",
         "Dagens miljövillkor",
         save_variables=true, silent=true,
         max_add_discharge=max_add_discharge,
         save_csv=true, year_scenario=year_scenario)
