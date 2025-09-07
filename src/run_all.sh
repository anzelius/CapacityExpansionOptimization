#!/bin/bash
# "2017-01-01T08 2017-12-31T08 """ "2020-01-01T08 2020-12-31T08 """ "2017-01-01T08 2017-12-31T08 Renewable" "2017-01-01T08 2017-12-31T08 Nuclear"
rivers=("Dalälven" "Götaälv" "Indalsälven" "Ljungan" "Ljusnan" "Luleälven" "Skellefteälven" "Umeälven" "Ångermanälven")
params=("2016-01-01T08 2016-12-31T08 """ "2020-01-01T08 2020-12-31T08 """)
max_add_discharge="bottlenecks"

for river in "${rivers[@]}"; do
  for param in "${params[@]}"; do
      read start_date end_date year_scenario <<< "$param"

      echo "Running: $river $start_date $end_date $year_scenario"

      julia src/runner.jl "$river" "$start_date" "$end_date" "$year_scenario" "$max_add_discharge"
  done
done
 