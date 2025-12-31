import json
import ollama
import os

def clean_event_with_llm(raw_data):
    if isinstance(raw_data, list) and len(raw_data) > 0:
        raw_data = raw_data[0]
    
    name = raw_data.get("name", "Unknown Event")
    raw_date = raw_data.get("startDate", "")
    loc = raw_data.get("location", {}).get("name") if isinstance(raw_data.get("location"), dict) else "CofC Campus"
    desc = raw_data.get("description", "")

    prompt = f"""
    Fix this event data into valid JSON.
    Title: {name}
    Date: {raw_date}
    Location: {loc}
    Description: {desc}

    Return JSON with keys: "title", "date", "location", "description".
    - "date" must be YYYY-MM-DD only.
    - "description" must be under 20 words.
    """

    try:
        response = ollama.chat(
            model='llama3.2:1b',
            messages=[{'role': 'user', 'content': prompt}],
            format='json',
            options={'temperature': 0}
        )
        return json.loads(response['message']['content'])
    except Exception as e:
        return {
            "title": name,
            "date": raw_date[:10] if raw_date else "Unknown",
            "location": loc,
            "description": desc[:50] + "..." if desc else ""
        }

def main():
    input_path = os.path.join("output", "raw_events.json")
    output_path = os.path.join("output", "clean_events.json")

    if not os.path.exists(input_path):
        print("Error: raw_events.json not found.")
        return

    with open(input_path, "r") as f:
        raw_data_list = json.load(f)

    final_clean_events = []
    print(f"Starting AI Processing for {len(raw_data_list)} events...")

    for i, entry in enumerate(raw_data_list):
        raw_event = entry.get('raw_event', {})
        if isinstance(raw_event, list) and len(raw_event) > 0:
            raw_event = raw_event[0]
        
        cleaned = clean_event_with_llm(raw_event)
        if cleaned:
            cleaned['source_url'] = raw_event.get('url', 'Unknown')
            final_clean_events.append(cleaned)
            print(f"[{i+1}/{len(raw_data_list)}] Cleaned: {cleaned.get('title')}")

    with open(output_path, "w") as f:
        json.dump(final_clean_events, f, indent=2)

if __name__ == "__main__":
    main()