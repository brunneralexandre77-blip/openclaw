#!/usr/bin/env python3
"""
Post-Call Workflow System for Alex Corp
Automatically processes call transcripts and manages action items
"""

import requests
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
from local_memory.memory_system import LocalMemorySystem

class PostCallWorkflow:
    def __init__(self):
        self.memory = LocalMemorySystem()
        self.vapi_key = self._load_vapi_key()
        self.action_log_path = Path('/Users/milfred/.openclaw/workspace/action_log.json')
        
    def _load_vapi_key(self):
        with open('/Users/milfred/.openclaw/credentials/services/vapi-credentials.json') as f:
            return json.load(f)['apiKey']
    
    def process_call(self, call_id: str):
        """
        Complete post-call workflow:
        1. Fetch transcript
        2. Save to memory
        3. Screen for actions
        4. Log action items
        5. Track execution
        """
        print("="*60)
        print("🔄 POST-CALL WORKFLOW INITIATED")
        print("="*60)
        
        # Step 1: Fetch call data
        call_data = self._fetch_call_data(call_id)
        if not call_data:
            print("❌ Failed to fetch call data")
            return None
        
        transcript = call_data.get('transcript', '')
        print(f"✅ Step 1: Call data fetched (Duration: {call_data.get('duration', 'unknown')}s)")
        
        # Step 2: Save to memory
        memory_id = self._save_to_memory(call_id, call_data, transcript)
        print(f"✅ Step 2: Saved to memory (ID: {memory_id})")
        
        # Step 3: Screen for action items
        actions = self._screen_for_actions(transcript)
        print(f"✅ Step 3: Screened for actions ({len(actions)} found)")
        
        # Step 4: Log action items
        action_log_id = self._log_action_items(call_id, actions, transcript)
        print(f"✅ Step 4: Actions logged (Log ID: {action_log_id})")
        
        # Step 5: Track execution
        self._track_execution(call_id, actions)
        print(f"✅ Step 5: Execution tracking enabled")
        
        # Summary
        print("\n" + "="*60)
        print("📋 WORKFLOW SUMMARY")
        print("="*60)
        print(f"Call ID: {call_id}")
        print(f"Memory ID: {memory_id}")
        print(f"Action Items: {len(actions)}")
        for i, action in enumerate(actions, 1):
            print(f"  {i}. {action['type']}: {action['description'][:60]}...")
        
        return {
            'call_id': call_id,
            'memory_id': memory_id,
            'action_log_id': action_log_id,
            'actions': actions
        }
    
    def _fetch_call_data(self, call_id: str):
        """Fetch call data from Vapi.ai"""
        headers = {"Authorization": f"Bearer {self.vapi_key}"}
        response = requests.get(
            f"https://api.vapi.ai/call/{call_id}",
            headers=headers
        )
        if response.status_code == 200:
            return response.json()
        return None
    
    def _save_to_memory(self, call_id: str, call_data: dict, transcript: str):
        """Save call transcript and metadata to memory"""
        
        # Full transcript memory
        memory_id = self.memory.store_memory(
            content=f"""Phone Call Transcript - {datetime.now().strftime('%Y-%m-%d %H:%M')}
Call ID: {call_id}
Duration: {call_data.get('duration', 'unknown')}s
Status: {call_data.get('status')}

TRANSCRIPT:
{transcript}

METADATA:
- Customer: {call_data.get('customer', {}).get('name', 'Alex')}
- Phone: {call_data.get('customer', {}).get('number', 'N/A')}
- Started: {call_data.get('startedAt')}
- Ended: {call_data.get('endedAt')}""",
            agent_id="milfred",
            category="decision",
            importance=10
        )
        
        # Also save a summary
        summary = f"Phone call with Alex on {datetime.now().strftime('%Y-%m-%d')}. Call ID: {call_id}. Transcript saved in memory {memory_id}."
        self.memory.store_memory(
            content=summary,
            agent_id="milfred",
            category="task",
            importance=8
        )
        
        return memory_id
    
    def _screen_for_actions(self, transcript: str):
        """Screen transcript for action items"""
        actions = []
        
        # Common action patterns
        action_keywords = {
            'booking': ['book', 'reservation', 'table', 'reserve'],
            'call': ['call', 'phone', 'contact'],
            'email': ['email', 'send', 'write'],
            'schedule': ['schedule', 'remind', 'set up'],
            'purchase': ['buy', 'purchase', 'order'],
            'research': ['find', 'search', 'look up'],
            'create': ['create', 'make', 'build'],
            'update': ['update', 'change', 'modify']
        }
        
        transcript_lower = transcript.lower()
        
        # Check for booking requests
        if any(kw in transcript_lower for kw in action_keywords['booking']):
            # Extract restaurant name, time, people
            import re
            
            # Try to find restaurant name
            restaurant_patterns = [
                r'(?:at|for)\s+([A-Z][a-zA-Z\s]+(?:brasserie|restaurant|bar|cafe))',
                r'(?:restaurant|place)\s+(?:called|named)?\s+([A-Z][a-zA-Z\s]+)',
                r'book\s+a\s+table\s+(?:at|for)\s+([A-Z][a-zA-Z\s]+)'
            ]
            
            restaurant = None
            for pattern in restaurant_patterns:
                match = re.search(pattern, transcript, re.IGNORECASE)
                if match:
                    restaurant = match.group(1).strip()
                    break
            
            # Try to find time
            time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(AM|PM|am|pm)?', transcript)
            time_str = time_match.group(0) if time_match else "7:30 PM"
            
            # Try to find party size
            people_match = re.search(r'(\d+)\s*(?:people|person|pax|guests)', transcript, re.IGNORECASE)
            people = people_match.group(1) if people_match else "2"
            
            actions.append({
                'type': 'restaurant_booking',
                'description': f"Book table at {restaurant or 'restaurant'} for {people} people at {time_str}",
                'details': {
                    'restaurant': restaurant,
                    'time': time_str,
                    'people': people,
                    'date': 'tonight'
                },
                'status': 'pending',
                'priority': 'high'
            })
        
        # Check for other action types...
        for action_type, keywords in action_keywords.items():
            if action_type != 'booking' and any(kw in transcript_lower for kw in keywords):
                actions.append({
                    'type': action_type,
                    'description': f"Detected {action_type} request in transcript",
                    'details': {'keywords_found': [kw for kw in keywords if kw in transcript_lower]},
                    'status': 'pending',
                    'priority': 'medium'
                })
        
        return actions
    
    def _log_action_items(self, call_id: str, actions: list, transcript: str):
        """Log action items to action log file"""
        
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'call_id': call_id,
            'actions': actions,
            'transcript_preview': transcript[:200] + '...' if len(transcript) > 200 else transcript,
            'status': 'logged'
        }
        
        # Load existing log or create new
        if self.action_log_path.exists():
            with open(self.action_log_path, 'r') as f:
                log = json.load(f)
        else:
            log = {'entries': []}
        
        log['entries'].append(log_entry)
        
        # Save updated log
        with open(self.action_log_path, 'w') as f:
            json.dump(log, f, indent=2)
        
        # Also save to memory
        for action in actions:
            self.memory.store_memory(
                content=f"""ACTION ITEM from call {call_id}:
Type: {action['type']}
Description: {action['description']}
Status: {action['status']}
Priority: {action['priority']}
Logged: {datetime.now().strftime('%Y-%m-%d %H:%M')}""",
                agent_id="milfred",
                category="task",
                importance=9
            )
        
        return len(log['entries'])
    
    def _track_execution(self, call_id: str, actions: list):
        """Set up execution tracking"""
        tracking_info = {
            'call_id': call_id,
            'total_actions': len(actions),
            'completed': 0,
            'pending': len(actions),
            'started_at': datetime.now().isoformat()
        }
        
        # Save tracking to memory
        self.memory.store_memory(
            content=f"Execution tracking for call {call_id}: {len(actions)} actions pending",
            agent_id="milfred",
            category="task",
            importance=7
        )
    
    def mark_action_complete(self, call_id: str, action_type: str, result: str):
        """Mark an action as completed"""
        completion_mem = self.memory.store_memory(
            content=f"""ACTION COMPLETED
Call ID: {call_id}
Action Type: {action_type}
Result: {result}
Completed: {datetime.now().strftime('%Y-%m-%d %H:%M')}""",
            agent_id="milfred",
            category="task",
            importance=10
        )
        print(f"✅ Action marked complete (Memory ID: {completion_mem})")
        return completion_mem


def process_recent_call():
    """Process the most recent call"""
    # Load last call ID
    try:
        with open('/tmp/last_vapi_call.json', 'r') as f:
            last_call = json.load(f)
            call_id = last_call.get('call_id')
    except:
        print("❌ No recent call found. Run a call first.")
        return
    
    workflow = PostCallWorkflow()
    result = workflow.process_call(call_id)
    
    if result:
        print("\n✅ Post-call workflow complete!")
        print(f"📊 Call ID: {result['call_id']}")
        print(f"🧠 Memory ID: {result['memory_id']}")
        print(f"📝 Actions: {len(result['actions'])}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        call_id = sys.argv[1]
        workflow = PostCallWorkflow()
        workflow.process_call(call_id)
    else:
        process_recent_call()
