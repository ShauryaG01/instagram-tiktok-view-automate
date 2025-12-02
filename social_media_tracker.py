#!/usr/bin/env python3
"""
Social Media Views Tracker
Automatically fetches video views from Instagram and TikTok and updates Google Sheets
"""

import os
import json
from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
import instaloader
import requests
from time import sleep

class SocialMediaTracker:
    def __init__(self, spreadsheet_url, credentials_file='credentials.json'):
        """
        Initialize the tracker with Google Sheets credentials
        
        Args:
            spreadsheet_url: URL of your Google Sheet
            credentials_file: Path to your Google service account JSON file
        """
        # Set up Google Sheets connection
        self.scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        
        try:
            self.creds = Credentials.from_service_account_file(
                credentials_file, 
                scopes=self.scopes
            )
            self.client = gspread.authorize(self.creds)
            self.sheet = self.client.open_by_url(spreadsheet_url)
            print("✓ Connected to Google Sheets")
        except Exception as e:
            print(f"✗ Error connecting to Google Sheets: {e}")
            raise
        
        # Initialize Instagram loader
        self.ig_loader = instaloader.Instaloader()
        
    def fetch_instagram_data(self, username):
        """
        Fetch Instagram profile and recent posts data
        
        Args:
            username: Instagram username (without @)
            
        Returns:
            List of dictionaries containing post data
        """
        print(f"\nFetching Instagram data for @{username}...")
        
        try:
            profile = instaloader.Profile.from_username(
                self.ig_loader.context, 
                username
            )
            
            posts_data = []
            # Get recent posts (last 12)
            for post in profile.get_posts():
                if len(posts_data) >= 12:  # Limit to recent posts
                    break
                    
                post_data = {
                    'platform': 'Instagram',
                    'username': username,
                    'post_url': f"https://www.instagram.com/p/{post.shortcode}/",
                    'timestamp': post.date_utc.strftime('%Y-%m-%d %H:%M:%S'),
                    'views': post.video_view_count if post.is_video else 'N/A',
                    'likes': post.likes,
                    'comments': post.comments,
                    'caption': post.caption[:100] if post.caption else '',
                    'is_video': post.is_video,
                    'checked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                posts_data.append(post_data)
                sleep(2)  # Be nice to Instagram's servers
                
            print(f"✓ Fetched {len(posts_data)} Instagram posts")
            return posts_data
            
        except Exception as e:
            print(f"✗ Error fetching Instagram data: {e}")
            return []
    
    def fetch_tiktok_data(self, username):
        """
        Fetch TikTok data using web scraping approach
        Note: This is a basic implementation. For production, consider using TikTok API
        
        Args:
            username: TikTok username (without @)
            
        Returns:
            List of dictionaries containing video data
        """
        print(f"\nFetching TikTok data for @{username}...")
        
        # Note: Direct TikTok API requires approval
        # This is a placeholder for the structure
        # You'll need to implement either:
        # 1. Official TikTok API (requires approval)
        # 2. Third-party libraries like TikTokApi
        # 3. Web scraping with Selenium/Playwright
        
        print("⚠ TikTok fetching requires additional setup (see README)")
        print("  Options:")
        print("  1. Apply for TikTok Developer API access")
        print("  2. Use unofficial TikTokApi library")
        print("  3. Use web scraping with Selenium")
        
        return []
    
    def update_google_sheet(self, posts_data, sheet_name='Social Media Data'):
        """
        Update Google Sheet with fetched data
        
        Args:
            posts_data: List of post data dictionaries
            sheet_name: Name of the worksheet to update
        """
        if not posts_data:
            print("No data to update")
            return
            
        print(f"\nUpdating Google Sheet: {sheet_name}...")
        
        try:
            # Try to get existing worksheet or create new one
            try:
                worksheet = self.sheet.worksheet(sheet_name)
            except gspread.exceptions.WorksheetNotFound:
                worksheet = self.sheet.add_worksheet(
                    title=sheet_name, 
                    rows=1000, 
                    cols=20
                )
                
            # Set up headers if sheet is empty
            if worksheet.row_count == 0 or worksheet.acell('A1').value is None:
                headers = [
                    'Platform', 'Username', 'Post URL', 'Posted At', 
                    'Views', 'Likes', 'Comments', 'Caption', 
                    'Is Video', 'Last Checked'
                ]
                worksheet.update('A1:J1', [headers])
                # Format header row
                worksheet.format('A1:J1', {
                    'textFormat': {'bold': True},
                    'backgroundColor': {'red': 0.8, 'green': 0.8, 'blue': 0.8}
                })
            
            # Prepare data rows
            rows = []
            for post in posts_data:
                row = [
                    post.get('platform', ''),
                    post.get('username', ''),
                    post.get('post_url', ''),
                    post.get('timestamp', ''),
                    str(post.get('views', '')),
                    str(post.get('likes', '')),
                    str(post.get('comments', '')),
                    post.get('caption', ''),
                    'Yes' if post.get('is_video') else 'No',
                    post.get('checked_at', '')
                ]
                rows.append(row)
            
            # Append new data
            if rows:
                worksheet.append_rows(rows)
                print(f"✓ Added {len(rows)} rows to Google Sheet")
            
        except Exception as e:
            print(f"✗ Error updating Google Sheet: {e}")
    
    def create_summary_sheet(self):
        """
        Create a summary dashboard in a separate sheet
        """
        try:
            summary_sheet = self.sheet.add_worksheet(
                title='Summary Dashboard', 
                rows=100, 
                cols=10
            )
            
            # Add summary formulas and structure
            headers = ['Metric', 'Instagram', 'TikTok', 'Total']
            summary_sheet.update('A1:D1', [headers])
            
            metrics = [
                ['Total Posts', '', '', ''],
                ['Total Views', '', '', ''],
                ['Total Likes', '', '', ''],
                ['Average Views per Post', '', '', ''],
                ['Last Updated', '', '', '']
            ]
            summary_sheet.update('A2:D6', metrics)
            
            print("✓ Created summary dashboard")
            
        except gspread.exceptions.WorksheetNotFound:
            print("Summary sheet already exists")
        except Exception as e:
            print(f"✗ Error creating summary sheet: {e}")

    def run_tracking(self, instagram_username=None, tiktok_username=None):
        """
        Run the complete tracking process
        
        Args:
            instagram_username: Instagram username to track
            tiktok_username: TikTok username to track
        """
        print("=" * 60)
        print("Starting Social Media Tracking...")
        print("=" * 60)
        
        all_posts_data = []
        
        if instagram_username:
            ig_data = self.fetch_instagram_data(instagram_username)
            all_posts_data.extend(ig_data)
        
        if tiktok_username:
            tt_data = self.fetch_tiktok_data(tiktok_username)
            all_posts_data.extend(tt_data)
        
        if all_posts_data:
            self.update_google_sheet(all_posts_data)
            print("\n" + "=" * 60)
            print("✓ Tracking completed successfully!")
            print("=" * 60)
        else:
            print("\n⚠ No data was fetched")


def main():
    """
    Main function to run the tracker
    """
    # Configuration
    SPREADSHEET_URL = 'https://docs.google.com/spreadsheets/d/1ZyKVgwGAfyaRbDfx8TdwHnBrotRpZfZm5iiCeNvPckA'
    INSTAGRAM_USERNAME = 'shauryag.mensa'  # without @
    TIKTOK_USERNAME = 'shilaahaneesa'  # without @
    
    # Initialize tracker
    tracker = SocialMediaTracker(
        spreadsheet_url=SPREADSHEET_URL,
        credentials_file='credentials.json'
    )
    
    # Run tracking
    tracker.run_tracking(
        instagram_username=INSTAGRAM_USERNAME,
        tiktok_username=TIKTOK_USERNAME
    )


if __name__ == '__main__':
    main()
