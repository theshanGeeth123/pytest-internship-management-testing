# test_3_mocking.py
import pytest
from services import InternshipManager
from database import DBConnection
from notifications import EmailService
from models import Student

def test_approve_internship_mocks_email(mocker):
    # 1. Standard Setup
    db = DBConnection()
    db.save_student(Student("IT001", "Amila", 3.5))
    email_service = EmailService()
    manager = InternshipManager(db, email_service)

    # 2. THE MOCK: Intercept the email sending function
    # We tell PyTest: "If anything tries to call send_acceptance_email, fake it!"
    mock_email = mocker.patch.object(email_service, 'send_acceptance_email')

    # 3. Run the main logic
    result = manager.approve_internship("IT001", "WSO2", "amila@example.com")

    # 4. Assertions
    assert result == True
    
    # PROVE THE MOCK WORKED: Verify the email function was called with correct details, 
    # even though no real email was sent.
    mock_email.assert_called_once_with("amila@example.com", "WSO2")

