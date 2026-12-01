import pickle
import pandas as pd
import numpy as np

with open(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\models\kmeans.pkl", "rb") as f:
    kmeans = pickle.load(f)

df = pd.read_parquet(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\models\spotify_processed.parquet")

cluster_inst = df.groupby("cluster")["instrumentalness"].mean()
print("Clusters sorted by mean instrumentalness (top 10):")
print(cluster_inst.sort_values(ascending=False).head(10))

print("\nClusters sorted by mean instrumentalness (bottom 10):")
print(cluster_inst.sort_values(ascending=True).head(10))

# For a high instrumental cluster, let's look at genres and tracks
top_cluster = cluster_inst.idxmax()
print(f"\nTop Instrumental Cluster #{top_cluster} (mean inst = {cluster_inst[top_cluster]:.3f}):")
cluster_df = df[df["cluster"] == top_cluster]
print("Top genres:", cluster_df["track_genre"].value_counts().head(5).to_dict())
print("Sample tracks:")
for _, r in cluster_df.head(5).iterrows():
    print(f"  - {r['track_name']} by {r['artists']} [inst={r['instrumentalness']:.3f}]")

# Let's check Queen - Bohemian Rhapsody cluster
bohemian = df[df["track_name"].str.lower() == "bohemian rhapsody"].iloc[0]
boh_cluster = bohemian["cluster"]
print(f"\nBohemian Rhapsody Cluster #{boh_cluster}:")
print(f"  Seed track inst: {bohemian['instrumentalness']}")
print(f"  Cluster mean inst: {cluster_inst[boh_cluster]:.4f}")

