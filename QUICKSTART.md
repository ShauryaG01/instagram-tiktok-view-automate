# Quick Start Guide - 5 Minutes Setup

Get your Instagram/TikTok views tracking in Google Sheets in 5 minutes!

## ⚡ Steps

### 1️⃣ Google Sheets Setup (2 minutes)

1. Create a [new Google Sheet](https://sheets.google.com)
2. Go to [Google Cloud Console](https://console.cloud.google.com)
3. Create a new project
4. Enable **Google Sheets API** and **Google Drive API**
5. Create a **Service Account** (IAM & Admin > Service Accounts)
6. Download the JSON key → rename to `credentials.json`
7. Copy the service account email from the JSON file
8. **Share your Google Sheet** with that email (Editor access)

### 2️⃣ Install & Configure (1 minute)

```bash
# Install dependencies
pip install -r requirements.txt

# Edit social_media_tracker.py
# Replace these 3 lines:
SPREADSHEET_URL = 'YOUR_SHEET_URL_HERE'
INSTAGRAM_USERNAME = 'cristiano'  # Your Instagram username
TIKTOK_USERNAME = 'khaby.lame'    # Your TikTok username
```

### 3️⃣ Run (30 seconds)

```bash
python social_media_tracker.py
```

Check your Google Sheet - data should appear!

### 4️⃣ Automate (1 minute)

**Option A: Run every 6 hours on your computer**
```bash
python scheduler.py
```

**Option B: Use GitHub Actions (free, runs in cloud)**
1. Create a GitHub repo
2. Copy `.github_workflows_tracker.yml` to `.github/workflows/tracker.yml`
3. Add secrets in GitHub (Settings > Secrets):
   - `GOOGLE_CREDENTIALS` = content of credentials.json
   - `SPREADSHEET_URL` = your sheet URL
   - `INSTAGRAM_USERNAMES` = cristiano,leomessi
   - `TIKTOK_USERNAMES` = khaby.lame

**Option C: Cron (Linux/Mac)**
```bash
crontab -e
# Add: 0 */6 * * * cd /path/to/tracker && python social_media_tracker.py
```

## 📊 What You Get

Your Google Sheet will have:
- Platform (Instagram/TikTok)
- Username
- Post URL (clickable)
- Views count
- Likes, Comments
- Timestamp
- Auto-updates every X hours

## 🆘 Troubleshooting

**"Login required" error**
→ Account might be private or rate-limited. Try different account or add delays.

**"Invalid credentials"**
→ Make sure you shared the sheet with the service account email.

**No data appearing**
→ Check username is correct (without @), account is public.

## 🎯 Next Steps

- Track multiple accounts: Edit `scheduler.py`
- Customize update frequency: Change `UPDATE_INTERVAL_HOURS`
- Add visualizations: Use Google Sheets charts
- Read full documentation: See `README.md`

---

That's it! Your tracking system is live. 🚀
