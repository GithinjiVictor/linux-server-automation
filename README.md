# Linux Server Automation & Monitoring Scripts ⚙️🐧

A collection of operational scripts written in Python and Bash designed to automate routine data centre and server administrative tasks, monitor system resources, and detect basic security anomalies.

## 🚀 Purpose
In enterprise infrastructure environments, manual server checking is inefficient. These scripts were developed to demonstrate foundational knowledge in **system observability**, **log parsing**, and **proactive incident alerting**.

## 📂 Repository Contents

### 1. `resource_monitor.py` (Python)
An automated resource polling script utilizing the `psutil` library. 
*   **How it works:** It runs continuously via a `while` loop, checking CPU and RAM utilization percentages every 5 seconds.
*   **Automation:** If the recorded metrics cross predefined safety thresholds (e.g., CPU > 85%), it automatically triggers a warning and appends the anomaly to a persistent `server_health.log` file for later review.

### 2. `ssh_log_parser.sh` (Bash)
A cybersecurity-focused log analysis script.
*   **How it works:** It parses the standard Linux `/var/log/auth.log` (or secure log) using command-line utilities (`grep`, `awk`, `sort`, `uniq`).
*   **Automation:** It extracts IPs that have failed authentication and checks them against a failure threshold (e.g., > 5 attempts). It then outputs these IPs as "Suspicious", simulating the initial detection phase for tooling like Fail2Ban.

## 🛠️ Technologies Demonstrated
*   **Linux Command Line:** Bash scripting, text stream processing (`awk`, `grep`).
*   **Python:** OS-level interaction (`psutil`), automated logging.
*   **Concepts:** Observability, log aggregation principles, threshold-based alerting.
