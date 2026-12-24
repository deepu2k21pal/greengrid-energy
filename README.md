# GreenGrid Energy

Solar Farm Operations and Reliability Portal.

## Project Overview

A cloud-hosted application for monitoring solar facilities across India.

## Facilities

| Facility | Generation | Target | Status |
|---|---:|---:|---|
| Coimbatore Solar Park | 480 kW | 500 kW | Operational |
| Madurai Solar Park | 210 kW | 350 kW | Warning |
| Tirunelveli Solar Park | 0 kW | 400 kW | Offline |

## Technology Stack

- Python Flask
- HTML and CSS
- Docker
- Terraform
- Ansible
- AWS
- GitHub Actions
- CloudWatch

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m flask --app app run

## Deployment Strategy
The application is containerized and deployed through an automated pipeline.
