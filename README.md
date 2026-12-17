# End-to-End DevOps Automation & Cloud Deployment

An end-to-end DevOps portfolio project demonstrating application development, automated testing, containerization, CI/CD, Kubernetes orchestration, infrastructure as code, and monitoring.

## Project Overview

This project automates the build, test, and deployment workflow of a Python Flask application using modern DevOps tools.

### Technology Stack

- **Programming:** Python, Flask
- **Version Control:** Git, GitHub
- **CI/CD:** Jenkins
- **Containerization:** Docker, Docker Compose
- **Orchestration:** Kubernetes (Kind), kubectl
- **Infrastructure as Code:** Terraform
- **Monitoring:** Prometheus
- **Testing:** pytest
- **Cloud:** AWS EC2 (Terraform configuration prepared; deployment not yet performed)

## Architecture

Developer → GitHub → Jenkins Pipeline → Automated Tests → Docker Image → Kubernetes Deployment

Prometheus monitors the Flask application through its `/metrics` endpoint.

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Health check |
| `/ready` | Readiness check |
| `/metrics` | Prometheus metrics |

## 1. Python Flask Application

- Developed a Flask application with health and readiness endpoints.
- Implemented Prometheus-compatible application metrics.
- Added automated unit tests using pytest.

Run locally:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m app.main
```

## 2. Git and GitHub

- Maintained project source code using Git.
- Hosted the repository on GitHub.
- Used commits and pushes to manage code changes and trigger CI/CD.

**GitHub Repository:**

https://github.com/smitamalusare2003-lab/devops-cloud-deployment

## 3. Docker and Docker Compose

- Created a Docker image for the Flask application.
- Used Docker Compose to run Flask and Prometheus services.
- Verified application health through the containerized environment.

Run:

```bash
docker compose up -d --build
docker compose ps
```

Services:

- Flask: http://localhost:5000
- Prometheus: http://localhost:9090

Stop:

```bash
docker compose down
```

## 4. Jenkins CI/CD Pipeline

Configured a Jenkins Pipeline integrated with the GitHub repository.

Pipeline stages:

1. Checkout source code
2. Install Python dependencies
3. Run automated pytest tests
4. Build Docker image
5. Run application smoke test

**Verification:** Jenkins pipeline completed successfully, with all 4 tests passing and the application health check successful.

## 5. Kubernetes Deployment

Deployed the Flask application on a local Kind Kubernetes cluster.

Implemented:

- Kubernetes Deployment with 2 replicas
- NodePort Service
- Readiness and liveness probes
- CPU and memory requests and limits
- Horizontal Pod Autoscaler (HPA)

**Verification:** Pods reached Running status, application access was tested, and HPA scaling was verified under load.

Useful commands:

```bash
kubectl get nodes
kubectl get pods
kubectl get services
kubectl get hpa
kubectl top pods
```

## 6. Prometheus Monitoring

Configured Prometheus to scrape application metrics from Flask.

Monitoring configuration:

- Scrape interval: 15 seconds
- Job name: `flask-app`
- Metrics endpoint: `/metrics`
- Target: `web:5000`

**Verification:** Prometheus target reported `UP = 1`. Application HTTP request metrics were successfully collected.

Open: http://localhost:9090

Example PromQL queries:

```promql
up
```

```promql
http_requests_total
```

```promql
http_request_duration_seconds_count
```

## 7. Terraform and AWS

Created Terraform configuration for a demo AWS EC2 deployment.

Configuration includes:

- Ubuntu AMI lookup
- EC2 instance
- Security group
- Restricted SSH ingress
- Docker installation through EC2 user data
- Application URL output

Local Terraform checks completed successfully:

```bash
terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform fmt -check -recursive
```

**Deployment status:** AWS EC2 has not been provisioned. The Terraform configuration is validated locally. AWS deployment is optional and may incur charges.

Never commit AWS credentials, access keys, or sensitive configuration files.

## Project Verification Status

| Component | Status |
|---|---|
| Flask Application | Completed and tested |
| pytest | 4/4 tests passed |
| GitHub | Code pushed
## Monitoring & Observability

This project uses Prometheus and Grafana for application monitoring.

### Prometheus
- Collects Flask application metrics.
- Monitors HTTP requests.
- Scrapes metrics from `/metrics`.
- Scrape interval: 15 seconds.

### Grafana
- Visualizes Prometheus metrics.
- Dashboard: DevOps Application Monitoring.
- Panel: Total HTTP Requests.

### Kubernetes Monitoring
- Metrics Server collects CPU and memory usage.
- Horizontal Pod Autoscaler (HPA) scales Flask pods.
- Minimum replicas: 2
- Maximum replicas: 5
- CPU target: 70%

## Final Verification

| Component | Verification |
|---|---|
| Flask Health Check | Passed |
| Jenkins CI/CD | Success |
| Docker Build | Passed |
| Kubernetes Deployment | 2/2 Pods Running |
| HPA | Working |
| Prometheus Target | UP (1) |
| Grafana Dashboard | Working |
| Terraform | Validated |

**Note:** AWS EC2 deployment is not performed. Terraform configuration was validated locally.
## Project Screenshots

### Grafana Monitoring Dashboard
![Grafana Dashboard](screenshots/grafana-dashboard.png)

### Jenkins CI/CD Pipeline
![Jenkins Success](screenshots/jenkins-success.png)

### Kubernetes Deployment and HPA
![Kubernetes HPA](screenshots/kubernetes-hpa.png)

### Prometheus Monitoring
![Prometheus Target](screenshots/prometheus-target.png)