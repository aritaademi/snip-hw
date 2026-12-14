# Snip: a link shortener built from small services

Snip turns long addresses into short links such as `/r/k3X9pQ`, redirects visitors to the original address and counts every click. It is the application for the home assignments of the course Containerized Architecture (SEEU, 2026/2027).

The code works. Your job in the assignments is to package, connect and run it: first with Docker Compose, then on Kubernetes. You should not need to change any application code.

## Architecture

```mermaid
flowchart TB
    B([browser]) --> G[gateway]
    G -- "/" --> W[web]
    G -- "/api/links" --> L[links]
    G -- "/r/*" --> R[redirect]
    G -- "/api/stats" --> A[analytics]
    L --> LDB[(links-db)]
    R -- "cache miss: HTTP" --> L
    R -- "cache + click events" --> RD[(redis)]
    WK[analytics-worker] -- "reads events" --> RD
    WK -- writes --> ADB[(analytics-db)]
    A --> ADB
    A -. "backlog" .-> RD
    C[/cleanup job/] -. "internal API" .-> L
    C -. "internal API" .-> A
```

What happens when someone opens a short link:

1. The gateway sends `/r/<code>` to **redirect**.
2. redirect looks the code up in **redis**. On a miss it asks **links** over HTTP and caches the answer for `CACHE_TTL_SECONDS`.
3. redirect answers `302 Found` immediately and adds a click event to the Redis Stream `clicks`.
4. Later, an **analytics-worker** reads the event and writes it to **analytics-db**. Several workers can share the work.
5. The **analytics** service answers statistics questions from analytics-db.

Three rules of the design matter for deployment:

- Each database belongs to one part of the system. Only links uses links-db. Only analytics and analytics-worker use analytics-db. redirect never connects to a database.
- Counting is asynchronous. If the workers stop, redirects keep working and the events wait in the stream.
- Redis is optional for redirects. If it is down, redirect asks links directly (slower) and the click is not counted.

## Services

| Service | Folder | Kind | Port | Talks to |
|---|---|---|---|---|
| gateway | services/gateway | nginx reverse proxy | 8080 | web, links, redirect, analytics |
| web | services/web | React app, static files | 8080 | (none; the browser calls the gateway) |
| links | services/links | FastAPI | 8000 | links-db |
| redirect | services/redirect | FastAPI | 8000 | redis, links |
| analytics | services/analytics | FastAPI | 8000 | analytics-db, redis |
| analytics-worker | services/analytics-worker | Python process | 8001 (health and metrics only) | redis, analytics-db |
| cleanup | services/cleanup | Python script, exits when done | none | links, analytics |
| links-db | (image `postgres:16-alpine`) | PostgreSQL | 5432 | |
| analytics-db | (image `postgres:16-alpine`) | PostgreSQL | 5432 | |
| redis | (image `redis:7-alpine`) | Redis | 6379 | |

links and analytics create their tables when they start. If their database is not reachable at that moment, they exit with an error.

## Configuration

Every service reads its settings from environment variables. Any `*_PASSWORD` can instead be given as a file path in `*_PASSWORD_FILE`, which is how Docker and Kubernetes secrets are mounted.

### links

| Variable | Default | Meaning |
|---|---|---|
| `DB_HOST`, `DB_PORT` | `localhost`, `5432` | links-db address |
| `DB_NAME`, `DB_USER` | (none) | database and user |
| `DB_PASSWORD` or `DB_PASSWORD_FILE` | (none) | database password |
| `CODE_LENGTH` | `6` | length of generated codes |
| `DEFAULT_EXPIRY_DAYS` | `0` | expiry when the user gives none; 0 means never |

### redirect

| Variable | Default | Meaning |
|---|---|---|
| `LINKS_URL` | `http://links:8000` | where the links service is |
| `REDIS_HOST`, `REDIS_PORT` | `redis`, `6379` | Redis address |
| `CACHE_TTL_SECONDS` | `60` | how long a looked-up link stays in the cache |
| `STREAM_NAME` | `clicks` | Redis Stream for click events |

### analytics and analytics-worker

| Variable | Default | Meaning |
|---|---|---|
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` or `DB_PASSWORD_FILE` | | analytics-db, as for links |
| `REDIS_HOST`, `REDIS_PORT` | `redis`, `6379` | Redis address |
| `STREAM_NAME`, `GROUP_NAME` | `clicks`, `analytics` | stream and consumer group |
| `BATCH_SIZE` (worker) | `100` | events read at a time |
| `PROCESSING_DELAY_MS` (worker) | `0` | artificial delay per event, to simulate a slow worker |
| `PORT` (worker) | `8001` | port of the worker's health and metrics endpoints |

### cleanup

| Variable | Default | Meaning |
|---|---|---|
| `LINKS_URL`, `ANALYTICS_URL` | `http://links:8000`, `http://analytics:8000` | services to call |
| `RETENTION_DAYS` | `30` | raw clicks older than this are deleted; daily totals are kept |

### gateway

| Variable | Default in the image | Meaning |
|---|---|---|
| `DNS_RESOLVER` | `127.0.0.11` | DNS server nginx uses to find services (Docker's embedded DNS) |
| `WEB_UPSTREAM` | `web:80` | |
| `LINKS_UPSTREAM` | `links:8000` | |
| `REDIRECT_UPSTREAM` | `redirect:8000` | |
| `ANALYTICS_UPSTREAM` | `analytics:8000` | |

All services also accept `LOG_LEVEL` (default `INFO`) and `APP_VERSION`.

## Endpoints

Routed by the gateway:

| Path | Service | Purpose |
|---|---|---|
| `/` | web | the user interface |
| `/api/links` (GET, POST), `/api/links/{code}` (GET, DELETE) | links | manage links; API docs at `/api/links/docs` |
| `/r/{code}` | redirect | follow a short link |
| `/api/stats/{code}`, `/api/stats/summary`, `/api/stats/top` | analytics | statistics; API docs at `/api/stats/docs` |
| `/api/links/_info`, `/r/_info`, `/api/stats/_info` | each | status shown in the "Under the hood" panel |

Not routed by the gateway, for other services and for the platform:

| Path | On | Purpose |
|---|---|---|
| `/healthz` | every HTTP service and the worker | the process is alive |
| `/readyz` | links, redirect, analytics, worker | the service can reach what it depends on |
| `/metrics` | links, redirect, analytics, worker | Prometheus metrics |
| `/internal/...` | links, analytics | used by redirect and cleanup only; the gateway answers 404 |

Every HTTP response carries an `X-Served-By` header with the service name and the container's host name, so you can see which replica answered.

## Generating traffic

`tools/loadgen.py` needs only Python 3. It sends requests to `/r/<code>` for the links that exist and prints which replicas answered:

```
python3 tools/loadgen.py --url http://localhost:8080 --seconds 30 --workers 20
```

## About the Dockerfiles

Every service folder contains a Dockerfile that builds a working image. They were written quickly and contain several common mistakes: they are large, slow to rebuild, insecure, or behave badly when stopped. Improving them is part of Home Assignment 1.


---

## Running the complete application with Docker Compose

### Prerequisites

Install the following:

- Docker Desktop with Docker Compose v2.
- Git, to clone the repository.
- Python 3, only if you want to use the load generator.

### 1. Clone the repository

```powershell
git clone <YOUR-REPOSITORY-URL>
cd <YOUR-REPOSITORY-FOLDER>
```

### 2. Configure environment variables

Create your local `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Review `.env` and adjust the project name, published port, cache TTL, retention period, and replica counts if needed.

The `.env` file contains deployment-specific configuration and must not be committed.

### 3. Generate database secrets

Generate two independent database passwords:

```powershell
.\tools\init-secrets.ps1
```

The script creates:

- `secrets/links_db_password`
- `secrets/analytics_db_password`

Each password is generated using a cryptographically secure random number generator. Existing secret files are never overwritten.

Keep the `secrets` directory private. Never commit it to Git.

### 4. Build and start the application

Build all seven application images and start the complete deployment:

```powershell
docker compose up --build -d
```

Docker Compose also pulls the PostgreSQL and Redis images when necessary.

Check the containers:

```powershell
docker compose ps
```

Wait until the services report healthy status.

### 5. Open the application

Open the following address in your browser:

```text
http://localhost:20000
```

The port is controlled by `APP_PORT` in `.env`. Use your configured port if it differs from `20000`.

Only the gateway publishes a host port. The other application services and databases communicate over private Docker networks.

### 6. Run the optional cleanup job

The cleanup service is an on-demand maintenance task. It is not started with the normal application deployment.

Run it with:

```powershell
docker compose --profile maintenance run --rm cleanup
```

It removes expired links and raw click records older than `RETENTION_DAYS`. Daily click aggregates are retained.

### 7. Inspect logs and service status

Show the status of all services:

```powershell
docker compose ps
```

Follow logs:

```powershell
docker compose logs -f
```

View logs for a specific service:

```powershell
docker compose logs -f redirect
```

Stop viewing logs with `Ctrl+C`.

### 8. Stop the application

Stop and remove the containers and Compose networks:

```powershell
docker compose down
```

Named database and Redis volumes are preserved, so data remains available when the application is started again.

**Important:** Do not use `docker compose down -v` unless you intentionally want to delete persistent data.

To start the application again:

```powershell
docker compose up -d
```

### Docker Compose deployment design

The deployment consists of ten services:

- Gateway and web frontend.
- Links API and its PostgreSQL database.
- Redirect API.
- Analytics API and its PostgreSQL database.
- Analytics workers.
- Redis.
- On-demand cleanup job.

The deployment uses separate internal Docker networks to restrict communication between services. The links database is accessible only to the links service. The analytics database is accessible only to analytics and its workers.

PostgreSQL credentials are supplied through Docker secrets rather than hardcoded environment variables. Database data is stored in named volumes. Redis uses append-only file persistence with `appendfsync everysec`.

The redirect and analytics-worker replica counts are configurable through `.env`.

### Load testing

The included load generator can simulate concurrent requests:

```powershell
python .\tools\loadgen.py --url http://localhost:20000 --seconds 30 --workers 20
```

Change the URL port if you changed `APP_PORT` in `.env`.

---

## Docker image optimization

The seven application images were optimized as part of Home Assignment 1.

The improvements include:

- Smaller pinned base images.
- Dependency-layer caching.
- Multi-stage builds for the React frontend.
- Non-root users with fixed numeric IDs.
- Improved graceful shutdown behavior.
- `.dockerignore` files to reduce build context size.
- Removal of unnecessary development dependencies and startup scripts.

Before-and-after measurements, container user checks, rebuild timings, and shutdown timings are documented in the `evidence/` directory.


---

## Running the application on Kubernetes

Home Assignment 2 deploys Snip to a local Kubernetes cluster using Minikube. The deployment uses individual Kubernetes Deployments and Services for the application components and their databases.

### Kubernetes architecture

The Kubernetes deployment contains nine Deployments:

| Component | Replicas | Container port | Service type |
|---|---:|---:|---|
| gateway | 2 | 8080 | NodePort |
| web | 2 | 8080 | ClusterIP |
| links | 2 | 8000 | ClusterIP |
| links-db | 1 | 5432 | ClusterIP |
| redirect | 3 | 8000 | ClusterIP |
| analytics | 2 | 8000 | ClusterIP |
| analytics-db | 1 | 5432 | ClusterIP |
| analytics-worker | 2 | 8001 | ClusterIP |
| redis | 1 | 6379 | ClusterIP |

The gateway is the only component exposed outside the cluster. Its NodePort is `30711`. The other components communicate through Kubernetes Services and cluster DNS.

### Personal deployment parameters

The Kubernetes namespace is `snip-s0711`. The deployment uses:

- Image tag: `1.0.1`
- Short-code length: `6`
- Redirect cache TTL: `30` seconds
- Cleanup retention: `28` days
- Redirect replicas: `3`
- Analytics-worker replicas: `2`

See `PARAMS.md` for the parameter calculations.

### Prerequisites

Install:

- Docker Desktop
- Minikube
- kubectl
- Git

### 1. Start Minikube

From the project directory, start a local cluster:

```powershell
minikube start --driver=docker
```

Check the cluster:

```powershell
kubectl get nodes
```

### 2. Build the application images

Build the seven application images:

```powershell
docker build -t snip-gateway:1.0.1 .\services\gateway
docker build -t snip-web:1.0.1 .\services\web
docker build -t snip-links:1.0.1 .\services\links
docker build -t snip-redirect:1.0.1 .\services\redirect
docker build -t snip-analytics:1.0.1 .\services\analytics
docker build -t snip-analytics-worker:1.0.1 .\services\analytics-worker
docker build -t snip-cleanup:1.0.1 .\services\cleanup
```

snip-gateway:1.0.1
snip-web:1.0.1
snip-links:1.0.1
snip-redirect:1.0.1
snip-analytics:1.0.1
snip-analytics-worker:1.0.1
snip-cleanup:1.0.1

Load the images into Minikube:

```powershell
minikube image load snip-gateway:1.0.1
minikube image load snip-web:1.0.1
minikube image load snip-links:1.0.1
minikube image load snip-redirect:1.0.1
minikube image load snip-analytics:1.0.1
minikube image load snip-analytics-worker:1.0.1
minikube image load snip-cleanup:1.0.1
```

The Kubernetes manifests use `imagePullPolicy: IfNotPresent`, allowing the cluster to use the locally loaded images.

### 3. Deploy the application

Apply all root-level Kubernetes manifests:

```powershell
kubectl apply -f .\k8s\
```

The manifests create the namespace, database Deployments and Services, application Deployments and Services, and gateway.

Check the Deployments:

```powershell
kubectl get deployments -n snip-s0711
```

Check the Pods:

```powershell
kubectl get pods -n snip-s0711
```

Check the Services:

```powershell
kubectl get services -n snip-s0711
```

Wait for the application Deployments to become available:

```powershell
kubectl rollout status deployment/gateway -n snip-s0711
kubectl rollout status deployment/web -n snip-s0711
kubectl rollout status deployment/links -n snip-s0711
kubectl rollout status deployment/redirect -n snip-s0711
kubectl rollout status deployment/analytics -n snip-s0711
kubectl rollout status deployment/analytics-worker -n snip-s0711
```

The database and Redis Deployments should also be running before the application is used.

### 4. Access the application

Start a Minikube Service tunnel:

```powershell
minikube service gateway -n snip-s0711 --url
```

Keep this PowerShell window open while using the application. Minikube prints a local URL; open that URL in a browser.

The gateway routes frontend requests and API calls to the corresponding Services inside the cluster.

### 5. Run the cleanup Pod

The cleanup manifest is kept separately under `k8s/manual/` because cleanup is an on-demand task rather than a continuously running service.

Run:

```powershell
kubectl apply -f .\k8s\manual\cleanup-pod.yaml
```

Inspect its status and logs:

```powershell
kubectl get pod cleanup -n snip-s0711
kubectl logs cleanup -n snip-s0711
```

The Pod uses `restartPolicy: Never` and exits after deleting expired links and old raw click records.

To run it again after it has completed, delete the existing Pod and apply the manifest again:

```powershell
kubectl delete pod cleanup -n snip-s0711
kubectl apply -f .\k8s\manual\cleanup-pod.yaml
```

### 6. Scale application components

For example, scale redirect from three to five replicas:

```powershell
kubectl scale deployment redirect --replicas=5 -n snip-s0711
kubectl get pods -n snip-s0711 -l app.kubernetes.io/name=redirect
```

Restore the assignment configuration:

```powershell
kubectl scale deployment redirect --replicas=3 -n snip-s0711
```

### 7. Inspect logs and application status

View logs for a Deployment:

```powershell
kubectl logs deployment/redirect -n snip-s0711
kubectl logs deployment/links -n snip-s0711
kubectl logs deployment/analytics-worker -n snip-s0711
```

Inspect application status through the gateway:

```powershell
$BASE_URL = "http://127.0.0.1:YOUR-TUNNEL-PORT"

Invoke-RestMethod "$BASE_URL/api/links/_info"
Invoke-RestMethod "$BASE_URL/r/_info"
Invoke-RestMethod "$BASE_URL/api/stats/_info"
```

Replace `YOUR-TUNNEL-PORT` with the port printed by the Minikube tunnel command.

### 8. Remove the Kubernetes deployment

Delete the assignment namespace:

```powershell
kubectl delete namespace snip-s0711
```

This removes the namespace and all resources inside it. The assignment deliberately does not configure persistent volumes, so database data is lost when the database Pods are replaced or the namespace is deleted.

### Kubernetes design notes

- Each component is deployed independently, with its own Deployment and Service.
- Kubernetes Services provide stable internal addresses while Pod IP addresses may change.
- The gateway uses Kubernetes DNS at `10.96.0.10` and fully qualified Service names.
- Redirect and links use a rolling-update strategy with `maxSurge: 1` and `maxUnavailable: 0`.
- The cleanup Pod is managed separately from the normal application Deployments.
- The assignment intentionally uses no PersistentVolumes, ConfigMaps, Secrets, probes, Jobs, or CronJobs, in accordance with its restrictions. Database passwords in the manifests are development-only values; a production deployment should use Kubernetes Secrets and persistent storage.
- The deployment and failure experiments are documented in `evidence/`.
