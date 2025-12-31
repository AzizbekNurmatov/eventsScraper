import os
import json
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def upload_events():
    input_path = os.path.join("output", "clean_events.json")
    if not os.path.exists(input_path):
        print("Error: clean_events.json not found.")
        return

    with open(input_path, "r") as f:
        events = json.load(f)

    print(f"Attempting to upload {len(events)} events to Supabase...")
    for event in events:
        data = {
            "title": event.get("title"),
            "event_date": event.get("date"),
            "location": event.get("location"),
            "description": event.get("description"),
            "source_url": event.get("source_url")
        }
        try:
            supabase.table("scraped_events").upsert(data, on_conflict="source_url").execute()
            print(f"Successfully synced: {data['title']}")
        except Exception as e:
            print(f"Error syncing {data['title']}: {e}")

if __name__ == "__main__":
    upload_events()