import os

# 1. Update recommender.py
rec_path = r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\recommender.py"
with open(rec_path, "r", encoding="utf-8") as f:
    rec_code = f.read()

target = '    def __init__(self, model_dir: str = "models"):\n        self.model_dir = model_dir'
replacement = '''    def __init__(self, model_dir: Optional[str] = None):
        if model_dir is None:
            model_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
        self.model_dir = model_dir'''

if target in rec_code:
    rec_code = rec_code.replace(target, replacement, 1)
    print("recommender.py replaced (LF)")
elif target.replace("\n", "\r\n") in rec_code:
    rec_code = rec_code.replace(target.replace("\n", "\r\n"), replacement.replace("\n", "\r\n"), 1)
    print("recommender.py replaced (CRLF)")
else:
    print("Target not found in recommender.py")

with open(rec_path, "w", encoding="utf-8") as f:
    f.write(rec_code)

# 2. Update lastfm_user.py User-Agent
lfm_path = r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\lastfm_user.py"
with open(lfm_path, "r", encoding="utf-8") as f:
    lfm_code = f.read()

ua_old = 'headers={"User-Agent": "find-fm-scrobbler/1.0 (https://github.com/ashutosh-clicks/find.fm)"}'
ua_new = 'headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}'
if ua_old in lfm_code:
    lfm_code = lfm_code.replace(ua_old, ua_new)
    print("lastfm_user.py User-Agent updated")

with open(lfm_path, "w", encoding="utf-8") as f:
    f.write(lfm_code)

# 3. Update album_art.py User-Agent and cache_file default
art_path = r"c:\Users\asuso\Desktop\Github Repos\Practice\music-recommender\backend\album_art.py"
with open(art_path, "r", encoding="utf-8") as f:
    art_code = f.read()

art_ua_old = 'headers={"User-Agent": "MusicMind-ML/1.0"}'
art_ua_new = 'headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}'
if art_ua_old in art_code:
    art_code = art_code.replace(art_ua_old, art_ua_new)
    print("album_art.py User-Agent updated")

art_target = '    def __init__(self, cache_file: str = "models/album_art_cache.json"):'
art_repl = '''    def __init__(self, cache_file: Optional[str] = None):
        if cache_file is None:
            cache_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "album_art_cache.json")'''
if art_target in art_code:
    art_code = art_code.replace(art_target, art_repl, 1)
    print("album_art.py cache_file updated (LF)")
elif art_target.replace("\n", "\r\n") in art_code:
    art_code = art_code.replace(art_target.replace("\n", "\r\n"), art_repl.replace("\n", "\r\n"), 1)
    print("album_art.py cache_file updated (CRLF)")

with open(art_path, "w", encoding="utf-8") as f:
    f.write(art_code)

print("Done updating backend files.")

