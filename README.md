# Dealership Lead Platform - Kubernetes Microservices

A production-ready microservices platform for automotive dealership lead management, demonstrating modern DevOps practices with Kubernetes, Docker, and CI/CD automation.

## 🏗️ Architecture
```
Customer → Lead API → Redis Queue → Worker → PostgreSQL ← CRM Sync
```

**Services:**
- **Lead API** (FastAPI) - Receives customer inquiries
- **Worker** - Processes leads and assigns to salespeople
- **CRM Sync** - Integrates with external CRM systems
- **Redis** - Message queue
- **PostgreSQL** - Persistent data storage

## 🚀 Technologies

- **Container Orchestration:** Kubernetes (Minikube for local)
- **Containerization:** Docker
- **Infrastructure as Code:** Kubernetes manifests
- **CI/CD:** GitHub Actions
- **Languages:** Python 3.11
- **Databases:** PostgreSQL 16, Redis 7

## 📁 Project Structure
```
dealership-platform/
├── k8s/                    # Kubernetes manifests
│   ├── lead-api/
│   ├── postgres/
│   └── redis/
├── services/               # Microservices
│   ├── lead-api/
│   ├── worker/
│   └── crm-sync/
└── docker-compose.yml      # Local development
```

## 🏃 Quick Start

### Prerequisites
- Docker Desktop
- Minikube
- kubectl

### Local Development (Docker Compose)
```bash
docker compose up
```

Access Lead API at `http://localhost:8000`

### Kubernetes Deployment
```bash
# Start Minikube
minikube start

# Point to Minikube's Docker
& minikube -p minikube docker-env --shell powershell | Invoke-Expression

# Build images
docker build -t lead-api:v1 ./services/lead-api

# Deploy all services
kubectl apply -f k8s/redis/
kubectl apply -f k8s/postgres/
kubectl apply -f k8s/lead-api/

# Verify deployment
kubectl get pods
kubectl get services

# Access Lead API
kubectl port-forward service/lead-api 8000:8000
```

## 🧪 Testing
```bash
# Health check
curl http://localhost:8000/health

# Submit test lead
curl -X POST http://localhost:8000/leads \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","phone":"555-1234","interested_in":"Toyota Camry"}'
```

## 📊 Monitoring

(Coming soon: Prometheus + Grafana)

## 🔄 CI/CD

GitHub Actions automatically:
- Builds Docker images on push
- Runs tests
- Deploys to Kubernetes

## 🛠️ Development

Built as part of a DevOps learning journey to demonstrate:
- Microservices architecture
- Container orchestration
- Infrastructure as Code
- GitOps practices
- Production deployment patterns

---

**Status:** Active Development | 

## 📚 What I Learned

This project was built as part of a structured DevOps learning journey. Key takeaways:

### Technical Skills Gained

**Containerization & Orchestration:**
- Deep understanding of Docker layering and image optimization
- Kubernetes object model (Pods, Services, Deployments, PVCs)
- Service discovery and internal networking
- Rolling updates and zero-downtime deployments
- Resource management and scaling strategies

**CI/CD & Automation:**
- GitHub Actions workflow design
- Automated Docker builds with multi-stage pipelines
- Image tagging strategies (latest + commit SHA)
- Integration with container registries (DockerHub)

**Infrastructure Patterns:**
- Microservices architecture design
- Stateless vs stateful service patterns
- Message queue-based async processing
- Persistent storage in containerized environments
- Load balancing and high availability

**Operational Skills:**
- kubectl command-line proficiency
- Log aggregation and debugging
- Troubleshooting pod failures and image pull issues
- Health checks and readiness probes
- Resource monitoring

### Key Challenges Overcome

1. **Image Pull Caching** - Learned about imagePullPolicy and :latest tag caching
2. **State Management** - Implemented PersistentVolumes for database data
3. **Service Communication** - Configured internal DNS and ClusterIP services
4. **CI/CD Integration** - Connected GitHub Actions to Kubernetes deployments

### Production-Ready Practices

- ✅ Infrastructure as Code (all resources in Git)
- ✅ Declarative configuration (Kubernetes manifests)
- ✅ Automated testing and deployment
- ✅ Structured logging for observability
- ✅ Health check endpoints
- ✅ Documentation and runbooks

### Next Steps

To make this truly production-ready, I would add:
- Secrets management (Vault/Sealed Secrets)
- Monitoring stack (Prometheus + Grafana)
- Ingress controller with TLS
- Database migrations framework
- Comprehensive test suite
- Multi-environment support (dev/staging/prod)

**License:** MIT