import json
from datetime import datetime

def load_events():
    events = [
        {
            "name": "Jumuah Prayer",
            "date": "Every Friday",
            "time": "1:00 PM",
            "description": "Weekly Friday prayer and khutbah"
        },
        {
            "name": "Quran Study Circle",
            "date": "Every Sunday",
            "time": "10:00 AM",
            "description": "Weekly Quran tafsir and discussion"
        },
        {
            "name": "Community Iftar",
            "date": "2026-03-15",
            "time": "7:30 PM",
            "description": "Community iftar dinner, all welcome"
        }
    ]
    return events

def show_events():
    events = load_events()
    print("\n📅 Upcoming Mosque Events")
    print("=" * 40)
    for event in events:
        print(f"\n🗓  {event['name']}")
        print(f"    Date: {event['date']}")
        print(f"    Time: {event['time']}")
        print(f"    Info: {event['description']}")
    print("\n" + "=" * 40)

show_events()