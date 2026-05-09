import smtplib
import logging
from email.message import EmailMessage
from datetime import datetime


def send_email(
    sender_email,
    sender_password,
    receiver_email,
    subject,
    message,
    dry_run=True
):

    msg = EmailMessage()

    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(message)

    try:

        if dry_run:

            print(f"[DRY RUN] Email would be sent to {receiver_email}")

            logging.info(
                f"{datetime.now()} - DRY RUN SUCCESS - {receiver_email}"
            )

            return "DRY_RUN_SUCCESS"

        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.starttls()

            server.login(sender_email, sender_password)

            server.send_message(msg)

        print(f"Email sent successfully to {receiver_email}")

        logging.info(
            f"{datetime.now()} - SUCCESS - {receiver_email}"
        )

        return "SUCCESS"

    except Exception as e:

        logging.error(
            f"{datetime.now()} - FAILED - {receiver_email} - {str(e)}"
        )

        print(f"Failed to send email to {receiver_email}")

        return "FAILED"