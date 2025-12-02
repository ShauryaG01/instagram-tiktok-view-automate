#!/usr/bin/env python3
"""
Enhanced Social Media Views Tracker with TikTok Support
Automatically fetches video views from Instagram and TikTok and updates Google Sheets
"""

import os
import json
from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
import instaloader
from time import sleep
import asyncio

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
    
    async def fetch_tiktok_data_async(self, username):
        """
        Fetch TikTok data using TikTokApi library
        
        Args:
            username: TikTok username (without @)
            
        Returns:
            List of dictionaries containing video data
        """
        print(f"\nFetching TikTok data for @{username}...")
        
        try:
            from TikTokApi import TikTokApi
            
            posts_data = []
            
            async with TikTokApi() as api:
                await api.create_sessions(ms_tokens=[None], num_sessions=1, sleep_after=3)
                
                user = api.user(username)
                
                video_count = 0
                async for video in user.videos(count=12):
                    if video_count >= 12:
                        break
                    
                    post_data = {
                        'platform': 'TikTok',
                        'username': username,
                        'post_url': f"https://www.tiktok.com/@{username}/video/{video.id}",
                        'timestamp': datetime.fromtimestamp(video.create_time).strftime('%Y-%m-%d %H:%M:%S'),
                        'views': video.stats.get('playCount', 0),
                        'likes': video.stats.get('diggCount', 0),
                        'comments': video.stats.get('commentCount', 0),
                        'caption': video.desc[:100] if hasattr(video, 'desc') else '',
                        'is_video': True,
                        'checked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
                    posts_data.append(post_data)
                    video_count += 1
                    
            print(f"✓ Fetched {len(posts_data)} TikTok videos")
            return posts_data
            
        except ImportError:
            print("⚠ TikTokApi not installed. Run: pip install TikTokApi")
            print("⚠ Also run: playwright install")
            return []
        except Exception as e:
            print(f"✗ Error fetching TikTok data: {e}")
            print("Note: TikTok may block automated requests. Try again later.")
            return []
    
    def fetch_tiktok_data(self, username):
        """
        Synchronous wrapper for async TikTok fetching
        """
        try:
            return asyncio.run(self.fetch_tiktok_data_async(username))
        except Exception as e:
            print(f"✗ Error in TikTok fetching: {e}")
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
    Main function to run the tracker - SUPPORTS MULTIPLE ACCOUNTS
    """
    # Configuration
    SPREADSHEET_URL = 'https://docs.google.com/spreadsheets/d/1ZyKVgwGAfyaRbDfx8TdwHnBrotRpZfZm5iiCeNvPckA'
    
    # Multiple Instagram accounts
    INSTAGRAM_USERNAMES = [
        'shauryag.mensa',
        'bhavi.talks',
        # Add more accounts here
    ]
    
    # Multiple TikTok accounts
    TIKTOK_USERNAMES = [
        'shilaahaneesa',
        'shaurya2844',
        # Add more accounts here
    ]
    
    # Initialize tracker
    tracker = SocialMediaTracker(
        spreadsheet_url=SPREADSHEET_URL,
        credentials_file='credentials.json'
    )
    
    # Track all Instagram accounts
    for username in INSTAGRAM_USERNAMES:
        print(f"\n--- Processing Instagram: @{username} ---")
        try:
            tracker.run_tracking(instagram_username=username)
            sleep(5)  # Delay between accounts
        except Exception as e:
            print(f"Error tracking @{username}: {e}")
    
    # Track all TikTok accounts
    for username in TIKTOK_USERNAMES:
        print(f"\n--- Processing TikTok: @{username} ---")
        try:
            tracker.run_tracking(tiktok_username=username)
            sleep(5)  # Delay between accounts
        except Exception as e:
            print(f"Error tracking @{username}: {e}")


if __name__ == '__main__':
    main()