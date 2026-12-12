# Redis Persistence Test

## Before Restart
- Redis stream: clicks
- Stream length: 4619
- Consumer group: analytics
- Consumers: 2
- Pending events: 0
- Lag: 0
- Append-only file (AOF): enabled
- Append fsync: everysec

## Restart
Redis was restarted using:

docker compose restart redis

The Redis container returned to a healthy state.

## After Restart
- Stream length: 4619
- Consumer group: analytics
- Consumers: 2
- Pending events: 0
- Lag: 0
- AOF: enabled
- Named volume: snip-s0711_redis-data
- Volume mount: /data

## Conclusion
The Redis stream and consumer-group state survived the container restart.
Redis persistence is enabled through AOF, and the /data directory is backed
by a named Docker volume.

This test verifies container-restart persistence. It does not test recovery
after deleting the Redis volume.
