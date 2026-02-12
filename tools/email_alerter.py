import smtplib
from email.mime.text import MIMEText
from langchain.tools import tool
from config.settings import EMAIL_FROM, EMAIL_USER, EMAIL_PASSWORD


@tool
def send_email_alert(recipient: str, subject: str, improvements: str) -> str:
    """Send SEO improvement recommendations via email.
    
    Args:
        recipient: Email address to send alert to
        subject: Email subject
        improvements: SEO improvement recommendations
    """
    try:
        msg = MIMEText(improvements)
        msg["Subject"] = subject
        msg["From"] = EMAIL_FROM
        msg["To"] = recipient
        
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_USER, EMAIL_PASSWORD)
            server.send_message(msg)
        
        return f"Alert sent to {recipient}"
    except Exception as e:
        return f"Error sending email: {str(e)}"
