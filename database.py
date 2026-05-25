import sqlite3

conn = sqlite3.connect("jobs.db")

cursor = conn.cursor()

# JOBS TABLE
cursor.execute("""

CREATE TABLE IF NOT EXISTS jobs (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT,
    description TEXT,
    category TEXT,
    department TEXT,
    last_date TEXT,
    apply_link TEXT,
    status TEXT

)

""")

# USERS TABLE
cursor.execute("""

CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    email TEXT,

    password TEXT

)

""")

# SAVED JOBS TABLE
cursor.execute("""

CREATE TABLE IF NOT EXISTS saved_jobs (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    job_id INTEGER

)

""")

# SAMPLE JOBS
jobs = [

    (
        "Junior Engineer Recruitment",
        "Engineering Government Job",
        "engineering",
        "WBPSC",
        "2026-06-30",
        "https://psc.wb.gov.in",
        "active"
    ),

    (
        "Software Developer Internship",
        "Government IT Job",
        "software",
        "NIC",
        "2026-07-05",
        "https://www.nic.in",
        "active"
    ),

    (
        "Bank PO Recruitment",
        "Banking Government Job",
        "banking",
        "IBPS",
        "2026-06-28",
        "https://www.ibps.in",
        "active"
    )

]

cursor.executemany("""

INSERT INTO jobs
(
title,
description,
category,
department,
last_date,
apply_link,
status
)

VALUES (?, ?, ?, ?, ?, ?, ?)

""", jobs)

conn.commit()

conn.close()

print("Database Ready")