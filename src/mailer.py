import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import SMTP, EMAIL_FROM, EMAIL_TO

def send_email(subject: str, html_body: str, to_addresses=None):
    to_addresses = to_addresses or [EMAIL_TO]
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = EMAIL_FROM
    msg["To"] = ", ".join(to_addresses)
    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP(SMTP["HOST"], SMTP["PORT"]) as server:
        server.starttls()
        server.login(SMTP["USER"], SMTP["PASS"])
        server.sendmail(EMAIL_FROM, to_addresses, msg.as_string())
