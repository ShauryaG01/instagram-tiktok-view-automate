# 📦 Social Media Views Tracker - Complete Package

Your complete solution for tracking Instagram and TikTok video views automatically in Google Sheets!

## 🎯 What This Does

Automatically fetches video views from Instagram and TikTok accounts and updates a Google Sheet with:
- Video views count
- Likes and comments
- Post URLs
- Timestamps
- Historical tracking
- Automatic updates (hourly/daily)

## 📁 Files Included

### Core Files
1. **social_media_tracker.py** - Main tracker script
   - Fetches Instagram data (works out of the box)
   - Framework for TikTok data
   - Updates Google Sheets automatically

2. **scheduler.py** - Automated scheduling
   - Runs tracker at intervals (hourly/daily)
   - Handles multiple accounts
   - Keeps running in background

3. **examples.py** - Example usage scripts
   - Test your connection
   - Multiple usage examples
   - Copy and modify as needed

### Documentation
4. **QUICKSTART.md** - 5-minute setup guide
   - Fastest way to get started
   - Step-by-step instructions
   - Perfect for beginners

5. **README.md** - Complete documentation
   - Detailed setup instructions
   - Scheduling options (cron, Task Scheduler, GitHub Actions)
   - Troubleshooting guide
   - Advanced configuration

### Configuration Files
6. **requirements.txt** - Python dependencies
   - Lists all required packages
   - Run: `pip install -r requirements.txt`

7. **.env.example** - Environment variables template
   - Copy to `.env` and fill in your values
   - Keeps secrets out of code

8. **.gitignore** - Git ignore file
   - Protects credentials
   - Prevents committing sensitive files

9. **github_actions_workflow.yml** - Cloud automation
   - Free automated tracking in GitHub
   - Runs without your computer
   - Copy to `.github/workflows/tracker.yml`

## 🚀 Quick Start (Choose One)

### Option 1: Fastest Setup (5 minutes)
```bash
1. Follow QUICKSTART.md
2. Run: pip install -r requirements.txt
3. Edit social_media_tracker.py (3 lines)
4. Run: python social_media_tracker.py
```

### Option 2: With Automation (10 minutes)
```bash
1. Follow QUICKSTART.md steps
2. Run: python scheduler.py
   (Keeps running and updates automatically)
```

### Option 3: Cloud-Based (Free, No Server)
```bash
1. Create GitHub repository
2. Upload all files
3. Add secrets in GitHub Settings
4. Runs automatically in the cloud
   (See github_actions_workflow.yml)
```

## 📊 What Your Google Sheet Will Look Like

| Platform | Username | Post URL | Views | Likes | Comments | Posted At | Last Checked |
|----------|----------|----------|-------|-------|----------|-----------|--------------|
| Instagram | cristiano | [link] | 1.2M | 150K | 5K | 2024-01-01 | 2024-01-02 |
| Instagram | cristiano | [link] | 980K | 120K | 3K | 2024-01-02 | 2024-01-02 |
| TikTok | khaby.lame | [link] | 5.5M | 800K | 12K | 2024-01-01 | 2024-01-02 |

## 🔧 Setup Requirements

### Software
- Python 3.8+ (download from python.org)
- pip (comes with Python)

### Google Setup (Free)
- Google account
- Google Sheet (free)
- Google Cloud project (free tier)
- Service account credentials

### Accounts to Track
- Instagram: Public accounts work immediately
- TikTok: Requires additional setup (see README.md)

## ✨ Features

✅ **Instagram**
- Video views tracking
- Likes and comments
- Automatic updates
- Multiple accounts
- Works with public accounts

✅ **TikTok**
- Framework included
- Requires API setup or scraping
- See README.md for options

✅ **Google Sheets**
- Automatic data updates
- Historical tracking
- Clickable URLs
- Formatted tables
- Multiple worksheets

✅ **Automation**
- Hourly/daily updates
- Multiple scheduling options
- Cloud-based (free with GitHub)
- Or run on your computer

✅ **Security**
- Credentials protected
- Environment variables
- .gitignore included
- Best practices followed

## 📱 Customization

### Track Different Accounts
Edit `scheduler.py`:
```python
INSTAGRAM_USERNAMES = ['account1', 'account2', 'account3']
TIKTOK_USERNAMES = ['tiktok1', 'tiktok2']
```

### Change Update Frequency
Edit `scheduler.py`:
```python
UPDATE_INTERVAL_HOURS = 6  # Change to 1, 12, 24, etc.
```

### Multiple Sheets
Edit `social_media_tracker.py`:
```python
tracker.update_google_sheet(data, sheet_name='My Custom Sheet')
```

## 🆘 Need Help?

1. **Start with**: QUICKSTART.md (simplest guide)
2. **Problems?**: README.md (troubleshooting section)
3. **Examples**: examples.py (working code samples)

## 📈 Use Cases

- **Personal**: Track your own social media growth
- **Business**: Monitor competitor accounts
- **Agency**: Track client accounts
- **Research**: Collect data for analysis
- **Reporting**: Generate automatic reports

## ⚙️ Scheduling Options Summary

| Method | Where | Cost | Setup Time |
|--------|-------|------|------------|
| scheduler.py | Your computer | Free | 2 min |
| Cron | Linux/Mac | Free | 3 min |
| Task Scheduler | Windows | Free | 5 min |
| GitHub Actions | Cloud | Free | 10 min |
| Cloud Functions | AWS/GCP | Free tier | 15 min |

## 🔐 Important Notes

⚠️ **Security**
- Never commit `credentials.json` to Git
- Use `.env` for sensitive data
- Keep service account credentials safe

⚠️ **Rate Limits**
- Instagram: Be respectful, add delays
- TikTok: Follow API guidelines
- Google Sheets: 300 requests/minute (free tier)

⚠️ **Terms of Service**
- Use responsibly
- Respect platform terms
- Don't scrape private content

## 🎓 Learning Path

1. **Beginner**: Use QUICKSTART.md → Run social_media_tracker.py
2. **Intermediate**: Set up scheduler.py → Customize tracking
3. **Advanced**: Deploy with GitHub Actions → Multi-account tracking

## 🔄 Updates & Maintenance

- Check for Instagram library updates: `pip install --upgrade instaloader`
- Rotate service account keys periodically
- Monitor Google Sheets quota usage
- Review tracked data regularly

## 📞 Support Resources

- **Google Sheets API**: https://developers.google.com/sheets/api
- **Instaloader Docs**: https://instaloader.github.io/
- **TikTok API**: https://developers.tiktok.com/
- **Python Schedule**: https://schedule.readthedocs.io/

## 🎉 You're Ready!

Everything you need is in this package. Start with QUICKSTART.md and you'll be tracking views in 5 minutes!

---

**Created with ❤️ for automated social media tracking**

Need help? Read QUICKSTART.md first, then README.md for detailed instructions.
