import scraper
import processor
import uploader
import time

def run_full_pipeline():
    print("🚀 --- STARTING EVENT PIPELINE --- 🚀")
    start_time = time.time()

    # Phase 1: Scrape
    print("\nPhase 1: Scraping...")
    events = scraper.scrape_events()
    scraper.save_raw_events(events)
    print(f"✅ Scraped {len(events)} raw events.")

    # Phase 2: Process
    print("\nPhase 2: Processing with AI...")
    processor.main()
    print("✅ AI processing complete.")

    # Phase 3: Upload
    print("\nPhase 3: Uploading to Supabase...")
    uploader.upload_events()
    print("✅ Database sync complete.")

    duration = round(time.time() - start_time, 2)
    print(f"\n✨ --- PIPELINE FINISHED IN {duration}s --- ✨")

if __name__ == "__main__":
    run_full_pipeline()