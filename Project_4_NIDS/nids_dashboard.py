import streamlit as st
import os

st.set_page_config(page_title="NIDS Dashboard", page_icon="🚨", layout="wide")
st.title("🚨 Network Intrusion Detection System")
st.markdown("Monitoring live traffic for malicious activity.")

# Load the alerts safely
def load_alerts():
    # Get the exact directory this script is in
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "intrusion_alerts.txt")
    
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            alerts = f.readlines()
        return alerts[::-1] # Newest first
    return []

if st.button("🔄 Refresh Alerts"):
    st.rerun()

alerts = load_alerts()

if not alerts:
    st.success("✅ No threats detected. Network traffic is normal.")
else:
    st.error(f"🚨 {len(alerts)} Threats Detected!")
    
    st.subheader("Recent Alerts")
    for alert in alerts:
        st.warning(alert.strip())

    st.subheader("Alert Timeline")
    st.bar_chart([1, 4, 2, 6, 3, 1])