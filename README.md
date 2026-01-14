CloudBasedAIDeploy
===================
Problem Statement
- Provide a lightweight FastAPI service that serves ML model predictions and is ready for containerization and GKE deployment.
- Include health endpoints for readiness/liveness to support Kubernetes probes.
- Keep configuration (registry image, static IP) externalized to avoid leaking sensitive values.

Learning Objective
- Learn how to package a FastAPI app into a Docker image, deploy it on GKE with a LoadBalancer service, and parameterize manifests via env vars.
- Understand basic readiness/liveness probing and a simple predict endpoint contract.

Impact
- Faster path from prototype to a cloud-hosted inference API.
- Clear separation of code vs. deployment values, reducing risk of leaking registry paths or IPs when pushing to GitHub.

Tech Stack Used
- FastAPI + Uvicorn
- Python 3.10
- Docker
- Kubernetes (GKE)
- Optional: PyTorch/TensorFlow placeholder in model loader

Repo Structure
- api/: FastAPI service (dummy model loader and predict stub).
- k8s/: Deployment, Service, and HPA manifests (HPA currently empty).
- model/: placeholder for artifacts.
- web/: placeholder frontend (package.json and src/ are empty).

How to do Local Setup
1) cd api
2) python -m venv .venv && .venv/Scripts/activate
3) pip install -r app/requirements.txt
4) uvicorn app.main:app --host 0.0.0.0 --port 8000

Docker
- Build: docker build -t ai-api:local ./api
- Run: docker run -p 8000:8000 ai-api:local

How to check Live
- Health: GET /health/live and GET /health/ready
- Prediction: POST /predict with body { "data": [ ... ] }
- Current live service is fronted by a LoadBalancer; the static IP is injected via env when applying manifests.

Kubernetes Deployment Notes
- Put deployment values in .env (REGISTRY_IMAGE, LOADBALANCER_IP). Do not commit real values to git.
- Render manifests with envsubst (requires sh):
	- envsubst < k8s/deployment.yaml | kubectl apply -f -
	- envsubst < k8s/service.yaml | kubectl apply -f -
- Alternatively, edit rendered YAML locally with correct values and apply: kubectl apply -f k8s/
- Add HPA settings in k8s/hpa.yaml if you want autoscaling.

Security Tips
- Keep secrets in env vars or a secrets manager; do not commit credentials or real static IPs.
- Remove or rotate any registry paths or IPs that should remain private.

Conclusion
- The app is ready for local runs, container builds, and GKE deployment with externalized configuration. Update .env with your real values before applying to a cluster and keep that file out of version control.
