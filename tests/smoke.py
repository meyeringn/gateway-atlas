"""Browser smoke test: open every city, build a briefing, and fail on any console error.

Run:  pip install playwright && python -m playwright install chromium
      python3 tests/smoke.py
"""
import functools, http.server, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    failures = []

    def route(r):
        if r.request.url.startswith(base):
            r.continue_()
        else:  # fonts, analytics
            kind = "text/css" if "css" in r.request.url else "application/javascript"
            r.fulfill(body="", content_type=kind, headers={"Access-Control-Allow-Origin": "*"})

    with sync_playwright() as p:
        b = p.chromium.launch()
        for width in (375, 1280):
            page = b.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.route("**/*", route)
            page.goto(f"{base}/index.html")
            tabs = page.locator("#tabs [role=tab]")
            names = tabs.all_inner_texts()
            if len(names) != 11:
                failures.append(f"{width}px: {len(names)} city tabs, expected 11")
            for i, name in enumerate(names):
                tabs.nth(i).click()
                if page.inner_text("#pageTitle") != name:
                    failures.append(f"{width}px: the {name} tab opened {page.inner_text('#pageTitle')}")
                if name not in page.inner_text("#briefing h2"):
                    failures.append(f"{width}px: the briefing didn't follow {name}")
            tabs.nth(len(names) - 1).press("Home")
            if page.inner_text("#pageTitle") != names[0]:
                failures.append(f"{width}px: the Home key didn't go to the first city")
            page.check("#bStudents")
            if "Questions for students" not in page.inner_text("#briefing"):
                failures.append(f"{width}px: the briefing options don't work")
            over = page.evaluate("document.documentElement.scrollWidth") - width
            if over > 0:
                failures.append(f"{width}px: the page scrolls sideways by {over}px")
            failures += [f"{width}px browser error: {e}" for e in errors]
            page.close()
        b.close()
    srv.shutdown()
    print("\n".join(f"FAIL  {f}" for f in failures) or "PASS  11 cities, briefing builder and keyboard, at 375px and 1280px")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
