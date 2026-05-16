import streamlit as st
import socket
from scanner import run_scan
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Port Scanner",
    page_icon="🔍",
    layout="centered"
)

# Title
st.title("🔍 Port Scanner Tool")
st.markdown("---")

# Input section
target = st.text_input("🎯 Enter Target IP or Domain", 
                        placeholder="e.g. 127.0.0.1 or scanme.nmap.org")

col1, col2 = st.columns(2)
with col1:
    start_port = st.number_input("Start Port", 
                                  min_value=1, 
                                  max_value=65535, 
                                  value=1)
with col2:
    end_port = st.number_input("End Port", 
                                min_value=1, 
                                max_value=65535, 
                                value=1024)

# Scan button
if st.button("🚀 Start Scan"):

    if not target:
        st.error("❌ Please enter a target IP or domain!")

    elif start_port > end_port:
        st.error("❌ Start port must be less than end port!")

    else:
        try:
            # Resolve domain to IP
            ip = socket.gethostbyname(target)
            st.info(f"📡 Scanning {target} ({ip}) "
                   f"on ports {start_port} to {end_port}...")

            # Start timer
            start_time = datetime.now()

            # Progress bar
            with st.spinner("Scanning ports... please wait ⏳"):
                results = run_scan(ip, start_port, end_port)

            # End timer
            end_time = datetime.now()
            duration = (end_time - start_time).seconds

            st.markdown("---")

            # Show results
            if results:
                st.success(f"✅ Scan complete! Found "
                          f"{len(results)} open ports in {duration}s")

                # Results table
                st.subheader("📊 Open Ports Found:")

                # Header
                col1, col2, col3 = st.columns(3)
                col1.markdown("**PORT**")
                col2.markdown("**SERVICE**")
                col3.markdown("**STATUS**")
                st.markdown("---")

                # Results rows
                for r in results:
                    col1, col2, col3 = st.columns(3)
                    col1.write(r["port"])
                    col2.write(r["service"])
                    col3.write("🟢 Open")

            else:
                st.warning("⚠️ No open ports found in this range!")

            st.markdown("---")
            st.caption(f"⏱️ Scan completed in {duration} seconds")

        except socket.gaierror:
            st.error("❌ Invalid IP or domain! Please check and try again.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("⚠️ Only scan IPs and domains you own or have permission to scan!")