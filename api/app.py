from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

DB_PATH = "db/email_automation.db"

# -----------------------------------
# DATABASE INIT
# -----------------------------------
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()

# -----------------------------------
# MODEL
# -----------------------------------
class Contact(BaseModel):
    name: str
    email: str

# -----------------------------------
# HOME
# -----------------------------------
@app.get("/")
def home():
    return {"message": "API Running"}

# -----------------------------------
# GET CONTACTS
# -----------------------------------
@app.get("/contacts")
def get_contacts():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts")

    rows = cursor.fetchall()

    conn.close()

    contacts = []

    for row in rows:
        contacts.append({
            "id": row[0],
            "name": row[1],
            "email": row[2]
        })

    return contacts

# -----------------------------------
# ADD CONTACT
# -----------------------------------
@app.post("/contacts")
def add_contact(contact: Contact):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO contacts(name,email) VALUES (?,?)",
        (contact.name, contact.email)
    )

    conn.commit()
    conn.close()

    return {"message": "Contact added successfully"}

# -----------------------------------
# DELETE CONTACT
# -----------------------------------
@app.delete("/contacts/{contact_id}")
def delete_contact(contact_id: int):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM contacts WHERE id=?",
        (contact_id,)
    )

    conn.commit()
    conn.close()

    return {"message": "Contact deleted"}