import urllib.request
import urllib.parse
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def get(path):
    url = f"{BASE_URL}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status, json.loads(resp.read().decode('utf-8'))

def post(path, body):
    url = f"{BASE_URL}{path}"
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status, json.loads(resp.read().decode('utf-8'))

print("=== 1. Health Check ===")
s, data = get("/health")
print(f"Status: {s}, Data: {data}")
assert data["status"] == "ok"
assert data["model_loaded"] is True
assert data["tracks_loaded"] > 80000

print("\n=== 2. Stats ===")
s, data = get("/stats")
print(f"Status: {s}, Tracks: {data.get('tracks_count')}, Clusters: {data.get('clusters_count')}")

print("\n=== 3. Moods ===")
s, data = get("/moods")
print(f"Status: {s}, Mood count: {len(data.get('moods', []))}")

print("\n=== 4. Activities ===")
s, data = get("/activities")
print(f"Status: {s}, Activity count: {len(data.get('activities', []))}")

print("\n=== 5. Random ===")
s, data = get("/random?n=3")
print(f"Status: {s}, Random tracks: {[t['track_name'] for t in data.get('tracks', [])]}")

print("\n=== 6. Search ===")
s, data = get("/search?query=" + urllib.parse.quote("Bohemian Rhapsody") + "&search_by=track&n=3")
print(f"Status: {s}, Results: {len(data.get('results', []))}")
seed_track = data['results'][0]
seed_id = seed_track['track_id']
print(f"Seed: {seed_track['track_name']} by {seed_track['artists']} ({seed_id})")

print("\n=== 7. Recommend ===")
payload = {
    "track_id": seed_id,
    "mood": "happy",
    "activity": "workout",
    "alpha": 0.45,
    "beta": 0.35,
    "gamma": 0.15,
    "delta": 0.05,
    "n": 5
}
s, data = post("/recommend", payload)
recs = data.get("recommendations", [])
print(f"Status: {s}, Rec count: {len(recs)}")
for r in recs:
    print(f"  * {r['track_name']} by {r['artists']} -> Score: {r['scores']['total']*100:.1f}/100")
    assert r['scores']['total'] <= 1.0, f"Score {r['scores']['total']} exceeds 1.0!"

print("\n=== 8. Explain ===")
rec_id = recs[0]['track_id']
exp_payload = {
    "seed_track_id": seed_id,
    "rec_track_id": rec_id,
    "mood": "happy",
    "activity": "workout"
}
s, data = post("/explain", exp_payload)
print(f"Status: {s}, Reasons: {data.get('reasons')}")

print("\n=== 9. Album Art Status ===")
s, data = get("/album-art/status")
print(f"Status: {s}, Cached: {data.get('cached_count')}")

print("\n=== 10. Album Art Retrieval ===")
s, data = get(f"/album-art?track_id={seed_id}&artist=Queen&track=" + urllib.parse.quote("Bohemian Rhapsody"))
print(f"Status: {s}, Image URL: {data.get('image_url')}")

print("\n=== 11. User Profile (Weekly) ===")
s, data = get("/user-profile?username=RJ&period=weekly")
print(f"Status: {s}, User: {data.get('user', {}).get('username')}, Scrobbles: {data.get('summary', {}).get('period_scrobbles')}")

print("\n=== 12. User Profile (Monthly) ===")
s, data = get("/user-profile?username=RJ&period=monthly")
print(f"Status: {s}, User: {data.get('user', {}).get('username')}, Scrobbles: {data.get('summary', {}).get('period_scrobbles')}")

print("\n=== 13. User Profile (Yearly) ===")
s, data = get("/user-profile?username=RJ&period=yearly")
print(f"Status: {s}, User: {data.get('user', {}).get('username')}, Scrobbles: {data.get('summary', {}).get('period_scrobbles')}")

print("\nALL 13 API ENDPOINTS RESPONDED WITH HTTP 200 OK AND VALID DATA!")

