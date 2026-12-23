import urllib.request
import json

url = "https://ws.audioscrobbler.com/2.0/?method=user.getinfo&user=RJ&api_key=b25b959554ed76058ac220b7b2e0a026&format=json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
try:
    with urllib.request.urlopen(req, timeout=5) as resp:
        print("Success:", resp.read().decode('utf-8')[:200])
except Exception as e:
    print("Error:", e)

