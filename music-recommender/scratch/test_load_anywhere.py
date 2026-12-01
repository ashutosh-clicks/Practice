import sys
import os

sys.path.insert(0, r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend")
from main import recommender

print("Current Working Directory:", os.getcwd())
recommender.load()
print("Success! Tracks ready:", len(recommender.spotify_df))

