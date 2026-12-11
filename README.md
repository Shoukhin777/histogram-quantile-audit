# histogram-quantile-audit

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Merge compatible telemetry histograms and report honest percentile intervals instead of interpolating unknown values.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Compatible cumulative histograms and requested percentiles |
| Output | Merged counts and exact nearest-rank bucket intervals |
| Limits | No distribution assumption or Prometheus parsing; inputs must represent disjoint samples. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py histogram.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Observability #Histograms #Metrics #Telemetry #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Merge compatible cumulative telemetry histograms and report exact rank bounds instead of invented percentiles.

Python 3.10+. No external dependencies.

Run `python tool.py histogram.json` with the example input below.

```json
{
  "histograms": [
    {
      "unit": "ms",
      "bounds": [
        10,
        20,
        50
      ],
      "counts": [
        4,
        8,
        9
      ],
      "total": 10
    },
    {
      "unit": "ms",
      "bounds": [
        10,
        20,
        50
      ],
      "counts": [
        2,
        4,
        5
      ],
      "total": 5
    }
  ],
  "percentiles": [
    50,
    90,
    99
  ]
}
```

Each input histogram has strictly increasing nonnegative integer upper bounds, cumulative nonnegative integer counts at those bounds, and a total count including overflow. All histograms must have identical bounds and units, and cover disjoint observations. Counts are summed exactly, not averaged. A requested percentile is an integer from 1 to 100; its nearest-rank sample is reported as a bounded interval, with an exclusive lower bound and inclusive upper bound. The first bucket has a minimum of zero inclusive and overflow has no finite upper bound. No interpolation or assumed distribution is used. Empty datasets return null percentile bounds. Only nonnegative integer observations are modeled; this is not a Prometheus parser. Never publish real metrics.

Run tests: `python -m unittest -v`.

MIT License. See LICENSE.
