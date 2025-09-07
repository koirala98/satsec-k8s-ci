# satsec-k8s-ci

Container, Kubernetes manifests, and GitHub Actions CI for SatSec projects.

## Contents
- `Dockerfile` for the Flask dashboard (can be adapted).
- `k8s/deployment.yaml` + `k8s/service.yaml` (NodePort example).
- `.github/workflows/ci.yml` runs lint & tests on push.

## Quickstart (local Docker)
```bash
docker build -t satsec-flask:latest .
docker run -p 5000:5000 satsec-flask:latest
```

## Quickstart (Kubernetes kind/minikube)
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get svc satsec-flask -o wide
```

---
## 📬 Contact
- Email: **koiralasushant12@gmail.com**
- LinkedIn: **https://www.linkedin.com/in/sushant-koirala-71b589252/**
