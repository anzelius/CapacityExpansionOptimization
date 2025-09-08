include("../model/FORSA.jl")


mean_etas = [] 
global nr_of_turbines = 0 

for river in rivers 
    plants = PLANTINFO[river]
    turbines = TURBINEINFO[river]

    plantinfo = Dict(p.name => p for p in plants)
    turbineinfo = Dict(t.name_nr => t for t in turbines)
    PLANT = [p.name for p in plants[1:end-1]] # Don't include the last plant as it is the Hav
    realplants = [plantinfo[p].nr_turbines != 0 for p in PLANT]
    reservoir = [plantinfo[p].nr_turbines == 0 for p in PLANT]
    PPLANT = PLANT[realplants]
    RES = PLANT[reservoir]
    TURBINE = Dict(plantinfo[p].nr_turbines > 0 ? p => collect(1:plantinfo[p].nr_turbines) : p => Int[] for p in PLANT)

    for t in turbines
        push!(mean_etas, t.meaneta)
        global nr_of_turbines += 1 
    end 
end 

println("Mean eta: ", sum(mean_etas)/nr_of_turbines)
