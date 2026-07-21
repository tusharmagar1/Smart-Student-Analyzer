# 📊 Smart Student Analyzer

A simple and interactive **Streamlit** web app that calculates a student's total marks, percentage, and grade based on scores in four subjects. It also includes a bonus tool to generate multiplication tables.

---

## ✨ Features

- 👨‍🎓 Enter student name and marks for **Math, Science, English, and Computer**
- 🧮 Automatically calculates:
  - Total marks
  - Percentage
  - Grade (A+, A, B, C, or Fail) with emojis
- 📚 Generate a multiplication table for any number (1–20)
- 🎨 Clean, centered UI with custom styling

---

## 🖥️ Demo Preview

```
📊 Smart Student Analyzer
---------------------------------
Enter Student Name: John Doe
Math: 95 | Science: 88 | English: 76 | Computer: 92

Result for John Doe
Total Marks: 351
Percentage: 87.75
Grade: A 🎉
```

---

## 🛠️ Tech Stack

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)

---

## 📦 Installation

1. **Clone the repository** (or download the script):
   ```bash
   git clone https://github.com/your-username/smart-student-analyzer.git
   cd smart-student-analyzer
   ```

2. **Install dependencies**:
   ```bash
   pip install streamlit
   ```

3. **Run the app**:
   ```bash
   streamlit run app.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in your browser.

---

## 📁 Project Structure

```
smart-student-analyzer/
│
├── app.py          # Main Streamlit application
└── README.md        # Project documentation
```

---

## 🧠 How It Works

| Function | Description |
|----------|-------------|
| `calculate_total(marks)` | Sums up marks using a `for` loop |
| `calculate_percentage(total, subjects)` | Divides total by number of subjects |
| `assign_grade(percentage)` | Uses `if-elif-else` to assign a grade |
| `multiplication_table(number)` | Generates a 1–10 multiplication table |

**Grading Scale:**

| Percentage | Grade |
|------------|-------|
| ≥ 90 | A+ 🌟 |
| ≥ 75 | A 🎉 |
| ≥ 60 | B 👍 |
| ≥ 40 | C 🙂 |
| < 40 | Fail ❌ |

---

## 🚀 Future Improvements

- Support for adding/removing subjects dynamically
- Export results as PDF or CSV
- Store and view past student records
- Add charts for visualizing performance

---

## ❤️ Credits

Made with ❤️ using **Python & Streamlit**
