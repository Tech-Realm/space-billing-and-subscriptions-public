#!/usr/bin/env bash
# Lago via its upstream docker-compose, pinned. Reuse by reference: clone upstream, never vendor it.
set -euo pipefail
LAGO_VERSION=v1.57.0
DIR="${DIR:-$HOME/lago}"
[ -d "$DIR/.git" ] || git clone https://github.com/getlago/lago "$DIR"
git -C "$DIR" fetch -q --tags origin && git -C "$DIR" checkout -q "$LAGO_VERSION"
cd "$DIR"
export LAGO_RSA_PRIVATE_KEY="${LAGO_RSA_PRIVATE_KEY:-$(openssl genrsa 2048 2>/dev/null | base64 | tr -d '\n')}"
docker compose up -d
echo "Lago ${LAGO_VERSION} starting (front on http://127.0.0.1:80, api on :3000)"
