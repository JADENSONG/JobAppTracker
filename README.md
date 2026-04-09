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
