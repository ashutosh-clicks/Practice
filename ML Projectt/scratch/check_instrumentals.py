import pandas as pd

df = pd.read_parquet(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\models\spotify_processed.parquet")

queries = ["Clair de Lune", "Moonlight Sonata", "Sandstorm", "Animals", "Experience", "Time", "Intro", "Interstellar"]
for q in queries:
    m = df[df["track_name"].str.contains(q, case=False, na=False)].head(2)
    for _, r in m.iterrows():
        print(f"[{r['track_genre']}] {r['track_name']} by {r['artists']} -> inst = {r['instrumentalness']}")

