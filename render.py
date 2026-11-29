"""Regenerate entry.png from index.html.

The page draws its dotted world map with an inline script, so it is served
over a short-lived local HTTP server and photographed with headless
Chromium at 1024x1024. The screenshot lands in news.png and entry.png.
"""

import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

FOLDER = os.path.dirname(os.path.abspath(__file__))
BROWSER = os.path.expanduser(
    "~/.cache/ms-playwright/chromium-1187/chrome-linux/chrome"
)


def render() -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=FOLDER)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=BROWSER)
            page = browser.new_page(viewport={"width": 1024, "height": 1024})
            page.goto(f"http://127.0.0.1:{server.server_address[1]}/index.html")
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(FOLDER, "news.png"))
            browser.close()
    finally:
        server.shutdown()
    with open(os.path.join(FOLDER, "news.png"), "rb") as fh:
        payload = fh.read()
    with open(os.path.join(FOLDER, "entry.png"), "wb") as fh:
        fh.write(payload)
    print(f"entry.png regenerated: {len(payload)} bytes")


if __name__ == "__main__":
    render()
