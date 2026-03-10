#!/bin/bash

# Simple SSH Bruteforce Attempt Monitor
# Parses /var/log/auth.log for failed SSH attempts and outputs suspicious IPs

LOG_FILE="/var/log/auth.log"
THRESHOLD=5

echo "Analyzing $LOG_FILE for failed SSH login attempts..."
echo "Threshold set to $THRESHOLD failures."
echo "---------------------------------------------------"

# Check if log file exists
if [ ! -f "$LOG_FILE" ]; then
    echo "Error: Log file $LOG_FILE not found. (Note: on some systems this might be /var/log/secure)"
    exit 1
fi

# Extract failed attempts, sort by IP, and count occurrences
grep "Failed password" $LOG_FILE | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | while read count ip; do
    if [ "$count" -ge "$THRESHOLD" ]; then
        echo "[WARNING] Suspicious IP Detected: $ip ($count failed attempts)"
        # Future improvement: Automatically add to iptables or Fail2Ban
        # iptables -A INPUT -s $ip -j DROP
    fi
done

echo "---------------------------------------------------"
echo "Log analysis complete."
