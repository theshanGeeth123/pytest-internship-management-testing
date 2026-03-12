# services.py
from models import Student
from database import DBConnection
from notifications import EmailService

class InternshipManager:
    def __init__(self, db: DBConnection, email_service: EmailService):
        self.db = db
        self.email_service = email_service

    def register_student(self, student_id, name, gpa):
        new_student = Student(student_id, name, gpa)
        self.db.save_student(new_student)
        return new_student

    def approve_internship(self, student_id, company_name, email_address):
        student = self.db.get_student(student_id)
        
        if not student:
            raise ValueError("Student not found in database")
            
        if student.is_eligible():
            student.status = "Approved"
            student.company_assigned = company_name
            self.db.save_student(student)
            self.email_service.send_acceptance_email(email_address, company_name)
            return True
            
        return False