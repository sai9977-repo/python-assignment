import sqlite3
import pandas as pd

DB_PATH = "db/movies.db"

conn = sqlite3.connect(DB_PATH)

query = """
SELECT movieid, title, imdbid, overview, productioncompanies, releasedate,
       budget, revenue, runtime, language, genres, status
FROM movies
WHERE overview IS NOT NULL
  AND TRIM(overview) != ''
LIMIT 75;
"""

df = pd.read_sql_query(query, conn)
df.to_csv("output/sampled_movies.csv", index=False)

print(f"Saved {len(df)} movies to output/sampled_movies.csv")
conn.close()