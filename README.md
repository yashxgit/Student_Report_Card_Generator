 🎓 Student Report Card Generator & Analytics System
A robust, feature-rich Python & Web application for managing student academic records, validating subject marks via custom exception handling, calculating percentages and letter grades, identifying class & subject toppers, and exporting report cards to formatted text files and JSON databases.
---
## 🌟 Key Features
- **📝 Student Details & Mark Management**: Register students with Roll Number / ID, Name, Class/Section, and subject marks.
- **🛡️ Custom Exception Handling**: Enforces mark ranges (`0.0` to `100.0`) and numeric inputs. Throws custom exceptions (`InvalidMarkError`, `DuplicateStudentError`, `StudentNotFoundError`, `NoStudentsError`) on invalid inputs.
- **🧮 Automatic Calculations**:
  - Total Marks Scored & Maximum Possible Marks
  - Overall Percentage (`%`)
  - Letter Grade Assignment (`A+`, `A`, `B`, `C`, `D`, `F`) based on percentage thresholds
  - Result Status (`PASS` / `FAIL` / `Subject Backlog`)
- **🏆 Class Analytics & Topper Identification**:
  - **Overall Class Topper(s)**: Automatically computes highest overall percentage scorer.
  - **Subject-wise Toppers**: Pinpoints the top scorer for each subject.
  - **Class Performance Breakdown**: Class average percentage, pass rate, and pass/fail counters.
- **📄 Report Generation & Export**:
  - ASCII formatted text report cards (`report_card_<id>.txt`).
  - Overall Class Summary Analytics report (`class_summary_report.txt`).
  - Structured JSON Database export (`students_database.json`).
- **💻 Dual Interfaces**:
  - **Interactive Terminal CLI**: Menu-driven command-line interface with input validation and exception catching.
  - **Modern Web Dashboard**: Single-page web application featuring glassmorphism UI, interactive modal report cards, real-time stats, print support, and dark mode.
- **🧪 Unit Tested**: Includes a 13-case automated unit test suite.
---
## 📁 Project Structure
```text
student_report_card_generator/
├── exceptions.py          # Custom exception hierarchy
├── student.py             # Student data model & calculation logic
├── report_generator.py    # Class manager, topper finder & file exports
├── cli.py                 # Interactive command-line menu
├── main.py                # Main entry point (CLI & --demo mode)
├── test_report_card.py    # Automated unit test suite
├── .gitignore             # Git ignore configuration
├── README.md              # Project documentation
├── reports/               # Output directory for generated report files
└── web/                   # Browser Web Application UI
    ├── index.html         # Web app dashboard markup
    ├── style.css          # Glassmorphism design system & print styles
    └── app.js             # Client-side analytics & report generator script
```
---
## 🚀 Quick Start & Installation
### Prerequisites
- **Python 3.8+** (Installed & added to PATH)
- **Git**
### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/student-report-card-generator.git
   cd student-report-card-generator
   ```
---
## 🖥️ Usage
### 1. Interactive Command-Line Interface (CLI)
Run the menu-driven terminal interface:
```bash
py main.py
```
**Menu Options:**
1. Add New Student & Input Marks
2. Update Marks for Existing Student
3. View Student Report Card
4. List All Registered Students
5. Find Class Topper & Subject Toppers
6. Save Individual Student Report Card to File
7. Save Overall Class Summary Report to File
8. Load Pre-populated Sample Data
### 2. Automated Demonstration Mode
To run the automated harness that tests invalid mark exception catching, populates sample students, finds toppers, and exports files:
```bash
py main.py --demo
```
### 3. Launching the Web Dashboard
Serve the `web/` directory using Python's built-in HTTP server:
```bash
py -m http.server 8080 --directory web
```
Then open **[http://localhost:8080](http://localhost:8080)** in your browser.
---
## 🧪 Running Unit Tests
Run the automated test suite to verify calculation accuracy and exception handling:
```bash
py -m unittest test_report_card.py
```
**Test Coverage Highlights:**
- Invalid negative marks (`< 0`) raise `InvalidMarkError`
- Invalid marks exceeding maximum bounds (`> 100`) raise `InvalidMarkError`
- Non-numeric input strings raise `InvalidMarkError`
- Duplicate student registration raises `DuplicateStudentError`
- Querying missing student ID raises `StudentNotFoundError`
- Calculations for Total, Percentage, Grade, Pass/Fail, and Toppers
---
## 🛡️ Exception Handling Specification
|
 Exception Class 
|
 Parent Exception 
|
 Trigger Condition 
|
|
:---
|
:---
|
:---
|
|
`InvalidMarkError`
|
`ReportCardException`
|
 Marks entered are 
`< 0`
, 
`> 100`
, or non-numeric 
|
|
`DuplicateStudentError`
|
`ReportCardException`
|
 Adding a student with an ID that already exists 
|
|
`StudentNotFoundError`
|
`ReportCardException`
|
 Fetching or editing a student ID not in database 
|
|
`NoStudentsError`
|
`ReportCardException`
|
 Computing toppers/statistics when dataset is empty 
|
---
## 📊 Sample Output
### Printable Report Card
```text
============================================================
                   STUDENT REPORT CARD                   
============================================================
 Roll / ID  : S101
 Student Name: Diana Prince
 Grade/Class : Class 10-A
------------------------------------------------------------
 SUBJECT                   | MARKS (100)  | GRADE   
------------------------------------------------------------
 Computer Science          | 100.00       | A+      
 English                   | 95.00        | A+      
 History                   | 98.00        | A+      
 Mathematics               | 99.00        | A+      
 Science                   | 97.00        | A+      
------------------------------------------------------------
 Total Marks Scored : 489.00 / 500.00
 Overall Percentage : 97.80%
 Final Letter Grade : A+
 Result Status      : PASS
============================================================
```
---
## 📜 License
This project is open-source and available under the [MIT License](LICENSE).
