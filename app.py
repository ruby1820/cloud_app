import streamlit as st
from data.database import init_db, register_user, login_user, get_user_role

# Initialize database
init_db()

st.set_page_config(page_title="Hosting Booking App", page_icon="🌐")

# -------------------------
# Logout button
# -------------------------
if "logged_in" in st.session_state and st.session_state["logged_in"]:
    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.experimental_rerun()

# -------------------------
# Login/Register Menu
# -------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""

if not st.session_state["logged_in"]:
    st.title("🌐 Hosting Booking App")
    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Login":
        st.header("🔐 Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user = login_user(username, password)
            if user:
                st.success(f"Welcome, {username} 👋")
                st.session_state["username"] = username
                st.session_state["logged_in"] = True

                # Role-based info
                role = get_user_role(username)
                if role == "admin":
                    st.info("Go to **Admin Panel** from the sidebar")
                else:
                    st.info("Go to **User Dashboard** from the sidebar")
            else:
                st.error("❌ Incorrect username or password")

    elif choice == "Register":
        st.header("🆕 Register New Account")
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            if username and email and password:
                success = register_user(username, email, password)
                if success:
                    st.success("Account created successfully 🎉")
                    st.info("(Email verification will be added in full version)")
                else:
                    st.warning("⚠️ Username already exists. Choose another one.")
            else:
                st.error("❌ Please fill in all required fields.")
