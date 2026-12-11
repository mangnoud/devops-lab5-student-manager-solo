"""Student Manager — DevOps Lab 5: Main application."""
if __package__:
    from .student import Student
else:
    from student import Student


def add_student(students: list, student_id: str, name: str,
                age: int, grade: str) -> list:
    """Thêm sinh viên; giữ nguyên danh sách khi mã đã tồn tại."""
    for student in students:
        if student.student_id == student_id:
            print(f"Mã sinh viên {student_id} đã tồn tại!")
            return students
    new_student = Student(student_id, name, age, grade)
    students.append(new_student)
    print(f"Đã thêm sinh viên: {new_student}")
    return students


def main():
    """Chạy ví dụ thêm, hiển thị và tìm kiếm sinh viên."""
    print("=" * 50)
    print("STUDENT MANAGER — DevOps Lab 5")
    print("=" * 50)
    students = [
        Student("SV001", "Nguyen Van A", 20, "K20"),
        Student("SV002", "Tran Thi B", 21, "K20"),
        Student("SV003", "Le Van C", 19, "K21"),
    ]
    students = add_student(students, "SV004", "Pham Thi D", 22, "K19")
    for student in students:
        print(f"  {student}")
    print(f"\nTotal: {len(students)} students")


if __name__ == "__main__":
    main()
