# Part B - Analytics Verification

## Summary endpoint

The endpoint /api/stats/summary was tested with all five short codes.

| Short Code | Recorded Clicks |
|---|---:|
| DGQPsI | 5 |
| 8HHZys | 1 |
| 5vUGhC | 1 |
| gB7Rg2 | 1 |
| vkMkZf | 1 |

Total recorded clicks: 9.

## Top links endpoint

The endpoint /api/stats/top returned five links ranked by click count.

The Google link (DGQPsI) ranked first with five clicks.

## Conclusion

Both analytics endpoints returned the expected results.
The asynchronous click-processing pipeline successfully transferred
click events from Redis into the analytics database.
