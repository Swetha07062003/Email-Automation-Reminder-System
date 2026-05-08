import pandas as pd
import smtplib
import os
import schedule
import time
import logging

from email.message import EmailMessage
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# Dry run mode
DRY_RUN = True

# Logging setup
logging.basicConfig(
    filename='logs/email.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Read CSV files
contacts_df = pd.read_csv('data/contacts.csv')
reminders_df = pd.read_csv('data/reminders.csv')

# Read email template
with open('templates/email_template.txt', 'r') as file:
    template = file.read()

# Store report data
report_data = []

def send_email(name, email, reminder_title, reminder_date):

    personalized_message = template.format(
        name=name,
        reminder_title=reminder_title,
        reminder_date=reminder_date
    )

    msg = EmailMessage()

    msg['Subject'] = f"Reminder: {reminder_title}"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = email

    msg.set_content(personalized_message)

    try:

        if DRY_RUN:

            print("\n============================")
            print(f"[DRY RUN] Email to: {email}")
            print("============================")
            print(personalized_message)

            status = "DRY_RUN_SUCCESS"

        else:

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)

            status = "SENT"

        logging.info(f"SUCCESS: Email sent to {email}")

    except Exception as e:

        logging.error(f"FAILED: {email} - {str(e)}")

        status = "FAILED"

    report_data.append({
        "Name": name,
        "Email": email,
        "Reminder": reminder_title,
        "Date": reminder_date,
        "Status": status,
        "Timestamp": datetime.now()
    })

def process_reminders():

    for _, reminder in reminders_df.iterrows():

        contact = contacts_df[
            contacts_df['email'] == reminder['email']
        ]

        if not contact.empty:

            name = contact.iloc[0]['name']

            send_email(
                name,
                reminder['email'],
                reminder['reminder_title'],
                reminder['reminder_date']
            )

def generate_report():

    report_df = pd.DataFrame(report_data)

    report_df.to_csv(
        'outputs/report.csv',
        index=False
    )

    print("\nReport generated successfully!")

print("Email Automation System Running...")

# Run automation
process_reminders()

# Generate report
generate_report()