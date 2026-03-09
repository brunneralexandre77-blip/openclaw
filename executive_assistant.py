#!/usr/bin/env python3
"""
Executive Assistant - Alex Corp Sub-Agent
Handles travel, reservations, and personal tasks
"""

import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = "/Users/milfred/.openclaw/memory/agents/executive_assistant.db"

def get_memory(category=None):
    """Retrieve preferences from memory"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    if category:
        cursor.execute("SELECT key, value FROM preferences WHERE category=?", (category,))
    else:
        cursor.execute("SELECT category, key, value FROM preferences")
    
    results = cursor.fetchall()
    conn.close()
    return results

def save_memory(category, key, value):
    """Save preference to memory"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT OR REPLACE INTO preferences (category, key, value, updated_at)
        VALUES (?, ?, ?, ?)
    """, (category, key, value, datetime.now().isoformat()))
    
    conn.commit()
    conn.close()
    return True

def add_booking(booking_type, venue, date, time, details=""):
    """Add a booking to memory"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO bookings (type, venue, date, time, details, status)
        VALUES (?, ?, ?, ?, ?, 'confirmed')
    """, (booking_type, venue, date, time, details))
    
    conn.commit()
    booking_id = cursor.lastrowid
    conn.close()
    return booking_id

def get_restaurants():
    """Get all saved restaurants"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT name, cuisine, location, rating, notes FROM restaurants")
    results = cursor.fetchall()
    conn.close()
    return results

def save_restaurant(name, cuisine, location, rating=None, notes=""):
    """Save restaurant to memory"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT OR REPLACE INTO restaurants (name, cuisine, location, rating, notes)
        VALUES (?, ?, ?, ?, ?)
    """, (name, cuisine, location, rating, notes))
    
    conn.commit()
    conn.close()
    return True

def show_preferences_summary():
    """Display all preferences"""
    prefs = get_memory()
    summary = {}
    for row in prefs:
        if len(row) == 3:
            cat, key, val = row
        else:
            cat, key, val = 'general', row[0], row[1]
        
        if cat not in summary:
            summary[cat] = {}
        summary[cat][key] = val
    
    return json.dumps(summary, indent=2)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Executive Assistant - Usage:")
        print("  python3 executive_assistant.py show-preferences")
        print("  python3 executive_assistant.py save-preference <category> <key> <value>")
        print("  python3 executive_assistant.py add-booking <type> <venue> <date> <time> [details]")
        print("  python3 executive_assistant.py save-restaurant <name> <cuisine> <location> [rating] [notes]")
        sys.exit(0)
    
    command = sys.argv[1]
    
    if command == "show-preferences":
        print(show_preferences_summary())
    
    elif command == "save-preference" and len(sys.argv) >= 5:
        save_memory(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"✅ Saved: {sys.argv[2]}.{sys.argv[3]} = {sys.argv[4]}")
    
    elif command == "add-booking" and len(sys.argv) >= 6:
        details = sys.argv[6] if len(sys.argv) > 6 else ""
        booking_id = add_booking(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], details)
        print(f"✅ Booking added: ID {booking_id}")
    
    elif command == "save-restaurant" and len(sys.argv) >= 5:
        rating = float(sys.argv[5]) if len(sys.argv) > 5 else None
        notes = sys.argv[6] if len(sys.argv) > 6 else ""
        save_restaurant(sys.argv[2], sys.argv[3], sys.argv[4], rating, notes)
        print(f"✅ Restaurant saved: {sys.argv[2]}")
    
    else:
        print("Invalid command or missing arguments")
