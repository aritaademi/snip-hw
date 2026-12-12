# Personal Parameters

**Student Name:** Arita Ademi
**Student ID:** 130711

## Digit Extraction

- d1 (last digit): 1
- d2 (second-last digit): 1
- d3 (third-last digit): 7
- P (last four digits): 0711

## Calculated Parameters

| Parameter | Calculation | Value |
|---|---|---|
| PROJECT | snip-s + P | snip-s0711 |
| APP_PORT | 20000 + 711 | 20711 |
| CODE_LENGTH | 5 + (1 mod 4) | 6 |
| CACHE_TTL | 15 x (1 + (1 mod 4)) | 30 seconds |
| RETENTION_DAYS | 7 x (1 + (7 mod 4)) | 28 days |
| REDIRECT_REPLICAS | 2 + (1 mod 3) | 3 |
| WORKER_REPLICAS | 1 + (1 mod 3) | 2 |
