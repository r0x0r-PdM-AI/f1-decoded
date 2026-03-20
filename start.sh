#!/bin/bash
# F1 Decoded — dev startup script
# Starts Flask and Tailwind watch in parallel
# Usage: ./start.sh

echo "Starting F1 Decoded dev environment..."

# Start Tailwind watch in background
npx tailwindcss -i ./src/input.css -o ./static/dist/output.css --watch &
TAILWIND_PID=$!
echo "Tailwind watch started (PID $TAILWIND_PID)"

# Start Flask in foreground
flask run

# When Flask exits (Ctrl+C), kill Tailwind watch too
kill $TAILWIND_PID
echo "Tailwind watch stopped."
