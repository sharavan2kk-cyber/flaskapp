# Cloud Task Manager — Full-Stack Flask, Auth, SQLite, REST API & Android App on AWS EC2

A full-stack Python Flask Progressive Web App (PWA) featuring **User Authentication**, **SQLite3 persistent storage**, and a **JSON REST API**, deployed on **AWS EC2 (Amazon Linux 2023)** behind **Nginx** and **Gunicorn**, secured with **Let's Encrypt HTTPS**, and packaged as a **Trusted Web Activity (TWA)** Android application published on **PhonePe Appstore (Indus Appstore)** and **Uptodown**.

- **Live Web App:** https://duckdns.org
- **Live JSON REST API:** https://duckdns.org

---

## Architecture Overview

```text
Android App (TWA .apk) / Web Browser / REST API Client
        │
        ▼  HTTPS (Port 443 + Digital Asset Links)
DuckDNS Domain (sharavanflask2026.duckdns.org) ──▶ AWS Elastic IP
        │
        ▼
Nginx Reverse Proxy (Port 80/443, SSL via Certbot)
        │
        ▼  Local Socket (127.0.0.1:8000)
Gunicorn WSGI Server (Managed via systemd)
        │
        ▼
Python Flask App (Auth + Web UI + REST API) ──▶ SQLite3 Database (app_data.db)
```

---

## Repository Structure

```text
flaskapp/
├── app.py                      # Main Flask backend (Auth, SQLite CRUD, REST API)
├── requirements.txt            # Python dependencies
├── templates/
│   ├── auth.html               # Sign Up & Log In interface
│   └── index.html              # Authenticated private Cloud Task Manager UI
├── static/
│   ├── icon-512.png            # 512x512 PWA & Android store icon
│   ├── manifest.json           # Progressive Web App manifest
│   ├── sw.js                   # Service worker
│   └── .well-known/
│       └── assetlinks.json     # Android TWA SHA-256 domain verification
├── infra/
│   └── setup_ec2.sh            # Amazon Linux 2023 EC2 bootstrap script
├── deploy/
│   ├── flaskapp.service        # systemd Gunicorn background service
│   ├── flaskapp.conf           # Nginx reverse proxy configuration
│   └── sync_github.sh          # Automated GitHub sync script
├── .github/
│   └── workflows/
│       └── deploy.yml          # GitHub Actions CI/CD workflow
├── .gitignore                  # Excludes *.db, venv/, and private keys
└── README.md
```
