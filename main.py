# main.py
from database import DBConnection
from notifications import EmailService
from services import InternshipManager

def run_system():
    print("--- STARTING INTERNSHIP SYSTEM ---")
    
    # 1. Initialize our infrastructure (Database and Email)
    db = DBConnection()
    email_sender = EmailService()
    
    # 2. Start our main manager, passing in the infrastructure
    manager = InternshipManager(db, email_sender)

    # 3. Let's register a student with a good GPA (3.5)
    print("\n[Action] Registering Amila (GPA: 3.5)...")
    manager.register_student(student_id="IT001", name="Amila", gpa=3.5)

    # 4. Let's try to approve Amila for an internship at WSO2
    print("\n[Action] Approving Amila for WSO2 internship...")
    is_approved = manager.approve_internship(
        student_id="IT001", 
        company_name="WSO2", 
        email_address="amila@example.com"
    )
   
    if is_approved:
        print("-> Success! Amila was approved.")
    else:
        print("-> Failed to approve Amila.")

    # 5. Let's register another student with a low GPA (2.5)
    print("\n[Action] Registering Nimal (GPA: 2.5)...")
    manager.register_student(student_id="IT002", name="Nimal", gpa=2.5)

    # 6. Let's try to approve Nimal for an internship
    print("\n[Action] Approving Nimal for Sysco LABS internship...")
    is_nimal_approved = manager.approve_internship(
        student_id="IT002", 
        company_name="Sysco LABS", 
        email_address="nimal@example.com"
    )
    
    if is_nimal_approved:
        print("-> Success! Nimal was approved.")
    else:
        print("-> Failed to approve Nimal. GPA is too low.")

    print("\n--- SYSTEM SHUTDOWN ---")

if __name__ == "__main__":
    run_system()