"""
exceptions.py
Custom exception classes for the Student Report Card Generator.
"""
class ReportCardException(Exception):
    """Base exception class for Report Card system errors."""
    pass
class InvalidMarkError(ReportCardException):
    """
    Raised when a student mark is invalid.
    Examples: negative numbers, non-numeric values, or values greater than 100.
    """
    def __init__(self, subject: str, value: object, reason: str = "Mark must be a numeric value between 0 and 100"):
        self.subject = subject
        self.value = value
        self.reason = reason
        super().__init__(f"Invalid mark for '{subject}': {value} ({reason})")
class DuplicateStudentError(ReportCardException):
    """Raised when attempting to register a student with an existing ID/Roll Number."""
    def __init__(self, student_id: str):
        self.student_id = student_id
        super().__init__(f"Student with ID/Roll Number '{student_id}' already exists.")
class StudentNotFoundError(ReportCardException):
    """Raised when a student ID cannot be found in the generator records."""
    def __init__(self, student_id: str):
        self.student_id = student_id
        super().__init__(f"Student with ID/Roll Number '{student_id}' was not found.")
class NoStudentsError(ReportCardException):
    """Raised when performing operations requiring students when no student data exists."""
    def __init__(self, message: str = "No student records available."):
        super().__init__(message)
