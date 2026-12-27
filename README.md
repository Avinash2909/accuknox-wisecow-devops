# Wisecow Application – Docker, Kubernetes and CI/CD

## 1. Project Overview

This project containerizes and deploys the Wisecow application using Docker and Kubernetes.

It also implements a GitHub Actions CI pipeline to automatically build and publish Docker images to Docker Hub whenever changes are pushed to the `main` branch.

Two Python scripting tasks are included:
- System Health Monitoring
- Application Health Checking

## 2. Technologies Used

- **Application:** Bash
- **Containerization:** Docker
- **Container Registry:** Docker Hub
- **Orchestration:** Kubernetes
- **Local Kubernetes Environment:** Minikube
- **Ingress Controller:** NGINX
- **Security:** TLS with a self-signed certificate
- **CI/CD:** GitHub Actions
- **Scripting:** Python
- **Python Libraries:** psutil, requests

## 3. Project Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── docker-build.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── scripts/
│   ├── system_health_monitor.py
│   └── application_health_checker.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
├── wisecow.sh
└── README.md
```

## 4. Docker Implementation

Created a Dockerfile using Ubuntu 24.04 as the base image.

Installed the required application dependencies:
- fortune-mod
- cowsay
- netcat-openbsd

Built the Docker image:

```bash
docker build -t wisecow:latest .
```

Run the container:

```bash
docker run -d --name wisecow-container -p 4499:4499 wisecow:latest
```

Test the application:

```bash
curl http://localhost:4499
```

## 5. Docker Hub Integration

Docker image repository:

https://hub.docker.com/r/avinash9909/wisecow

The GitHub Actions workflow publishes two image tags:

- `avinash9909/wisecow:latest`
- `avinash9909/wisecow:<commit-sha>`

## 6. Kubernetes Deployment

Created Kubernetes manifests for Deployment and Service.

The Deployment runs two Wisecow replicas and includes:
- Readiness probe
- Liveness probe
- CPU and memory resource requests and limits

Apply the manifests:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Test the application through the Kubernetes Service:

```bash
kubectl port-forward service/wisecow-service 8080:4499
```

In another terminal:

```bash
curl http://localhost:8080
```

## 7. HTTPS and TLS Configuration

Enabled the NGINX Ingress Controller in Minikube.

Generated a self-signed TLS certificate for `wisecow.local` and created a Kubernetes TLS secret named `wisecow-tls`.

Apply the Ingress manifest:

```bash
kubectl apply -f k8s/ingress.yaml
```

Check the Ingress:

```bash
kubectl get ingress
```

Forward the HTTPS port:

```bash
kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 8443:443
```

Test HTTPS:

```bash
curl -k --resolve wisecow.local:8443:127.0.0.1 https://wisecow.local:8443
```

**Note:** The certificate is self-signed and intended for local testing. The `-k` option allows curl to test the HTTPS endpoint without trusting the self-signed certificate.

## 8. GitHub Actions CI Pipeline

Created a workflow at:

`.github/workflows/docker-build.yml`

The workflow:
1. Triggers when code is pushed to the `main` branch.
2. Checks out the source code.
3. Configures Docker Buildx.
4. Authenticates with Docker Hub using GitHub repository secrets.
5. Builds the Docker image.
6. Pushes the `latest` and commit-specific image tags to Docker Hub.

Configure these GitHub repository secrets:

| Secret | Description |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

The current workflow automates image building and publishing. The Minikube deployment is updated separately using `kubectl`; automatic deployment to the local cluster is not configured.

## 9. Python Scripting Tasks

### 9.1 System Health Monitoring

File: `scripts/system_health_monitor.py`

Monitors:
- CPU utilization
- Memory utilization
- Disk utilization
- Top five memory-consuming processes

Alerts are displayed when CPU, memory or disk usage exceeds 80%.

Run:

```bash
python scripts/system_health_monitor.py
```

### 9.2 Application Health Checker

File: `scripts/application_health_checker.py`

Monitors application availability using HTTP requests.

Features:
- Checks HTTP response status codes.
- Reports UP for successful 2xx responses.
- Reports DOWN for unsuccessful responses, connection failures and timeouts.
- Supports configurable monitoring intervals and request timeouts.

Run:

```bash
python scripts/application_health_checker.py --url http://localhost:8080
```

Custom interval and timeout:

```bash
python scripts/application_health_checker.py --url http://localhost:8080 --interval 5 --timeout 3
```

Press `Ctrl + C` to stop monitoring.

## 10. Python Environment Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 11. Testing Results

| Component | Test | Result |
|---|---|---|
| Docker | Container execution | Passed |
| Kubernetes | Two application replicas | Passed |
| Kubernetes Service | HTTP response | Passed |
| NGINX Ingress | Ingress configuration | Passed |
| TLS | HTTPS endpoint | Passed |
| GitHub Actions | Docker image build and push | Passed |
| System Health Monitor | CPU, memory and disk monitoring | Passed |
| Application Health Checker | HTTP 200 response | Passed |
| Application Health Checker | Connection refused | Passed |

## 12. Security Considerations

- Docker Hub credentials are stored in GitHub Actions secrets.
- TLS private keys and certificates are excluded from Git tracking.
- Python virtual environments are excluded from Git tracking.
- The local TLS certificate is self-signed and should be replaced with a trusted certificate for production use.

## 13. Future Enhancements

- Implement automated Kubernetes deployment after successful image publishing.
- Configure production-grade TLS certificates.
- Add persistent logging and alert notifications to the monitoring scripts.
- Integrate monitoring and deployment validation into the CI/CD workflow.

## Author

Avinash Reddy
