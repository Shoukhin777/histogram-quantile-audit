# histogram-quantile-audit

Created and owned by Shoukhin.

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
