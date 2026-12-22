#!/bin/bash
set -e

cd /home/ec2-user/myflaskapp
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart flaskapp
sudo systemctl reload nginx
echo "Deployment complete!"
