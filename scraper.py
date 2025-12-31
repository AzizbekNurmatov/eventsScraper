import requests
from bs4 import BeautifulSoup
import json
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


if __name__ == "__main__":
    events = scrape_events()

    with open("output/raw_events.json", "w") as f:
        json.dump(events, f, indent=2)

    print(f"Scraped {len(events)} events")
