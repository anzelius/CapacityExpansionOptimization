#!/bin/bash
# "Dalälven" "Götaälv" "Indalsälven" "Ljungan" "Ljusnan"
rivers=("Skellefteälven" "Umeälven" "Ångermanälven" "Luleälven")
params=("2016-01-01T08 2016-12-31T08 """ "2017-01-01T08 2017-12-31T08 """ "2020-01-01T08 2020-12-31T08 """ "2017-01-01T08 2017-12-31T08 Renewable" "2017-01-01T08 2017-12-31T08 Nuclear")

for river in "${rivers[@]}"; do
  for param in "${params[@]}"; do
      read start_date end_date year_scenario <<< "$param"

      echo "Running: $river $start_date $end_date $year_scenario"

      julia src/runner.jl "$river" "$start_date" "$end_date" "$year_scenario"
  done
done




# in terminal before running: chmod +x run_all.sh
# ./run_all.sh 
 