import psutil
import logging
import time
from datetime import datetime

# Setup basic logging to a file
LOG_FILE = "server_health.log"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Define alert thresholds (percentages)
CPU_THRESHOLD = 85.0
MEMORY_THRESHOLD = 90.0

def check_system_health():
    """Polls the system CPU and Memory usage and logs warnings if thresholds are exceeded."""
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    mem_usage = memory.percent

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] CPU: {cpu_usage}% | RAM: {mem_usage}%")

    if cpu_usage > CPU_THRESHOLD:
        alert_msg = f"HIGH CPU ALERT: CPU usage has reached {cpu_usage}% (Threshold: {CPU_THRESHOLD}%)"
        print(f"⚠️ {alert_msg}")
        logging.warning(alert_msg)

    if mem_usage > MEMORY_THRESHOLD:
        alert_msg = f"HIGH RAM ALERT: Memory usage has reached {mem_usage}% (Threshold: {MEMORY_THRESHOLD}%)"
        print(f"⚠️ {alert_msg}")
        logging.warning(alert_msg)

if __name__ == "__main__":
    print("Starting automated system resource monitor... (Press Ctrl+C to stop)")
    print(f"Logging alerts to: {LOG_FILE}\n")
    try:
        while True:
            check_system_health()
            time.sleep(5)  # Poll every 5 seconds
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        logging.info("System monitoring service stopped.")
