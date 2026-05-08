import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Email Automation Dashboard",
    page_icon="📧",
    layout="wide"
)

# ---------------- DATABASE ----------------
DB_PATH = "db/email_automation.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def load_contacts():
    conn = get_connection()
    try:
        df = pd.read_sql_query("SELECT * FROM contacts", conn)
    except:
        df = pd.DataFrame(columns=["id", "name", "email"])
    conn.close()
    return df

def add_contact(name, email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO contacts (name, email)
        VALUES (?, ?)
    """, (name, email))

    conn.commit()
    conn.close()

def delete_contact(contact_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))

    conn.commit()
    conn.close()

# ---------------- LOAD DATA ----------------
df = load_contacts()

total_contacts = len(df)
emails_sent = total_contacts * 2
scheduled = total_contacts

# ---------------- DARK THEME ----------------
st.markdown("""
<style>

html, body, [class*="css"] {
    background-color: #020617;
    color: white;
    font-family: 'Segoe UI';
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#081028,#03122f);
    border-right: 1px solid #1e293b;
}

.sidebar-title {
    font-size: 40px;
    font-weight: bold;
    color: #38bdf8;
}

.main-title {
    font-size: 54px;
    font-weight: 800;
    color: white;
}

.subtitle {
    color: #cbd5e1;
    margin-bottom: 30px;
}

.card {
    background: linear-gradient(145deg,#172554,#1e3a8a);
    padding: 28px;
    border-radius: 22px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0px 8px 25px rgba(0,0,0,0.35);
}

.metric-title {
    color: #d1d5db;
    font-size: 18px;
}

.metric-value {
    color: #60a5fa;
    font-size: 52px;
    font-weight: bold;
}

.metric-sub {
    color: #22c55e;
    font-size: 16px;
}

.chart-box {
    background: #03122f;
    padding: 20px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.08);
}

.section-title {
    font-size: 34px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 15px;
}

.stButton button {
    background: linear-gradient(90deg,#2563eb,#3b82f6);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 24px;
    font-weight: bold;
}

.stButton button:hover {
    background: linear-gradient(90deg,#1d4ed8,#2563eb);
}

div[data-baseweb="select"] > div {
    background-color: #1e293b !important;
    color: white !important;
}

.stTextInput input {
    background-color: #1e293b;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown(
    "<div class='sidebar-title'>📧 Email<br>System</div>",
    unsafe_allow_html=True
)

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Contacts", "Add Contact", "Analytics", "Scheduling"]
)

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":

    st.markdown(
        "<div class='main-title'>📧 Email Automation Dashboard</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Professional Email Reminder & Contact Management Platform</div>",
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class='card'>
            <div class='metric-title'>👥 Total Contacts</div>
            <div class='metric-value'>{total_contacts}</div>
            <div class='metric-sub'>↑ Active Users</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class='card'>
            <div class='metric-title'>📨 Emails Sent</div>
            <div class='metric-value'>{emails_sent}</div>
            <div class='metric-sub'>↑ 18% Growth</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class='card'>
            <div class='metric-title'>⏰ Scheduled</div>
            <div class='metric-value'>{scheduled}</div>
            <div class='metric-sub'>↑ Queue Active</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class='card'>
            <div class='metric-title'>🖥️ System Status</div>
            <div class='metric-value'>Online</div>
            <div class='metric-sub'>✓ Running</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([2,1])

    # -------- BAR CHART --------
    with col1:

        chart_df = pd.DataFrame({
            "Category": ["Contacts", "Emails", "Scheduled"],
            "Count": [total_contacts, emails_sent, scheduled]
        })

        fig = px.bar(
            chart_df,
            x="Category",
            y="Count",
            text="Count"
        )

        fig.update_traces(
            textfont_size=20,
            textfont_color="white",
            marker_color=["#60a5fa", "#818cf8", "#38bdf8"]
        )

        fig.update_layout(
            paper_bgcolor="#03122f",
            plot_bgcolor="#03122f",
            font=dict(color="white", size=16),
            xaxis=dict(
                title_font=dict(size=18, color="white"),
                tickfont=dict(size=16, color="white")
            ),
            yaxis=dict(
                title_font=dict(size=18, color="white"),
                tickfont=dict(size=16, color="white")
            ),
            title_font=dict(size=24, color="white")
        )

        st.plotly_chart(fig, use_container_width=True)

    # -------- PIE CHART --------
    with col2:

        pie_fig = go.Figure(
            data=[
                go.Pie(
                    labels=["Delivered", "Pending"],
                    values=[70, 30],
                    hole=0.5,
                    textinfo='percent',
                    textfont=dict(size=22, color="white"),
                    marker=dict(colors=["#6366f1", "#f97316"])
                )
            ]
        )

        pie_fig.update_layout(
            paper_bgcolor="#03122f",
            font=dict(color="white", size=16),
            showlegend=True
        )

        st.plotly_chart(pie_fig, use_container_width=True)

    st.markdown("## 📌 Recent Activity")

    st.success("✅ Contact Added Successfully")
    st.info("📨 Reminder Scheduled")
    st.warning("⚡ Email Delivery Completed")

# ---------------- CONTACTS ----------------
elif menu == "Contacts":

    st.markdown("## 👥 Contact Management")

    search = st.text_input("🔎 Search Contact")

    if search:
        filtered = df[
            df["name"].str.contains(search, case=False)
        ]
    else:
        filtered = df

    st.dataframe(filtered, use_container_width=True)

    st.markdown("## 🗑 Delete Contact")

    if not df.empty:

        contact_id = st.selectbox(
            "Select Contact ID",
            df["id"]
        )

        if st.button("Delete Contact"):
            delete_contact(contact_id)
            st.success("Contact deleted successfully")
            st.rerun()

# ---------------- ADD CONTACT ----------------
elif menu == "Add Contact":

    st.markdown("## ➕ Add New Contact")

    name = st.text_input("Enter Name")
    email = st.text_input("Enter Email")

    if st.button("Add Contact"):

        if name and email:
            add_contact(name, email)
            st.success("Contact Added Successfully")
            st.rerun()
        else:
            st.error("Please fill all fields")

# ---------------- ANALYTICS ----------------
elif menu == "Analytics":

    st.markdown("## 📊 Analytics Dashboard")

    analytics_df = pd.DataFrame({
        "Metric": ["Contacts", "Emails", "Scheduled"],
        "Value": [total_contacts, emails_sent, scheduled]
    })

    fig = px.line(
        analytics_df,
        x="Metric",
        y="Value",
        markers=True,
        text="Value"
    )

    fig.update_traces(
        line_color="#60a5fa",
        textfont=dict(size=20, color="white")
    )

    fig.update_layout(
        paper_bgcolor="#03122f",
        plot_bgcolor="#03122f",
        font=dict(color="white", size=18),
        xaxis=dict(
            tickfont=dict(size=16, color="white")
        ),
        yaxis=dict(
            tickfont=dict(size=16, color="white")
        )
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- SCHEDULING ----------------
elif menu == "Scheduling":

    st.markdown("## ⏰ Email Scheduling")

    recipient = st.text_input("Recipient Email")
    subject = st.text_input("Email Subject")

    schedule_date = st.date_input("Schedule Date")
    schedule_time = st.time_input("Schedule Time")

    if st.button("Schedule Email"):

        st.success(
            f"Email scheduled for {recipient} on {schedule_date} at {schedule_time}"
        )