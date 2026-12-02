#Network Intrusion Detection System (NIDS)

#Project Overview
This project is a Python-based Network Intrusion Detection System (NIDS) built for the CodeAlpha Cybersecurity Internship. It monitors live network traffic for malicious patterns, logs security alerts, and visualizes the threats on an interactive Streamlit dashboard.

#Features
- *Continuous Monitoring:* Uses `Scapy` to sniff network traffic in real-time.
- *Threat Detection Rules:*
  - *ICMP Flood Detection:* Alerts if an IP sends more than 5 ping requests within 10 seconds.
  - *Suspicious Port Monitoring:* Alerts on traffic directed to known backdoor ports (e.g., 4444).
- *Response Mechanism:* Automatically logs all alerts to `intrusion_alerts.txt` with timestamps.
- *Interactive Dashboard:* A Streamlit app that reads the alert logs and displays active threats.

#How to Run
1. *Start the NIDS Engine:*
   ```bash
   python nids_engine.py