#!/usr/bin/env python3
"""
Google API Integration for Milfred
Handles Gmail, Sheets, Docs, Drive access
"""

import os
import json
import base64
from pathlib import Path

# Configuration
CREDENTIALS_PATH = Path.home() / '.openclaw' / 'credentials' / 'google_credentials.json'
TOKEN_PATH = Path.home() / '.openclaw' / 'credentials' / 'google_token.json'

def get_credentials():
    """Load OAuth credentials from secure storage"""
    if not CREDENTIALS_PATH.exists():
        raise FileNotFoundError(f"Credentials not found at {CREDENTIALS_PATH}")
    
    with open(CREDENTIALS_PATH) as f:
        return json.load(f)

def setup_oauth_flow():
    """
    Guide user through OAuth authorization flow
    Returns authorization URL for user to visit
    """
    creds = get_credentials()
    client_id = creds['installed']['client_id']
    auth_uri = creds['installed']['auth_uri']
    redirect_uri = creds['installed']['redirect_uris'][0]
    
    # Required scopes for full access
    scopes = [
        'https://www.googleapis.com/auth/gmail.send',      # Send email
        'https://www.googleapis.com/auth/gmail.readonly',  # Read email
        'https://www.googleapis.com/auth/spreadsheets',    # Google Sheets
        'https://www.googleapis.com/auth/documents',       # Google Docs
        'https://www.googleapis.com/auth/drive.file',      # Google Drive
    ]
    
    scope_string = '%20'.join(scopes)
    
    auth_url = (
        f"{auth_uri}?"
        f"client_id={client_id}&"
        f"redirect_uri={redirect_uri}&"
        f"scope={scope_string}&"
        f"response_type=code&"
        f"access_type=offline&"
        f"prompt=consent"
    )
    
    return auth_url

if __name__ == "__main__":
    try:
        auth_url = setup_oauth_flow()
        print("=" * 70)
        print("GOOGLE API AUTHORIZATION REQUIRED")
        print("=" * 70)
        print("\nTo complete setup, please:")
        print("\n1. Visit this URL in your browser:")
        print(f"\n{auth_url}\n")
        print("2. Log in with brunneralexandre77@gmail.com")
        print("3. Grant all permissions")
        print("4. You'll be redirected to localhost (may show error - that's OK)")
        print("5. Copy the 'code' parameter from the URL")
        print("\nThen provide me the authorization code to complete setup.")
        print("=" * 70)
    except Exception as e:
        print(f"Error: {e}")
