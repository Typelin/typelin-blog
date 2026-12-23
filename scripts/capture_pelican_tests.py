import os
import shutil
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Folder that holds the HTML files listed in html_tests.
SOURCES = os.environ.get("PELICAN_SOURCES", os.path.join(ROOT, "archive", "pelican"))
out_dir = os.path.join(ROOT, "public", "images", "posts", "model-eval-2026-08")
os.makedirs(out_dir, exist_ok=True)

# Copy user screenshot
src_ss = os.path.join(SOURCES, "harness-ui.png")
dst_ss = os.path.join(out_dir, "deepseek-v4-flash-harness-ui.png")
if os.path.exists(src_ss):
    shutil.copy2(src_ss, dst_ss)
    print("User screenshot copied successfully:", dst_ss)

html_tests = [
    ("pelican-test-01-gpt-56-sol.png", os.path.join(SOURCES, "gpt-5.6-sol-pelican-bike.html")),
    ("pelican-test-02-deepseek-v4-pro.png", os.path.join(SOURCES, "deepseek-v4-pro-pelican-bike.html")),
    ("pelican-test-03-grok-46-build.png", os.path.join(SOURCES, "DeepSeek_PelicanBike.html")),
    ("pelican-test-04-grok-45-console.png", os.path.join(SOURCES, "grok-4.5-pelican-bike.html")),
    ("pelican-test-05-gemini-37-flash.png", os.path.join(SOURCES, "gemini-3.7-flash-high-pelican-bike.html")),
    ("pelican-test-06-deepseek-v4-flash.png", os.path.join(SOURCES, "deepseek-v4-flash-pelican-bike.html"))
]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    for out_name, file_path in html_tests:
        if os.path.exists(file_path):
            page = browser.new_page(viewport={"width": 1280, "height": 800}, device_scale_factor=1.5)
            normalized_path = file_path.replace("\\", "/")
            url = f"file:///{normalized_path}"
            page.goto(url, wait_until="load", timeout=15000)
            page.wait_for_timeout(2000) # wait for animation
            target_path = os.path.join(out_dir, out_name)
            page.screenshot(path=target_path)
            print(f"Rendered screenshot: {out_name}")
            page.close()
    browser.close()

print("All screenshots successfully generated!")
