# Exercise 14 – Distributed Tracing Investigation

## Objective

Investigate a slow Checkout API using observability tools (Metrics, Logs, and Traces) and identify the service responsible for the latency.

---

## Incident Description

Users reported that the Checkout API was responding slowly.

### Observations

**Grafana Metrics**

* 95th Percentile Latency: 4.8 seconds

**Prometheus Metrics**

* Request Count: Normal

**Tempo Trace**

```text
checkout-service
    ↓
inventory-service
    ↓
payment-service
```

Trace analysis showed:

```text
payment-service = 4.2 seconds
```

---

## Investigation Process

### 1. Metrics Analysis

Grafana indicated that the Checkout API latency had increased significantly.

```text
95th Percentile Latency = 4.8s
```

Request volume remained normal, eliminating traffic spikes as a possible cause.

### 2. Trace Analysis

The distributed trace revealed the request path:

```text
checkout-service
    ↓
inventory-service
    ↓
payment-service
```

The payment-service consumed approximately 4.2 seconds of the total request time.

### 3. Log Analysis

Application logs confirmed that the delay occurred during payment processing.

Example:

```text
checkout-service started
inventory-service completed in 0.2s
payment-service started
payment-service completed in 4.2s
```

---

## Root Cause

The bottleneck was identified in the **payment-service**.

```text
Total Latency: 4.8s
Payment Service: 4.2s
```

The payment-service was responsible for the majority of the request duration.

---

## Solution

* Investigated metrics using Grafana and Prometheus.
* Analyzed traces using Tempo.
* Reviewed application logs.
* Identified payment-service as the latency bottleneck.

---

## Commands Used

Build Docker Image:

```bash
docker build -t checkout-app .
```

Run Application:

```bash
docker run -p 5000:5000 checkout-app
```

Access Application:

```text
http://localhost:5000/checkout
```

---

## Project Structure

```text
exercise-14/
│
├── app.py
├── Dockerfile
└── README.md
```

---

## Demo Video

Demo Link:

```text
[PASTE DEMO VIDEO LINK HERE](https://drive.google.com/file/d/101YEuTDAVeBavh-Z1glLbgyeFTvPCvZl/view?usp=sharing)
```

---

## Author

Justus Faby Jeyakumar

GitHub: https://github.com/JustusFaby
