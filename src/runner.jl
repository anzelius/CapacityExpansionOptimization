include("FORSA.jl") 
include("bottlenecks.jl")

# runmodel.jl

river         = Symbol(ARGS[1])
start_date    = ARGS[2]
end_date = ARGS[3]
year_scenario = ARGS[4] 

connections, river_bottlenecks = create_connection_graph()
river_bottlenecks = get_river_bottlenecks(connections, river_bottlenecks)
add_discharge = sum(values(river_bottlenecks[river]))

runmodel(river, start_date, end_date, "Profit", "NonLinear",
         "Dagens miljövillkor",
         save_variables=true, silent=true,
         max_add_discharge=river_bottlenecks,
         save_csv=true, year_scenario=year_scenario)
