# models.py
class Student:
    def __init__(self, student_id, name, gpa):
        self.student_id = student_id
        self.name = name
        self.gpa = gpa
        self.status = "Pending"
        self.company_assigned = None

    def is_eligible(self):
        return self.gpa >= 3.0