print("SCRIPT STARTED")

import os
# print("ENV PASSWORD:", os.getenv("GMAIL_APP_PASSWORD"))

import smtplib
import pandas as pd
import os
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from jinja2 import Template

# ---------- EMAIL CONFIG ----------
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "vandanabasraniktl@gmail.com"
SENDER_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")  # SET ENV VAR
RESUME_PATH = "resume.pdf"

# ---------- LOAD TEMPLATE ----------
with open("email_template.txt", encoding="utf-8") as file:
    template = Template(file.read())

# ---------- LOAD HR DATA ----------
# CSV
# df = pd.read_csv("hr_data.csv")

# For Excel:
df = pd.read_excel("hr_data.xlsx", sheet_name="Sheet1")


# Clean spaces
for col in df.select_dtypes(include="object"):
    df[col] = df[col].str.strip()

# df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# ---------- SMTP CONNECTION ----------
server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
server.starttls()
server.login(SENDER_EMAIL, SENDER_PASSWORD)

# ---------- SEND EMAILS ----------
for _, row in df.iterrows():
    company_name = row["company_name"]
    hr_name = row["hr_name"]
    hr_email = row["hr_email"]

    email_text = template.render(
        company_name=company_name,
        hr_name=hr_name
    )

    # lines = email_text.split("\n")
    # subject = lines[0].replace("Subject:", "").strip()
    # body = "\n".join(lines[1:])
    subject = f"Job Application – {company_name}"
    body = email_text


    msg = MIMEMultipart("alternative")

    msg["From"] = SENDER_EMAIL
    msg["To"] = hr_email
    msg["Subject"] = subject

    ## body first
    msg.attach(MIMEText(body, "plain", "utf-8"))


    ##attachment after
    with open(RESUME_PATH, "rb") as f:
        resume = MIMEApplication(f.read(), Name="Vandana_Basrani_Resume.pdf")
        resume["Content-Disposition"] = 'attachment; filename="Vandana_Basrani_Resume.pdf"'
        msg.attach(resume)

    server.send_message(msg)
    print(f"✅ Email sent to {hr_email}")

    time.sleep(2)  # avoid spam detection

server.quit()
print("🎉 All emails sent successfully!")
