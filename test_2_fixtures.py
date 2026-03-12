# test_2_fixtures.py
import pytest
from database import DBConnection
from models import Student

# THE FIXTURE: This sets up the database state automatically
@pytest.fixture
def prepopulated_db():
    db = DBConnection()
    # Add a dummy student into the database
    dummy_student = Student("IT100", "Sunil", 3.2)
    db.save_student(dummy_student)
    return db

# THE TEST: We pass the fixture name into the test function
def test_database_retrieval(prepopulated_db):
    # Retrieve the student using the prepopulated database
    student = prepopulated_db.get_student("IT100")
    
    # Assert it retrieved the correct person
    assert student.name == "Sunil"
    assert student.gpa == 3.2