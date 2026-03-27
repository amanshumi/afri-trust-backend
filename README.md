# AfriTrust Backend (`afri-trust-backend`)

FastAPI service for **AfriTrust**, an API-first identity verification platform.

---

## 1. Introduction

AfriTrust is a modern, API-first identity verification platform designed for the African market. Inspired by solutions like Sumsub, AfriTrust provides businesses with a unified way to verify, manage, and reuse digital identities. It eliminates the need for each service to build its own Know Your Customer (KYC) process, reduces friction for end users, and helps organisations stay compliant with local and international regulations.

This document outlines the complete product specification and end-to-end system architecture for AfriTrust, developed as a SaaS offering. The platform focuses exclusively on identity verification, tiered onboarding, and attribute-based access – it does not handle payments, wallets, or financial transactions.

## 2. Product Overview

### 2.1 Problem Statement

- African consumers and businesses face fragmented identity systems – each financial or digital service requires a separate, often manual, KYC process.
- Regulatory compliance (for example AML, data protection) is complex and costly for organisations, especially startups and SMEs.
- Existing identity providers are either siloed (national ID systems) or not tailored to the unique challenges of the continent (document variety, network reliability, language diversity).

### 2.2 Solution

AfriTrust offers a centralised identity verification hub that:

- Allows users to verify once using AI-powered eKYC (electronic Know Your Customer) and biometrics.
- Enables businesses to query verified identity data (with user consent) and set attribute-based access rules.
- Supports tiered verification levels (for example Basic, Advanced, Premium) to match the risk and regulatory needs of different services.
- Is delivered as a SaaS platform with simple REST APIs, webhooks, and a management dashboard.

---

## Development

**Requirements:** Python 3.12+

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API: `http://127.0.0.1:8000`
- OpenAPI docs: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

### Environment

Configuration is read from the process environment, then `.env.example`, then `.env` (see `app/config.py`). Copy `.env.example` to `.env` when you need overrides; `.env` is gitignored.

| Variable | Description | Default |
|----------|-------------|---------|
| `ENVIRONMENT` | `development` enables permissive CORS (`*`, no credentials). | `development` |
| `DEBUG` | FastAPI `debug` flag. | `false` |
| `CORS_ORIGINS` | Comma-separated origins when not in `development`. | _(empty)_ |
| `API_PORT` | Host port for Docker Compose mapping. | `8000` |

### Docker

```bash
docker compose up --build
```

Same URLs as above on the mapped port (`API_PORT`, default `8000`).

To inject secrets or extra variables for Compose, add a `docker-compose.override.yml` (gitignored locally) or extend the service with an additional `env_file` pointing at your own file.

---

## Project layout

```
afri-trust-backend/
├── app/
│   ├── main.py      # FastAPI application
│   └── config.py    # Settings
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
└── README.md
```
