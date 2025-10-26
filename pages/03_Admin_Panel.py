import streamlit as st
from data.database import get_all_users, get_all_plans, get_user_role, update_user_role, delete_user

st.set_page_config(page_title="Admin Panel", page_icon="🛠️")

# Check login
if "username" not in st.session_state:
    st.warning("⚠️ Please log in first.")
    st.stop()

# Check admin role
if get_user_role(st.session_state["username"]) != "admin":
    st.error("🚫 You do not have permission to access this page.")
    st.stop()

st.title("🛠️ Admin Panel")
st.success(f"Welcome, **{st.session_state['username']}** 👑")

# =========================
# Users Management
# =========================
st.subheader("👥 Users Management")
users = get_all_users()

if not users:
    st.info("No users found.")
else:
    for user in users:
        col1, col2, col3, col4 = st.columns([2,2,2,2])
        with col1: st.write(user[0])
        with col2: st.write(user[1])
        with col3:
            role_option = st.selectbox(
                f"Role for {user[0]}", ["user", "admin"],
                index=0 if user[2]=="user" else 1,
                key=f"role_{user[0]}"
            )
        with col4:
            if st.button(f"Update Role {user[0]}", key=f"update_{user[0]}"):
                update_user_role(user[0], role_option)
                st.success(f"✅ Updated role for {user[0]} to {role_option}")
            if st.button(f"Delete {user[0]}", key=f"delete_{user[0]}"):
                delete_user(user[0])
                st.success(f"❌ Deleted user {user[0]} and their plans")
                st.experimental_rerun()

# =========================
# Display All Hosting Plans
# =========================
st.subheader("📦 Hosting Plans")
plans = get_all_plans()

if not plans:
    st.info("No hosting plans found.")
else:
    for plan in plans:
        plan_id = plan[0]
        username = plan[1]
        plan_name = plan[2]
        os_name = plan[3]
        software = plan[4]
        hardware = plan[5]
        price = plan[6]

        st.markdown(f"""
        👤 User: **{username}**  
        💠 Plan: **{plan_name}**  
        💻 OS: {os_name}  
        🧩 Software: {software}  
        💾 Hardware: {hardware}  
        💰 Price: ${price:.2f} / month  
        ---
        """)
