#!/usr/bin/env python3
"""
Example usage script for Social Media Tracker
Run this after setting up credentials.json and your spreadsheet
"""

from social_media_tracker import SocialMediaTracker

def example_single_account():
    """Example: Track a single Instagram account"""
    print("\n--- Example 1: Single Account ---")
    
    tracker = SocialMediaTracker(
        spreadsheet_url='YOUR_GOOGLE_SHEET_URL',
        credentials_file='credentials.json'
    )
    
    # Track one Instagram account
    tracker.run_tracking(instagram_username='cristiano')


def example_multiple_accounts():
    """Example: Track multiple accounts"""
    print("\n--- Example 2: Multiple Accounts ---")
    
    tracker = SocialMediaTracker(
        spreadsheet_url='YOUR_GOOGLE_SHEET_URL',
        credentials_file='credentials.json'
    )
    
    # List of accounts to track
    instagram_accounts = ['cristiano', 'leomessi', 'selenagomez']
    tiktok_accounts = ['khaby.lame']
    
    # Track all Instagram accounts
    for username in instagram_accounts:
        print(f"\nTracking Instagram: @{username}")
        tracker.run_tracking(instagram_username=username)
    
    # Track all TikTok accounts
    for username in tiktok_accounts:
        print(f"\nTracking TikTok: @{username}")
        tracker.run_tracking(tiktok_username=username)


def example_with_summary():
    """Example: Create tracking data with summary dashboard"""
    print("\n--- Example 3: With Summary Dashboard ---")
    
    tracker = SocialMediaTracker(
        spreadsheet_url='YOUR_GOOGLE_SHEET_URL',
        credentials_file='credentials.json'
    )
    
    # Create summary sheet
    tracker.create_summary_sheet()
    
    # Run tracking
    tracker.run_tracking(
        instagram_username='cristiano',
        tiktok_username='khaby.lame'
    )


def example_custom_sheet_names():
    """Example: Use custom sheet names for different purposes"""
    print("\n--- Example 4: Custom Sheet Names ---")
    
    tracker = SocialMediaTracker(
        spreadsheet_url='YOUR_GOOGLE_SHEET_URL',
        credentials_file='credentials.json'
    )
    
    # Fetch data
    ig_data = tracker.fetch_instagram_data('cristiano')
    
    # Update to custom sheet name
    tracker.update_google_sheet(ig_data, sheet_name='Cristiano Tracking')


def example_testing_connection():
    """Example: Test your Google Sheets connection"""
    print("\n--- Example 5: Test Connection ---")
    
    try:
        tracker = SocialMediaTracker(
            spreadsheet_url='YOUR_GOOGLE_SHEET_URL',
            credentials_file='credentials.json'
        )
        
        print("✓ Connection successful!")
        print("✓ You're ready to start tracking")
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        print("\nTroubleshooting steps:")
        print("1. Make sure credentials.json exists")
        print("2. Check if you shared the sheet with the service account email")
        print("3. Verify the spreadsheet URL is correct")


if __name__ == '__main__':
    print("=" * 60)
    print("Social Media Tracker - Examples")
    print("=" * 60)
    
    # Uncomment the example you want to run:
    
    # example_testing_connection()
    # example_single_account()
    # example_multiple_accounts()
    # example_with_summary()
    # example_custom_sheet_names()
    
    print("\n💡 Tip: Edit this file to uncomment the example you want to run")
    print("=" * 60)
