import requests
from bs4 import BeautifulSoup
import sqlite3

# Government website URL
url = "https://psc.wb.gov.in"

# Request website data
response = requests.get(url, verify=False)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Connect database
conn = sqlite3.connect("jobs.db")

cursor = conn.cursor()

# Find all links
links = soup.find_all("a")

# Loop through links
for link in links[:30]:

    title = link.text.strip()

    href = link.get("href")

    if title and href:

        # Create full link
        full_link = url + "/" + href

        # Insert into database
        cursor.execute("""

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

        """,

        (
            title,
            "Government Job Notification",
            "engineering",
            "WBPSC",
            "2026-12-31",
            full_link,
            "active"
        ))

# Save database
conn.commit()

# Close database
conn.close()

print("Jobs Inserted Successfully")