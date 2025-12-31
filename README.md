# Automated Event Scout & Normalization Pipeline

A production-ready data engineering project that automates the discovery, processing, and storage of local community events into a centralized Supabase database.

## Overview
The "Cold Start" problem is common for event platforms—how do you keep the app populated with fresh data without manual entry? This project solves that by creating an automated "scout" that finds events, cleans the data using Local AI (LLMs), and syncs it to the production database.

## The Architecture
The project follows a modular ETL (Extract, Transform, Load) pattern:

1.  **Extract (`scraper.py`)**: Uses Python and BeautifulSoup to target structured "Linked Data" (JSON-LD) from university calendars, ensuring the scraper is resilient to UI changes.
2.  **Transform (`processor.py`)**: Leverages a local LLM (**Llama 3.2 1B via Ollama**) to perform "Data Normalization." It maps inconsistent raw fields into a strict schema, standardizing dates and summarizing descriptions.
3.  **Load (`uploader.py`)**: Synchronizes the cleaned data with a **Supabase (PostgreSQL)** database using an "Upsert" strategy to prevent duplicate records.



## Thought Process & Engineering Choices
* **Why Local AI?**: I chose **Ollama** and the **Llama 3.2 1B** model to prioritize speed and data privacy. It allowed for high-speed JSON normalization without incurring API costs.
* **Resilient Scraping**: Instead of scraping brittle HTML classes, I targeted `application/ld+json` tags. This makes the pipeline "Future Proof" against website redesigns.
* **Data Integrity**: I implemented a "Deterministic Fallback" logic. If the AI fails to parse a specific field, the system falls back to raw Python extraction, ensuring no data is lost.

## Tech Stack
* **Language**: Python 3.10+
* **AI/ML**: Ollama, Llama 3.2 1B (Local LLM)
* **Database**: Supabase (PostgreSQL)
* **Tools**: BeautifulSoup4, Pydantic, Dotenv

## Lessons Learned
* **Small Models vs. Big Tasks**: I learned that 1B models require very specific "Prompt Engineering" to avoid hallucinations. I optimized the system by pre-filtering raw data in Python before handing it to the AI.
* **Idempotency**: I learned the importance of "Upserts." Ensuring the script can run 100 times without creating 100 duplicate events is critical for production reliability.