include("../model/FORSA.jl")
include("../model/bottlenecks.jl")
using XLSX, DataFrames, CSV

function get_flow_values(river, method)
    flow_values = Dict{Symbol, Int64}() 
    file_path = "$DATAFOLDER/$river/Qmetrics.xlsx"
    sheet_name = "Sheet1"  
   
    df = DataFrame(XLSX.readtable(file_path, sheet_name))

    plant_values = df[:, "Plant"]  
    hhq_values = df[:, method] 
    for (plant, hhq) in zip(plant_values, hhq_values)
        flow_values[Symbol(plant)] = round(hhq) 
    end 
    return flow_values
end 

function per_plant(river)
    plants = PLANTINFO[river]
    network = NETWORK[river]
    turbines = TURBINEINFO[river]
    plantinfo = Dict(p.name => p for p in plants)
    PLANT = [p.name for p in plants[1:end-1]] 
    realplants = [plantinfo[p].nr_turbines != 0 for p in PLANT]
    PPLANT = PLANT[realplants]
    TURBINE = Dict(plantinfo[p].nr_turbines > 0 ? p => collect(1:plantinfo[p].nr_turbines) : p => Int[] for p in PLANT)
    upstream_connections = Dict{Symbol, Vector{Symbol}}()
    downstream_connections = Dict{Symbol, Vector{Symbol}}()
    for p in network
        for u in p.upstream
            push!(get!(upstream_connections, p.name, Symbol[]), u.name)
            push!(get!(downstream_connections, u.name, Symbol[]), p.name)
        end
    end
    turbineinfo = Dict(t.name_nr => t for t in turbines)

    new_data = DataFrame(plant = [],
                        increased_revenue = [], 
                        expanded_capacity = [],
                        total_capacity = [],
                        reservoir = [],
                        reservoirhigh = [],
                        reservoirlow = [],
                        meanhead = [],
                        maxdischarge=[],
                        mq = [],
                        mhq =[],
                        mlq=[],
                        num_downstream_plants = [],
                        num_upstream_plants = [],
                        direct_bottleneck = [],
                        capacity_direct_upstream_plants_before =[],
                        capacity_direct_upstream_plants_after =[],
                        reservoir_direct_upstream_plants = [],
                        total_capacity_upstream_plants_before = [],
                        total_capacity_upstream_plants_after = [],
                        total_reservoir_upstream_plants =[],
                        capacity_direct_downstream_plants_before =[],
                        capacity_direct_downstream_plants_after =[],
                        reservoir_direct_downstream_plants = [],
                        total_capacity_downstream_plants_before = [],
                        total_capacity_downstream_plants_after = [],
                        total_reservoir_downstream_plants =[]) 

    mq = get_flow_values(river, "MQ")
    mhq = get_flow_values(river, "MHQ")
    mlq = get_flow_values(river, "MLQ")

    connections, river_bottlenecks = create_connection_graph()
    river_bottlenecks = get_river_bottlenecks(connections, river_bottlenecks)
    upstream_plants_dict, downstream_plants_dict = traverse_network(connections, river)

    no_exp_model = CSV.read("src/csv results/$river NonLinear 0 - plants.csv", DataFrame)
    exp_model = CSV.read("src/csv results/$river NonLinear 500 - plants.csv", DataFrame)

    for p in PPLANT
        maxdischarge = sum(turbineinfo[p,j].maxdischarge for j in TURBINE[p])
        capacity_direct_upstream_plants_before = haskey(upstream_connections, p) ?
        sum([turbineinfo[p_,j].maxdischarge for p_ in upstream_connections[p] if p_ in PPLANT for j in TURBINE[p_]]) : 0
        reservoir_direct_upstream_plants = haskey(upstream_connections, p) ? 
        sum([plantinfo[p_].reservoir for p_ in upstream_connections[p] if p_ in PPLANT]) : 0  
        total_capacity_upstream_plants_before = haskey(upstream_plants_dict, p) ?
        sum([turbineinfo[p_,j].maxdischarge for p_ in upstream_plants_dict[p] if p_ in PPLANT for j in TURBINE[p_]]) : 0        
        total_reservoir_upstream_plants = haskey(upstream_plants_dict, p) ? 
        sum([plantinfo[p_].reservoir for p_ in upstream_plants_dict[p] if p_ in PPLANT]) : 0

        capacity_direct_downstream_plants_before = haskey(downstream_connections, p) ?
        sum([turbineinfo[p_,j].maxdischarge for p_ in downstream_connections[p] if p_ in PPLANT for j in TURBINE[p_]]) : 0
        reservoir_direct_downstream_plants = haskey(downstream_connections, p) ? 
        sum([plantinfo[p_].reservoir for p_ in downstream_connections[p] if p_ in PPLANT]) : 0  
        total_capacity_downstream_plants_before = haskey(downstream_plants_dict, p) ?
        sum([turbineinfo[p_,j].maxdischarge for p_ in downstream_plants_dict[p] if p_ in PPLANT for j in TURBINE[p_]]) : 0        
        total_reservoir_downstream_plants = haskey(downstream_plants_dict, p) ? 
        sum([plantinfo[p_].reservoir for p_ in downstream_plants_dict[p] if p_ in PPLANT]) : 0

        no_expansion_data = no_exp_model[no_exp_model.plant .== String(p), :]          
        expansion_data = exp_model[exp_model.plant .== String(p), :]  

        increased_revenue = !isempty(expansion_data) ? expansion_data[1, :profit] - no_expansion_data[1, :profit] : NaN 
        expanded_capacity = !isempty(expansion_data) ? expansion_data[1, :increased_discharge] : NaN 
        total_capacity = !isempty(expansion_data) ? maxdischarge + expanded_capacity : NaN 

        capacity_direct_upstream_plants_after = haskey(upstream_connections, p) ? capacity_direct_upstream_plants_before + sum([sum(exp_model[exp_model.plant .== String(p_), :increased_discharge], init=0) for p_ in upstream_connections[p] if p_ in PPLANT], init=0) : 0
        total_capacity_upstream_plants_after = haskey(upstream_plants_dict, p) ? total_capacity_upstream_plants_before + sum([sum(exp_model[exp_model.plant .== String(p_), :increased_discharge], init=0) for p_ in upstream_plants_dict[p] if p_ in PPLANT], init=0) : 0 
        capacity_direct_downstream_plants_after = haskey(downstream_connections, p) ? capacity_direct_downstream_plants_before + sum([sum(exp_model[exp_model.plant .== String(p_), :increased_discharge], init=0) for p_ in downstream_connections[p] if p_ in PPLANT], init=0) : 0
        total_capacity_downstream_plants_after = haskey(downstream_plants_dict, p) ? total_capacity_downstream_plants_before + sum([sum(exp_model[exp_model.plant .== String(p_), :increased_discharge], init=0) for p_ in downstream_plants_dict[p] if p_ in PPLANT], init=0) : 0


        push!(new_data, (
        plant = String(p), 
        increased_revenue = increased_revenue, 
        expanded_capacity = expanded_capacity,
        total_capacity = total_capacity, 
        reservoir = plantinfo[p].reservoir, 
        reservoirhigh=plantinfo[p].reservoirhigh,
        reservoirlow=plantinfo[p].reservoirlow, 
        meanhead=plantinfo[p].meanhead, 
        maxdischarge=maxdischarge,
        mq=mq[p], 
        mhq=mhq[p], 
        mlq=mlq[p], 
        num_upstream_plants=haskey(upstream_plants_dict, p) ? length(upstream_plants_dict[p]) : 0,
        num_downstream_plants=haskey(downstream_plants_dict, p) ? length(downstream_plants_dict[p]) : 0,
        direct_bottleneck=(haskey(river_bottlenecks[river], p) ? river_bottlenecks[river][p] : 0),
        capacity_direct_upstream_plants_before =capacity_direct_upstream_plants_before,
        capacity_direct_upstream_plants_after = capacity_direct_upstream_plants_after,
        reservoir_direct_upstream_plants = reservoir_direct_upstream_plants,
        total_capacity_upstream_plants_before = total_capacity_upstream_plants_before,
        total_capacity_upstream_plants_after = total_capacity_upstream_plants_after,
        total_reservoir_upstream_plants = total_reservoir_upstream_plants,
        capacity_direct_downstream_plants_before = capacity_direct_downstream_plants_before,
        capacity_direct_downstream_plants_after = capacity_direct_downstream_plants_after,
        reservoir_direct_downstream_plants = reservoir_direct_downstream_plants,
        total_capacity_downstream_plants_before = total_capacity_downstream_plants_before,
        total_capacity_downstream_plants_after = total_capacity_downstream_plants_after,
        total_reservoir_downstream_plants = total_reservoir_downstream_plants
        ))
    end 
    CSV.write("Data table - $river.csv", new_data)

end

for river in rivers
    per_plant(river)
end 