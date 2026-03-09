#!/usr/bin/env python3
"""
Quick-start script for Alex Corp communication systems
Usage: python3 quick_call.py "Your message here"
"""

import requests
import json
from datetime import datetime

def make_conversational_call():
    """Make a two-way conversational call using Vapi.ai + ElevenLabs"""
    
    # Load credentials
    with open('/Users/milfred/.openclaw/credentials/services/vapi-credentials.json') as f:
        creds = json.load(f)
    
    api_key = creds['apiKey']
    assistant_id = creds['assistantId']
    phone_number_id = creds['phoneNumberId']
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    call_payload = {
        "assistantId": assistant_id,
        "phoneNumberId": phone_number_id,
        "customer": {
            "number": "+41794671358",
            "name": "Alex"
        },
        "assistantOverrides": {
            "voice": {
                "provider": "11labs",
                "voiceId": "iP95p4xoKVk53GoZ742B",  # Chris
                "model": "eleven_multilingual_v2"  # Proven stable model
            },
            "firstMessage": "Hello Alex, this is Milfred. How can I help you today?",
        }
    }
    
    response = requests.post(
        "https://api.vapi.ai/call",
        headers=headers,
        json=call_payload
    )
    
    if response.status_code == 201:
        call_data = response.json()
        print(f"✅ Call initiated!")
        print(f"Call ID: {call_data['id']}")
        print(f"Status: {call_data['status']}")
        return call_data['id']
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        return None

def check_call_status(call_id):
    """Check call status and get transcript"""
    
    with open('/Users/milfred/.openclaw/credentials/services/vapi-credentials.json') as f:
        creds = json.load(f)
    
    headers = {"Authorization": f"Bearer {creds['apiKey']}"}
    
    response = requests.get(
        f"https://api.vapi.ai/call/{call_id}",
        headers=headers
    )
    
    if response.status_code == 200:
        call_data = response.json()
        print(f"Status: {call_data['status']}")
        
        if call_data['status'] == 'ended':
            transcript = call_data.get('transcript', 'No transcript')
            print(f"\n📝 Transcript:\n{transcript}")
            return transcript
    
    return None

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        # Check status of last call
        call_id = sys.argv[2] if len(sys.argv) > 2 else input("Enter call ID: ")
        check_call_status(call_id)
    else:
        # Make new call
        print("🚀 Initiating conversational call with Chris voice...")
        call_id = make_conversational_call()
        if call_id:
            print(f"\n📱 Alex should receive the call shortly...")
            print(f"💾 Run: python3 quick_call.py check {call_id}")
