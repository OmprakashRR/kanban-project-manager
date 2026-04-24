#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."

docker stop pm-app 2>/dev/null || true
docker rm pm-app 2>/dev/null || true
echo "Stopped pm-app"
