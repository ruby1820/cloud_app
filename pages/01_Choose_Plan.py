import streamlit as st
from data.database import add_hosting_plan, update_hosting_plan

if "username" not in st.session_state:
    st.warning("⚠️ Please log in first.")
    st.stop()

username = st.session_state["username"]

st.title("🧩 Choose Your Hosting Plan")

# -------------------------
# Operating System
os_options = ["Linux (Ubuntu)", "Windows Server", "macOS Server"]
selected_os = st.selectbox("Operating System:", os_options)

# Software
st.markdown("### Select Software:")
col1, col2 = st.columns(2)
with col1:
    apache = st.checkbox("Apache")
    nginx = st.checkbox("Nginx")
    mysql = st.checkbox("MySQL")
with col2:
    php = st.checkbox("PHP")
    nodejs = st.checkbox("Node.js")
    python = st.checkbox("Python")

selected_software = [s for s, v in {
    "Apache": apache,
    "Nginx": nginx,
    "MySQL": mysql,
    "PHP": php,
    "Node.js": nodejs,
    "Python": python
}.items() if v]

# Hardware
st.markdown("### Select Hardware:")
cpu = st.slider("CPU Cores:", 1, 16, 4)
ram = st.selectbox("RAM:", ["2 GB", "4 GB", "8 GB", "16 GB", "32 GB"])
storage = st.selectbox("Storage (SSD):", ["50 GB", "100 GB", "250 GB", "500 GB", "1 TB"])
hardware_str = f"{cpu} CPU / {ram} / {storage}"

# Price Calculation
base_price = 5
cpu_price = cpu * 2
ram_price = int(ram.split()[0]) * 0.5
storage_price = int(storage.split()[0]) * 0.2
os_price = 5 if "Windows" in selected_os else 0
software_price = len(selected_software) * 1.5
total_price = base_price + cpu_price + ram_price + storage_price + os_price + software_price

st.markdown(f"### 💵 Total Price: **${total_price:.2f} / month**")

if st.button("Confirm and Save Plan"):
    plan_name = f"{selected_os} Plan"
    add_hosting_plan(username, plan_name, selected_os, selected_software, hardware_str, total_price)
    st.success("✅ Plan successfully saved!")
    st.info("Go back to **User Dashboard** to see your plans.")
