# Python Flask Application Helm Chart

This Helm chart deploys a Python Flask application with PostgreSQL database integration to a Kubernetes cluster.

## Prerequisites

- Kubernetes 1.19+
- Helm 3.0+
- PostgreSQL (included as dependency)

## Installation

### Using Helm

```bash
# Add dependencies
helm dependency update

# Install the chart
helm install python-app ./chart/ --namespace python-app --create-namespace

# Or with custom values
helm install python-app ./chart/ -f custom-values.yaml --namespace python-app
```

## Configuration

The following table lists the configurable parameters and their default values:

| Parameter | Description | Default |
|-----------|-------------|---------|
| `replicaCount` | Number of replicas | `2` |
| `image.repository` | Image repository | `registry.*****.com/*****/main/python-app` |
| `image.tag` | Image tag | `latest` |
| `service.type` | Service type | `NodePort` |
| `service.nodePort` | NodePort number | `30080` |
| `database.host` | Database host | `postgres` |
| `database.name` | Database name | `postgres` |

## Accessing the Application

The application is exposed via NodePort on port 30080:

```bash
# Get cluster nodes
kubectl get nodes -o wide

# Access the application
curl http://<NODE_IP>:30080/healthz
curl http://<NODE_IP>:30080/users
```

## Health Checks

The application includes liveness and readiness probes:

- **Liveness Probe**: `/healthz` endpoint
- **Readiness Probe**: `/healthz` endpoint

## Dependencies

- PostgreSQL (from `../infra/postgres`)

## Uninstalling

```bash
helm uninstall python-app --namespace python-app
```
