"""Refresh proposal screenshots from the live local lesson.

Start ``python -m uvicorn lab.web:app --host 127.0.0.1 --port 8765`` first.
Run with a Python environment containing Playwright and a Chromium browser.
``python -m playwright install chromium`` is one way to obtain the browser.
"""

from pathlib import Path

from playwright.sync_api import Error, sync_playwright


ASSETS = Path(__file__).resolve().parent / "assets"
URL = "http://127.0.0.1:8765/"


def capture(page, filename):
    page.screenshot(path=str(ASSETS / filename))


def main():
    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch()
        except Error:
            browser = playwright.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1320, "height": 1330})
        page.goto(URL)
        capture(page, "01-start.png")

        page.click("#start")
        page.wait_for_function("document.querySelector('#candidates .bar') !== null")
        capture(page, "02-sealed-board.png")
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden]) .score-row")
        capture(page, "03-recommendation.png")
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")
        capture(page, "04-forecast.png")
        page.click("#run")
        page.wait_for_selector("#outcome:not([hidden])")
        capture(page, "05-observation.png")
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden]) .score-row")
        capture(page, "09-second-advice.png")
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")
        capture(page, "10-second-forecast.png")
        page.click("#run")
        page.wait_for_function("document.querySelector('#uncertainty').textContent.includes('0.00 bits')")
        capture(page, "11-second-observation.png")
        page.click("#reveal")
        page.wait_for_selector("#feedback:not([hidden])")
        capture(page, "06-review.png")

        page.select_option("#scenario", "ambiguity")
        page.click("#start")
        page.wait_for_function("document.querySelector('#limit').textContent.includes('same noiseless result')")
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden]) .score-row")
        capture(page, "07-ambiguity.png")
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")
        page.click("#run")
        page.wait_for_selector("#outcome:not([hidden])")
        page.click("#reveal")
        page.wait_for_selector("#feedback:not([hidden])")
        capture(page, "08-ambiguity-review.png")
        browser.close()
        print("Captured eleven live proposal screenshots in slides/assets")


if __name__ == "__main__":
    main()
