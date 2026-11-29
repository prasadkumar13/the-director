import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

API_URL = "https://api.openverse.org/v1/audio/"

def search_openverse(query: str, license_str: str = "cc0,pdm", limit: int = 5, min_dur: float = 0.0, max_dur: float = 0.0):
    params = {
        "q": query,
        "license": license_str,
        "page_size": max(limit * 3, 15),
    }
    url = API_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "ReelStudio-Openverse/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    results = []
    for item in data.get("results", []):
        dur_s = (item.get("duration") or 0) / 1000.0
        if min_dur > 0 and dur_s < min_dur:
            continue
        if max_dur > 0 and dur_s > max_dur:
            continue
        results.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "duration_s": round(dur_s, 2),
            "license": item.get("license"),
            "filetype": item.get("filetype") or "mp3",
            "url": item.get("url"),
        })
        if len(results) >= limit:
            break
    return results

def main():
    parser = argparse.ArgumentParser(description="Search Openverse CC0 audio.")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--license", default="cc0,pdm", help="License filter (default: cc0,pdm)")
    parser.add_argument("--limit", type=int, default=5, help="Max results")
    parser.add_argument("--min-dur", type=float, default=0.0, help="Min duration in seconds")
    parser.add_argument("--max-dur", type=float, default=0.0, help="Max duration in seconds")
    parser.add_argument("--download", default="", help="Optional directory to download files into")
    args = parser.parse_args()

    hits = search_openverse(args.query, args.license, args.limit, args.min_dur, args.max_dur)
    print(json.dumps(hits, indent=2))

    if args.download and hits:
        out_dir = Path(args.download)
        out_dir.mkdir(parents=True, exist_ok=True)
        for i, h in enumerate(hits, 1):
            if not h["url"]:
                continue
            ext = h["filetype"] or "mp3"
            safe_title = "".join(c if c.isalnum() or c in "-_" else "_" for c in (h["title"] or f"track_{i}"))[:40]
            dest = out_dir / f"{i:02d}_{safe_title}.{ext}"
            req = urllib.request.Request(h["url"], headers={"User-Agent": "ReelStudio-Openverse/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                dest.write_bytes(r.read())
            print(f"Downloaded: {dest}")

if __name__ == "__main__":
    main()
