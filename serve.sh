#!/bin/sh
# Serve the HAMBURG ROOT (the parent directory), so a film's "a view of" links
# resolve to the sibling players (../../Schaltwerk/index.html?model=…).
# Usage: ./serve.sh [port]   → http://localhost:PORT/Laufbild/films/jak2-brake.html
cd "$(dirname "$0")/.." || exit 1
PORT="${1:-8000}"
echo "Serving Hamburg at http://localhost:$PORT — open http://localhost:$PORT/Laufbild/films/jak2-brake.html"
exec python3 -m http.server "$PORT"
