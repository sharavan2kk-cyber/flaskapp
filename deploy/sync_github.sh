#!/bin/bash
set -e
cd ~/myflaskapp
git add .
git status
git commit -m "\${1:-Update Flask app, templates, and deployment configs}" || echo "Nothing new to commit"
git push origin main
echo "GitHub sync complete!"
