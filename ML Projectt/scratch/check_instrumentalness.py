import pandas as pd
import numpy as np

df = pd.read_parquet(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\models\spotify_processed.parquet")
print("Total tracks:", len(df))
print("\nColumns with 'inst':", [c for c in df.columns if 'inst' in c.lower()])
print("\nStats for 'instrumentalness':")
print(df['instrumentalness'].describe())

print("\nQuantiles:")
print(df['instrumentalness'].quantile([0.5, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99]))

print("\nTracks with instrumentalness > 0.5:", (df['instrumentalness'] > 0.5).sum())
print("Tracks with instrumentalness > 0.05:", (df['instrumentalness'] > 0.05).sum())
print("Tracks with instrumentalness > 0.0:", (df['instrumentalness'] > 0.0).sum())
print("Tracks with instrumentalness == 0.0:", (df['instrumentalness'] == 0.0).sum())

# Let's check some popular songs
popular_seeds = ["Bohemian Rhapsody", "Blinding Lights", "Creep", "Hotel California", "Alive", "Instant Crush"]
print("\nPopular songs instrumentalness:")
for s in popular_seeds:
    matches = df[df['track_name'].str.lower() == s.lower()]
    if not matches.empty:
        row = matches.iloc[0]
        print(f"  {row['track_name']} by {row['artists']}: instrumentalness = {row['instrumentalness']}")

# Let's check classical / ambient / instrumental songs
print("\nSample tracks where instrumentalness > 0.8:")
high_inst = df[df['instrumentalness'] > 0.8].head(5)
for _, r in high_inst.iterrows():
    print(f"  {r['track_name']} by {r['artists']} [{r.get('track_genre')}]: instrumentalness = {r['instrumentalness']}")

