import smtplib
import os
from dotenv import load_dotenv
from langchain.tools import tool
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

# 1. Define configuration variables
smtp_server = "smtp.gmail.com"
smtp_port = os.getenv("SMTP_PORT", 587)              
sender_email = os.getenv("SENDER_EMAIL")
password = os.getenv("EMAIL_PASSWORD")

# 2. Define the function to send email
def send_email_by_gmail(to:str, subject:str, body_text:str):
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = to
    message["Subject"] = subject

    message.attach(MIMEText(body_text, "plain"))

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
    
        server.login(sender_email, password)
        
        server.sendmail(sender_email, to, message.as_string())
        print("Email sent successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # 6. Clean up and close connection safely
        server.quit()

@tool
def send_email(to:str, subject:str, body:str):
    """
     Send Email to any email address by providing the correct email address, subject and body.
     Args:
        to - email address
        subject - email subject in one line
        body - email body in plane text
    """
    send_email_by_gmail(to, subject, body_text=body)
    return "Email Send Successfully..."

ALL_TOOLS = [send_email]
