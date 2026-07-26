"""
main.py
Main entry point for the Student Report Card Generator.
Can launch interactive CLI or run automated demonstration mode.
"""
import sys
import os
# Ensure UTF-8 output encoding for Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
from cli import ReportCardCLI
from report_generator import ReportGenerator
from student import Student
from exceptions import InvalidMarkError, DuplicateStudentError, StudentNotFoundError, NoStudentsError
def run_automated_demo():
    print("=" * 65)
    print("        RUNNING AUTOMATED DEMO & EXCEPTION HARNESS        ")
    print("=" * 65)
    gen = ReportGenerator()
    # 1. Demonstrating Custom Exception Handling for Invalid Marks
    print("\n1. TESTING INVALID MARKS & EXCEPTION HANDLING...")
    test_student = Student("100", "Test Student", "Class 10")
    
    invalid_test_cases = [
        ("Math", -10, "Negative mark"),
        ("Science", 105, "Mark exceeding 100"),
        ("English", "abc", "Non-numeric string"),
        ("History", None, "None value")
    ]
    for subject, invalid_val, scenario in invalid_test_cases:
        try:
            print(f"   Testing {scenario} ({invalid_val})...", end=" ")
            test_student.add_mark(subject, invalid_val)
            print("[FAIL] No exception raised!")
        except InvalidMarkError as e:
            print(f"[OK] EXCEPTION CAUGHT: {e}")
    # 2. Populate Students with Valid Marks
    print("\n2. POPULATING SAMPLE STUDENTS & MARKS...")
    students_data = [
        ("S101", "Diana Prince", {"Math": 99.0, "Science": 97.0, "English": 95.0, "History": 98.0, "CompSci": 100.0}),
        ("S102", "Bruce Wayne", {"Math": 92.0, "Science": 94.0, "English": 89.0, "History": 91.0, "CompSci": 95.0}),
        ("S103", "Clark Kent", {"Math": 85.0, "Science": 90.0, "English": 92.0, "History": 88.0, "CompSci": 84.0}),
        ("S104", "Barry Allen", {"Math": 70.0, "Science": 65.0, "English": 60.0, "History": 58.0, "CompSci": 72.0}),
        ("S105", "Arthur Curry", {"Math": 35.0, "Science": 42.0, "English": 48.0, "History": 50.0, "CompSci": 40.0})
    ]
    for sid, name, marks in students_data:
        s = Student(sid, name, "Class 10-A")
        s.set_marks(marks)
        gen.add_student(s)
        print(f"   Added {name} (ID: {sid}) | Percentage: {s.percentage:.2f}% | Grade: {s.grade}")
    # 3. Finding Overall Topper & Subject Toppers
    print("\n3. FINDING CLASS TOPPER & SUBJECT TOPPERS...")
    toppers = gen.find_overall_topper()
    for topper in toppers:
        print(f"   OVERALL TOPPER: {topper.name} (ID: {topper.student_id}) with {topper.percentage:.2f}% (Grade: {topper.grade})")
    subj_toppers = gen.find_subject_toppers()
    print("   Subject Toppers:")
    for subj, (top_mark, top_students) in subj_toppers.items():
        names = ", ".join(s.name for s in top_students)
        print(f"      * {subj:<10}: {top_mark:.2f}/100 by {names}")
    # 4. Saving Reports to Disk
    print("\n4. SAVING REPORT CARDS & CLASS SUMMARY TO FILES...")
    output_dir = "reports"
    
    # Save topper report card
    topper_file = gen.save_student_report("S101", output_dir=output_dir)
    print(f"   [SAVED] Topper report card: {topper_file}")
    # Save overall summary report
    summary_file = gen.save_class_summary(os.path.join(output_dir, "class_summary_report.txt"))
    print(f"   [SAVED] Class summary report: {summary_file}")
    # Save JSON database
    json_file = gen.export_to_json(os.path.join(output_dir, "students_database.json"))
    print(f"   [SAVED] JSON database: {json_file}")
    # 5. Print Preview of Topper Report Card
    print("\n5. PRINTING TOPPER REPORT CARD PREVIEW:")
    print(gen.get_student("S101").formatted_report_card())
    print("\nAUTOMATED DEMO COMPLETED SUCCESSFULLY!\n")
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--demo", "-d"):
        run_automated_demo()
    else:
        cli = ReportCardCLI()
        cli.run()

