#!/bin/bash

# Start socat in background and capture its output
OUTPUT=$(socat -d -d pty,raw,echo=0 pty,raw,echo=0 2>&1 &)
sleep 1  # give socat a moment to set up

# Extract port names
PORT1=$(echo "$OUTPUT" | grep 'PTY is' | head -n1 | awk '{print $NF}')
PORT2=$(echo "$OUTPUT" | grep 'PTY is' | tail -n1 | awk '{print $NF}')

echo "Reader: $PORT1"
echo "Writer: $PORT2"

# Start mock data generator
while true; do
  echo "123.4,98.7,-45.2,67.8" > "$PORT2"
  sleep 0.005
done
