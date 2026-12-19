import random
import streamlit as st

st.set_page_config(page_title="Curiosity Hub")
st.title("🔭 Curiosity Hub")
st.subheader("AI • Science • Space • Future")
st.write("Stay curious. Explore the unknown.")

print("WELCOME TO CURIOSITY HUB")
print("=" * 35)
print("Explore AI, science, space and the future!")

discoveries = [
    {
        "category": "AI",
        "title": "How does AI learn?",
        "fact": "AI learns patterns from large amounts of data.",
        "explanation": "AI models use mathematical methods to identify patterns and generate predictions or responses."
    },
    {
        "category": "SCIENCE",
        "title": "Why is the sky blue?",
        "fact": "Air molecules scatter blue light more than red light.",
        "explanation": "This effect is called Rayleigh scattering. It makes the sky appear blue during the day."
    },
    {
        "category": "SPACE",
        "title": "Is there water on Mars?",
        "fact": "Mars has water ice beneath its surface and near its poles.",
        "explanation": "Scientists study this water to understand Mars's history and whether it could support future exploration."
    },
    {
        "category": "FUTURE",
        "title": "Can robots explore other planets?",
        "fact": "Robotic rovers already explore the surface of Mars.",
        "explanation": "Robots help scientists investigate places that are difficult or dangerous for humans to reach."
    }]
discovery = random.choice(discoveries)

print("\nTODAY'S DISCOVERY")
print("=" * 35)
print(discovery["category"])
print(discovery["title"])
print("\nDID YOU KNOW?")
print(discovery["fact"])
print("\nEXPLANATION")
print(discovery["explanation"])

