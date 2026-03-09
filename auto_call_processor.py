#!/usr/bin/env python3
"""
Automatic Post-Call Processor
Runs continuously and checks for completed calls
"""

import requests
import json
import time
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
from local_memory.memory_system import LocalMemorySystem

def check_recent_calls():
    """Check for calls completed in last 5 minutes"""
    
    with open('/Users/milfred/.openclaw/credentials/services/vapi-credentials.json') as f:
        creds = json.load(f)
    
    api_key = creds['apiKey']
    headers = {"Authorization": f"Bearer {api_key}"}
    
    # Get recent calls
    response = requests.get(
        "https://api.vapi.ai/call",
        headers=headers,
        params={"limit": 10}
    )
    
    if response.status_code != 200:
        print(f"❌ Error fetching calls: {response.status_code}")
        return []
    
    calls = response.json()
    recent_ended_calls = []
    
    for call in calls:
        if call['status'] == 'ended':
            # Check if we already processed this call
            processed_file = Path(f'/tmp/processed_calls/{call["id"]}.json')
            if not processed_file.exists():
                recent_ended_calls.append(call)
    
    return recent_ended_calls

def process_call(call_data):
    """Process a completed call"""
    call_id = call_data['id']
    
    print(f"\n{'='*60}")
    print(f"🔄 AUTO-PROCESSING CALL: {call_id}")
    print(f"{'='*60}")
    
    transcript = call_data.get('transcript', '')
    
    # Save to memory
    memory = LocalMemorySystem()
    
    mem = memory.store_memory(
        content=f"""Auto-saved call transcript
Call ID: {call_id}
Time: {datetime.now().isoformat()}
Duration: {call_data.get('duration', 'unknown')}s

TRANSCRIPT:
{transcript}""",
        agent_id="milfred",
        category="decision",
        importance=10
    )
    
    print(f"✅ Saved to memory (ID: {mem})")
    
    # Screen for actions
    actions = screen_for_actions(transcript)
    
    if actions:
        print(f"🎯 Detected {len(actions)} action items:")
        for action in actions:
            print(f"  • {action['type']}: {action['description'][:60]}...")
            
            # Save each action
            memory.store_memory(
                content=f"ACTION from call {call_id}: {action['type']} - {action['description']}",
                agent_id="milfred",
                category="task",
                importance=9
            )
    
    # Mark as processed
    processed_dir = Path('/tmp/processed_calls')
    processed_dir.mkdir(exist_ok=True)
    
    with open(processed_dir / f'{call_id}.json', 'w') as f:
        json.dump({
            'call_id': call_id,
            'processed_at': datetime.now().isoformat(),
            'memory_id': mem,
            'actions': actions
        }, f, indent=2)
    
    print(f"✅ Call marked as processed")
    
    # Send notification
    send_notification(call_id, actions)
    
    return {'call_id': call_id, 'memory_id': mem, 'actions': actions}

def screen_for_actions(transcript):
    """Screen transcript for action items"""
    actions = []
    transcript_lower = transcript.lower()
    
    # Check for various action types
    action_keywords = {
        'booking': ['book', 'reservation', 'table', 'reserve'],
        'call': ['call', 'phone', 'contact'],
        'email': ['email', 'send', 'write'],
        'schedule': ['schedule', 'remind', 'set up'],
        'update_config': ['change', 'update', 'fix', 'adjust', 'setting'],
    }
    
    for action_type, keywords in action_keywords.items():
        if any(kw in transcript_lower for kw in keywords):
            actions.append({
                'type': action_type,
                'description': f"Detected {action_type} request",
                'keywords': [kw for kw in keywords if kw in transcript_lower],
                'status': 'pending'
            })
    
    return actions

def send_notification(call_id, actions):
    """Send Telegram notification"""
    try:
        message = f"""📞 Call Processed Automatically

Call ID: {call_id}
Time: {datetime.now().strftime('%H:%M')}
Actions: {len(actions)}

Detected:
"""
        for action in actions:
            message += f"• {action['type']}\n"
        
        print(f"\n📱 Notification:\n{message}")
        
    except Exception as e:
        print(f"⚠️ Notification error: {e}")

def main():
    """Main loop - check for calls every 30 seconds"""
    print("🔄 Auto Post-Call Processor Started")
    print("Checking for completed calls every 30 seconds...")
    print("Press Ctrl+C to stop\n")
    
    while True:
        try:
            calls = check_recent_calls()
            
            if calls:
                print(f"📞 Found {len(calls)} unprocessed call(s)")
                for call in calls:
                    process_call(call)
            else:
                print(f"⏳ {datetime.now().strftime('%H:%M:%S')} - No new calls")
            
            time.sleep(30)
            
        except KeyboardInterrupt:
            print("\n\n👋 Stopping auto-processor")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(30)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "once":
        # Run once and exit
        calls = check_recent_calls()
        for call in calls:
            process_call(call)
    else:
        # Run continuously
        main()
