"""
report_generator.py
Manages collections of students, performs calculations (finding overall & subject toppers,
class statistics), and exports report cards to text and JSON files.
"""
import os
import json
from typing import Dict, List, Optional, Tuple
from student import Student
from exceptions import (
    DuplicateStudentError,
    StudentNotFoundError,
    NoStudentsError
)
class ReportGenerator:
    """
    Manager class for managing multiple students, computing toppers/analytics,
    and generating/saving reports to files.
    """
    def __init__(self):
        self._students: Dict[str, Student] = {}
    def add_student(self, student: Student) -> None:
        """Adds a student to the system. Raises DuplicateStudentError if ID exists."""
        if student.student_id in self._students:
            raise DuplicateStudentError(student.student_id)
        self._students[student.student_id] = student
    def get_student(self, student_id: str) -> Student:
        """Retrieves a student by ID. Raises StudentNotFoundError if missing."""
        sid = str(student_id).strip()
        if sid not in self._students:
            raise StudentNotFoundError(sid)
        return self._students[sid]
    def remove_student(self, student_id: str) -> None:
        """Removes a student by ID. Raises StudentNotFoundError if missing."""
        sid = str(student_id).strip()
        if sid not in self._students:
            raise StudentNotFoundError(sid)
        del self._students[sid]
    def list_students(self) -> List[Student]:
        """Returns list of all students sorted by student_id."""
        return sorted(self._students.values(), key=lambda s: s.student_id)
    @property
    def student_count(self) -> int:
        """Returns total count of registered students."""
        return len(self._students)
    def find_overall_topper(self) -> List[Student]:
        """
        Finds the overall topper(s) with the highest percentage score.
        Returns a list of Student objects (handles ties).
        Raises NoStudentsError if no students exist or no student has marks.
        """
        if not self._students:
            raise NoStudentsError("Cannot find topper: No student records exist.")
        students_with_marks = [s for s in self._students.values() if s.marks]
        if not students_with_marks:
            raise NoStudentsError("Cannot find topper: No students have marks entered yet.")
        max_pct = max(s.percentage for s in students_with_marks)
        toppers = [s for s in students_with_marks if s.percentage == max_pct]
        return toppers
    def find_subject_toppers(self) -> Dict[str, Tuple[float, List[Student]]]:
        """
        Finds the highest scorer(s) for each subject across all students.
        Returns a dict mapping:
            subject -> (highest_mark, list_of_students)
        Raises NoStudentsError if no students have marks.
        """
        if not self._students:
            raise NoStudentsError("Cannot find subject toppers: No student records exist.")
        subject_marks: Dict[str, Dict[float, List[Student]]] = {}
        for student in self._students.values():
            for subject, mark in student.marks.items():
                if subject not in subject_marks:
                    subject_marks[subject] = {}
                if mark not in subject_marks[subject]:
                    subject_marks[subject][mark] = []
                subject_marks[subject][mark].append(student)
        if not subject_marks:
            raise NoStudentsError("Cannot find subject toppers: No marks recorded yet.")
        toppers_by_subject = {}
        for subject, mark_map in subject_marks.items():
            highest_mark = max(mark_map.keys())
            toppers_by_subject[subject] = (highest_mark, mark_map[highest_mark])
        return toppers_by_subject
    def get_class_statistics(self) -> dict:
        """Computes average class percentage, pass rate, grade counts, and topper info."""
        if not self._students:
            raise NoStudentsError("No student records available for class statistics.")
        students_with_marks = [s for s in self._students.values() if s.marks]
        if not students_with_marks:
            return {
                "total_students": len(self._students),
                "evaluated_students": 0,
                "class_average_pct": 0.0,
                "pass_count": 0,
                "fail_count": 0,
                "pass_percentage": 0.0,
                "toppers": []
            }
        percentages = [s.percentage for s in students_with_marks]
        avg_pct = round(sum(percentages) / len(percentages), 2)
        pass_count = sum(1 for s in students_with_marks if s.status.startswith("PASS"))
        fail_count = len(students_with_marks) - pass_count
        pass_pct = round((pass_count / len(students_with_marks)) * 100, 2)
        overall_toppers = self.find_overall_topper()
        return {
            "total_students": len(self._students),
            "evaluated_students": len(students_with_marks),
            "class_average_pct": avg_pct,
            "pass_count": pass_count,
            "fail_count": fail_count,
            "pass_percentage": pass_pct,
            "toppers": overall_toppers
        }
    def generate_class_summary_report(self) -> str:
        """Generates a text report summarizing the whole class performance."""
        stats = self.get_class_statistics()
        line = "=" * 65
        sub_line = "-" * 65
        lines = [
            line,
            "                    CLASS SUMMARY & ANALYTICS REPORT             ",
            line,
            f" Total Registered Students  : {stats['total_students']}",
            f" Total Evaluated Students   : {stats['evaluated_students']}",
            f" Class Average Percentage   : {stats['class_average_pct']:.2f}%",
            f" Total Passed               : {stats['pass_count']}",
            f" Total Failed               : {stats['fail_count']}",
            f" Pass Percentage            : {stats['pass_percentage']:.2f}%",
            sub_line,
            " OVERALL CLASS TOPPER(S):",
        ]
        if stats['toppers']:
            for topper in stats['toppers']:
                lines.append(f"   * {topper.name} (ID: {topper.student_id}) - {topper.percentage:.2f}% (Grade {topper.grade})")
        else:
            lines.append("   None recorded.")
        lines.append(sub_line)
        lines.append(" SUBJECT-WISE TOPPERS:")
        try:
            subj_toppers = self.find_subject_toppers()
            for subject, (highest_mark, toppers) in sorted(subj_toppers.items()):
                names = ", ".join(f"{s.name} (ID: {s.student_id})" for s in toppers)
                lines.append(f"   - {subject:<20}: {highest_mark:.2f}/100 -> {names}")
        except NoStudentsError:
            lines.append("   No subject marks available.")
        lines.append(sub_line)
        lines.append(f" {'ID':<10} | {'STUDENT NAME':<22} | {'TOTAL':<10} | {'PCT (%)':<8} | {'GRADE':<5} | {'STATUS':<6}")
        lines.append(sub_line)
        for student in self.list_students():
            if student.marks:
                lines.append(
                    f" {student.student_id:<10} | {student.name:<22} | "
                    f"{student.total_marks:<10.2f} | {student.percentage:<8.2f} | "
                    f"{student.grade:<5} | {student.status:<6}"
                )
            else:
                lines.append(
                    f" {student.student_id:<10} | {student.name:<22} | "
                    f"{'N/A':<10} | {'N/A':<8} | {'N/A':<5} | {'UNGRADED':<6}"
                )
        lines.append(line)
        return "\n".join(lines)
    def save_student_report(self, student_id: str, output_dir: str = "reports") -> str:
        """
        Saves individual report card text file for student.
        Returns the absolute filepath of the created file.
        """
        student = self.get_student(student_id)
        os.makedirs(output_dir, exist_ok=True)
        filename = f"report_card_{student.student_id}.txt"
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(student.formatted_report_card())
        return os.path.abspath(filepath)
    def save_class_summary(self, filepath: str = "reports/class_summary_report.txt") -> str:
        """
        Saves overall class summary report text file.
        Returns the absolute filepath.
        """
        output_dir = os.path.dirname(filepath)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        report_content = self.generate_class_summary_report()
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report_content)
        return os.path.abspath(filepath)
    def export_to_json(self, filepath: str = "reports/students_database.json") -> str:
        """Exports all student records to JSON file."""
        output_dir = os.path.dirname(filepath)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        data = [s.to_dict() for s in self.list_students()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        return os.path.abspath(filepath)
    def import_from_json(self, filepath: str) -> int:
        """Imports student records from JSON file. Returns count imported."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        imported_count = 0
        for item in data:
            student = Student.from_dict(item)
            if student.student_id not in self._students:
                self.add_student(student)
                imported_count += 1
            else:
                self._students[student.student_id] = student
                imported_count += 1
        return imported_count
