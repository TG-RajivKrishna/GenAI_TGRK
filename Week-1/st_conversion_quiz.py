import streamlit as st
import random

st.title("📏 Unit Conversion Quiz App")

# --- Define quiz questions ---
questions = [
    {"question": "Convert 100 cm to m", "answer": 1.0, "unit": "m"},
    {"question": "Convert 5 m to cm", "answer": 500.0, "unit": "cm"},
    {"question": "Convert 2 kg to g", "answer": 2000.0, "unit": "g"},
    {"question": "Convert 5000 g to kg", "answer": 5.0, "unit": "kg"},
    {"question": "Convert 1 L to mL", "answer": 1000.0, "unit": "mL"},
    {"question": "Convert 2000 mL to L", "answer": 2.0, "unit": "L"},
    {"question": "Convert 10 km to m", "answer": 10000.0, "unit": "m"},
    {"question": "Convert 120 min to hours", "answer": 2.0, "unit": "hours"},
    {"question": "Convert 1 hour to seconds", "answer": 3600.0, "unit": "seconds"},
    {"question": "Convert 2500 mm to m", "answer": 2.5, "unit": "m"},
]

# --- Initialize session state ---
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = random.randint(0, len(questions) - 1)

current_question = questions[st.session_state.q_index]

st.subheader("Question:")
st.write(current_question["question"])

# --- User input ---
user_answer = st.number_input("Enter your answer:", step=0.1)
submit = st.button("Submit")

if submit:
    correct_answer = current_question["answer"]
    if abs(user_answer - correct_answer) < 0.01:
        st.success(f"✅ Correct! The answer is {correct_answer} {current_question['unit']}.")
        st.session_state.score += 1
    else:
        st.error(f"❌ Wrong! The correct answer is {correct_answer} {current_question['unit']}.")

    # Move to next question
    st.session_state.q_index = random.randint(0, len(questions) - 1)

st.write("---")
st.write(f"**Your Score:** {st.session_state.score}")

st.button("Next Question", on_click=lambda: st.session_state.update(q_index=random.randint(0, len(questions)-1)))
