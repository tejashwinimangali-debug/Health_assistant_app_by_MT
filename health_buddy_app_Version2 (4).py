import streamlit as st

st.set_page_config(page_title="Health Buddy", page_icon="💖")

# Title
st.markdown("## 💖 Health Buddy App")
st.markdown("Your simple all-in-one health companion!")

# Sidebar Navigation
menu = st.sidebar.radio(
    "📌 Choose a Section",
    ["🏠 Home", "🧮 BMI Checker", "💧 Water Reminder", "😴 Sleep Reminder", "✨ Tips"],
)

# -----------------------------
# HOME SECTION
# -----------------------------
if menu == "🏠 Home":
    st.markdown("### 👋 Welcome to Health Buddy!")
    st.write("Track your health, get reminders, and stay fit with easy tools.")
    st.write("Select any section from the left sidebar to continue.")

    st.markdown("### 🌟 Features")
    st.write("- BMI calculation")
    st.write("- Water tracking")
    st.write("- Sleep tracking")
    st.write("- Health tips")


# -----------------------------
# BMI SECTION
# -----------------------------
elif menu == "🧮 BMI Checker":
    st.markdown("### 🧮 BMI & Health Check")

    age = st.number_input("Enter your Age (years)", min_value=1, max_value=120)
    height = st.number_input("Enter Height (cm)", min_value=50, max_value=250)
    weight = st.number_input("Enter Weight (kg)", min_value=10.0, max_value=300.0)

    if st.button("Calculate BMI"):
        height_m = height / 100
        bmi =
