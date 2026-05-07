import streamlit as st

st.title("✨ Personality Quiz ✨")

st.write("Answer these questions and discover your type!")

score = 0

# Question 1
q1 = st.radio(
    "What do you enjoy most?",
    ["Reading", "Traveling", "Designing", "Gaming"]
)

if q1 == "Designing":
    score += 1

# Question 2
q2 = st.radio(
    "Choose a weekend activity:",
    ["Sleeping", "Creating content", "Watching movies", "Shopping"]
)

if q2 == "Creating content":
    score += 1

# Question 3
q3 = st.radio(
    "What describes you best?",
    ["Creative", "Calm", "Funny", "Adventurous"]
)

if q3 == "Creative":
    score += 1

# Result button
if st.button("Show My Personality"):

    if score >= 2:
        st.success("🎨 You are a Creative Soul!")
    else:
        st.success("🌸 You are a Calm Thinker!")