# ✅ Setup Checklist

Follow this checklist to get your tracker running!

## Pre-Setup
- [ ] Python 3.8+ installed on your computer
- [ ] Text editor installed (VS Code, Notepad++, etc.)
- [ ] Google account ready

---

## Part 1: Google Sheets Setup

### Create Google Sheet
- [ ] Go to https://sheets.google.com
- [ ] Create new spreadsheet
- [ ] Name it (e.g., "Social Media Tracker")
- [ ] Copy the URL from browser

### Setup Google Cloud
- [ ] Go to https://console.cloud.google.com
- [ ] Create new project (or select existing)
- [ ] Write down project name: _______________

### Enable APIs
- [ ] Click "APIs & Services" → "Library"
- [ ] Search "Google Sheets API" → Enable
- [ ] Search "Google Drive API" → Enable

### Create Service Account
- [ ] Go to "IAM & Admin" → "Service Accounts"
- [ ] Click "Create Service Account"
- [ ] Enter name: _______________
- [ ] Click "Create and Continue"
- [ ] Role: Select "Editor"
- [ ] Click "Done"

### Download Credentials
- [ ] Click on the service account you created
- [ ] Go to "Keys" tab
- [ ] Click "Add Key" → "Create New Key"
- [ ] Choose JSON format
- [ ] Download file
- [ ] Rename to `credentials.json`
- [ ] Place in same folder as tracker scripts

### Share Your Sheet
- [ ] Open your Google Sheet
- [ ] Click "Share" button
- [ ] Find service account email in `credentials.json`
  (Look for "client_email": "xxx@xxx.iam.gserviceaccount.com")
- [ ] Paste email in share box
- [ ] Give "Editor" access
- [ ] Uncheck "Notify people"
- [ ] Click "Share"

---

## Part 2: Install Python Packages

- [ ] Open terminal/command prompt
- [ ] Navigate to tracker folder
- [ ] Run: `pip install -r requirements.txt`
- [ ] Wait for installation to complete
- [ ] Check for errors (if any, copy and search online)

---

## Part 3: Configure Tracker

### Edit social_media_tracker.py
- [ ] Open `social_media_tracker.py` in text editor
- [ ] Find line: `SPREADSHEET_URL = 'YOUR_GOOGLE_SHEET_URL_HERE'`
- [ ] Replace with your actual Google Sheet URL
- [ ] Find line: `INSTAGRAM_USERNAME = 'your_instagram_username'`
- [ ] Replace with Instagram username to track (without @)
- [ ] Find line: `TIKTOK_USERNAME = 'your_tiktok_username'`
- [ ] Replace with TikTok username (or leave as is if not tracking TikTok)
- [ ] Save file

Example:
```python
SPREADSHEET_URL = 'https://docs.google.com/spreadsheets/d/ABC123/edit'
INSTAGRAM_USERNAME = 'cristiano'
TIKTOK_USERNAME = 'khaby.lame'
```

---

## Part 4: First Run

- [ ] Open terminal/command prompt
- [ ] Navigate to tracker folder
- [ ] Run: `python social_media_tracker.py`
- [ ] Watch for success messages
- [ ] Check your Google Sheet for data
- [ ] Verify data looks correct

### If it works:
- [ ] 🎉 Celebrate! You're tracking social media views!
- [ ] Move to Part 5 (Automation)

### If it doesn't work:
- [ ] Check error message
- [ ] Common fixes:
  - [ ] Verify credentials.json is in correct folder
  - [ ] Confirm sheet is shared with service account
  - [ ] Check username is correct (no @ symbol)
  - [ ] Ensure account is public
  - [ ] Try different username to test

---

## Part 5: Automation (Choose One)

### Option A: Use Scheduler Script (Easiest)
- [ ] Open `scheduler.py` in text editor
- [ ] Update `SPREADSHEET_URL`, usernames, and interval
- [ ] Save file
- [ ] Run: `python scheduler.py`
- [ ] Leave terminal open (minimize it)
- [ ] Will run automatically every X hours

### Option B: Cron Job (Linux/Mac)
- [ ] Open terminal
- [ ] Run: `crontab -e`
- [ ] Add line: `0 */6 * * * cd /path/to/tracker && python social_media_tracker.py`
- [ ] Replace `/path/to/tracker` with your actual path
- [ ] Save and exit
- [ ] Runs automatically in background

### Option C: Task Scheduler (Windows)
- [ ] Open Task Scheduler
- [ ] Click "Create Basic Task"
- [ ] Name: "Social Media Tracker"
- [ ] Trigger: Choose frequency (daily, hourly, etc.)
- [ ] Action: "Start a program"
- [ ] Program: `python`
- [ ] Arguments: `C:\path\to\social_media_tracker.py`
- [ ] Replace path with your actual path
- [ ] Finish setup

### Option D: GitHub Actions (Cloud - No Computer Needed)
- [ ] Create GitHub account (if needed)
- [ ] Create new repository
- [ ] Upload all tracker files
- [ ] Create folder: `.github/workflows/`
- [ ] Move `github_actions_workflow.yml` to that folder
- [ ] Rename to `tracker.yml`
- [ ] Go to Settings → Secrets and variables → Actions
- [ ] Add secrets:
  - [ ] `GOOGLE_CREDENTIALS` = full content of credentials.json
  - [ ] `SPREADSHEET_URL` = your sheet URL
  - [ ] `INSTAGRAM_USERNAMES` = cristiano,leomessi
  - [ ] `TIKTOK_USERNAMES` = khaby.lame
- [ ] Push to GitHub
- [ ] Check Actions tab to see it running

---

## Part 6: Verification

- [ ] Wait for next scheduled run
- [ ] Check Google Sheet for new data
- [ ] Verify timestamps are updating
- [ ] Confirm views are being tracked

---

## Part 7: Customization (Optional)

- [ ] Add more accounts to track
- [ ] Change update frequency
- [ ] Create summary dashboard
- [ ] Add data visualizations in Google Sheets
- [ ] Set up email notifications

---

## ✅ Final Checklist

- [ ] Google Sheet created and shared ✓
- [ ] Credentials downloaded and placed ✓
- [ ] Python packages installed ✓
- [ ] Tracker configured ✓
- [ ] First test run successful ✓
- [ ] Automation setup complete ✓
- [ ] Data updating automatically ✓

---

## 📊 Expected Results

You should see:
- ✅ New rows added to Google Sheet
- ✅ Video views tracked
- ✅ Timestamps showing when checked
- ✅ Links to actual posts
- ✅ Automatic updates

---

## 🆘 Troubleshooting

### Error: "No module named 'gspread'"
**Fix**: Run `pip install -r requirements.txt`

### Error: "Invalid credentials"
**Fix**: 
1. Check credentials.json is in correct location
2. Verify sheet is shared with service account email

### Error: "Login required"
**Fix**: 
1. Verify username is correct (without @)
2. Check if account is public
3. Try a different account

### No data appearing
**Fix**:
1. Check username spelling
2. Ensure account is public
3. Verify internet connection
4. Try running again

### "Rate limited"
**Fix**:
1. Wait a few minutes
2. Increase delays between requests
3. Reduce frequency of checks

---

## 📝 Notes

Date completed: __________
Accounts tracking: __________
Update frequency: __________
Any issues: __________

---

**🎉 Congratulations! Your social media tracker is now live!**

Save this checklist for future reference or when adding new accounts.
