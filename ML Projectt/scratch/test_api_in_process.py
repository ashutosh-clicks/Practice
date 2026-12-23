import sys
import os
import traceback

sys.path.insert(0, os.path.abspath(r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend"))

import main
from main import recommender, RecommendRequest, ExplainRequest

print("Loading models...")
recommender.load()
print(f"Models loaded. is_fitted={recommender.is_fitted}")

print("\n1. Testing health_check:")
print(main.health_check())

print("\n2. Testing get_model_stats:")
print(main.get_model_stats())

print("\n3. Testing list_moods:")
print("Mood count:", len(main.list_moods()['moods']))

print("\n4. Testing list_activities:")
print("Activity count:", len(main.list_activities()['activities']))

print("\n5. Testing search_tracks:")
search_res = main.search_tracks(query="Bohemian Rhapsody", search_by="track", n=5)
print("Search results count:", search_res['count'])
seed_id = search_res['results'][0]['track_id']
print(f"Using seed: {search_res['results'][0]['track_name']} ({seed_id})")

print("\n6. Testing get_recommendations:")
req = RecommendRequest(
    track_id=seed_id,
    mood="happy",
    activity="workout",
    alpha=0.4,
    beta=0.35,
    gamma=0.15,
    delta=0.1,
    n=5
)
rec_res = main.get_recommendations(req)
print("Rec count:", rec_res['count'])
for r in rec_res['recommendations']:
    print(f"  - {r['track_name']} by {r['artists']} [score: {r['scores']['total']}]")

print("\n7. Testing explain_recommendation:")
exp_req = ExplainRequest(
    seed_track_id=seed_id,
    rec_track_id=rec_res['recommendations'][0]['track_id'],
    mood="happy",
    activity="workout"
)
exp_res = main.explain_recommendation(exp_req)
print("Explain reasons:", exp_res['reasons'])

print("\n8. Testing user-profile (RJ):")
try:
    up = main.get_user_profile(username="RJ", period="weekly")
    print("User profile name:", up['user']['name'])
except Exception as e:
    print("User profile exception:", e)
    traceback.print_exc()

print("\n9. Testing album-art status:")
print(main.get_art_status())

print("\nAll in-process tests completed successfully!")
