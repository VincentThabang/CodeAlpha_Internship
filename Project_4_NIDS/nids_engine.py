from scapy.all import sniff, IP, ICMP, TCP
from collections import defaultdict
import time
import os

# --- CONFIGURATION ---
# Get the directory of the current script to save the file safely
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ALERT_LOG = os.path.join(SCRIPT_DIR, "intrusion_alerts.txt")
TIME_WINDOW = 10 
PING_THRESHOLD = 5 

# --- TRACKERS ---
icmp_tracker = defaultdict(list)

def log_alert(message):
    """Logs the alert to a file and prints to console."""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    alert_msg = f"[{timestamp}] ALERT: {message}"
    print(alert_msg)
    
    # Save to file
    with open(ALERT_LOG, "a") as f:
        f.write(alert_msg + "\n")

def detect_threats(packet):
    """Analyzes packets for malicious patterns."""
    if IP in packet:
        src_ip = packet[IP].src
        current_time = time.time()

        # RULE 1: Detect ICMP Flood
        if ICMP in packet:
            icmp_tracker[src_ip].append(current_time)
            
            # Filter out old timestamps
            icmp_tracker[src_ip] = [t for t in icmp_tracker[src_ip] if current_time - t <= TIME_WINDOW]
            
            if len(icmp_tracker[src_ip]) > PING_THRESHOLD:
                log_alert(f"Potential ICMP Flood (Ping Sweep) detected from {src_ip}!")
                # Reset tracker to prevent spamming the log for every single packet
                icmp_tracker[src_ip] = [] 

        # RULE 2: Detect Suspicious Ports
        if TCP in packet:
            dst_port = packet[TCP].dport
            if dst_port in [4444, 31337]:
                log_alert(f"Suspicious TCP traffic to port {dst_port} from {src_ip}")

def start_monitoring():
    print("🛡️ NIDS Engine Started... Monitoring for threats.")
    print(f"Logs will be saved to: {ALERT_LOG}")
    print("Press Ctrl+C to stop.")
    try:
        sniff(prn=detect_threats, store=False)
    except KeyboardInterrupt:
        print("\nStopping NIDS...")

if __name__ == "__main__":
    start_monitoring()