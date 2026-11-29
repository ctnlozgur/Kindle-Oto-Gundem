import smtplib
import os
from email.message import EmailMessage

def send_to_kindle(epub_path):
    msg = EmailMessage()
    msg["Subject"] = "Günlük Bülten"
    msg["From"] = os.environ["SENDER_EMAIL"]
    msg["To"] = os.environ["KINDLE_EMAIL"]  # ornek: kullanici_adi@kindle.com
    msg.set_content("Günlük kişisel gazeteniz ektedir.")

    with open(epub_path, "rb") as f:
        epub_data = f.read()
        msg.add_attachment(
            epub_data,
            maintype="application",
            subtype="epub+zip",
            filename=os.path.basename(epub_path)
        )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(os.environ["SENDER_EMAIL"], os.environ["SENDER_APP_PASSWORD"])
        smtp.send_message(msg)
