# Social Media Views Tracker - Setup Guide

Track Instagram and TikTok video views automatically and update them to Google Sheets daily/hourly.

## 📋 Features

- ✅ Fetch Instagram posts and video views
- ✅ Track TikTok videos (requires additional setup)
- ✅ Automatic Google Sheets updates
- ✅ Historical data tracking
- ✅ Schedulable (hourly/daily updates)
- ✅ Support for multiple accounts

## 🚀 Quick Start

### Step 1: Google Sheets Setup

1. **Create a Google Sheet**
   - Go to [Google Sheets](https://sheets.google.com)
   - Create a new spreadsheet
   - Copy the URL (you'll need this later)

2. **Set up Google Cloud Project**
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create a new project (or select existing)
   - Enable the following APIs:
     - Google Sheets API
     - Google Drive API

3. **Create Service Account**
   - In Google Cloud Console, go to "IAM & Admin" > "Service Accounts"
   - Click "Create Service Account"
   - Name it (e.g., "social-media-tracker")
   - Click "Create and Continue"
   - Grant it "Editor" role
   - Click "Done"

4. **Download Credentials**
   - Click on the service account you just created
   - Go to "Keys" tab
   - Click "Add Key" > "Create New Key"
   - Choose JSON format
   - Download the file and rename it to `credentials.json`
   - Place it in the same folder as `social_media_tracker.py`

5. **Share Your Spreadsheet**
   - Open your Google Sheet
   - Click "Share"
   - Add the service account email (found in credentials.json under "client_email")
   - Give it "Editor" permissions

### Step 2: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt
```

### Step 3: Configure the Script

Edit `social_media_tracker.py` and update these lines:

```python
SPREADSHEET_URL = 'YOUR_GOOGLE_SHEET_URL_HERE'  # Paste your sheet URL
INSTAGRAM_USERNAME = 'cristiano'  # Instagram username (without @)
TIKTOK_USERNAME = 'khaby.lame'   # TikTok username (without @)
```

### Step 4: Run the Script

```bash
python social_media_tracker.py
```

## 📅 Scheduling Automatic Updates

### Option 1: Using Cron (Linux/Mac)

```bash
# Open crontab editor
crontab -e

# Add one of these lines:

# Run every hour
0 * * * * cd /path/to/your/script && python social_media_tracker.py

# Run every day at 9 AM
0 9 * * * cd /path/to/your/script && python social_media_tracker.py

# Run every 6 hours
0 */6 * * * cd /path/to/your/script && python social_media_tracker.py
```

### Option 2: Using Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, hourly, etc.)
4. Action: Start a program
5. Program: `python`
6. Arguments: `path\to\social_media_tracker.py`

### Option 3: Using GitHub Actions (Free Cloud Option)

Create `.github/workflows/tracker.yml`:

```yaml
name: Social Media Tracker

on:
  schedule:
    # Run every 6 hours
    - cron: '0 */6 * * *'
  workflow_dispatch: # Allow manual trigger

jobs:
  track:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tracker
      env:
        GOOGLE_CREDENTIALS: ${{ secrets.GOOGLE_CREDENTIALS }}
      run: |
        echo "$GOOGLE_CREDENTIALS" > credentials.json
        python social_media_tracker.py
```

Store your `credentials.json` content in GitHub Secrets as `GOOGLE_CREDENTIALS`.

### Option 4: Using Cloud Functions

**Google Cloud Functions / AWS Lambda / Azure Functions**
- Upload your script
- Set up scheduled triggers
- Great for hands-off automation

## 📊 Google Sheet Structure

The script creates sheets with this structure:

### "Social Media Data" Sheet
| Platform | Username | Post URL | Posted At | Views | Likes | Comments | Caption | Is Video | Last Checked |
|----------|----------|----------|-----------|-------|-------|----------|---------|----------|--------------|
| Instagram | user123 | url | 2024-01-01 | 1500 | 120 | 45 | Caption... | Yes | 2024-01-02 10:00 |

### "Summary Dashboard" Sheet
- Total posts tracked
- Total views across platforms
- Average engagement
- Last update timestamp

## 🔧 Advanced Configuration

### Tracking Multiple Accounts

```python
accounts = [
    {'platform': 'instagram', 'username': 'account1'},
    {'platform': 'instagram', 'username': 'account2'},
    {'platform': 'tiktok', 'username': 'account3'},
]

for account in accounts:
    if account['platform'] == 'instagram':
        tracker.run_tracking(instagram_username=account['username'])
    elif account['platform'] == 'tiktok':
        tracker.run_tracking(tiktok_username=account['username'])
```

### Using Environment Variables

Create a `.env` file:

```env
SPREADSHEET_URL=https://docs.google.com/spreadsheets/d/YOUR_ID/edit
INSTAGRAM_USERNAME=your_username
TIKTOK_USERNAME=your_username
```

Update script to use:

```python
from dotenv import load_dotenv
load_dotenv()

SPREADSHEET_URL = os.getenv('SPREADSHEET_URL')
INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME')
```

## 🎯 TikTok Setup (Additional Steps Required)

Instagram works out of the box with public accounts. TikTok requires additional setup:

### Option 1: TikTok Official API
1. Apply for [TikTok Developer Account](https://developers.tiktok.com/)
2. Create an app
3. Request access to Display API or Research API
4. Use official endpoints

### Option 2: Unofficial TikTokApi Library

```bash
pip install TikTokApi
playwright install
```

Add to script:
```python
from TikTokApi import TikTokApi

async def fetch_tiktok_with_api(username):
    async with TikTokApi() as api:
        user = api.user(username)
        async for video in user.videos():
            print(f"Views: {video.stats['playCount']}")
```

### Option 3: Web Scraping with Selenium

```bash
pip install selenium webdriver-manager
```

More robust but slower approach.

## 🐛 Troubleshooting

### Common Issues

**"Login required" error for Instagram**
- Instagram may require login for some accounts
- Use `instaloader.Instaloader()` with login:
  ```python
  L = instaloader.Instaloader()
  L.login(username, password)
  ```

**Rate limiting**
- Instagram: Add delays between requests (already included)
- TikTok: Use official API or respect rate limits

**Google Sheets quota exceeded**
- Free tier: 300 read/write requests per minute
- Batch operations when possible

**Missing data**
- Check if accounts are public
- Verify usernames are correct (without @)

## 📈 Data Visualization

Your Google Sheet can create charts automatically:
1. Select your data range
2. Insert > Chart
3. Choose line chart to track views over time
4. Create dashboard with multiple charts

## 🔐 Security Best Practices

- ✅ Never commit `credentials.json` to Git
- ✅ Add to `.gitignore`:
  ```
  credentials.json
  .env
  __pycache__/
  ```
- ✅ Use environment variables for sensitive data
- ✅ Rotate service account keys periodically

## 📝 License

Feel free to use and modify for your needs!

## 🆘 Support

For issues with:
- Google Sheets API: [Google Sheets API Docs](https://developers.google.com/sheets/api)
- Instagram: [Instaloader Docs](https://instaloader.github.io/)
- TikTok API: [TikTok Developer Portal](https://developers.tiktok.com/)
# instagram-tiktok-view-automate
