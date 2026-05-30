# Distributed Rate Limiter

A distributed rate limiter built with **FastAPI**, **Redis**, **Lua scripting**, and the **Sliding Window Log algorithm**.

## 🔗 Links

* **GitHub:** https://github.com/saloni-432/Rate-limiter

## Features

* Sliding Window Log rate limiting algorithm
* Distributed rate limiting using Redis
* Atomic operations with Redis Lua scripts
* FastAPI middleware integration
* Per-user / API key based limiting
* Configurable request capacity & time window
* Automatic cleanup using Redis expiry
* Load testing with Locust
* Dockerized setup

---

## Run locally

Start Redis:

```bash
docker run -d -p 6379:6379 redis
```

Run FastAPI:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

---

## Docker Setup

Run everything using Docker Compose:

```bash
docker-compose up --build
```

---

## 🚀 Endpoints

| Method | Endpoint | Description                 |
| ------ | -------- | --------------------------- |
| GET    | `/test`  | Test rate limiting behavior |

---

## Architecture

```text
Client
   ↓
FastAPI Middleware
   ↓
RateLimiter Service
   ↓
Redis Lua Script
   ↓
Redis Request Store
   ↓
Allow / Reject Decision
```

---

## Example Workflow

```text
HTTP Request
    ↓
FastAPI Middleware
    ↓
Extract client_id
    ↓
Redis Lua Script (Atomic Execution)
    ↓
Fetch stored request timestamps
    ↓
Remove expired requests
    ↓
Count valid requests inside window
    ↓
ALLOW → Store new timestamp → Route Handler
REJECT → HTTP 429 Response
```

---

## Sliding Window Logic

Algorithm flow:

```text
1. Fetch request timestamps from Redis
2. Compute current time window
3. Remove expired timestamps
4. Count valid requests inside window
5. If count >= capacity → reject request
6. Else add current request timestamp
7. Store updated state atomically
8. Return allow / reject decision
```

---

## Lua Script Logic

The rate limiting decision runs entirely inside a **Redis Lua script** to guarantee atomicity.

Operations performed atomically:

* Read request history
* Remove expired timestamps
* Count valid requests
* Add current request timestamp
* Update Redis state
* Return allow/reject decision

This prevents race conditions under concurrent traffic.

---

## Load Testing

Run Locust:

```bash
locust -f locustfile.py
```

Open:

```text
http://localhost:8089
```

Example test setup:

```text
Users: 100
Spawn Rate: 10/sec
Duration: 1 minute
```

Expected behavior:

* Requests inside window → **200 OK**
* Excess requests → **429 Too Many Requests**
* Automatic reset after window expiration

---

## Future Improvements

* Redis Sorted Set implementation
* Retry-After response headers
* Per-route limits
* IP + User combined limiting
* Prometheus metrics
* Grafana dashboard
* Token Bucket implementation comparison
