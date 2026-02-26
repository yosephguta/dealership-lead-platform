# Deployment Guide

## Prerequisites

- Docker Desktop installed and running
- Minikube installed (`minikube version`)
- kubectl installed (`kubectl version --client`)
- DockerHub account (for CI/CD)

## Local Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/yosephguta/dealership-lead-platform.git
cd dealership-lead-platform
```

### 2. Start Services with Docker Compose
```bash
docker compose up
```

Access Lead API at `http://localhost:8000`

## Kubernetes Deployment

### 1. Start Minikube
```bash
minikube start --driver=docker
```

### 2. Deploy Services
```bash
# Deploy Redis
kubectl apply -f k8s/redis/

# Deploy PostgreSQL with persistent storage
kubectl apply -f k8s/postgres/

# Deploy Lead API
kubectl apply -f k8s/lead-api/

# Verify deployment
kubectl get pods
kubectl get services
```

### 3. Access Lead API
```bash
# Port forward to access locally
kubectl port-forward service/lead-api 8000:8000
```

Then visit `http://localhost:8000`

## CI/CD Pipeline

### Automated Deployment

Every push to `main` triggers:

1. **Build** - Docker image built with commit SHA
2. **Push** - Image pushed to DockerHub
3. **Tag** - Tagged as `:latest` and `:commit-sha`

### Manual Deployment

To deploy a specific version:
```bash
# Update deployment with specific image
kubectl set image deployment/lead-api lead-api=fluffydabs/lead-api:commit-sha

# Watch rollout
kubectl rollout status deployment/lead-api
```

### Rollback
```bash
# Rollback to previous version
kubectl rollout undo deployment/lead-api

# Rollback to specific revision
kubectl rollout undo deployment/lead-api --to-revision=2
```

## Testing
```bash
# Health check
curl http://localhost:8000/health

# Submit test lead
curl -X POST http://localhost:8000/leads \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-1234",
    "interested_in": "Toyota Camry"
  }'
```

## Troubleshooting

### Pods not starting
```bash
kubectl describe pod pod-name
kubectl logs pod-name
```

### Image pull errors
```bash
# Check image exists
kubectl describe pod pod-name | grep Image

# Force pull fresh image
kubectl delete pod -l app=lead-api
```

### Database connection issues
```bash
# Verify PostgreSQL is running
kubectl exec -it postgres-pod -- psql -U dealership_user -d dealership

# Check service DNS
kubectl exec -it lead-api-pod -- nslookup postgres
```

## Cleanup
```bash
# Delete all Kubernetes resources
kubectl delete -f k8s/

# Stop Minikube
minikube stop

# Delete Minikube cluster
minikube delete
```