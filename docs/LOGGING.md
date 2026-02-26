# Logging and Observability Guide

## Overview

The Lead API implements structured logging for production observability. All services log to stdout, which Kubernetes captures and makes queryable.

## Log Format
```
2026-02-23 16:30:45 - lead-api - INFO - Lead received: John Doe (john@example.com) - Interested in: Toyota Camry
```

**Format:** `timestamp - service - level - message`

## Viewing Logs in Kubernetes

### Real-time logs (follow mode)
```bash
kubectl logs -l app=lead-api -f
```

### Last 100 lines
```bash
kubectl logs -l app=lead-api --tail=100
```

### Logs from specific pod
```bash
kubectl logs pod-name
```

### Previous container (after crash)
```bash
kubectl logs pod-name --previous
```

## Log Levels

- **INFO**: Normal operations (startup, lead submissions)
- **DEBUG**: Detailed diagnostics (health checks, metrics)
- **WARNING**: Potential issues
- **ERROR**: Failures requiring attention

## Key Log Events

### Service Startup
```
Lead API starting up in development environment
Redis URL: redis://redis:6379
Database URL: configured
```

### Lead Submission
```
Lead received: Jane Smith (jane@test.com) - Interested in: Honda Civic
Lead jane@test.com processed successfully
```

### Health Checks
```
Health check called
```

## Monitoring Endpoints

### Health Check
```bash
GET /health
```

Returns service status and timestamp.

### Metrics
```bash
GET /metrics
```

Basic service metrics (extensible with Prometheus).

## Production Recommendations

For production deployment, add:

1. **Centralized Logging**
   - Loki or ELK stack
   - Log aggregation across all pods
   - Search and filtering capabilities

2. **Metrics Collection**
   - Prometheus for metrics scraping
   - Grafana for visualization
   - Custom business metrics

3. **Alerting**
   - Alert on error rates
   - Alert on service unavailability
   - Alert on performance degradation

4. **Tracing**
   - OpenTelemetry for distributed tracing
   - Request correlation across services