#!/bin/bash

# Simple Health Monitoring Script
# Checks connectivity and latency to core network devices

OUTPUT_FILE="health_report.txt"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

# Array of device IPs to check (could be parsed from inventory.yaml in a more advanced version)
DEVICES=("192.168.1.10" "192.168.1.11" "8.8.8.8")

echo "==========================================" >> $OUTPUT_FILE
echo "Network Health Report - $TIMESTAMP" >> $OUTPUT_FILE
echo "==========================================" >> $OUTPUT_FILE

for IP in "${DEVICES[@]}"
do
    echo -n "[*] Checking connectivity to $IP... "
    if ping -c 3 $IP > /dev/null 2>&1; then
        LATENCY=$(ping -c 3 $IP | tail -1 | awk '{print $4}' | cut -d '/' -f 2)
        echo "UP (Latency: ${LATENCY}ms)"
        echo "$TIMESTAMP - $IP - UP - ${LATENCY}ms" >> $OUTPUT_FILE
    else
        echo "DOWN"
        echo "$TIMESTAMP - $IP - DOWN" >> $OUTPUT_FILE
    fi
done

echo "Report saved to $OUTPUT_FILE"
echo "" >> $OUTPUT_FILE

read -p "Process complete. Press Enter to exit..."
