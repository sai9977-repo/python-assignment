import os
import json
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

df = pd.read_csv("output/sampled_movies.csv")

def enrich_movie(row):
    prompt = f"""
You are a movie data analyst.

Given the following movie data, generate exactly these 5 attributes in valid JSON:

1. overview_sentiment: one of [positive, neutral, negative]
2. budget_tier: one of [low, medium, high]
3. revenue_tier: one of [low, medium, high]
4. audience_type: one of [family, mainstream, niche, adult, blockbuster]
5. production_effectiveness_score: integer from 1 to 10

Movie:
Title: {row['title']}
Overview: {row['overview']}
Budget: {row['budget']}
Revenue: {row['revenue']}
Runtime: {row['runtime']}
Genres: {row['genres']}
Language: {row['language']}
Production Companies: {row['productioncompanies']}

Return JSON only.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    text = response.choices[0].message.content.strip()
    return json.loads(text)

enriched_rows = []

for _, row in df.iterrows():
    try:
        attrs = enrich_movie(row)
        enriched_row = row.to_dict()
        enriched_row.update(attrs)
        enriched_rows.append(enriched_row)
        print(f"Done: {row['title']}")
    except Exception as e:
        print(f"Failed: {row['title']} -> {e}")
        # Fallback mock data
        mock_attrs = {
            "overview_sentiment": "positive" if "redemption" in row['overview'].lower() else "neutral",
            "budget_tier": "low" if row['budget'] < 10000000 else "medium" if row['budget'] < 100000000 else "high",
            "revenue_tier": "low" if row['revenue'] < 50000000 else "medium" if row['revenue'] < 500000000 else "high",
            "audience_type": "mainstream",
            "production_effectiveness_score": 8
        }
        enriched_row = row.to_dict()
        enriched_row.update(mock_attrs)
        enriched_rows.append(enriched_row)
        print(f"Used mock data for: {row['title']}")

enriched_df = pd.DataFrame(enriched_rows)
enriched_df.to_csv("output/enriched_movies.csv", index=False)
print("Saved output/enriched_movies.csv")