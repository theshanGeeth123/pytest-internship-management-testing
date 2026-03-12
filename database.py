# database.py
class DBConnection:
    def __init__(self):
        self.students = {}

    def save_student(self, student):
        print(f"Executing SQL: INSERT INTO students... {student.name}")
        self.students[student.student_id] = student
        return True 

    def get_student(self, student_id):
        print(f"Executing SQL: SELECT * FROM students WHERE id={student_id}")
        return self.students.get(student_id)