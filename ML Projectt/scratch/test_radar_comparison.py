import pandas as pd

df = pd.read_parquet(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\models\spotify_processed.parquet")

def print_chart_values(title):
    m = df[df['track_name'].str.contains(title, case=False, na=False)].iloc[0]
    print(f"\n--- {m['track_name']} by {m['artists']} [{m.get('track_genre')}] ---")
    features = ["danceability", "energy", "valence", "acousticness", "instrumentalness", "speechiness"]
    for f in features:
        raw = m[f]
        pct = round(raw * 100)
        print(f"  {f.capitalize():<18}: raw={raw:.5f} -> {pct}%")

print_chart_values("Bohemian Rhapsody")
print_chart_values("Clair de Lune")
print_chart_values("Experience")
print_chart_values("Sandstorm")

