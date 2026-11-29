---
name: openverse-audio
description: Search and download free, openly-licensed (CC0 / Public Domain) background music, ambient beds, and real-world sound effects from the Openverse Audio API (api.openverse.org). Use when a video needs CC0 background music, ambient soundscapes, or niche real recordings not in local SFX libraries.
---

# Openverse Audio (`api.openverse.org`)

Search ~5.2M openly-licensed audio recordings with zero API key required. Always filter to `cc0,pdm` by default so tracks are safe for YouTube, Reels, Shorts, and commercial client work without attribution requirements.

## Usage

```powershell
& "e:\OCTOBER\Reel Studio\.venv\Scripts\python.exe" "e:\OCTOBER\Reel Studio\.agents\skills\openverse-audio\scripts\search_openverse.py" "dark ambient synth" --limit 5 --download "work/audio"
```

### Options
- `--license`: Comma-separated licenses (default: `cc0,pdm`).
- `--min-dur`: Minimum duration in seconds (e.g. `30` for background music).
- `--max-dur`: Maximum duration in seconds (e.g. `5` for short SFX).
- `--limit`: Number of results to return (default: `5`).
- `--download <dir>`: Optional folder to download the matching `.mp3`/audio files into.
