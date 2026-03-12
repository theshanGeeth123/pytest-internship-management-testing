from services import InternshipManager
from database import DBConnection
from notifications import EmailService


def test_register_student_for_report():
    db = DBConnection()
    email = EmailService()
    manager = InternshipManager(db, email)

    student = manager.register_student("IT301", "Saman", 3.2)

    assert student.student_id == "IT301"
    assert student.name == "Saman"
    assert student.gpa == 3.2
    assert student.status == "Pending"


def test_approve_eligible_student_for_report():
    db = DBConnection()
    email = EmailService()
    manager = InternshipManager(db, email)

    manager.register_student("IT302", "Kamal", 3.6)

    result = manager.approve_internship(
        "IT302",
        "WSO2",
        "kamal@example.com"
    )

    student = db.get_student("IT302")

    assert result is True
    assert student.status == "Approved"
    assert student.company_assigned == "WSO2"


def test_reject_low_gpa_student_for_report():
    db = DBConnection()
    email = EmailService()
    manager = InternshipManager(db, email)

    manager.register_student("IT303", "Nimal", 2.4)

    result = manager.approve_internship(
        "IT303",
        "Sysco LABS",
        "nimal@example.com"
    )

    student = db.get_student("IT303")

    assert result is False
    assert student.status == "Pending"
    assert student.company_assigned is None