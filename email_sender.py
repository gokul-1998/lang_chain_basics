import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from secret import email_sender, app_pass, receiver_email


def send_email(
    receiver_email,
    subject,
    message
):
    try:
        # Create email
        msg = MIMEMultipart()
        msg["From"] = email_sender
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        # Connect to Gmail SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        # Login
        server.login(email_sender, app_pass)

        # Send email
        server.sendmail(email_sender, receiver_email, msg.as_string())

        print("Email sent successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        server.quit()

