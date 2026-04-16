import streamlit as st
import wikipedia

st.set_page_config(page_title="AI HEALTH COMPANION", page_icon="🏥")

st.title("AI HEALTH COMPANION")
st.write("Welcome to AI Health Companion")
st.write("Your Health Assistant")

menu = st.sidebar.selectbox("Menu", [
    "Home",
    "Symptom Checker",
    "Diet Plan",
    "Doctor Info"
])

# HOME
if menu == "Home":
    st.success("Emergency Help Fast")
    st.info("Talk to Doctor Anytime")

# SYMPTOM CHECKER (Wikipedia based)
elif menu == "Symptom Checker":
    st.header("Symptom Checker")

    symptoms = st.text_input("Enter disease or symptom")

    if st.button("Check"):
        try:
            result = wikipedia.summary(symptoms, sentences=3)
            st.write(result)
        except:
            st.error("No information found")

# DIET PLAN
elif menu == "Diet Plan":
    st.header("Diet Plan")

    disease = st.text_input("Enter disease")

    if st.button("Get Diet"):
        try:
            result = wikipedia.summary(disease + " diet", sentences=3)
            st.write(result)
        except:
            st.error("No diet info found")

# DOCTOR INFO
elif menu == "Doctor Info":
    st.header("Doctor Info")

    topic = st.text_input("Search medical topic")

    if st.button("Search"):
        try:
            result = wikipedia.summary(topic, sentences=3)
            st.write(result)
        except:
            st.error("No info found")