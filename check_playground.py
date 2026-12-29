"""Test the standalone demo. Pass --preview to refresh the README screenshot."""

from argparse import ArgumentParser
from pathlib import Path

from playwright.sync_api import Page, expect, sync_playwright


ROOT = Path(__file__).resolve().parent


def check(page: Page, preview: bool) -> None:
    page.goto((ROOT / "index.html").as_uri())
    queue = page.locator("#queue")
    receive = page.locator("#receive")
    quote = page.locator("#quote")

    receive.click()
    expect(queue).to_have_text("Q101 · Quote received. For review: Q101.")
    receive.click()
    expect(queue).to_have_text("Q101 · Duplicate ignored. For review: Q101.")
    quote.select_option("Q102")
    receive.click()
    expect(queue).to_have_text("Q102 · Quote received. For review: Q101, Q102.")
    quote.select_option("Q101")
    page.locator("#reply").click()
    expect(queue).to_have_text("Q101 · Reply recorded. For review: Q102.")
    if preview:
        page.locator("main").screenshot(path=ROOT / "workflow-preview.png")
    receive.click()
    expect(queue).to_have_text("Q101 · Already answered. Event ignored. For review: Q102.")
    quote.select_option("Q103")
    page.locator("#book").click()
    receive.click()
    expect(queue).to_have_text("Q103 · Already booked. Event ignored. For review: Q102.")

    page.get_by_role("button", name="Renewals").click()
    for offset, decision in [
        ("-1", "Overdue."), ("0", "Review now."), ("7", "Review now."),
        ("8", "Review later."), ("", "Ask for the missing date."),
    ]:
        page.locator("#expiry").select_option(offset)
        expect(page.locator("#review")).to_have_text(decision)

    page.get_by_role("button", name="Draft recovery").click()
    brief = page.locator("#brief")
    draft = page.locator("#draft")
    brief.fill(" ")
    draft.click()
    expect(page.locator("#result")).to_have_text("Enter a sample request first.")
    brief.fill("Bring two fabric samples.")
    draft.click()
    expect(draft).to_have_text("Retry")
    expect(brief).to_have_value("Bring two fabric samples.")
    draft.click()
    copy = page.locator("#copy")
    expect(copy).to_have_value(
        "Could you confirm the details for this request?\n\nBring two fabric samples."
    )
    copy.fill("Please confirm the fabric colours.")
    page.get_by_role("button", name="Quote review").click()
    expect(queue).to_contain_text("For review: Q102.")
    page.get_by_role("button", name="Draft recovery").click()
    expect(copy).to_have_value("Please confirm the fabric colours.")
    expect(page.locator("#log li")).to_have_count(6)
    if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
        raise AssertionError("The demo overflows the viewport")

    page.locator("#reset").click()
    expect(queue).to_have_text("No quotes received.")
    expect(quote).to_have_value("Q101")
    expect(copy).to_have_value("")
    expect(brief).to_be_editable()
    expect(draft).to_have_text("Prepare draft")
    expect(page.locator("#log li")).to_have_count(1)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--chromium", help="Path to a local Chromium executable")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium)
        try:
            for width in (375, 1280):
                page = browser.new_page(viewport={"width": width, "height": 900})
                check(page, args.preview and width == 1280)
                page.close()
                print(f"PASS Chromium at {width}px")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
