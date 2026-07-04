# SA-CVaR-RAF Public Data

This repository provides the public benchmark and synthetic input instances associated with the manuscript **Safety-admission-aware risk-averse routing and outsourcing allocation for hazardous-materials fleet operations**.

## Public release scope

The release is intentionally limited to input data:

- `data/public_mdvrp_inputs.zip`: public MDVRP benchmark files used for the deterministic route-search validation layer. The archive contains the original public MDVRP files and the converted CSV representation used by the experiments.
- `data/synthetic_main_N100.zip`, `data/synthetic_main_N200.zip`, `data/synthetic_main_N500.zip`, and `data/synthetic_main_N1000.zip`: synthetic SA-CVaR-RAF input instances for the main synthetic comparison.

The release does **not** include operational case data, run-level computational results, objective values, CVaR results, routes, logs, ablation results, sensitivity results, or proprietary enterprise records.

## Synthetic instance files

Each synthetic instance directory contains:

- `orders.csv`: transportation orders and order-level attributes.
- `vehicles.csv`: candidate self-owned vehicles and risk-score inputs.
- `warehouses.csv`: depot/loading-node data.
- `scenarios.csv`: scenario identifiers and probabilities.
- `arcs.csv`: feasible directed arcs and deterministic travel-cost inputs.
- `arc_risk.csv`: scenario-dependent internal-service risk values.
- `outsource_risk.csv`: scenario-dependent outsourced-service risk values.
- `instance_diagnostic.json`: basic instance-size and generation diagnostics.

## Integrity checks

File sizes and SHA-256 checksums are listed in `metadata/manifest.csv`. Archive-level checks are listed in `metadata/release_audit.json`.

To verify the downloaded package, run:

```bash
python scripts/validate_manifest.py
```

## Citation

If you use these data, please cite the associated manuscript after publication.

## License

Unless otherwise stated by the authors, the released public and synthetic input data are distributed for academic review and reproducibility use. Check the final published article and repository release notes for the authoritative license statement.
