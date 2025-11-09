import streamlit as st

# Streamlit app title
st.title("🧮 Simple Math Operations")

# Input numbers
a = st.number_input("Enter the first number (a):", value=0.0)
b = st.number_input("Enter the second number (b):", value=0.0)

# Select operation
operation = st.selectbox(
    "Choose an operation:",
    ("Addition", "Subtraction", "Multiplication", "Division")
)

# Perform operation
if st.button("Calculate"):
    if operation == "Addition":
        result = a + b
        st.success(f"The result of {a} + {b} = {result}")

    elif operation == "Subtraction":
        result = a - b
        st.success(f"The result of {a} - {b} = {result}")

    elif operation == "Multiplication":
        result = a * b
        st.success(f"The result of {a} × {b} = {result}")

    elif operation == "Division":
        if b != 0:
            result = a / b
            st.success(f"The result of {a} ÷ {b} = {result}")
        else:
            st.error("Division by zero is not allowed!")
