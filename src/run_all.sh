#!/bin/bash
# 
rivers=("Skellefteälven")
params=("2016-01-01T08 2016-01-31T08 """ "2017-01-01T08 2017-01-31T08 Renewable")
max_add_discharge="500"

for river in "${rivers[@]}"; do
  for param in "${params[@]}"; do
      read start_date end_date year_scenario <<< "$param"

      echo "Running: $river $start_date $end_date $year_scenario"

      julia src/runner.jl "$river" "$start_date" "$end_date" "$year_scenario" "$max_add_discharge"
  done
done
 