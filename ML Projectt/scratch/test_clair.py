import urllib.request
import urllib.parse
import json

BASE_URL = "http://127.0.0.1:8000"

def get(path):
    url = f"{BASE_URL}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status, json.loads(resp.read().decode('utf-8'))

s, res = get("/search?query=" + urllib.parse.quote("Clair de Lune") + "&n=1")
track = res["results"][0]
print(f"Track: {track['track_name']} by {track['artists']}")
print("Features:", json.dumps(track["features"], indent=2))

