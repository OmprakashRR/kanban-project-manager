#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."

docker build -t pm-app .
docker run --rm -d -p 8000:8000 --name pm-app pm-app
echo "Started pm-app on http://localhost:8000"
