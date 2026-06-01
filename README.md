# 🧮 Production-Grade Calculator (CLI + Web GUI)

Successfully developed a smart math computation engine as part of my Python Development Internship at **Synent Technologies** (Task 1).

💡 **Project Overview:** This project features both a robust Command Line Interface (CLI) to strictly meet internship guidelines and a modern Web Graphical User Interface (GUI) to showcase advanced development skills.

---

## 🔹 Core Features Implemented

* **Continuous Loop Architecture:** Allows users to execute multiple mathematical equations seamlessly without restarting the application.
* **Defensive Input Sanitization:** Automatically intercepts and flags invalid data configurations like characters, empty spaces, or text strings.
* **Zero-Division Shield:** Implements clean logical error checking to block $x / 0$ runtime failure exceptions before they crash the application backend.
* **Dual Interface Mode:** Operates natively inside the terminal or displays as a fully responsive layout in your web browser.

---

## 🛠️ Technology Stack Used

* **Core Language:** Python 3
* **Web UI Framework:** Streamlit

---

## 🚀 How to Run the Project

1. Install the web application server dependency:
```bash
pip install streamlit
python -m streamlit run app_calculator.py
python calculator.py
