"""
cli.py
Interactive Command-Line Interface for the Student Report Card Generator.
Implements user menus, exception handling for invalid mark inputs, topper finding,
and file saving.
"""
import sys
import os
# Ensure UTF-8 output encoding for Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
from report_generator import ReportGenerator
from student import Student
from exceptions import (
    InvalidMarkError,
    DuplicateStudentError,
    StudentNotFoundError,
    NoStudentsError
)
DEFAULT_SUBJECTS = ["Mathematics", "Science", "English", "History", "Computer Science"]
class ReportCardCLI:
    """CLI application runner for Student Report Card Generator."""
    def __init__(self):
        self.generator = ReportGenerator()
    def print_banner(self):
        print("\n" + "=" * 65)
        print("      STUDENT REPORT CARD GENERATOR & ANALYTICS SYSTEM      ")
        print("=" * 65)
    def print_menu(self):
        print("\n--- MAIN MENU ---")
        print(" 1. Add New Student & Input Marks")
        print(" 2. Add / Update Marks for Existing Student")
        print(" 3. View Student Report Card")
        print(" 4. List All Registered Students")
        print(" 5. Find Class Topper & Subject Toppers")
        print(" 6. Save Individual Student Report Card to File")
        print(" 7. Save Overall Class Summary Report to File")
        print(" 8. Load Pre-populated Sample Data")
        print(" 0. Exit")
        print("-" * 65)
    def input_mark_with_retry(self, subject_name: str) -> float:
        """
        Prompts user for a mark for the given subject.
        Catches InvalidMarkError exception and re-prompts until a valid mark is entered.
        """
        while True:
            raw_input = input(f"   Enter marks for '{subject_name}' (0 - 100): ").strip()
            try:
                # Validates using Student static method which raises InvalidMarkError if invalid
                valid_mark = Student.validate_mark(subject_name, raw_input)
                return valid_mark
            except InvalidMarkError as err:
                print(f"   [!] EXCEPTION CAUGHT: {err}")
                print("      Please enter a valid numeric value between 0 and 100.\n")
    def handle_add_student(self):
        print("\n--- ADD NEW STUDENT ---")
        student_id = input(" Enter Roll Number / Student ID: ").strip()
        if not student_id:
            print(" [!] Error: Student ID cannot be empty.")
            return
        name = input(" Enter Student Name: ").strip()
        if not name:
            print(" [!] Error: Student Name cannot be empty.")
            return
        grade_level = input(" Enter Class/Grade (default: Class 10): ").strip() or "Class 10"
        try:
            student = Student(student_id=student_id, name=name, grade_level=grade_level)
            self.generator.add_student(student)
            print(f" [OK] Student '{name}' (ID: {student_id}) successfully registered!")
        except DuplicateStudentError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
            return
        # Option to input marks immediately
        enter_now = input("\n Do you want to enter marks now? (y/n): ").strip().lower()
        if enter_now == 'y':
            self.handle_input_marks_for_student(student)
    def handle_input_marks_for_student(self, student: Student):
        print(f"\n--- ENTER MARKS FOR {student.name.upper()} (ID: {student.student_id}) ---")
        print(" Enter marks for subjects. Exception handling will reject invalid inputs (e.g. <0, >100, non-numeric).")
        
        custom_subjs = input("\n Press ENTER to use standard subjects (Math, Science, English, History, CompSci)\n or enter custom subjects separated by comma: ").strip()
        
        if custom_subjs:
            subjects = [s.strip() for s in custom_subjs.split(",") if s.strip()]
        else:
            subjects = DEFAULT_SUBJECTS
        for subject in subjects:
            mark = self.input_mark_with_retry(subject)
            student.add_mark(subject, mark)
        print(f"\n [OK] Marks successfully recorded for {student.name}!")
        print(f" Total: {student.total_marks:.2f} | Percentage: {student.percentage:.2f}% | Grade: {student.grade}")
    def handle_add_marks_existing(self):
        print("\n--- UPDATE MARKS FOR EXISTING STUDENT ---")
        student_id = input(" Enter Student ID/Roll Number: ").strip()
        try:
            student = self.generator.get_student(student_id)
            self.handle_input_marks_for_student(student)
        except StudentNotFoundError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
    def handle_view_student_report(self):
        print("\n--- VIEW STUDENT REPORT CARD ---")
        student_id = input(" Enter Student ID/Roll Number: ").strip()
        try:
            student = self.generator.get_student(student_id)
            print("\n" + student.formatted_report_card())
        except StudentNotFoundError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
    def handle_list_students(self):
        print("\n--- REGISTERED STUDENTS ---")
        students = self.generator.list_students()
        if not students:
            print(" No students registered yet.")
            return
        print(f" {'ID':<10} | {'STUDENT NAME':<25} | {'CLASS':<12} | {'MARKS COUNT':<12} | {'PCT (%)':<8}")
        print("-" * 75)
        for s in students:
            pct_str = f"{s.percentage:.2f}%" if s.marks else "N/A"
            print(f" {s.student_id:<10} | {s.name:<25} | {s.grade_level:<12} | {len(s.marks):<12} | {pct_str:<8}")
    def handle_find_toppers(self):
        print("\n--- CLASS & SUBJECT TOPPERS ---")
        try:
            overall_toppers = self.generator.find_overall_topper()
            print("\n OVERALL CLASS TOPPER(S):")
            for topper in overall_toppers:
                print(f"    * Name       : {topper.name}")
                print(f"      Roll/ID    : {topper.student_id}")
                print(f"      Percentage : {topper.percentage:.2f}%")
                print(f"      Total Marks: {topper.total_marks:.2f} / {topper.max_possible_marks:.2f}")
                print(f"      Grade      : {topper.grade}\n")
            subject_toppers = self.generator.find_subject_toppers()
            print(" SUBJECT-WISE TOPPERS:")
            for subject, (highest_mark, toppers) in sorted(subject_toppers.items()):
                top_names = ", ".join(f"{s.name} (ID: {s.student_id})" for s in toppers)
                print(f"    * {subject:<20}: Highest Mark = {highest_mark:.2f} -> {top_names}")
        except NoStudentsError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
    def handle_save_student_report(self):
        print("\n--- SAVE INDIVIDUAL STUDENT REPORT ---")
        student_id = input(" Enter Student ID/Roll Number: ").strip()
        try:
            filepath = self.generator.save_student_report(student_id)
            print(f" [OK] Report card saved successfully!")
            print(f"      File path: {filepath}")
        except StudentNotFoundError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
        except Exception as e:
            print(f" [!] Error saving report file: {e}")
    def handle_save_class_summary(self):
        print("\n--- SAVE OVERALL CLASS SUMMARY REPORT ---")
        try:
            filepath = self.generator.save_class_summary()
            print(f" [OK] Class summary report saved successfully!")
            print(f"      File path: {filepath}")
        except NoStudentsError as err:
            print(f" [!] EXCEPTION CAUGHT: {err}")
        except Exception as e:
            print(f" [!] Error saving class report: {e}")
    def load_sample_data(self):
        print("\n--- LOADING PRE-POPULATED SAMPLE DATA ---")
        sample_students = [
            ("101", "Alice Smith", {"Mathematics": 95.0, "Science": 92.5, "English": 88.0, "History": 91.0, "Computer Science": 98.0}),
            ("102", "Bob Johnson", {"Mathematics": 78.5, "Science": 82.0, "English": 70.0, "History": 65.0, "Computer Science": 84.0}),
            ("103", "Charlie Brown", {"Mathematics": 42.0, "Science": 48.0, "English": 55.0, "History": 38.0, "Computer Science": 50.0}),
            ("104", "Diana Prince", {"Mathematics": 99.0, "Science": 97.0, "English": 94.0, "History": 96.0, "Computer Science": 100.0}),
            ("105", "Evan Davis", {"Mathematics": 88.0, "Science": 90.0, "English": 85.0, "History": 82.0, "Computer Science": 89.0}),
        ]
        added_count = 0
        for sid, name, marks in sample_students:
            try:
                student = Student(student_id=sid, name=name, grade_level="Class 10-A")
                student.set_marks(marks)
                self.generator.add_student(student)
                added_count += 1
            except DuplicateStudentError:
                pass
        print(f" [OK] Successfully loaded {added_count} sample student records into system!")
    def run(self):
        self.print_banner()
        while True:
            self.print_menu()
            choice = input(" Select an option (0-8): ").strip()
            if choice == "1":
                self.handle_add_student()
            elif choice == "2":
                self.handle_add_marks_existing()
            elif choice == "3":
                self.handle_view_student_report()
            elif choice == "4":
                self.handle_list_students()
            elif choice == "5":
                self.handle_find_toppers()
            elif choice == "6":
                self.handle_save_student_report()
            elif choice == "7":
                self.handle_save_class_summary()
            elif choice == "8":
                self.load_sample_data()
            elif choice == "0":
                print("\n Thank you for using Student Report Card Generator. Goodbye!\n")
                break
            else:
                print(" [!] Invalid option. Please enter a number from 0 to 8.")
if __name__ == "__main__":
    cli = ReportCardCLI()
    cli.run()
