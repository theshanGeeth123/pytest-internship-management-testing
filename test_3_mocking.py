# test_3_mocking.py
import pytest
from services import InternshipManager
from database import DBConnection
from notifications import EmailService
from models import Student

def test_approve_internship_mocks_email(mocker):

    db = DBConnection()
    db.save_student(Student("IT001", "Amila", 3.5))
    email_service = EmailService()
    manager = InternshipManager(db, email_service)

    mock_email = mocker.patch.object(email_service, 'send_acceptance_email')

    result = manager.approve_internship("IT001", "WSO2", "amila@example.com")

    assert result == True
    
    mock_email.assert_called_once_with("amila@example.com", "WSO2")

