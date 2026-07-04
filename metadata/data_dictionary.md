# Data Dictionary

This document describes the public release at a field-family level. Column names are preserved from the released CSV files.

## `public_mdvrp_inputs.zip`

- `public_mdvrp_raw/`: original public MDVRP benchmark files.
- `public_mdvrp_converted/<instance>/depots.csv`: depot records.
- `public_mdvrp_converted/<instance>/nodes.csv`: unified node records.
- `public_mdvrp_converted/<instance>/orders.csv`: customer/order records.
- `public_mdvrp_converted/<instance>/vehicles.csv`: generated vehicle records for the converted benchmark.
- `public_mdvrp_converted/<instance>/distance_matrix.csv`: Euclidean distance matrix.
- `public_mdvrp_converted/<instance>/instance_meta.json`: conversion metadata.

## `synthetic_main_N*.zip`

Released instances: `N100`, `N200`, `N500`, and `N1000`.

- `orders.csv`: synthetic order inputs.
- `vehicles.csv`: synthetic vehicle and safety-admission inputs.
- `warehouses.csv`: synthetic warehouse/loading-node inputs.
- `scenarios.csv`: scenario probabilities.
- `arcs.csv`: feasible routing arcs and deterministic costs.
- `arc_risk.csv`: scenario-dependent internal-service risk inputs.
- `outsource_risk.csv`: scenario-dependent outsourcing risk inputs.
- `instance_diagnostic.json`: instance generation diagnostics.

No result tables, route outputs, objective values, run logs, real-case files, ablation files, or sensitivity files are included.
