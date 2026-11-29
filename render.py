"""Render index.html (the newspaper page) to entry.png / news.png.

Serves the repo folder over http, screenshots the 1024x1024 page with
the locally installed Playwright Chromium, then optimises the PNG with
PIL so it stays well under the 1 MiB gate limit. Deterministic layout:
fixed viewport, fixed content, no network beyond localhost.
"""

import glob
import os
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = 8931


def find_chromium() -> str:
    hits = sorted(glob.glob(os.path.expanduser(
        "~/.cache/ms-playwright/chromium-*/chrome-linux/chrome")))
    if not hits:
        raise SystemExit("chromium not found under ~/.cache/ms-playwright")
    return hits[-1]


def main() -> int:
    from playwright.sync_api import sync_playwright

    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
        cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/index.html", timeout=1)
                break
            except Exception:
                time.sleep(0.2)
        raw = os.path.join(HERE, "_raw.png")
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=find_chromium())
            page = browser.new_page(viewport={"width": 1024, "height": 1024})
            page.goto(f"http://127.0.0.1:{PORT}/index.html")
            page.wait_for_timeout(600)
            page.screenshot(path=raw)
            browser.close()
    finally:
        server.terminate()

    from PIL import Image
    img = Image.open(raw).convert("RGB")
    assert img.size == (1024, 1024), img.size
    for name in ("entry.png", "news.png"):
        img.save(os.path.join(HERE, name), optimize=True)
    os.remove(raw)
    print("entry.png bytes:", os.path.getsize(os.path.join(HERE, "entry.png")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
