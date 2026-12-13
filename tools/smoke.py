"""Exercise the generated guide in Chromium on desktop and mobile."""
import os
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]


def check_guide(page, url):
    page.goto(url)
    expect(page.locator("nav a")).to_have_count(8)
    for view in ("readme", "methods", "initial", "results", "data", "index", "practices", "catalogue"):
        page.locator(f'nav a[href="#{view}"]').click()
        expect(page.locator(f"#page.{view} h1")).to_be_visible()
        if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
            raise AssertionError(f"{view} overflows at {page.viewport_size['width']}px")
        if view == "readme":
            banner = page.locator(".banner img")
            expect(banner).to_be_visible()
            banner.evaluate("img => img.decode()")
            expect(page.locator(".badges img")).to_have_count(11)
        elif view == "data":
            page.locator('a[href="#file/verify.py"]').first.click()
            expect(page.locator("#page.file h1")).to_have_text("verify.py")
            expect(page.locator("#page.file pre")).to_contain_text("def main()")
        elif view == "index":
            expect(page.locator("#entries details")).to_have_count(375)
            page.locator("#grade").select_option("direct")
            expect(page.locator("#entries details")).to_have_count(11)
        elif view == "practices":
            for count in (19, 0):
                page.locator("#ptoggle").click()
                expect(page.locator("details.practice[open]")).to_have_count(count)
            page.locator("#pgroup").select_option(label="Models and effort")
            expect(page.locator("details.practice:visible")).to_have_count(2)

    page.locator("#showAll").click()
    expect(page.locator("#catList details")).to_have_count(37)
    page.locator("#findText").fill("email")
    result = page.locator('#catList details[data-id="S6"]')
    expect(result).to_be_visible()
    if not result.evaluate("el => el.open"):
        result.locator("summary").click()
    result.locator('a[href="#index/S6"]').click()
    expect(page.locator("#topic")).to_have_value("S6")
    expect(page.locator("#entries details")).to_have_count(2)
    page.locator("#entries summary").first.click()
    expect(page.locator("#entries details[open] table")).to_be_visible()


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "_site" / "index.html")
    url = target if target.startswith(("http://", "https://", "file://")) else Path(target).resolve().as_uri()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.getenv("PLAYWRIGHT_CHANNEL"))
        for width in (1120, 390):
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            check_guide(page, url)
            if errors:
                raise AssertionError(errors)
            page.close()
            print(f"Guide checks passed at {width}px")
        browser.close()
