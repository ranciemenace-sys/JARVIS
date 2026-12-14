import smtplib
from email.mime.text import MIMEText

def send_email(smtp_server, port, sender, receiver, subject, content):
        # Set up the SMTP server
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()
        # Login to your email account
        server.login(sender, "password")
        # Create the email message
        msg = MIMEText(content)
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = receiver
        # Send the email
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()