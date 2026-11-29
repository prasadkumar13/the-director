---
name: stock-broll
description: Search and download free HD/4K vertical (9:16) or landscape stock B-roll videos and photos from Pexels and Pixabay APIs. Use alongside media-picker whenever a video needs clean stock B-roll footage or photos on demand.
---

# Stock B-Roll (`Pexels` & `Pixabay`)

Fetch free stock videos and photos on demand, defaulting to **portrait (9:16)** HD/4K for Reels, Shorts, and TikTok.

## Setup (Free API Key)
Set one or both environment variables (or put them in `config.json` in this skill folder):
- `PEXELS_API_KEY` — free at `pexels.com/api`
- `PIXABAY_API_KEY` — free at `pixabay.com/api/docs`

## Usage

```powershell
& "e:\OCTOBER\Reel Studio\.venv\Scripts\python.exe" "e:\OCTOBER\Reel Studio\.agents\skills\stock-broll\scripts\fetch_broll.py" "developer coding night" --provider pexels --type video --orientation portrait --limit 5 --download "work/broll"
```

### Options
- `--provider`: `pexels` (default) or `pixabay`
- `--type`: `video` (default) or `photo`
- `--orientation`: `portrait` (default, 9:16), `landscape` (16:9), or `square`
- `--limit`: Number of results (default: `5`)
- `--download <dir>`: Optional folder to download the best HD file for each result
