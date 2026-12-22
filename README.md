# Full-Stack Flask Web & Android App on AWS EC2

A lightweight Python Flask Progressive Web App (PWA) deployed on **AWS EC2 (Amazon Linux 2023)** behind **Nginx** and **Gunicorn**, secured with **Let's Encrypt HTTPS**, and packaged as a **Trusted Web Activity (TWA)** Android application published on **PhonePe Appstore (Indus Appstore)** and **Uptodown**.

---

## Architecture Overview

```text
Android App (TWA .apk) / Web Browser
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
Python Flask Application (app.py, PWA Manifest, Service Worker)
```

---

## Tech Stack & Cloud Infrastructure

* **Cloud Compute & Networking:** AWS EC2 (`t2.micro` / `t3.micro`), Security Groups (Ports 22, 80, 443), AWS Elastic IP
* **Web Server & Process Manager:** Nginx (Reverse Proxy), Gunicorn (WSGI), Linux `systemd`
* **Security & DNS:** DuckDNS Dynamic DNS, Let's Encrypt SSL/TLS (`certbot`), Android Digital Asset Links (`assetlinks.json`)
* **Backend & Frontend:** Python 3, Flask, HTML5, Web App Manifest (`manifest.json`), Service Worker (`sw.js`)
* **Mobile Packaging & Distribution:** PWABuilder / Bubblewrap (TWA `.apk` & `.aab`), PhonePe Appstore (Indus Appstore), Uptodown

---

## Repository Structure

```text
flask-aws-android-app/
├── app.py                      # Main Flask routes (/, /privacy, /.well-known/assetlinks.json)
├── requirements.txt            # Python dependencies (Flask, Gunicorn)
├── templates/
│   └── index.html              # Mobile-responsive frontend with PWA manifest & service worker registration
├── static/
│   ├── icon-512.png            # 512x512 maskable PWA & store icon
│   ├── manifest.json           # Progressive Web App configuration
│   ├── sw.js                   # Service worker for installability
│   └── .well-known/
│       └── assetlinks.json     # SHA-256 fingerprint verification for full-screen Android TWA
├── deploy/
│   ├── flaskapp.service        # systemd service unit for background Gunicorn execution
│   └── flaskapp.conf           # Nginx reverse proxy and SSL configuration
└── README.md
```

---

## Deployment & Setup Summary

1. **EC2 Provisioning:** Launched an Amazon Linux 2023 EC2 instance with inbound rules for SSH (`22`), HTTP (`80`), and HTTPS (`443`), attached to a static Elastic IP.
2. **WSGI & Reverse Proxy:** Configured Gunicorn as a background `systemd` service (`flaskapp.service`) bound to `127.0.0.1:8000` behind Nginx.
3. **SSL/TLS & Domain Verification:** Mapped a DuckDNS subdomain to the Elastic IP, provisioned free SSL certificates using Certbot, and served `/.well-known/assetlinks.json` to verify domain ownership for Android TWA.
4. **Android Packaging & Store Releases:** Generated signed `.apk` and `.aab` packages via PWABuilder and published the release builds to **PhonePe Appstore** and **Uptodown** (available under **GitHub Releases**).
