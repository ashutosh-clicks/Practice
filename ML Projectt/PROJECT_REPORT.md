# Project Report: find.fm — Hybrid Music Recommendation & Scrobbler Discovery System

**Date:** November 2026  
**Project Directory:** `music-recommender/`  
**Application Stack:** Python (FastAPI, scikit-learn, SciPy, pandas) · Next.js 16 (React 19, TypeScript, Recharts, Lucide React)

---

## 1. Executive Summary

**find.fm** is a full-stack, explainable hybrid music recommendation and listening-analytics platform inspired by **Last.fm**. Traditional single-paradigm recommenders suffer from cold-start failures (collaborative filtering alone cannot recommend unrated tracks) or narrow filter bubbles and acoustic false positives (audio-only matching pairs unrelated genres with similar tempo/loudness).

To address these limitations, **find.fm** fuses four distinct signals—**Content-Based Audio Clustering**, **Item-Based Collaborative Filtering**, **Context-Aware Mood & Activity Alignment**, and **Popularity Normalization**—with **dynamic weight normalization**, a **semantic genre-affinity matrix**, and **artist/title de-duplication**. In addition, the platform integrates official album artwork retrieval (Last.fm API with iTunes Search API fallback) and a live Last.fm Scrobbler Profile dashboard for weekly, monthly, and yearly listening trend visualization.

---

## 2. Problem Statement & Objectives

### 2.1 Challenges Addressed
1. **Cold-Start & Sparsity:** User-artist listening matrices are extremely sparse (`~99.72%` empty cells), leaving long-tail tracks without collaborative signals.
2. **Acoustic False Positives:** Purely continuous audio similarity (tempo, loudness, energy) can match stylistically incompatible tracks (e.g., Broadway show-tunes or comedy tracks matching mainstream pop).
3. **Artist Monopoly & Duplicate Editions:** Unfiltered collaborative filtering often fills top-N lists with multiple tracks from the same artist or redundant remastered/live versions of the same song.
4. **Score Calibration:** Unnormalized user-tunable weights ($\alpha, \beta, \gamma, \delta$) previously allowed hybrid match scores to exceed `100/100`.
5. **Lack of Transparency:** Black-box recommendations give users no insight into *why* a track was suggested or how acoustic features (such as Spotify's `instrumentalness`) behave.

### 2.2 Project Objectives
- Build an end-to-end ML pipeline combining **81,344 Spotify tracks** across **113 genres** with **92,834 Last.fm scrobble interactions** across **17,632 artists**.
- Guarantee bounded, calibrated match scores strictly in $[0, 100]$.
- Provide real-time Explainable AI (XAI) breakdowns for every recommended track.
- Deliver a responsive, Last.fm-themed web interface (`#D51007` crimson dark mode) with scoped search, interactive mood/activity controls, and personal Last.fm trend analytics.

---

## 3. Datasets & Preprocessing

### 3.1 Data Sources
| Dataset | Scale (After Preprocessing) | Key Attributes | Role in Pipeline |
| :--- | :--- | :--- | :--- |
| **Spotify Tracks Dataset** (`backend/data/spotify/dataset.csv`) | **81,344** unique tracks, **113** genres | `track_id`, `track_name`, `artists`, `album_name`, `popularity`, `duration_ms`, `track_genre`, and 9 audio features | Content-based clustering, mood classification, context alignment, search |
| **Last.fm HetRec 2011** (`backend/data/lastfm/artists.dat`, `user_artists.dat`) | **17,632** artists, **92,834** listening records | `userid`, `artistid`, `weight` (play count), artist names | Item-based collaborative filtering via sparse user-artist matrix |

### 3.2 Preprocessing Pipeline (`backend/recommender.py`)
1. **Deduplication & Cleaning:** Raw Spotify records are deduplicated on `(track_name, artists)` and filtered for missing audio features.
2. **Dual-Stage Feature Scaling:**
   - `loudness` (dB) and `tempo` (BPM) are first scaled to $[0, 1]$ via `MinMaxScaler` (`loudness_norm`, `tempo_norm`).
   - All 9 feature columns—`danceability`, `energy`, `loudness_norm`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo_norm`—are then standardized to zero mean and unit variance using `StandardScaler`.
3. **Log-Normalization of Scrobbles:** Last.fm play counts (`weight`) exhibit heavy power-law skew from super-listeners. Play counts are transformed via $w' = \ln(1 + w)$ (`np.log1p`) before constructing a `scipy.sparse.csr_matrix` of shape `(n_artists, n_users)`.
4. **Serialization:** Trained artifacts (`kmeans.pkl`, `scaler.pkl`, `norm_scalers.pkl`, `artist_matrix.pkl`, `artist_mappings.pkl`, `spotify_processed.parquet`, `lastfm_artists.parquet`) are saved to `backend/models/` by `backend/initialize.py` for sub-second API startup.

---

## 4. System Architecture

```mermaid
flowchart TD
    subgraph Data["Data & External APIs"]
        D1["Spotify CSV<br/>81,344 Tracks · 113 Genres"]
        D2["Last.fm HetRec 2011<br/>17,632 Artists · 92,834 Scrobbles"]
        D3["Live Last.fm API + iTunes Search API"]
    end

    subgraph Backend["FastAPI Backend (Port 8000)"]
        M1["K-Means (k=60) + Cosine Similarity"]
        M2["Sparse CSR Matrix + Fuzzy Artist Bridge"]
        M3["ContextEngine (Russell Moods + 8 Activities)"]
        M4["Hybrid Scorer + Genre Affinity + Diversity Filter"]
        M5["AlbumArtManager (JSON Cache) & LastFmUserService"]
    end

    subgraph Frontend["Next.js 16 Frontend (Port 3000)"]
        F1["Discover Tab: SearchBar, ContextPanel, SongCard, SongTile"]
        F2["Visuals: FeatureRadarChart, ExplanationModal, ModelStatsModal"]
        F3["Profile Tab: ProfileView + Weekly/Monthly/Yearly SVG Trends"]
    end

    D1 --> M1 & M3
    D2 --> M2
    M1 & M2 & M3 --> M4
    D3 --> M5
    M4 & M5 --> F1 & F2 & F3
```

---

## 5. Methodology & Algorithmic Design

### 5.1 Content-Based Filtering (`_content_scores`)
- **Clustering:** Tracks are partitioned into **$k = 60$ clusters** using `KMeans(n_clusters=60, random_state=42, n_init="auto")`, validated in `backend/notebooks/03_clustering.py` via Elbow inertia curves, Silhouette analysis, and 2D PCA projection.
- **Candidate Selection:** Given a seed track, cosine similarity is computed against all tracks in the seed's cluster (taking up to `350` top candidates) plus an overflow of the top 10% (`>= 90th percentile`) most similar tracks across other clusters to prevent hard cluster boundary misses.

### 5.2 Item-Based Collaborative Filtering (`_collaborative_artist_scores`)
- **Artist Bridging:** Because Spotify artist strings (`artists_lower`) may differ slightly from Last.fm artist names, `thefuzz.process.extractOne` (with `score_cutoff=70`) bridges the seed artist to its Last.fm artist code.
- **On-Demand Similarity:** Rather than precomputing a dense $17.6\text{K} \times 17.6\text{K}$ matrix, cosine similarity is computed on demand between the seed artist's sparse user vector and `self.artist_matrix`, returning the top 100 peer artists normalized to $[0, 1]$.

### 5.3 Context-Aware Engine (`backend/context_engine.py`)
- **Russell's Circumplex Model of Affect:** Every track is classified into one of 5 quadrants using `valence` and `energy`:
  - `happy` (*Happy / Euphoric*: $v \in [0.6, 1.0], e \in [0.6, 1.0]$)
  - `calm` (*Calm / Peaceful*: $v \in [0.6, 1.0], e \in [0.0, 0.4]$)
  - `sad` (*Sad / Melancholic*: $v \in [0.0, 0.4], e \in [0.0, 0.4]$)
  - `intense` (*Angry / Intense*: $v \in [0.0, 0.4], e \in [0.6, 1.0]$)
  - `neutral` (*Neutral*: fallback region)
- **Activity Alignment:** Cosine similarity is computed against 9-dimensional target vectors for 8 activities: `focus`, `study`, `workout`, `sleep`, `party`, `meditation`, `commute`, and `creative`.

### 5.4 Hybrid Fusion, Genre Affinity & Diversity Filtering
1. **Dynamic Weight Normalization:** Raw slider weights ($\alpha, \beta, \gamma, \delta$) are clamped $\ge 0$ (with $\delta = 0$ when no mood/activity is active) and normalized:
   $$\hat{w}_i = \frac{w_i}{\alpha + \beta + \gamma + \delta}, \quad \sum \hat{w}_i = 1.0$$
2. **Candidate Pool Enrichment:** Combines content candidates (`350`), top collaborative filtering tracks (`150`), and top popular tracks in the seed's genre (`100`), excluding the seed track itself.
3. **Semantic Genre Affinity (`compute_genre_affinity`):** Applies a multiplier $\text{Affinity}_{\text{genre}} \in [0.35, 1.25]$ across 9 genre families (`rock`, `metal`, `pop`, `electronic`, `hip-hop`, `folk_acoustic`, `classical`, `ambient_chill`, `latin`):
   - Exact genre match: `1.25`
   - Same genre family: `1.15`
   - Cross-family mismatch (e.g., classical vs. metal/hip-hop/electronic): `0.40`
   - Novelty genres (`children`, `kids`, `disney`, `comedy`, `show-tunes`, `anime`) when seed is non-novelty: `0.35`
4. **Bounded Final Score:**
   $$\text{Score}_{100} = \text{round}\Big(100 \times \text{clip}\big((\hat{\alpha} C + \hat{\beta} CF + \hat{\gamma} Pop + \hat{\delta} Ctx) \times \text{Affinity}_{\text{genre}}, \; 0.0, \; 1.0\big)\Big)$$
5. **De-Duplication & Artist Diversity:** `clean_title()` strips `- Remastered`, `- Live`, `(feat. ...)`, and edition suffixes to prevent duplicate songs, while an artist cap limits results to **max 2 tracks per artist** (**max 1** for the seed's own artist).

---

## 6. Implementation Details

### 6.1 Backend REST API (`backend/main.py`)
Built with **FastAPI 0.108.0** and **Uvicorn 0.25.0**, resolving model paths relative to `__file__` so the server starts reliably from any working directory:
- `GET /health`, `GET /stats`, `GET /moods`, `GET /activities`, `GET /random`
- `GET /search` (tiered exact $\rightarrow$ prefix $\rightarrow$ substring $\rightarrow$ fuzzy fallback across `all`, `track`, or `artist`)
- `POST /recommend` & `POST /explain`
- `GET /album-art`, `POST /import-lastfm-art`, `GET /album-art/status` (`backend/album_art.py`)
- `GET /user-profile` (`backend/lastfm_user.py` for `weekly`, `monthly`, and `yearly` Last.fm summaries)

### 6.2 Frontend Application (`frontend/`)
Built with **Next.js 16.4.3** (App Router, Turbopack), **React 19.3.0**, **TypeScript**, **Recharts 3.10.1**, and **Lucide React 1.61.0**:
- **Discover Workspace (`app/page.tsx`):** `SearchBar` with scope pills and quick-seed chips, `ContextPanel` with 4 weight presets and sliders, `SongCard` (seed track + 6-axis `FeatureRadarChart`), `RecommendationGrid` + `SongTile` (`0–100` score gauge, Top 5 / Top 10 toggle, clipboard playlist export), and `ExplanationModal`.
- **Profile Workspace (`components/ProfileView.tsx`):** Last.fm username lookup, period switcher (`weekly`, `monthly`, `yearly`), KPI cards, SVG listening-trend area chart, top artists/tracks/albums, and acoustic mood alignment with one-click track seeding.

---

## 7. Engineering Challenges & Resolutions

| Challenge | Root Cause | Resolution Implemented |
| :--- | :--- | :--- |
| **Scores Exceeding 100** | Slider weights ($\alpha+\beta+\gamma+\delta$) could sum to $> 1.0$ (e.g., `1.4`), pushing `total * 100` above 100. | Added dynamic weight normalization ($\sum \hat{w}_i = 1.0$) and `np.clip(..., 0.0, 1.0)` in `recommender.py`, plus `Math.min(100, Math.max(0, ...))` guards in `SongTile.tsx`, `SongCard.tsx`, and `page.tsx`. |
| **Genre Drift & Artist Monopolies** | Pure 9-feature audio matching paired show-tunes/comedy with pop; CF flooded results with 4–5 tracks per artist and remasters. | Implemented `GENRE_FAMILIES`, `NOVELTY_GENRES`, `clean_title()` deduplication, and the max-2-per-artist diversity cap. |
| **Working-Directory Path Failures** | Hardcoded relative `"models"` paths failed when launching uvicorn outside `backend/`. | Anchored `MODEL_DIR` and `cache_file` to `os.path.dirname(os.path.abspath(__file__))` in `main.py`, `recommender.py`, and `album_art.py`, and added `start_all.bat`. |
| **Last.fm API 403 Forbidden** | Custom `User-Agent` headers were rejected by Last.fm/Cloudflare. | Updated request headers in `lastfm_user.py` and `album_art.py` to standard browser `User-Agent` strings, keeping simulated fallback intact. |
| **`MoodQuadrant` Startup Crash** | `MoodQuadrant` dataclass expected 8 positional arguments while instantiations passed 7 after emoji removal. | Reordered `emoji: str = ""` as an optional trailing field in `backend/context_engine.py`. |
| **Radar Chart "Instrumental = 0%" Confusion** | Spotify's `instrumentalness` measures *absence of vocals* (vocal rock/pop tracks score `~0.0003`, rounding to `0%`), whereas users interpreted it as instrument presence. | Verified dataset clusters (16,078 tracks $>0.50$; Cluster #11 mean `0.877`), relabeled the axis to `No Vocals (Inst)` in `FeatureRadarChart.tsx`, added dynamic vocal/instrumental tooltips, and added an explanatory footnote in `ExplanationModal.tsx`. |

---

## 8. Verification Summary

- **Backend API Verification:** All 13 endpoints (`/health`, `/stats`, `/moods`, `/activities`, `/random`, `/search`, `/recommend`, `/explain`, `/album-art/status`, `/album-art`, and `/user-profile` across weekly/monthly/yearly) were verified returning `HTTP 200 OK` with `81,344` tracks loaded.
- **Scoring & Quality Verification:**
  - *Bohemian Rhapsody* (Queen) recommended classic/hard/psych-rock peers (*The Beatles*, *Led Zeppelin*, *Aerosmith*, *Pink Floyd*, *Guns N' Roses*) with bounded scores (`87.8–97.9/100`) even when raw input weights summed to `2.8`.
  - *Blinding Lights* (The Weeknd) recommended electronic/pop/dance peers (*Elley Duhé*, *Taylor Swift*, *Sia*, *Alan Walker*, *Owl City*) with bounded scores (`63.6–72.2/100`).
- **Instrumental Feature Verification:** Confirmed non-vocal tracks (*Clair de Lune* `91.9%`, *Moonlight Sonata* `91.6%`, *Experience* `96.1%`, *Sandstorms* `94.0%`) reflect high instrumentalness in both the Parquet store and K-Means clusters.

---

## 9. How to Run

- **One-Click Windows Launcher:** Double-click `music-recommender/start_all.bat` to launch the FastAPI backend (`http://127.0.0.1:8000`), the Next.js frontend (`http://localhost:3000`), and open the browser automatically.
- **Manual Launch:**
  - Backend: `cd music-recommender\backend && .\venv\Scripts\uvicorn.exe main:app --host 127.0.0.1 --port 8000`
  - Frontend: `cd music-recommender\frontend && npm run dev`

---

## 10. Limitations & Future Scope

1. **Mood-Only Context Scoring:** `ContextEngine.compute_alignment_scores` currently computes target cosine similarity when an `activity` is selected; mood-only queries rely on the post-scoring hard mood filter (`mood_key`) rather than continuous target vectors.
2. **Artist-Level Collaborative Granularity:** Last.fm HetRec 2011 provides user-artist scrobble counts rather than track-level user interactions, so CF scores are projected from artist similarity onto tracks.
3. **Future Enhancements:** Track-level collaborative embeddings, user feedback persistence (like/skip reinforcement), and playlist export directly to Spotify/Last.fm OAuth accounts.
