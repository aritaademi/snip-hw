# Part C - Analytics Worker Outage and Recovery Test

## Initial state

Before stopping the workers:
- Analytics Worker replicas: 2
- Both workers were healthy.
- Redis Stream length: 14

## Worker outage

Both workers were stopped using:

docker compose stop analytics-worker

Both containers exited successfully.

## Traffic during outage

The load generator was executed with:

python tools/loadgen.py --url http://localhost:20711 --seconds 20 --workers 10 --codes DGQPsI,8HHZys,5vUGhC,gB7Rg2,vkMkZf

Results:
- Requests: 4,605
- HTTP 302 responses: 4,605
- Failed requests: 0
- Throughput: 230 requests/second
- p50 latency: 36 ms
- p95 latency: 95 ms

All three Redirect replicas handled requests.

## Redis backlog

Before outage:
- Stream entries: 14

During outage:
- Stream entries: 4,619
- Consumer group lag: 4,605
- Pending: 0

This confirmed that Redirect continued publishing click events to Redis while workers were unavailable.

## Recovery

Both workers were restarted using:

docker compose start analytics-worker

Both became healthy.

Worker logs showed successful batch processing and recovery of abandoned events. Transient PostgreSQL deadlocks were observed during concurrent writes, but processing subsequently recovered.

Final Redis consumer group:
- Consumers: 2
- Entries read: 4,619
- Pending: 0
- Lag: 0

## Analytics verification

The analytics API returned:

- DGQPsI: 953
- 8HHZys: 887
- 5vUGhC: 922
- gB7Rg2: 943
- vkMkZf: 914

Total: 4,619 clicks.

Conclusion: Redirect remained available during the worker outage, Redis retained the events, and the workers successfully processed the backlog after recovery.
