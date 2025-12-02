#!/usr/bin/env python3
"""
Automated Scheduler for Social Media Tracker
Runs the tracker at specified intervals
"""

import schedule
import time
from datetime import datetime
from social_media_tracker import SocialMediaTracker
import os

# Configuration
SPREADSHEET_URL = os.getenv('SPREADSHEET_URL', 'YOUR_GOOGLE_SHEET_URL_HERE')
INSTAGRAM_USERNAMES = ['cristiano', 'leomessi']  # Add multiple accounts
TIKTOK_USERNAMES = ['khaby.lame']  # Add multiple accounts
UPDATE_INTERVAL_HOURS = 6  # How often to update

def run_tracker():
    """Run the tracker for all configured accounts"""
    print(f"\n{'='*60}")
    print(f"Scheduled run started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    try:
        tracker = SocialMediaTracker(
            spreadsheet_url=SPREADSHEET_URL,
            credentials_file='credentials.json'
        )
        
        # Track Instagram accounts
        for username in INSTAGRAM_USERNAMES:
            print(f"\n--- Tracking Instagram: @{username} ---")
            tracker.run_tracking(instagram_username=username)
            time.sleep(5)  # Small delay between accounts
        
        # Track TikTok accounts
        for username in TIKTOK_USERNAMES:
            print(f"\n--- Tracking TikTok: @{username} ---")
            tracker.run_tracking(tiktok_username=username)
            time.sleep(5)  # Small delay between accounts
        
        print(f"\n{'='*60}")
        print(f"✓ Scheduled run completed successfully!")
        print(f"{'='*60}\n")
        
    except Exception as e:
        print(f"\n✗ Error during scheduled run: {e}")
        print(f"Next attempt in {UPDATE_INTERVAL_HOURS} hours\n")

def main():
    """Main scheduler function"""
    print("🚀 Social Media Tracker Scheduler Started")
    print(f"Update interval: Every {UPDATE_INTERVAL_HOURS} hours")
    print(f"Tracking {len(INSTAGRAM_USERNAMES)} Instagram account(s)")
    print(f"Tracking {len(TIKTOK_USERNAMES)} TikTok account(s)")
    print("\nPress Ctrl+C to stop\n")
    
    # Run immediately on start
    run_tracker()
    
    # Schedule recurring runs
    schedule.every(UPDATE_INTERVAL_HOURS).hours.do(run_tracker)
    
    # Keep the script running
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Scheduler stopped by user")
    except Exception as e:
        print(f"\n\n✗ Scheduler error: {e}")
