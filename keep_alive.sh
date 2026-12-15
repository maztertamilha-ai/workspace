#!/bin/bash
while true; do
  curl -s http://127.0.0.1:18789/ > /dev/null 2>&1
  sleep 1440
done
