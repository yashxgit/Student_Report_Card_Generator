"""
student.py
Student class module representing a student, their marks, grade calculations,
and formatted text report generation.
"""
from typing import Dict, Union
from exceptions import InvalidMarkError
class Student:
    """
    Represents a student with details and subject marks.
    Enforces strict validation of marks using custom exceptions.
    """
    
    def __init__(self, student_id: str, name: str, grade_level: str = "Class 10"):
        self.student_id = str(student_id).strip()
        self.name = name.strip()
        self.grade_level = grade_level.strip()
        self._marks: Dict[str, float] = {}
    @staticmethod
    def validate_mark(subject: str, value: Union[int, float, str]) -> float:
        """
        Validates a subject mark.
        Raises InvalidMarkError if value is non-numeric, negative, or > 100.
        """
        try:
            val_float = float(value)
        except (ValueError, TypeError):
            raise InvalidMarkError(subject, value, reason="Mark must be a valid numeric value.")
        
        if val_float < 0.0 or val_float > 100.0:
            raise InvalidMarkError(subject, val_float, reason="Mark must be between 0 and 100 inclusive.")
            
        return round(val_float, 2)
    def add_mark(self, subject: str, mark: Union[int, float, str]) -> None:
        """Adds or updates a subject mark after validation."""
        subj_clean = subject.strip().title()
        if not subj_clean:
            raise InvalidMarkError("Subject", subject, reason="Subject name cannot be empty.")
        validated_mark = self.validate_mark(subj_clean, mark)
        self._marks[subj_clean] = validated_mark
    def set_marks(self, marks_dict: Dict[str, Union[int, float, str]]) -> None:
        """Sets multiple subject marks at once."""
        validated = {}
        for subj, val in marks_dict.items():
            subj_clean = subj.strip().title()
            validated[subj_clean] = self.validate_mark(subj_clean, val)
        self._marks = validated
    @property
    def marks(self) -> Dict[str, float]:
        """Returns a copy of subject marks."""
        return dict(self._marks)
    @property
    def total_marks(self) -> float:
        """Calculates total marks scored across all subjects."""
        return round(sum(self._marks.values()), 2)
    @property
    def max_possible_marks(self) -> float:
        """Calculates total maximum possible marks (100 per subject)."""
        return float(len(self._marks) * 100)
    @property
    def percentage(self) -> float:
        """Calculates total percentage achieved."""
        if not self._marks:
            return 0.0
        return round((self.total_marks / self.max_possible_marks) * 100, 2)
    @property
    def grade(self) -> str:
        """
        Determines overall letter grade based on percentage:
        90 - 100 : A+
        80 - 89.9: A
        70 - 79.9: B
        60 - 69.9: C
        50 - 59.9: D
        < 50     : F
        """
        pct = self.percentage
        if not self._marks:
            return "N/A"
        if pct >= 90.0:
            return "A+"
        elif pct >= 80.0:
            return "A"
        elif pct >= 70.0:
            return "B"
        elif pct >= 60.0:
            return "C"
        elif pct >= 50.0:
            return "D"
        else:
            return "F"
    @property
    def status(self) -> str:
        """Pass if percentage >= 50 and no individual subject < 40, else Fail."""
        if not self._marks:
            return "N/A"
        if self.percentage < 50.0:
            return "FAIL"
        if any(m < 40.0 for m in self._marks.values()):
            return "FAIL (Subject Backlog)"
        return "PASS"
    def get_subject_grade(self, mark: float) -> str:
        """Determines grade for an individual subject mark out of 100."""
        if mark >= 90:
            return "A+"
        elif mark >= 80:
            return "A"
        elif mark >= 70:
            return "B"
        elif mark >= 60:
            return "C"
        elif mark >= 50:
            return "D"
        else:
            return "F"
    def generate_report_card(self) -> str:
        """Generates a nicely formatted text report card."""
        return self.formatted_report_card()
    def formatted_report_card(self) -> str:
        """Returns a printable ASCII text report card string."""
        line = "=" * 60
        sub_line = "-" * 60
        
        output = [
            line,
            "                   STUDENT REPORT CARD                   ",
            line,
            f" Roll / ID  : {self.student_id}",
            f" Student Name: {self.name}",
            f" Grade/Class : {self.grade_level}",
            sub_line,
            f" {'SUBJECT':<25} | {'MARKS (100)':<12} | {'GRADE':<8}",
            sub_line
        ]
        
        if not self._marks:
            output.append(" No marks entered yet.")
        else:
            for subject, mark in sorted(self._marks.items()):
                sub_grade = self.get_subject_grade(mark)
                output.append(f" {subject:<25} | {mark:<12.2f} | {sub_grade:<8}")
                
        output.extend([
            sub_line,
            f" Total Marks Scored : {self.total_marks:.2f} / {self.max_possible_marks:.2f}",
            f" Overall Percentage : {self.percentage:.2f}%",
            f" Final Letter Grade : {self.grade}",
            f" Result Status      : {self.status}",
            line
        ])
        
        return "\n".join(output)
    def to_dict(self) -> dict:
        """Serializes student object to dictionary for JSON storage."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade_level": self.grade_level,
            "marks": self._marks,
            "total_marks": self.total_marks,
            "percentage": self.percentage,
            "grade": self.grade,
            "status": self.status
        }
    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        """Deserializes student object from dictionary."""
        student = cls(
            student_id=data["student_id"],
            name=data["name"],
            grade_level=data.get("grade_level", "Class 10")
        )
        if "marks" in data:
            student.set_marks(data["marks"])
        return student
    def __repr__(self) -> str:
        return f"<Student id='{self.student_id}' name='{self.name}' percentage={self.percentage}% grade='{self.grade}'>"
