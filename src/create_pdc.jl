include("create_csv.jl")
include("FORSA.jl")
using JLD2
using CSV, DataFrames, Dates, Plots


function create_pdc(path, filename) 
    run = read_results_one_river(path, filename)
    river = split(path, '/')[1]
    _, _, _, _, model, _, _, added = split(filename, ' ')


    is_dict = (run.added_discharge_capacity isa Dict) ? true : false 
    # collect total power production every hour from every turbine in every plant 
    power_production = []
    for (t, d) in enumerate(run.date_TIME)
        power_production_new_turbine = sum([run.power_production_added[is_dict ? DateTime(d) : t, is_dict ? p : i] for (i, p) in enumerate(run.PPLANT)])
        power_production_old_turbines = sum([run.power_turbines[d, p, j] for p in run.PPLANT for j in run.TURBINE[p]])
        push!(power_production, power_production_new_turbine+power_production_old_turbines)
    end 
    sorted_values = sort(power_production, rev=true)
    pl = plot(sorted_values, title="$river - Expansion: $(split(added, '.')[1])", xlabel="Hour", ylabel="Power [MW]", legend=false)
    return pl, power_production, sorted_values    
end

global total_power_production1 = []
global total_power_production2 = []
global total_power_production3 = []
for river in [:Indalsälven]
    path_ = "$river/scenarios/Dagens miljövillkor/results"
    filename_ = "2016-01-01T08 to 2016-12-31T08 Profit NonLinear Dagens miljövillkor 0.jld2"
    p1 , pp1, sorted_values1 = create_pdc(path_, filename_) 

    path_ = "$river/scenarios/Dagens miljövillkor/results"
    filename_ = "2016-01-01T08 to 2016-12-31T08 Profit NonLinear Dagens miljövillkor 500.jld2"
    p2, pp2, sorted_values2 = create_pdc(path_, filename_)  

    path_ = "$river/scenarios/Dagens miljövillkor/results"
    filename_ = "2016-01-01T08 to 2016-12-31T08 Profit NonLinear Dagens miljövillkor 1000.jld2"
    p3, pp3, sorted_values3 = create_pdc(path_, filename_)  

    gr()
    pl = plot(vec(sorted_values1), title="$river", label="Expansion: 0", xlabel="Hour", ylabel="Power [MW]")
    plot!(vec(sorted_values2), label="Expansion: 500", xlabel="Hour", ylabel="Power [MW]")
    plot!(vec(sorted_values3), label="Expansion: 1000", xlabel="Hour", ylabel="Power [MW]")
    #pl = plot(p1, p2, p3, layout=(1, 3), size=(1400,400))

    display(pl)
    readline()
    #=
    if isempty(total_power_production1)
        global total_power_production1 = copy(pp1)
        global total_power_production2 = copy(pp2) 
        global total_power_production3 = copy(pp3) 
    else
        global total_power_production1 .+= pp1
        global total_power_production2 .+= pp2
        global total_power_production3 .+= pp3 
    end 
    =#
end 
#=
println(typeof(total_power_production3))

sorted_values1 = sort(vec(total_power_production1), rev=true)
sorted_values2 = sort(vec(total_power_production2), rev=true)
sorted_values3 = sort(vec(total_power_production3), rev=true)
gr()
p1 = plot(vec(sorted_values1), title="All", label="Expansion: 0", xlabel="Hour", ylabel="Power [MW]")
plot!(vec(sorted_values2), label="Expansion: 500", xlabel="Hour", ylabel="Power [MW]")
plot!(vec(sorted_values3), label="Expansion: 1000", xlabel="Hour", ylabel="Power [MW]")
#pl = plot(p1, p2, p3, layout=(1, 3), size=(1400,400))

display(p1)
readline()
#savefig(pl, "All")
=#