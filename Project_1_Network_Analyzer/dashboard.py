import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(page_title="Network Traffic Analyzer", page_icon="🛡️", layout="wide")

st.title("🛡️ Network Traffic Dashboard")
st.markdown("Analyzing traffic from `network_traffic.csv`")

# Load the data
try:
    df = pd.read_csv("network_traffic.csv")
except FileNotFoundError:
    st.error("Error: `network_traffic.csv` not found. Please run your analyzer first.")
    st.stop()

# --- TOP METRICS ---
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Packets", len(df))
col2.metric("Unique Source IPs", df['source_ip'].nunique())
col3.metric("Unique Destination IPs", df['destination_ip'].nunique())
col4.metric("Alerts Triggered", len(df[df['alert'] != "Normal"]))

st.divider()

# --- CHARTS ---
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Protocol Breakdown")
    protocol_counts = df['protocol'].value_counts()
    st.bar_chart(protocol_counts)

with col_chart2:
    st.subheader("Top 5 Source IPs")
    top_ips = df['source_ip'].value_counts().head(5)
    st.bar_chart(top_ips)

st.divider()

# --- RAW DATA TABLE ---
st.subheader("📄 Raw Packet Data")
st.dataframe(df, width='stretch')