#!/bin/bash
set -e
sudo dnf update -y
sudo dnf install -y python3-pip nginx certbot python3-certbot-nginx git
mkdir -p ~/myflaskapp/templates ~/myflaskapp/static/.well-known
cd ~/myflaskapp
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
sudo systemctl enable --now nginx
echo "EC2 Bootstrap Complete"
