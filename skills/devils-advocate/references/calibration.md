# Calibration log — template

Every trial leaves a prediction. Record it here, then record what happened. A
skill that never checks its own predictions is just a louder opinion.

| Date | Subject | Prediction (threshold) | By when | Outcome | Verdict |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Worked example (fictional)

| Date | Subject | Prediction (threshold) | By when | Outcome | Verdict |
| --- | --- | --- | --- | --- | --- |
| 2025-03-01 | Cache design review | The cache halves p95 from 240 ms to 120 ms | 2025-03-15 | 190 ms | wrong — 21% not 50% |
| 2025-03-01 | Pricing review | At $9/month, 70% margin needs a 60% hit rate | 2025-03-30 | 48% hit rate, 41% margin | wrong — price raised |

## Rules

- One row per prediction, written **before** the measurement.
- The outcome is a number, not an opinion.
- If a prediction fails, the finding that produced it is re-scored, not explained
  away.
- Keep this file generic. Project-specific rows belong in the project's own docs.
