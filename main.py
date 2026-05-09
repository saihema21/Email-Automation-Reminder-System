import os
import logging
import pandas as pd

from dotenv import load_dotenv
from datetime import datetime

from src.email_sender import send_email
from src.scheduler import run_scheduler
from src.report_generator import generate_report
from src.utils import load_template, personalize_message

# Load Environment Variables
load_dotenv()

# Email Credentials
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# Dry Run Mode
DRY_RUN = False

# Logging Configuration
logging.basicConfig(
    filename="logs/email_logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Load CSV Files
contacts_df = pd.read_csv("data/contacts.csv")
reminders_df = pd.read_csv("data/reminders.csv")

# Load Email Template
template = load_template(
    "templates/email_template.html"
)


def run_email_automation():

    report_data = []

    for index, row in contacts_df.iterrows():

        name = row["name"]
        receiver_email = row["email"]

        reminder = reminders_df.iloc[index]["reminder"]

        personalized_message = personalize_message(
            template,
            name,
            reminder
        )

        subject = "Automated Reminder Notification"

        status = send_email(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD,
            receiver_email,
            subject,
            personalized_message,
            dry_run=DRY_RUN
        )

        report_data.append({
            "name": name,
            "email": receiver_email,
            "status": status,
            "timestamp": datetime.now()
        })

    generate_report(report_data)


if __name__ == "__main__":

    print("Email Automation System Started...")

    run_scheduler(run_email_automation)