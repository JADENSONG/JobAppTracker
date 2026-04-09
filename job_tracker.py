#!/usr/bin/env python3
"""
Job Application Tracker
=======================
Logs job applications to a Google Sheet from the terminal.

COLUMN ORDER IN SHEET:
  Company | Position | Location | Date Applied | Status | Pay | Link

INPUT FORMAT:
  python job_tracker.py <Company> <Position> <Location> <Pay> <Link>

  - Separate fields with SPACES
  - Use PIPES (|) as spaces within a field:
      e.g.  Software|Engineer  →  "Software Engineer"
  - Date is auto-filled with today's date
  - Status is auto-filled as "Waiting"
  - Pay accepts a single number or a range:
      e.g.  120000  or  120000-150000

EXAMPLE:
  python job_tracker.py Google Software|Engineer Hybrid,NYC 130000-150000 https://careers.google.com/jobs/123

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SETUP GUIDE (do this once)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. CREATE A GOOGLE CLOUD PROJECT
   - Go to https://console.cloud.google.com/
   - Click "New Project", give it any name, click "Create"

2. ENABLE THE SHEETS API
   - In your project, go to "APIs & Services" > "Library"
   - Search "Google Sheets API" and click "Enable"

3. CREATE A SERVICE ACCOUNT
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "Service Account"
   - Give it a name (e.g. "job-tracker"), click "Done"

4. DOWNLOAD THE KEY FILE
   - Click your new service account from the list
   - Go to the "Keys" tab > "Add Key" > "Create new key" > JSON
   - A JSON file will download — save it somewhere safe
   - Set the path below: CREDENTIALS_PATH = "/path/to/your/key.json"

5. SHARE YOUR GOOGLE SHEET WITH THE SERVICE ACCOUNT
   - Open your Google Sheet (create one if needed)
   - Click "Share" and paste the service account email
     (it looks like: job-tracker@your-project.iam.gserviceaccount.com)
   - Give it "Editor" access
   - Copy the Sheet ID from the URL:
     https://docs.google.com/spreadsheets/d/SHEET_ID_IS_HERE/edit
   - Set it below: SHEET_ID = "your-sheet-id"

6. INSTALL DEPENDENCIES
   pip install gspread google-auth

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

import sys
import gspread
from google.oauth2.service_account import Credentials
from datetime import date

# ── CONFIG (edit these two lines) ──────────────────────────────────────────
CREDENTIALS_PATH = r"C:\Users\jaden\OneDrive\Desktop\JobAppTracker\jobapptracker-492120-835e26898217.json"
SHEET_ID         = "1gS_fNj0PPG-d2no5WbNAp5BGV3AtOiB6xxxX5C2UmHo"      # from your Google Sheet URL
SHEET_TAB        = "Sheet1"             # tab name inside the spreadsheet
# ───────────────────────────────────────────────────────────────────────────

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
]

HEADERS = ["Company", "Position", "Location", "Date Applied", "Status", "Pay", "Link"]


def parse_field(raw: str) -> str:
    """Replace hyphens with spaces so 'Software-Engineer' → 'Software Engineer'."""
    return raw.replace("-", " ")


def get_sheet():
    creds = Credentials.from_service_account_file(CREDENTIALS_PATH, scopes=SCOPES)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_ID).worksheet(SHEET_TAB)
    return sheet


def ensure_headers(sheet):
    """Add header row if the sheet is empty."""
    first_row = sheet.row_values(1)
    if not first_row:
        sheet.append_row(HEADERS, value_input_option="RAW")
        print("📋 Header row added to sheet.")


def add_application(company, position, location, pay, link):
    today      = date.today().strftime("%Y-%m-%d")
    status     = "Waiting"

    row = [
        parse_field(company),
        parse_field(position),
        parse_field(location),
        today,
        status,
        parse_field(pay),
        f'=HYPERLINK("{link}", "Apply")',
    ]

    sheet = get_sheet()
    ensure_headers(sheet)
    sheet.append_row(row, value_input_option="USER_ENTERED")

    print("\n✅ Application logged successfully!")
    print(f"   Company   : {row[0]}")
    print(f"   Position  : {row[1]}")
    print(f"   Location  : {row[2]}")
    print(f"   Date      : {row[3]}")
    print(f"   Status    : {row[4]}")
    print(f"   Pay       : {row[5]}")
    print(f"   Link      : {row[6]}\n")


def print_usage():
    print("""
Usage:
  python job_tracker.py <Company> <Position> <Location> <Pay> <Link>

Example:
  python job_tracker.py Google Software|Engineer Hybrid,NYC 130000-150000 https://careers.google.com

Notes:
  - Use pipes (|) as spaces within any field: Software|Engineer → "Software Engineer"
  - Date is auto-set to today
  - Status is auto-set to "Waiting"
  - Pay can be a single number (120000) or a range (120000-150000)
""")


def main():
    if len(sys.argv) != 6:
        print("❌ Expected exactly 5 arguments.\n")
        print_usage()
        sys.exit(1)

    _, company, position, location, pay, link = sys.argv
    add_application(company, position, location, pay, link)


if __name__ == "__main__":
    main()