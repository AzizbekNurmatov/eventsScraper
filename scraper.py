import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime

URL = "https://calendar.charleston.edu/calendar"

def scrape_events():
    res = requests.get(URL, timeout=10)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, "html.parser")
    events = []
    groups = soup.select(".em-card-group.em-card-group--small")

    for group in groups:
        script = group.select_one('script[type="application/ld+json"]')
        if not script:
            continue
        try:
            data = json.loads(script.string)
            event = {
                "source": "college_calendar",
                "scraped_at": datetime.utcnow().isoformat(),
                "raw_event": data
            }
            events.append(event)
        except json.JSONDecodeError:
            continue
    return events

def save_raw_events(events):
    os.makedirs("output", exist_ok=True)
    with open("output/raw_events.json", "w") as f:
        json.dump(events, f, indent=2)

if __name__ == "__main__":
    # Allows running this file individually for testing
    data = scrape_events()
    save_raw_events(data)
    print(f"Scraped {len(data)} events")