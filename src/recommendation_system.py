import os
import json
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

df = pd.read_csv("output/enriched_movies.csv")

def parse_user_query(user_query: str):
    # Mock response for demonstration
    if "action" in user_query.lower() and "high revenue" in user_query.lower():
        return {"genres_contains": "Action", "revenue_tier": "high"}
    return {}

def filter_movies(filters):
    filtered = df.copy()

    if "genres_contains" in filters and filters["genres_contains"]:
        genre = filters["genres_contains"].lower()
        filtered = filtered[filtered["genres"].fillna("").str.lower().str.contains(genre)]

    if "overview_sentiment" in filters and filters["overview_sentiment"]:
        filtered = filtered[filtered["overview_sentiment"] == filters["overview_sentiment"]]

    if "budget_tier" in filters and filters["budget_tier"]:
        filtered = filtered[filtered["budget_tier"] == filters["budget_tier"]]

    if "revenue_tier" in filters and filters["revenue_tier"]:
        filtered = filtered[filtered["revenue_tier"] == filters["revenue_tier"]]

    if "min_runtime" in filters:
        filtered = filtered[filtered["runtime"] >= filters["min_runtime"]]

    if "max_runtime" in filters:
        filtered = filtered[filtered["runtime"] <= filters["max_runtime"]]

    return filtered.head(5)

def explain_results(user_query, results_df):
    # Mock explanation for demonstration
    return f"These movies match your query '{user_query}' based on genre and revenue criteria. They are highly recommended for their quality and popularity."

if __name__ == "__main__":
    queries = [
        "Recommend action movies with high revenue and positive sentiment",
        "Summarize preferences for user based on their ratings and movie overviews",
        "Compare movies based on budget and revenue"
    ]
    examples = []
    for user_query in queries:
        filters = parse_user_query(user_query)
        results = filter_movies(filters)
        explanation = explain_results(user_query, results)
        examples.append({
            "query": user_query,
            "filters": filters,
            "results": results[["title", "genres", "runtime"]].to_dict(orient="records"),
            "explanation": explanation
        })
    
    with open("output/recommendation_examples.json", "w") as f:
        json.dump(examples, f, indent=2)
    
    print("Examples saved to output/recommendation_examples.json")
    print("Sample output:")
    print(json.dumps(examples[0], indent=2))