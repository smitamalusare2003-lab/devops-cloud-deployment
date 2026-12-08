# End-to-End DevOps Automation & Cloud Deployment

A portfolio-ready starter project that demonstrates a Python Flask service, automated tests, Docker packaging, Jenkins CI, Kubernetes deployment manifests, Prometheus metrics, and optional AWS EC2 provisioning with Terraform.

## Architecture

Developer -> GitHub -> Jenkins pipeline -> pytest -> Docker image -> Kubernetes / AWS EC2

Prometheus scrapes the Flask `/metrics` endpoint. The app exposes `/`, `/health`, `/ready`, and `/metrics`.

## 1. Run locally (Python)

Requirements: Python 3.10+.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
pytest -q
python -m app.main
```

Open http://127.0.0.1:5000 and http://127.0.0.1:5000/health.

## 2. Run with Docker Compose

Requirements: Docker Engine and Docker Compose plugin.

```bash
docker compose up --build -d
docker compose ps
```

- Flask app: http://localhost:5000
- Prometheus: http://localhost:9090
- Metrics: http://localhost:5000/metrics

Stop: `docker compose down`.

## 3. Push to GitHub

Create an empty GitHub repository, then from this project directory:

```bash
git init
git add .
git commit -m "Initial DevOps automation project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/devops-cloud-deployment.git
git push -u origin main
```

## 4. Jenkins CI pipeline

Use a Jenkins agent that has Git, Python 3, Docker Engine, and permission to run Docker. Create a Pipeline job and point it to your GitHub repository. The included `Jenkinsfile` checks out source, installs dependencies, runs pytest, builds the Docker image, and smoke-tests a container.

For a real deployment pipeline, add Docker Hub credentials in Jenkins Credentials and add a controlled push stage. Do not put passwords or tokens in the Jenkinsfile.

## 5. Kubernetes deployment

Build and push the image first:

```bash
docker build -t YOUR_DOCKERHUB_USERNAME/devops-flask-app:1.0.0 .
docker login
docker push YOUR_DOCKERHUB_USERNAME/devops-flask-app:1.0.0
```

Replace `YOUR_DOCKERHUB_USERNAME` in `k8s/deployment.yaml`, then:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods,svc
kubectl port-forward service/devops-flask-service 8080:80
```

Open http://localhost:8080. HPA requires Metrics Server and a cluster with CPU metrics enabled:

```bash
kubectl apply -f k8s/hpa.yaml
kubectl get hpa
```

## 6. Optional AWS deployment with Terraform

**Cost warning:** AWS resources can incur charges. Review the AWS Free Tier and pricing, set a budget alert, and destroy resources after testing. Do not expose SSH to the whole internet.

1. Push your Docker image to Docker Hub and replace `YOUR_DOCKERHUB_USERNAME` in `terraform/main.tf`.
2. Copy `terraform/terraform.tfvars.example` to `terraform/terraform.tfvars` and set `ssh_cidr` to your own public IP followed by `/32`.
3. Configure AWS credentials using an IAM user/role with least privilege; never commit credentials.
4. Run:

```bash
cd terraform
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
```

The output prints the app URL. When finished:

```bash
terraform destroy
```

This Terraform demo creates one EC2 instance and a security group. It is a learning deployment, not a production architecture.

## Suggested resume bullets (only after you implement and verify each part)

- Built and containerized a Python Flask application using Docker, including health checks and Prometheus metrics.
- Created a Jenkins CI pipeline to automate dependency installation, unit testing, Docker image build, and container smoke testing.
- Deployed a multi-replica Flask workload on Kubernetes with readiness/liveness probes, resource limits, and optional HPA.
- Provisioned a demo AWS EC2 environment using Terraform and restricted SSH ingress to a specified IP range.

## Project checklist

- [ ] Run tests locally
- [ ] Build and run Docker image
- [ ] Verify Prometheus scrapes the Flask metrics endpoint
- [ ] Push code to GitHub
- [ ] Run Jenkins pipeline successfully
- [ ] Deploy to Kubernetes
- [ ] (Optional) Provision AWS EC2 with Terraform and destroy it after testing

## Important

This is a ready-to-start project template. Cloud deployment is not pre-executed: you must supply your own GitHub, Docker Hub, Jenkins, Kubernetes, and AWS access. Never share access keys, passwords, or private tokens in chat or commit them to Git.
