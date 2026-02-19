import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Smart Student Analyzer", page_icon="📊", layout="centered")

st.markdown("<h1 style='text-align: center; color: #4CAF50;'>📊 Smart Student Analyzer</h1>", unsafe_allow_html=True)
st.write("---")

# -----------------------------
# Functions
# -----------------------------

def calculate_total(marks):
    total = 0
    for mark in marks:   # Loop
        total += mark
    return total

def calculate_percentage(total, subjects):
    return total / subjects

def assign_grade(percentage):
    if percentage >= 90:
        return "A+ 🌟"
    elif percentage >= 75:
        return "A 🎉"
    elif percentage >= 60:
        return "B 👍"
    elif percentage >= 40:
        return "C 🙂"
    else:
        return "Fail ❌"

def multiplication_table(number):
    table = ""
    for i in range(1, 11):
        table += f"{number} x {i} = {number*i}\n"
    return table

# -----------------------------
# User Input Section
# -----------------------------

st.subheader("👨‍🎓 Student Information")

name = st.text_input("Enter Student Name")

col1, col2 = st.columns(2)

with col1:
    m1 = st.number_input("Math Marks", min_value=0, max_value=100)
    m2 = st.number_input("Science Marks", min_value=0, max_value=100)

with col2:
    m3 = st.number_input("English Marks", min_value=0, max_value=100)
    m4 = st.number_input("Computer Marks", min_value=0, max_value=100)

marks = [m1, m2, m3, m4]   # List (Data Type)

# -----------------------------
# Button Action
# -----------------------------

if st.button("🚀 Analyze Result"):
    
    total = calculate_total(marks)
    percentage = calculate_percentage(total, len(marks))
    grade = assign_grade(percentage)
    
    st.success(f"Result for {name}")
    
    st.write("### 📌 Results")
    st.write("Total Marks:", total)
    st.write("Percentage:", round(percentage, 2))
    st.write("Grade:", grade)

    # Operators used: +, /, >=
    # Control Flow used: if-elif-else
    # Loop used: for loop

st.write("---")

# -----------------------------
# Multiplication Table Section
# -----------------------------

st.subheader("📚 Generate Multiplication Table")

number = st.number_input("Enter a number", min_value=1, max_value=20)

if st.button("Generate Table"):
    table = multiplication_table(number)
    st.text(table)

st.write("---")
st.markdown("<center>Made with ❤️ using Python & Streamlit</center>", unsafe_allow_html=True)
