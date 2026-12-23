"""Create WebP copies of heavy post images and point the posts at them.

The PNG/JPEG originals stay in public/ so existing links and social previews
keep working. Safe to run repeatedly.

Usage: python scripts/optimize-post-images.py
"""

import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
POSTS = ROOT / "src" / "content" / "posts"
MIN_BYTES = 120_000
MAX_WIDTH = 1920
REFERENCE = re.compile(r"/(?:images/[^\s)\"'<>]+|banner)\.(?:png|jpe?g)")


def convert(ref):
    source = PUBLIC / ref.lstrip("/")
    if not source.exists() or source.stat().st_size < MIN_BYTES:
        return None
    target = source.with_suffix(".webp")
    if not target.exists() or target.stat().st_mtime < source.stat().st_mtime:
        with Image.open(source) as image:
            image = image.convert("RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB")
            if image.width > MAX_WIDTH:
                image = image.resize((MAX_WIDTH, round(image.height * MAX_WIDTH / image.width)), Image.LANCZOS)
            image.save(target, "WEBP", quality=88, method=6)
    if target.stat().st_size >= source.stat().st_size * 0.9:
        target.unlink()
        return None
    return ref, ref[: ref.rfind(".")] + ".webp", source.stat().st_size, target.stat().st_size


def main():
    posts = {path: path.read_bytes().decode("utf-8") for path in sorted(POSTS.rglob("*.md*"))}
    refs = sorted({ref for text in posts.values() for ref in REFERENCE.findall(text)})
    with ThreadPoolExecutor(6) as pool:
        done = [item for item in pool.map(convert, refs) if item]
    mapping = {old: new for old, new, _, _ in done}
    for path, text in posts.items():
        updated = REFERENCE.sub(lambda match: mapping.get(match.group(0), match.group(0)), text)
        if updated != text:
            path.write_bytes(updated.encode("utf-8"))
    before, after = sum(item[2] for item in done), sum(item[3] for item in done)
    print(f"{len(done)} images: {before // 1024} KB -> {after // 1024} KB")


if __name__ == "__main__":
    main()
