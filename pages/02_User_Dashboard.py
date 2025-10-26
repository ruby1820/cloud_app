import streamlit as st
from data.database import get_user_plans, update_hosting_plan, delete_hosting_plan

if "username" not in st.session_state:
    st.warning("⚠️ Please log in first.")
    st.stop()

username = st.session_state["username"]

st.title("📊 User Dashboard")
st.write(f"Welcome, **{username}**! Here you can manage your hosting plans.")

plans = get_user_plans(username)

if not plans:
    st.info("📭 No hosting plans found.")
else:
    for plan in plans:
        plan_id, plan_name, os_name, software, hardware, price = plan
        with st.expander(f"{plan_name} - ${price:.2f}/month"):
            st.write(f"**OS:** {os_name}")
            st.write(f"**Software:** {software}")
            st.write(f"**Hardware:** {hardware}")
            st.write(f"**Price:** ${price:.2f}")

            # Option to delete
            if st.button(f"Delete {plan_name}", key=f"del_{plan_id}"):
                delete_hosting_plan(plan_id)
                st.success(f"✅ {plan_name} deleted")
                st.experimental_rerun()
