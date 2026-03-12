# notifications.py
class EmailService:
    def send_acceptance_email(self, email_address, company_name):
        # In a real app, this connects to an SMTP server like SendGrid
        print(f"Connecting to SMTP... Sending email to {email_address} for {company_name}")
        return True