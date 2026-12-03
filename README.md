# Smart Campus Dashboard using DevOps and AWS Cloud

A campus dashboard showing **student statistics, attendance summary, announcements and upcoming events**, built with a Flask REST API and an HTML/CSS/JavaScript frontend, containerised with Docker, and deployed automatically to **AWS EC2** using a **GitHub Actions CI/CD pipeline**.

## Architecture

```
Developer (VS Code, Windows)
        │  git push (main)
        ▼
GitHub Repository ──► GitHub Actions
                        1. Test   (pytest)
                        2. Build  (docker compose build + smoke test)
                        3. Deploy (SSH → EC2 → docker compose up -d --build)
                                  │
                                  ▼
                AWS EC2 (Ubuntu, default VPC, Docker)
        ┌──────────────────────────────────────────────┐
 User ─►│ :80  frontend (Nginx)  ── /api/* ──► backend │
        │      static HTML/CSS/JS      (Flask+Gunicorn :5000) │
        └──────────────────────────────────────────────┘
```

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript served by Nginx |
| Backend | Python Flask REST API (Gunicorn) |
| Data | In-memory sample data (no database) |
| Containers | Separate Dockerfiles + Docker Compose |
| CI/CD | GitHub Actions |
| Cloud | AWS EC2 (Ubuntu 24.04, default VPC) |

## REST API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Health check |
| GET | `/api/stats` | Student / faculty / department statistics |
| GET | `/api/attendance` | Overall, department-wise and weekly attendance |
| GET | `/api/announcements` | Campus announcements |
| GET | `/api/events` | Upcoming events with days left |

## Project structure

```
smart-campus-dashboard/
├── .github/workflows/ci-cd.yml   # CI/CD pipeline
├── backend/
│   ├── app.py                    # Flask REST API
│   ├── data.py                   # Sample data
│   ├── requirements.txt
│   ├── Dockerfile
│   └── tests/                    # pytest unit tests
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   ├── js/app.js
│   ├── nginx.conf                # Serves UI + proxies /api to backend
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Run locally (optional, needs Docker Desktop)

```bash
docker compose up -d --build
# open http://localhost
```

## CI/CD secrets (GitHub → Settings → Secrets and variables → Actions)

| Secret | Value |
|---|---|
| `EC2_HOST` | EC2 public IPv4 address |
| `EC2_USER` | `ubuntu` |
| `EC2_SSH_KEY` | Full contents of the `.pem` key pair file |

No credentials or keys are stored in this repository.

## Live URL

`http://<EC2_PUBLIC_IP>`
