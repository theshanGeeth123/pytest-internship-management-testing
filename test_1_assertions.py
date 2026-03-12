# test_1_assertions.py
from models import Student

def test_eligibility_high_gpa():
    # Setup a student with a GPA of 3.5
    student = Student("IT001", "Amila", 3.5)
    
    # ASSERTION: We expect is_eligible() to be True
    assert student.is_eligible() == True

def test_eligibility_low_gpa():
    # Setup a student with a GPA of 2.5
    student = Student("IT002", "Nimal", 2.5)
    
    # ASSERTION: We expect is_eligible() to be False
    assert student.is_eligible() == False