import streamlit as st
from auth import login_page, register_page, logout

# ✅ Use stable API instead of experimental
query_params = st.query_params
current_page = query_params.get("page", "login")

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

# Authentication handling
if not st.session_state.logged_in:
    if current_page == "register":
        register_page()
    else:
        login_page()
    st.stop()

# Logout button
st.sidebar.button("Logout", on_click=logout)

# Background image function
def set_background(image_url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{image_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Apply background
set_background("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRju77dqq6sQD-yJ5m4NRC4YWjYNT3bUk5vpZSuNvNFpwkzkEF7VkMbsIE&s")
import streamlit as st

st.set_page_config(page_title="Health Stress Monitoring System", layout="centered")

st.title("Stress Monitoring and Health Advisory System")

st.write("Enter sensor values to analyze stress level and get medical recommendations")

# ---------------- INPUT SECTION ----------------
bpm = st.number_input("BPM (Heart Rate)", min_value=0, max_value=250, value=80)
spo2 = st.number_input("SpO2 (%)", min_value=50, max_value=100, value=98)

temp = st.number_input("Temperature (°C)", value=29.0)
humidity = st.number_input("Humidity (%)", value=50.0)

x = st.number_input("X-axis acceleration", value=9.0)
y = st.number_input("Y-axis acceleration", value=4.0)
z = st.number_input("Z-axis acceleration", value=0.0)

# ---------------- STRESS LOGIC ----------------
def stress_level(bpm, spo2, x, y, z):

    motion = abs(x) + abs(y) + abs(z)

    if bpm == 0:
        return "NO DATA"

    if bpm <= 90 and spo2 >= 96 and motion < 12:
        return "LOW"

    elif bpm <= 110 and spo2 >= 94:
        return "MODERATE"

    elif bpm <= 140 and spo2 >= 90 or motion > 15:
        return "HIGH"

    else:
        return "CRITICAL"

# ---------------- MEDICAL RECOMMENDATION ----------------
def recommendation(level):
    if level == "LOW":
        return """
Condition: Normal physiological state

Exercise:
- Light walking 20–30 minutes daily
- Stretching or yoga for flexibility

Diet:
- Balanced diet with fruits and vegetables
- Adequate water intake (2–3 liters daily)

Food:
- Whole grains, vegetables, nuts
- Avoid excess caffeine

Health Tips:
- Maintain regular sleep cycle (7–8 hours)
- Continue normal physical activity
"""

    elif level == "MODERATE":
        return """
Condition: Mild stress detected

Exercise:
- Breathing exercises for 5–10 minutes
- Light yoga or meditation
- Avoid heavy exercise

Diet:
- Fresh fruits and balanced meals
- Reduce processed food intake

Food:
- Bananas, apples, leafy vegetables
- Coconut water or buttermilk

Health Tips:
- Take regular breaks
- Reduce mental workload
- Improve sleep quality
"""

    elif level == "HIGH":
        return """
Condition: High stress detected

Exercise:
- Deep breathing (pranayama)
- Slow walking only
- No intense physical activity

Diet:
- Light and easily digestible food
- Increase hydration

Food:
- Soups, oats, fruits
- Avoid caffeine, sugar, junk food

Health Tips:
- Rest immediately when symptoms occur
- Reduce workload and screen time
- Practice relaxation techniques daily
"""

    elif level == "CRITICAL":
        return """
Condition: Critical physiological stress

Medical Advice:
- Immediate rest required
- Avoid all physical activity

Exercise:
- Not recommended until stable

Diet:
- Only light fluids if needed
- Avoid heavy food intake

Food:
- ORS or electrolyte solutions if necessary

Health Tips:
- Continuous monitoring required
- Seek medical attention if condition persists
- Avoid all stress triggers
"""
    else:
        return "No data available"

# ---------------- PREDICTION BUTTON ----------------
if st.button("Analyze Stress Level"):

    level = stress_level(bpm, spo2, x, y, z)
    advice = recommendation(level)

    st.subheader("Result")

    st.write("Stress Level:", level)

    st.subheader("Medical Recommendation")
    st.text(advice)

    