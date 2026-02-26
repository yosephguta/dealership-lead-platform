# System Architecture

## High-Level Overview
```
┌──────────────┐
│   Customer   │
│   Browser    │
└──────┬───────┘
       │ HTTP POST /leads
       ▼
┌──────────────────────────────────────────────────┐
│              Kubernetes Cluster                  │
│                                                  │
│  ┌────────────────┐                             │
│  │   Lead API     │ (2 replicas)                │
│  │   (FastAPI)    │ Load Balanced               │
│  └────────┬───────┘                             │
│           │ Writes                               │
│           ▼                                      │
│  ┌────────────────┐       ┌──────────────────┐  │
│  │  Redis Queue   │◄──────│  Worker Service  │  │
│  │  (Message Bus) │       │  (Processor)     │  │
│  └────────────────┘       └────────┬─────────┘  │
│                                    │             │
│                                    │ Writes      │
│                                    ▼             │
│  ┌────────────────┐       ┌──────────────────┐  │
│  │   PostgreSQL   │◄──────│  CRM Sync        │  │
│  │   (Database)   │       │  (Integration)   │  │
│  │  + Persistent  │       └──────────────────┘  │
│  │    Volume      │                             │
│  └────────────────┘                             │
└──────────────────────────────────────────────────┘
```

## Component Details

### Lead API (FastAPI)
- **Purpose**: Receive customer lead submissions via HTTP
- **Replicas**: 2 (for high availability and load balancing)
- **Exposed**: Via Kubernetes Service on port 8000
- **Dependencies**: Redis, PostgreSQL
- **Endpoints**:
  - `POST /leads` - Submit new lead
  - `GET /health` - Health check
  - `GET /metrics` - Basic metrics

### Redis
- **Purpose**: Message queue for asynchronous processing
- **Type**: In-memory data store
- **Use Case**: Decouples lead intake from processing

### Worker Service
- **Purpose**: Process leads from queue and assign to salespeople
- **Replicas**: 1 (scalable to multiple)
- **Pattern**: Queue consumer
- **Dependencies**: Redis (read), PostgreSQL (write)

### PostgreSQL
- **Purpose**: Persistent storage for leads and assignments
- **Storage**: PersistentVolumeClaim (1Gi)
- **Backup**: Volume survives pod restarts
- **Schema**: Leads, salespeople, assignments (to be implemented)

### CRM Sync Service
- **Purpose**: Sync data to external CRM systems
- **Pattern**: Event-driven integration
- **Dependencies**: PostgreSQL (read)

## Data Flow

1. **Lead Submission**
```
   Customer → Lead API → Redis Queue
```

2. **Lead Processing**
```
   Redis Queue → Worker → PostgreSQL
```

3. **CRM Integration**
```
   PostgreSQL → CRM Sync → External CRM API
```

## Kubernetes Resources

### Deployments
- `lead-api`: 2 replicas
- `redis`: 1 replica
- `postgres`: 1 replica
- `worker`: 1 replica
- `crm-sync`: 1 replica

### Services
- `lead-api`: LoadBalancer (external access)
- `redis`: ClusterIP (internal only)
- `postgres`: ClusterIP (internal only)

### Persistent Storage
- `postgres-pvc`: 1Gi PersistentVolumeClaim

## Scalability

### Horizontal Scaling
```bash
# Scale workers for high load
kubectl scale deployment/worker --replicas=5

# Scale API for more traffic
kubectl scale deployment/lead-api --replicas=4
```

### Considerations
- **Stateless services** (API, Worker, CRM Sync): Easily scalable
- **Stateful services** (Redis, PostgreSQL): Require clustering for HA

## Security (Production)

- [ ] Use Kubernetes Secrets for credentials
- [ ] Implement network policies
- [ ] Enable TLS/SSL for external endpoints
- [ ] Use role-based access control (RBAC)
- [ ] Regular security scanning of images

## Monitoring & Observability

- Structured logging to stdout
- Kubernetes captures logs
- Health check endpoints
- Metrics endpoints (extensible with Prometheus)

## Future Enhancements

1. **Service Mesh** (Istio/Linkerd) for advanced traffic management
2. **Horizontal Pod Autoscaling** based on CPU/memory
3. **Database replication** for high availability
4. **Redis clustering** for queue resilience
5. **API rate limiting** for DDoS protection