# find.fm — Hybrid Music Recommendation & Scrobbler Discovery Platform

**find.fm** is a full-stack machine learning web application for music discovery and listening-trend analytics. Inspired by **Last.fm**, it combines audio-feature clustering, user-artist collaborative filtering, and psychological mood/activity modeling to generate explainable, bounded (`0–100`) track recommendations across **81,344 tracks** and **113 genres**, alongside a live Last.fm profile analytics dashboard.

---

## 1. Core Capabilities

1. **Hybrid Multi-Signal Recommendation Engine (`backend/recommender.py`)**
   - **Content-Based Filtering:** Groups 81,344 Spotify tracks into **$k = 60$ K-Means clusters** using 9 normalized audio features (`danceability`, `energy`, `loudness_norm`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo_norm`) and ranks candidates via cosine similarity.
   - **Item-Based Collaborative Filtering:** Queries a sparse user-artist scrobble matrix built from the **Last.fm HetRec 2011** dataset (**17,632 artists**, **92,834 listening records**, ~99.72% sparsity) using log-normalized play counts.
   - **Context-Aware Alignment (`backend/context_engine.py`):** Maps tracks onto **Russell's Circumplex Model of Affect** (`happy`, `calm`, `sad`, `intense`, `neutral`) and scores alignment against 8 activity target vectors (`focus`, `study`, `workout`, `sleep`, `party`, `meditation`, `commute`, `creative`).
   - **Dynamic Weight Normalization & Bounded Scoring:** Automatically normalizes user-tuned weights ($\alpha, \beta, \gamma, \delta$) to sum to `1.0` and clips final scores to $[0.0, 1.0]$ so match scores never exceed `100/100`.
   - **Semantic Genre Affinity & Diversity Control:** Applies a genre-family affinity matrix (`rock`, `metal`, `pop`, `electronic`, `hip-hop`, `folk_acoustic`, `classical`, `ambient_chill`, `latin`) while penalizing novelty mismatches (`children`, `kids`, `disney`, `comedy`, `show-tunes`, `anime`), strips remaster/live duplicates via `clean_title()`, and caps results at 2 tracks per artist (1 for the seed artist).

2. **Scoped Search & Explainable AI**
   - **Tiered Track & Artist Search:** Supports `all`, `track`, and `artist` search scopes with exact, prefix, substring, and fuzzy typo-tolerant matching (`thefuzz`).
   - **Recommendation Breakdown (`POST /explain`):** Explains *why* a track was recommended (shared audio cluster, cosine similarity percentage, mood/activity alignment, and a feature-by-feature comparison table).
   - **Interactive Radar Visualization (`frontend/components/FeatureRadarChart.tsx`):** Plots 6 core audio dimensions (`Dance`, `Energy`, `Valence`, `Acoustic`, `No Vocals (Inst)`, `Speech`) using Recharts with contextual tooltips explaining Spotify's `instrumentalness` metric.

3. **Official Album Artwork Pipeline (`backend/album_art.py`)**
   - Fetches official cover art via Last.fm (`track.getInfo` / `album.getInfo`) with a zero-key fallback to the iTunes Search API (`600×600` artwork).
   - Persists resolved URLs to `backend/models/album_art_cache.json` and supports batch importing for popular catalog tracks (`POST /import-lastfm-art`).

4. **Last.fm Profile & Listening Trends (`backend/lastfm_user.py`, `frontend/components/ProfileView.tsx`)**
   - Looks up any public Last.fm username across **Weekly** (`7day`), **Monthly** (`1month`), and **Yearly** (`12month`) timeframes, with a deterministic simulated fallback if the external API is unreachable.
   - Displays KPI summaries (period scrobbles, daily average, listening hours, top genre, mood alignment, artist diversity score), an SVG listening-volume area chart, top artists/tracks/albums, and an acoustic/mood profile mapped against the Spotify catalog—with one-click **Seed** actions back into the recommender.

5. **Last.fm-Inspired UI (`frontend/`)**
   - Built with **Next.js 16.4.3** (App Router, Turbopack), **React 19.3**, **TypeScript**, **Recharts**, and **Lucide React** SVG icons.
   - Styled with Last.fm crimson (`#D51007`) and dark matte charcoal surfaces, featuring staggered tile animations, Top 5 / Top 10 toggles, clipboard playlist export, weight presets, and diagnostic modals (`HowItWorksModal`, `ModelStatsModal`, `LastFmImportModal`).

---

## 2. System Architecture

```mermaid
flowchart TD
    subgraph Data["Datasets & External APIs"]
        S["Spotify Tracks CSV<br/>81,344 tracks · 113 genres"]
        L["Last.fm HetRec 2011<br/>17,632 artists · 92,834 records"]
        LFM["Live Last.fm API + iTunes Fallback<br/>User Profiles & Album Art"]
    end

    subgraph ML["ML Pipeline & Feature Store (backend/models/)"]
        SC["StandardScaler + MinMaxScaler<br/>(Loudness & Tempo)"]
        KM["K-Means Clustering (k=60)"]
        CF["Sparse Artist-User CSR Matrix"]
        CE["ContextEngine<br/>Russell Mood Quadrants & 8 Activities"]
    end

    subgraph API["FastAPI Backend (Port 8000)"]
        REC["MusicRecommender<br/>Normalized Hybrid + Genre Affinity + Diversity"]
        USR["LastFmUserService"]
        ART["AlbumArtManager + Disk Cache"]
    end

    subgraph UI["Next.js Frontend (Port 3000)"]
        DISC["Discover Tab<br/>SearchBar · ContextPanel · SongCard · SongTile"]
        PROF["Profile Tab<br/>ProfileView · SVG Trend Chart"]
    end

    S --> SC --> KM --> REC
    L --> CF --> REC
    CE --> REC
    LFM --> USR & ART
    ART --> REC
    REC & USR --> UI
```

---

## 3. Repository Structure

```text
music-recommender/
├── start_all.bat                        # Windows launcher (starts backend, frontend, & browser)
├── start_backend.bat                    # Starts FastAPI on 127.0.0.1:8000
├── start_frontend.bat                   # Starts Next.js on localhost:3000
├── README.md                            # Original project quick-start guide
├── PROJECT_OVERVIEW.md                  # Detailed project documentation
├── backend/
│   ├── main.py                          # FastAPI app, CORS, lifespan model loader, & routes
│   ├── recommender.py                   # MusicRecommender (search, hybrid scoring, explain, stats)
│   ├── context_engine.py                # MoodQuadrant (Russell's model) & ACTIVITY_PROFILES
│   ├── album_art.py                     # AlbumArtManager (Last.fm + iTunes + JSON cache)
│   ├── lastfm_user.py                   # LastFmUserService (weekly/monthly/yearly trends)
│   ├── initialize.py                    # Offline training pipeline (fits & saves all artifacts)
│   ├── create_demo_dataset.py           # Helper to generate synthetic/demo data
│   ├── requirements.txt                 # Python dependencies (FastAPI, scikit-learn, pandas, etc.)
│   ├── data/
│   │   ├── spotify/dataset.csv          # Raw Spotify tracks dataset
│   │   └── lastfm/                      # HetRec 2011 artists.dat & user_artists.dat
│   ├── models/                          # Serialized artifacts (kmeans.pkl, scalers, parquet, cache)
│   └── notebooks/                       # EDA, clustering, and CF analysis scripts (01–04)
└── frontend/
    ├── package.json                     # Next.js 16.4.3, React 19.3, Recharts, Lucide React
    ├── app/
    │   ├── layout.tsx & globals.css     # App shell and Last.fm dark-theme design tokens
    │   └── page.tsx                     # Main Discover & Profile workspace orchestration
    ├── components/
    │   ├── SearchBar.tsx                # Scoped search (All / Song Name / Artist) + quick chips
    │   ├── ContextPanel.tsx             # Mood quadrants, activity tiles, & weight sliders
    │   ├── SongCard.tsx                 # Seed track card with FeatureRadarChart
    │   ├── SongTile.tsx                 # Ranked recommendation tile with 0–100 score gauge
    │   ├── RecommendationGrid.tsx       # Animated grid container & loading skeletons
    │   ├── FeatureRadarChart.tsx        # 6-axis Recharts audio profile radar
    │   ├── ProfileView.tsx              # Last.fm username lookup & listening trend charts
    │   ├── ExplanationModal.tsx         # Explainable AI breakdown modal
    │   ├── HowItWorksModal.tsx          # Hybrid scoring formula & architecture guide
    │   ├── ModelStatsModal.tsx          # Live dataset & cluster telemetry modal
    │   └── LastFmImportModal.tsx        # Batch album art importer modal
    ├── lib/api.ts                       # Typed fetch wrapper for FastAPI endpoints
    └── types/index.ts                   # Shared TypeScript interfaces
```

---

## 4. API Endpoints (`backend/main.py`)

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Returns server status, `model_loaded` flag, and total tracks loaded. |
| `GET` | `/stats` | Returns track count, cluster count, feature list, artist count, interactions, and sparsity. |
| `GET` | `/search` | Searches tracks by `query`, `search_by` (`all` \| `track` \| `artist`), and `n`. |
| `POST` | `/recommend` | Computes normalized hybrid recommendations for a `track_id` with mood, activity, and weights. |
| `POST` | `/explain` | Returns similarity reasons and per-feature comparison between seed and recommended track. |
| `GET` | `/moods` | Lists all 5 Russell Circumplex mood quadrants. |
| `GET` | `/activities` | Lists all 8 activity profiles (`focus`, `study`, `workout`, `sleep`, etc.). |
| `GET` | `/random` | Returns `n` random popular tracks for "Surprise Me" discovery. |
| `GET` | `/album-art` | Resolves or returns cached artwork URL for a track. |
| `POST` | `/import-lastfm-art` | Batch-caches artwork for the top `limit` popular tracks. |
| `GET` | `/album-art/status` | Reports cached artwork count and Last.fm key availability. |
| `GET` | `/user-profile` | Returns Last.fm user summary, trend points (`weekly`/`monthly`/`yearly`), and acoustic alignment. |

---

## 5. Tech Stack

- **Backend & ML:** Python 3.11, FastAPI `0.108.0`, Uvicorn `0.25.0`, pandas `2.1.4`, NumPy `1.26.2`, scikit-learn `1.3.2`, SciPy `1.11.4`, `thefuzz` `0.22.1`, PyArrow `14.0.2`.
- **Frontend:** Next.js `16.4.3`, React `19.3.0`, TypeScript `^5`, Recharts `^3.10.1`, Lucide React `^1.61.0`.

---

## 6. Running the Project

### Option A: One-Click Windows Launcher
Double-click [`start_all.bat`](file:///c:/Users/asuso/Desktop/Github%20Repos/Practice/music-recommender/start_all.bat) to launch both servers in dedicated console windows and open `http://localhost:3000`.

### Option B: Manual Terminal Setup
1. **Backend (Port 8000):**
   ```powershell
   cd music-recommender\backend
   .\venv\Scripts\uvicorn.exe main:app --host 127.0.0.1 --port 8000
   ```
   *(If training models from scratch with datasets in `backend/data/`, run `.\venv\Scripts\python.exe initialize.py` once first.)*

2. **Frontend (Port 3000):**
   ```powershell
   cd music-recommender\frontend
   npm run dev
   ```

3. Open **`http://localhost:3000`** in your browser (API interactive docs available at **`http://127.0.0.1:8000/docs`**).

