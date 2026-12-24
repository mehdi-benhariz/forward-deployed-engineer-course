#!/bin/sh
# ./release.sh v2     build v2 (or reuse it), start it, test it, and go back if the test fails
set -eu
new=$1
old=$(cat .live 2>/dev/null || true)

start() { VERSION=$1 docker compose up -d --wait --no-build app 2>&1 | grep -iE "error|unhealthy" || true; }
step()  { printf '%s  %s\n' "$(date +%H:%M:%S)" "$1"; }

docker image inspect "shop-assistant:$new" >/dev/null 2>&1 || {
    step "build $new"
    docker build -q --build-arg VERSION="$new" -t "shop-assistant:$new" . >/dev/null
}
step "start $new"
start "$new"
if python3 smoke.py "$new"; then
    echo "$new" > .live
    step "$new is live"
else
    [ -n "$old" ] || { step "$new failed, and there is no older version"; exit 1; }
    step "$new failed. Going back to $old"
    start "$old"
    python3 smoke.py "$old" && step "$old is live again"
    exit 1
fi
