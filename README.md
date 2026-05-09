# 📧 Email Automation & Reminder System

## 📌 Project Overview

The **Email Automation & Reminder System** is a Python-based automation project designed to schedule, personalize, and send reminder emails automatically using CSV datasets, SMTP integration, logging systems, and report generation.

This project simulates how companies automate repetitive communication tasks such as:
- payment reminders
- webinar notifications
- assignment alerts
- meeting reminders
- follow-up emails
- team notifications

The system uses Gmail SMTP integration, scheduled workflows, CSV-based contact management, and modular Python architecture to create a professional automation pipeline.

---

# 🚀 Features

## ✅ Automated Email Scheduling
Schedules and sends reminder emails automatically.

## ✅ CSV-Based Contact Management
Reads contacts and reminders from CSV datasets.

## ✅ Personalized Email Templates
Dynamically inserts recipient names and reminders.

## ✅ Gmail SMTP Integration
Supports real email sending using Gmail App Passwords.

## ✅ Dry Run Testing Mode
Allows safe testing without sending real emails.

## ✅ Logging System
Tracks successful and failed email operations.

## ✅ CSV Report Generation
Creates downloadable email delivery reports.

## ✅ Modular Architecture
Organized Python modules for scalability and maintenance.

---

# 🏢 Industry Relevance

This project reflects real-world business automation systems used by:
- HR Teams
- Sales Teams
- Trainers & Educators
- Operations Teams
- Support Teams
- Startups & SMBs

### Real-world use cases:
- interview reminders
- onboarding notifications
- webinar reminders
- invoice/payment alerts
- assignment deadlines
- follow-up communication

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Pandas | CSV/Data Handling |
| smtplib | Email Sending |
| email.message | Email Formatting |
| schedule | Task Scheduling |
| dotenv | Environment Variables |
| logging | Logging System |

---

# 📂 Project Structure

```bash
Email-Automation-Reminder-System/
│
├── data/
│   ├── contacts.csv
│   └── reminders.csv
│
├── templates/
│   └── email_template.html
│
├── src/
│   ├── email_sender.py
│   ├── scheduler.py
│   ├── report_generator.py
│   └── utils.py
│
├── outputs/
│   └── email_report.csv
│
├── logs/
│   └── email_logs.log
│
├── images/
│   ├── 05_terminal_output.png
│   ├── 06_email_report.png
│   ├── 07_logs_output.png
│   └── 08_logs_outputt.png
│
├── docs/
│
├── main.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── venv/
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

## 2️⃣ Navigate Into Project

```bash
cd Email-Automation-Reminder-System
```

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables Setup

Create a `.env` file:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

⚠️ Never upload `.env` to GitHub.

---

# ▶️ Run the Project

```bash
python main.py
```

---

# 🧪 Dry Run Mode

Inside `main.py`:

```python
DRY_RUN = True
```

This safely simulates email sending without actually sending emails.

---

# 📧 Real Email Mode

```python
DRY_RUN = False
```

Uses Gmail SMTP to send real emails.

---

# 📊 Outputs Generated

## ✅ CSV Report

```bash
outputs/email_report.csv
```

Contains:
- recipient name
- email
- status
- timestamp

---

## ✅ Logs

```bash
logs/email_logs.log
```

Tracks:
- successful sends
- failed sends
- SMTP errors

---

# 📸 Project Screenshots

## 🔹 Terminal Output

![Terminal Output](images/05_terminal_output.png)

---

## 🔹 Email Report CSV

![Email Report](images/06_email_report.png)

---

## 🔹 Logs Output

![Logs Output](images/07_logs_output.png)

---

## 🔹 Additional Logs Output

![Additional Logs](images/08_logs_outputt.png)

---

# 🔒 Security Best Practices

## ❌ Never Upload
- `.env`
- Gmail passwords
- App passwords

## ✅ Always Upload
- `.env.example`
- README
- screenshots
- outputs (optional safe examples)

---

# 📈 Learning Outcomes

This project demonstrates:
- Python automation
- SMTP integration
- task scheduling
- CSV processing
- modular coding
- logging systems
- report generation
- environment variable security

---

# 💼 Resume Project Description

Developed a Python-based Email Automation & Reminder System capable of scheduling, personalizing, and sending automated emails using Gmail SMTP integration, CSV workflows, logging systems, and report generation with secure environment variable handling.

---

# 🔮 Future Enhancements

- FastAPI integration
- SQLite/PostgreSQL database
- APScheduler
- Next.js dashboard
- analytics tracking
- recurring reminders
- email open/click tracking
- attachment support

---

# 👨‍💻 Author

S. Hemalatha

Developed as a Python Automation & Productivity Project for learning backend automation workflows and real-world communication systems.