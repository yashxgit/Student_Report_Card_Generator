"""
test_report_card.py
Unit tests for Student Report Card Generator.
"""
import os
import shutil
import unittest
from student import Student
from report_generator import ReportGenerator
from exceptions import (
    InvalidMarkError,
    DuplicateStudentError,
    StudentNotFoundError,
    NoStudentsError
)
class TestStudentReportCard(unittest.TestCase):
    def setUp(self):
        self.generator = ReportGenerator()
        self.test_dir = "test_reports"
    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    def test_invalid_mark_negative(self):
        """Test that negative marks raise InvalidMarkError."""
        student = Student("1", "John Doe")
        with self.assertRaises(InvalidMarkError) as ctx:
            student.add_mark("Math", -15)
        self.assertEqual(ctx.exception.subject, "Math")
    def test_invalid_mark_over_hundred(self):
        """Test that marks > 100 raise InvalidMarkError."""
        student = Student("1", "John Doe")
        with self.assertRaises(InvalidMarkError) as ctx:
            student.add_mark("Science", 105.5)
        self.assertEqual(ctx.exception.subject, "Science")
    def test_invalid_mark_non_numeric(self):
        """Test that non-numeric string marks raise InvalidMarkError."""
        student = Student("1", "John Doe")
        with self.assertRaises(InvalidMarkError) as ctx:
            student.add_mark("English", "ninety")
        self.assertEqual(ctx.exception.subject, "English")
    def test_valid_mark_edge_cases(self):
        """Test valid boundary marks (0 and 100)."""
        student = Student("1", "John Doe")
        student.add_mark("Math", 0)
        student.add_mark("Science", 100)
        self.assertEqual(student.marks["Math"], 0.0)
        self.assertEqual(student.marks["Science"], 100.0)
    def test_calculations_total_percentage_grade(self):
        """Test calculation of total marks, percentage, and grade thresholds."""
        student = Student("101", "Alice")
        # Total: 90 + 80 + 70 = 240 / 300 = 80%
        student.set_marks({"Math": 90, "Science": 80, "English": 70})
        self.assertEqual(student.total_marks, 240.0)
        self.assertEqual(student.max_possible_marks, 300.0)
        self.assertEqual(student.percentage, 80.0)
        self.assertEqual(student.grade, "A")
        self.assertEqual(student.status, "PASS")
    def test_grade_boundaries(self):
        """Test grade boundary thresholds."""
        s = Student("1", "Test")
        
        # A+ (>=90)
        s.set_marks({"M": 95})
        self.assertEqual(s.grade, "A+")
        
        # A (>=80)
        s.set_marks({"M": 85})
        self.assertEqual(s.grade, "A")
        # B (>=70)
        s.set_marks({"M": 75})
        self.assertEqual(s.grade, "B")
        # C (>=60)
        s.set_marks({"M": 65})
        self.assertEqual(s.grade, "C")
        # D (>=50)
        s.set_marks({"M": 55})
        self.assertEqual(s.grade, "D")
        # F (<50)
        s.set_marks({"M": 45})
        self.assertEqual(s.grade, "F")
        self.assertEqual(s.status, "FAIL")
    def test_duplicate_student_exception(self):
        """Test that registering duplicate student ID raises DuplicateStudentError."""
        s1 = Student("101", "Alice")
        s2 = Student("101", "Bob")
        self.generator.add_student(s1)
        with self.assertRaises(DuplicateStudentError):
            self.generator.add_student(s2)
    def test_student_not_found_exception(self):
        """Test querying non-existent student raises StudentNotFoundError."""
        with self.assertRaises(StudentNotFoundError):
            self.generator.get_student("999")
    def test_no_students_exception(self):
        """Test topper search on empty generator raises NoStudentsError."""
        with self.assertRaises(NoStudentsError):
            self.generator.find_overall_topper()
    def test_find_overall_and_subject_toppers(self):
        """Test finding overall topper and subject toppers correctly."""
        s1 = Student("101", "Alice")
        s1.set_marks({"Math": 90, "Science": 80}) # 85%
        s2 = Student("102", "Bob")
        s2.set_marks({"Math": 95, "Science": 90}) # 92.5% (Topper)
        self.generator.add_student(s1)
        self.generator.add_student(s2)
        toppers = self.generator.find_overall_topper()
        self.assertEqual(len(toppers), 1)
        self.assertEqual(toppers[0].student_id, "102")
        subj_toppers = self.generator.find_subject_toppers()
        self.assertEqual(subj_toppers["Math"][0], 95.0)
        self.assertEqual(subj_toppers["Math"][1][0].student_id, "102")
    def test_save_report_card_to_file(self):
        """Test saving report card to file."""
        s1 = Student("101", "Alice")
        s1.set_marks({"Math": 90, "Science": 85})
        self.generator.add_student(s1)
        file_path = self.generator.save_student_report("101", output_dir=self.test_dir)
        self.assertTrue(os.path.exists(file_path))
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Alice", content)
        self.assertIn("STUDENT REPORT CARD", content)
        self.assertIn("Total Marks Scored : 175.00 / 200.00", content)
        self.assertIn("Overall Percentage : 87.50%", content)
    def test_save_class_summary_report(self):
        """Test saving class summary report file."""
        s1 = Student("101", "Alice")
        s1.set_marks({"Math": 90})
        self.generator.add_student(s1)
        summary_file = os.path.join(self.test_dir, "summary.txt")
        saved_path = self.generator.save_class_summary(summary_file)
        self.assertTrue(os.path.exists(saved_path))
        with open(saved_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("CLASS SUMMARY & ANALYTICS REPORT", content)
        self.assertIn("Alice", content)
    def test_json_export_and_import(self):
        """Test JSON persistence round-trip."""
        s1 = Student("101", "Alice")
        s1.set_marks({"Math": 92.5})
        self.generator.add_student(s1)
        json_file = os.path.join(self.test_dir, "db.json")
        self.generator.export_to_json(json_file)
        self.assertTrue(os.path.exists(json_file))
        # Re-import into fresh generator
        new_gen = ReportGenerator()
        imported_count = new_gen.import_from_json(json_file)
        self.assertEqual(imported_count, 1)
        imported_student = new_gen.get_student("101")
        self.assertEqual(imported_student.name, "Alice")
        self.assertEqual(imported_student.marks["Math"], 92.5)
if __name__ == "__main__":
    unittest.main()
