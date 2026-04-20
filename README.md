# Movie Systems Design Assignment

## Overview
This project implements a movie recommendation system using Python, SQLite, and OpenAI's LLM for data enrichment and query processing. It demonstrates AI engineering skills in data handling, prompt engineering, and LLM integration.

## Prerequisites
- Python 3.x
- SQLite3 (built-in on macOS)
- OpenAI API key (sign up at platform.openai.com)

## Setup
1. Clone the repo and navigate to the directory.
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set API key in `.env`: `OPENAI_API_KEY=your_key_here`

## Usage
1. Inspect DB: `python src/inspect_db.py`
2. Sample movies: `python src/sample_movies.py`
3. Enrich data (requires API key with credits): `python src/enrich_movies.py` (falls back to mock data if quota exceeded)
4. Run recommendations: `python src/recommendation_system.py`

## Justification
- **Python**: Chosen for rich data science libraries (pandas, numpy) and simplicity.
- **SQLite**: Lightweight, built-in database for querying movie data.
- **OpenAI GPT-4o-mini**: Cost-effective LLM for structured JSON outputs in enrichment and recommendations. No additional libraries needed beyond requirements.txt.
- **Prompt Engineering**: Used structured prompts to generate consistent JSON responses for attributes and filters.
