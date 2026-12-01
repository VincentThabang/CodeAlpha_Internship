from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
from collections import Counter
import csv

# Project settings
PACKET_COUNT = 150  # Changed from 50 to 150 so you have time to trigger the curl command!
CSV_FILE = "network_traffic.csv"

# Statistics
protocol_stats = Counter()
captured_packets = []

# Ports that deserve additional investigation
SENSITIVE_PORTS = {
    23: "Telnet",
    445: "SMB",
    3389: "Remote Desktop"
}

def analyze_packet(packet):
    if IP not in packet:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    source_ip = packet[IP].src
    destination_ip = packet[IP].dst

    source_port = ""
    destination_port = ""

    if TCP in packet:
        protocol = "TCP"
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport
    elif UDP in packet:
        protocol = "UDP"
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport
    elif ICMP in packet:
        protocol = "ICMP"
    else:
        protocol = "OTHER"

    # Update protocol statistics
    protocol_stats[protocol] += 1

    # --- TRAFFIC REVIEW RULES ---
    alert = "Normal - no rule triggered"
    
    # We use the variable destination_port we defined above
    if destination_port == 4444:
        alert = "⚠️ ALERT: Suspicious Port 4444"
    elif destination_port == 8080:
        alert = "⚠️ ALERT: Traffic to Port 8080"
    elif destination_port in SENSITIVE_PORTS:
        service = SENSITIVE_PORTS[destination_port]
        alert = f"Review traffic to {service} port"
    elif destination_ip == "1.1.1.1":
        alert = "⚠️ ALERT: Traffic to 1.1.1.1"
       # --- TRAFFIC REVIEW RULES ---
    alert = "Normal"
    
    if destination_port == 4444:
        alert = "⚠️ ALERT: Suspicious Port 4444"
    elif destination_port == 8080:
        alert = "⚠️ ALERT: Traffic to Port 8080"
    elif destination_port in SENSITIVE_PORTS:
        service = SENSITIVE_PORTS[destination_port]
        alert = f"Review traffic to {service} port"
        
    # NEW FOOLPROOF RULE: Check BOTH source and destination
    elif source_ip.startswith("172.20.10.") or destination_ip.startswith("172.20.10."):
        alert = "⚠️ ALERT: Local Network Traffic"

    # Store packet information
    packet_data = {
        "timestamp": timestamp,
        "source_ip": source_ip,
        "destination_ip": destination_ip,
        "protocol": protocol,
        "source_port": source_port,
        "destination_port": destination_port,
        "alert": alert
    }

    captured_packets.append(packet_data)

    # Display packet information
    print("\nTimestamp:", timestamp)
    print("Source IP:", source_ip)
    print("Destination IP:", destination_ip)
    print("Protocol:", protocol)
    print("Source Port:", source_port)
    print("Destination Port:", destination_port)
    print("Traffic Review:", alert)
    print("-" * 50)

def save_report():
    fieldnames = [
        "timestamp", "source_ip", "destination_ip", "protocol", 
        "source_port", "destination_port", "alert"
    ]

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(captured_packets)

    print("\nReport saved to:", CSV_FILE)

def main():
    print("=" * 50)
    print("       NETWORK TRAFFIC ANALYZER")
    print("=" * 50)
    print("Capturing", PACKET_COUNT, "IP packets...")
    print("Please wait for the capture to finish.")

    try:
        sniff(
            filter="ip",
            prn=analyze_packet,
            count=PACKET_COUNT,
            store=False
        )
    except PermissionError:
        print("Permission denied. Run Command Prompt as Administrator.")
        return
    except Exception as error:
        print("Capture error:", error)
        return

    save_report()

    print("\nNETWORK TRAFFIC SUMMARY")
    print("=" * 50)
    for protocol, total in protocol_stats.items():
        print(protocol, ":", total, "packets")
    print("Total packets:", len(captured_packets))
    print("=" * 50)
    print("Capture complete!")

if __name__ == "__main__":
    main()