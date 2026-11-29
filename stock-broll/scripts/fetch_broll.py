import argparse
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.json"

def get_key(name: str) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    if CONFIG_PATH.exists():
        try:
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            return str(data.get(name, "")).strip()
        except Exception:
            pass
    return ""

def search_pexels(query: str, media_type: str, orientation: str, limit: int, key: str):
    headers = {"Authorization": key, "User-Agent": "ReelStudio-StockBroll/1.0"}
    if media_type == "video":
        url = f"https://api.pexels.com/videos/search?{urllib.parse.urlencode({'query': query, 'orientation': orientation, 'per_page': limit})}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        out = []
        for v in data.get("videos", []):
            files = sorted(v.get("video_files", []), key=lambda f: f.get("width") or 0, reverse=True)
            hd = next((f for f in files if (f.get("width") or 0) <= 1920), files[0] if files else None)
            if hd:
                out.append({
                    "id": v.get("id"),
                    "duration_s": v.get("duration"),
                    "width": hd.get("width"),
                    "height": hd.get("height"),
                    "url": hd.get("link"),
                    "ext": "mp4",
                })
        return out
    else:
        url = f"https://api.pexels.com/v1/search?{urllib.parse.urlencode({'query': query, 'orientation': orientation, 'per_page': limit})}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        return [
            {
                "id": p.get("id"),
                "width": p.get("width"),
                "height": p.get("height"),
                "url": p.get("src", {}).get("large2x") or p.get("src", {}).get("original"),
                "ext": "jpg",
            }
            for p in data.get("photos", [])
        ]

def search_pixabay(query: str, media_type: str, orientation: str, limit: int, key: str):
    ori_map = {"portrait": "vertical", "landscape": "horizontal", "square": "all"}
    ori = ori_map.get(orientation, "vertical")
    if media_type == "video":
        url = f"https://pixabay.com/api/videos/?{urllib.parse.urlencode({'key': key, 'q': query, 'per_page': limit})}"
        req = urllib.request.Request(url, headers={"User-Agent": "ReelStudio-StockBroll/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        out = []
        for v in data.get("hits", []):
            vid = v.get("videos", {}).get("large") or v.get("videos", {}).get("medium") or {}
            if vid.get("url"):
                out.append({
                    "id": v.get("id"),
                    "duration_s": v.get("duration"),
                    "width": vid.get("width"),
                    "height": vid.get("height"),
                    "url": vid.get("url"),
                    "ext": "mp4",
                })
        return out
    else:
        url = f"https://pixabay.com/api/?{urllib.parse.urlencode({'key': key, 'q': query, 'orientation': ori, 'per_page': limit, 'image_type': 'photo'})}"
        req = urllib.request.Request(url, headers={"User-Agent": "ReelStudio-StockBroll/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        return [
            {
                "id": p.get("id"),
                "width": p.get("imageWidth"),
                "height": p.get("imageHeight"),
                "url": p.get("largeImageURL"),
                "ext": "jpg",
            }
            for p in data.get("hits", [])
        ]

def main():
    parser = argparse.ArgumentParser(description="Fetch free HD stock B-roll from Pexels or Pixabay.")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--provider", choices=["pexels", "pixabay"], default="pexels")
    parser.add_argument("--type", dest="media_type", choices=["video", "photo"], default="video")
    parser.add_argument("--orientation", choices=["portrait", "landscape", "square"], default="portrait")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--download", default="", help="Optional output folder")
    args = parser.parse_args()

    key_name = "PEXELS_API_KEY" if args.provider == "pexels" else "PIXABAY_API_KEY"
    key = get_key(key_name)
    if not key:
        raise SystemExit(f"Missing {key_name}. Set it as an environment variable or in {CONFIG_PATH}")

    hits = (
        search_pexels(args.query, args.media_type, args.orientation, args.limit, key)
        if args.provider == "pexels"
        else search_pixabay(args.query, args.media_type, args.orientation, args.limit, key)
    )
    print(json.dumps(hits, indent=2))

    if args.download and hits:
        out_dir = Path(args.download)
        out_dir.mkdir(parents=True, exist_ok=True)
        for i, h in enumerate(hits, 1):
            dest = out_dir / f"{args.provider}_{h['id']}_{i:02d}.{h['ext']}"
            req = urllib.request.Request(h["url"], headers={"User-Agent": "ReelStudio-StockBroll/1.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
                dest.write_bytes(r.read())
            print(f"Downloaded: {dest}")

if __name__ == "__main__":
    main()
