# Part C - Redirect Scaling Test

The Redirect service was initially running with 3 replicas.

The Gateway container ID before scaling was:

4aa9144fab85e275c548134cb23cadb2eb46b999fb42240e0679980694a3d0cb

The service was scaled using:

docker compose up -d --scale redirect=5

After scaling, 5 Redirect containers were running and healthy:
- snip-s0711-redirect-1
- snip-s0711-redirect-2
- snip-s0711-redirect-3
- snip-s0711-redirect-4
- snip-s0711-redirect-5

The Gateway container ID after scaling was:

4aa9144fab85e275c548134cb23cadb2eb46b999fb42240e0679980694a3d0cb

The IDs match. Therefore, Redirect was successfully scaled from 3 to 5 replicas without restarting or recreating the Gateway.
