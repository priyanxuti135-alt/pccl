from pathlib import Path
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
NEWS = ROOT / "assets" / "news"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif"}
POLL_SECONDS = 0.5
STABLE_SAMPLES = 3


def image_snapshot():
    images = []
    for path in NEWS.iterdir():
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
            stat = path.stat()
            images.append((path.name, stat.st_size, stat.st_mtime_ns))
    return tuple(sorted(images, key=lambda image: image[0].lower()))


def generate_manifest():
    subprocess.run(
        [sys.executable, str(ROOT / "generate-media-manifest.py")],
        cwd=ROOT,
        check=True,
    )


generate_manifest()
last_generated = image_snapshot()
candidate = None
stable_samples = 0
print("Watching assets/news for photo changes.", flush=True)

while True:
    current = image_snapshot()
    if current == last_generated:
        candidate = None
        stable_samples = 0
    elif current == candidate:
        stable_samples += 1
        if stable_samples >= STABLE_SAMPLES:
            generate_manifest()
            last_generated = current
            candidate = None
            stable_samples = 0
    else:
        candidate = current
        stable_samples = 1

    time.sleep(POLL_SECONDS)
