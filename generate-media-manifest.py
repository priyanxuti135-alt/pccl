from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
GALLERY = ASSETS / "gallery"
REELS = ASSETS / "reels"
NEWS = ASSETS / "news"

GALLERY.mkdir(parents=True, exist_ok=True)
REELS.mkdir(parents=True, exist_ok=True)
NEWS.mkdir(parents=True, exist_ok=True)

image_extensions = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif"}
video_extensions = {".mp4", ".webm", ".ogg", ".mov"}

gallery = [
    "assets/gallery/" + path.name
    for path in sorted(GALLERY.iterdir(), key=lambda item: item.name.lower())
    if path.is_file() and path.suffix.lower() in image_extensions
]

news = [
    "assets/news/" + path.name
    for path in sorted(NEWS.iterdir(), key=lambda item: item.name.lower())
    if path.is_file() and path.suffix.lower() in image_extensions
]

def title_from_filename(path):
    title = re.sub(r"[_-]+", " ", path.stem).strip()
    return title.title() if title else "PCCL Reel"

reels = [
    {
        "title": title_from_filename(path),
        "file": "assets/reels/" + path.name,
        "url": "",
        "thumb": ""
    }
    for path in sorted(REELS.iterdir(), key=lambda item: item.name.lower())
    if path.is_file() and path.suffix.lower() in video_extensions
]

manifest = {"gallery": gallery, "reels": reels, "news": news}
with (ASSETS / "media-manifest.json").open("w", encoding="utf-8") as output:
    json.dump(manifest, output, ensure_ascii=False, indent=2)

script_manifest = ROOT / "js" / "media-manifest.js"
with script_manifest.open("w", encoding="utf-8") as output:
    output.write("window.PCCL_MEDIA = ")
    json.dump(manifest, output, ensure_ascii=False, indent=2)
    output.write(";\n")

print("Gallery: {} image(s)".format(len(gallery)))
print("Reels: {} video(s)".format(len(reels)))
print("News: {} image(s)".format(len(news)))
