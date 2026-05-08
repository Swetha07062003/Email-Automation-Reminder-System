import pandas as pd
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("db/email_automation.db")

# Read CSV files
contacts_df = pd.read_csv("data/contacts.csv")
reminders_df = pd.read_csv("data/reminders.csv")

# Insert contacts into database
contacts_df.to_sql(
    "contacts",
    conn,
    if_exists="append",
    index=False
)

# Insert reminders into database
reminders_df.to_sql(
    "reminders",
    conn,
    if_exists="append",
    index=False
)

print("CSV Data Imported Successfully!")

conn.close()