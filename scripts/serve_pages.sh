#!/usr/bin/env bash
# Serve a folder of pages to the user's other devices over Tailscale.
#
#   serve_pages.sh start <dir> [port]   serve <dir>, print the URL (default port 8765)
#   serve_pages.sh stop [port]          stop the server on that port
#   serve_pages.sh url [port]           print the URL again
#
# The server listens only on this machine's Tailscale address, so it is reachable from
# devices on the user's tailnet and from nowhere else: not localhost, not the local network.
set -euo pipefail

cmd=${1:-}
state_dir=${FOUNDRY_STATE_DIR:-.work}

address() {
    command -v tailscale >/dev/null || { echo "tailscale is not installed" >&2; exit 2; }
    tailscale ip -4 2>/dev/null | head -1 | grep . || { echo "tailscale is not connected" >&2; exit 2; }
}

host_name() {
    tailscale status --json | python3 -c 'import json,sys; print(json.load(sys.stdin)["Self"]["DNSName"].rstrip("."))'
}

case "$cmd" in
start)
    dir=${2:?folder to serve}
    port=${3:-8765}
    ip=$(address)
    mkdir -p "$state_dir"
    pid_file="$state_dir/serve-$port.pid"
    if [ -f "$pid_file" ] && kill -0 "$(cat "$pid_file")" 2>/dev/null; then
        echo "already serving on port $port" >&2
    else
        nohup python3 -m http.server "$port" --bind "$ip" --directory "$dir" >"$state_dir/serve-$port.log" 2>&1 &
        echo $! >"$pid_file"
        sleep 1
        kill -0 "$(cat "$pid_file")" 2>/dev/null || { echo "server did not start; see $state_dir/serve-$port.log" >&2; exit 1; }
    fi
    echo "http://$(host_name):$port/"
    ;;
stop)
    port=${2:-8765}
    pid_file="$state_dir/serve-$port.pid"
    [ -f "$pid_file" ] && kill "$(cat "$pid_file")" 2>/dev/null || true
    rm -f "$pid_file"
    ;;
url)
    address >/dev/null
    echo "http://$(host_name):${2:-8765}/"
    ;;
*)
    sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'
    exit 2
    ;;
esac
