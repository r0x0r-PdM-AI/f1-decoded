#!/bin/bash
# F1 Decoded — dev startup script
# Starts Flask and React (Vite) dev server in parallel
# Usage: ./start.sh

echo "Starting F1 Decoded dev environment..."

# Start React/Vite dev server in background (subshell keeps directory change isolated)
(cd client && npm run dev) &
VITE_PID=$!
echo "Vite dev server started (PID $VITE_PID)"

# Start Flask in foreground (runs from project root where app.py lives)
flask run

# When Flask exits (Ctrl+C), kill Vite too
kill $VITE_PID
echo "Vite dev server stopped."