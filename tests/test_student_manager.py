"""Kiểm thử chức năng bằng thư viện chuẩn unittest."""
import contextlib
import io
import unittest
from src.student import Student
from src.main import add_student, search_student


class StudentManagerTests(unittest.TestCase):
    def setUp(self):
        self.students = [Student("SV001", "Nguyen Van A", 20, "K20"),
                         Student("SV002", "Tran Thi B", 21, "K20")]
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)

    def test_serialization(self):
        self.assertEqual(self.students[0].to_dict(), {
            "student_id": "SV001", "name": "Nguyen Van A", "age": 20, "grade": "K20"})

    def test_add_new_student(self):
        result = add_student(self.students, "SV003", "Le Van C", 19, "K21")
        self.assertIs(result, self.students)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[-1].to_dict(), {
            "student_id": "SV003", "name": "Le Van C", "age": 19, "grade": "K21"})

    def test_duplicate_does_not_modify_list(self):
        original = [student.to_dict() for student in self.students]
        add_student(self.students, "SV001", "Duplicate", 30, "K30")
        self.assertEqual([student.to_dict() for student in self.students], original)

    def test_search_name_case_insensitive(self):
        self.assertEqual(search_student(self.students, "vAn"), [self.students[0]])

    def test_search_id_case_insensitive(self):
        self.assertEqual(search_student(self.students, "sv002"), [self.students[1]])

    def test_no_match(self):
        self.assertEqual(search_student(self.students, "missing"), [])

    def test_empty_list(self):
        self.assertEqual(search_student([], "Van"), [])

    def test_empty_keyword_matches_all(self):
        self.assertEqual(search_student(self.students, ""), self.students)

    def test_search_preserves_input(self):
        original = self.students.copy()
        search_student(self.students, "Van")
        self.assertEqual(self.students, original)


if __name__ == "__main__":
    unittest.main()
