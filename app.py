import streamlit as st
import pandas as pd 
import google.generativeai as genai
import os

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

st.sidebar.title("🏥 MediAlert AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Health Analysis",
        "About"
    ]
)

st.title("🏥 MediAlert AI")
st.subheader("Smart Health Monitoring & Risk Prediction System")

st.write("""
This AI system analyzes health parameters such as
Heart Rate, SpO₂ and Temperature and predicts
health risks with recommendations.
""")

st.info("""
🌍 SDG 3: Good Health and Well-Being

This project supports early health risk detection
and promotes better healthcare awareness.
""")

col1, col2, col3 = st.columns(3)

with col1:
    heart_rate = st.number_input(
        "❤️ Heart Rate (BPM)",
        min_value=0
    )

with col2:
    spo2 = st.number_input(
        "🫁 SpO₂ (%)",
        min_value=0
    )

with col3:
    temperature = st.number_input(
        "🌡 Temperature (°F)",
        min_value=0.0
    )

if st.button("🔍 Analyze Health"):

    score = 100

    if heart_rate > 100:
        score -= 15

    if temperature > 100:
        score -= 15

    if spo2 < 90:
        score -= 40

    if spo2 < 90:
        risk = "HIGH RISK"
        advice = "Seek medical attention immediately."
        st.error("""
🚨 EMERGENCY ALERT

Low Oxygen Level Detected

Seek Medical Attention Immediately
""")

    elif heart_rate > 100 or temperature > 100:
        risk = "MEDIUM RISK"
        advice = "Take rest and monitor your health."

    else:
        risk = "LOW RISK"
        advice = "Your health readings appear normal."

    st.metric("🏆 Health Score", f"{score}/100")

    st.subheader("Result")
    if risk == "LOW RISK":
        st.success("🟢 LOW RISK")
    
    elif risk == "MEDIUM RISK":
        st.warning("🟠 MEDIUM RISK")

    else:
        st.error("🔴 HIGH RISK")
        st.info(advice)
        st.subheader("🤖 AI Health Insights")
        prompt = f"""
You are MediAlert AI, a virtual healthcare assistant.

The following health parameters are provided:

Heart Rate: {heart_rate} BPM
SpO₂: {spo2} %
Temperature: {temperature} °F

Risk Level: {risk}

Provide the response in the following format:

🩺 Health Summary
Explain whether the readings are normal or abnormal in simple language.

⚠ Possible Health Concerns
Mention general concerns based on the readings.
Do NOT diagnose any disease.

💡 Recommendations
Give 4-5 simple health recommendations.

🚨 Emergency Advice
If the risk level is HIGH RISK, advise the user to seek immediate medical attention.

Keep the response under 180 words.
Use simple language that anyone can understand.
Do not mention that you are an AI model.
"""
        response = model.generate_content(prompt)
        st.write(response.text)

        st.markdown("---")

st.subheader("💡 Health Tips")

st.write("✔ Drink 2-3 liters of water daily")
st.write("✔ Exercise regularly")
st.write("✔ Sleep 7-8 hours")
st.write("✔ Monitor health parameters")

st.subheader("📈 Sample Health Trends")

data = {
    "Day":[1,2,3,4,5],
    "Heart Rate":[80,85,82,88,84]
}

df = pd.DataFrame(data)

st.line_chart(
    df.set_index("Day")
)