# Email Automation Reminder System

A full-stack Email Automation and Reminder Management System developed using FastAPI, Streamlit, SQLite, Pandas, and Plotly. This project helps users manage contacts, automate reminders, schedule emails, visualize analytics, and monitor email activities through an interactive dark-themed dashboard.

---

## Features

- Modern Dark UI Dashboard
- Dynamic Contact Management
- Add/Delete Contacts
- Email Scheduling System
- KPI Cards and Analytics
- Interactive Charts and Visualizations
- FastAPI Backend Integration
- Streamlit Frontend Dashboard
- SQLite Database Support
- Real-Time Data Reflection
- Search and Filter Contacts
- Responsive Dashboard Design

---

## Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI

### Database
- SQLite

### Libraries Used
- Pandas
- Plotly
- Requests
- SQLAlchemy
- Uvicorn

---

## Project Structure

```bash
Email-Automation-Reminder-System/
│
├── api/
│   └── app.py
│
├── data/
│   ├── contacts.csv
│   └── reminders.csv
│
├── db/
│   ├── database.py
│   ├── email_automation.db
│   └── schema.sql
│
├── logs/
│   └── email.log
│
├── outputs/
│   ├── dashboard.png
│   ├── analytics.png
│   ├── contact_management.png
│   ├── new_contact.png
│   └── mail_scheduling.png
│
├── src/
│   └── import_data.py
│
├── templates/
│   └── email_template.txt
│
├── dashboard.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Dashboard Modules

### Dashboard
- KPI Cards
- Analytics Overview
- Delivery Status Charts
- Recent Activity Monitoring

### Contact Management
- View Contacts
- Search Contacts
- Delete Contacts

### Add Contact
- Add New Contacts Dynamically
- Automatic Database Update

### Analytics
- Interactive Graphs
- Contact and Email Metrics

### Scheduling
- Schedule Reminder Emails
- Date and Time Selection

---

## Installation and Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/Swetha07062003/Email-Automation-Reminder-System.git
```

### Step 2: Navigate to Project Folder

```bash
cd Email-Automation-Reminder-System
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

### Step 5: Install Requirements

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Run FastAPI Backend

```bash
uvicorn api.app:app --reload
```

Backend URL:

```bash
http://127.0.0.1:8000
```

---

### Run Streamlit Dashboard

Open another terminal and run:

```bash
streamlit run dashboard.py
```

Dashboard URL:

```bash
http://localhost:8501
```

---

## Screenshots

### Main Dashboard

![Dashboard](outputs/dashboard.png)

### Contact Management

![Contacts](outputs/contact_management.png)

### Add Contact

![Add Contact](outputs/new_contact.png)

### Analytics Dashboard

![Analytics](outputs/analytics.png)

### Email Scheduling

![Scheduling](outputs/mail_scheduling.png)

---

## Key Functionalities

- CRUD Operations on Contacts
- Backend API Integration
- Dynamic Database Connectivity
- Email Reminder Scheduling
- Dashboard KPI Monitoring
- Interactive Analytics Charts
- Real-Time Dashboard Updates

---

## Future Enhancements

- SMTP Email Sending
- User Authentication
- Admin Dashboard
- Cloud Deployment
- AI-Based Email Recommendations
- Notification System
- Export Reports to PDF/Excel

---

## Learning Outcomes

This project demonstrates practical implementation of:

- Full Stack Python Development
- API Integration
- Data Visualization
- Database Management
- Dashboard Design
- Backend-Frontend Communication
- Real-Time Analytics Systems

---

## Author

### Swetha K

