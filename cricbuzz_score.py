from playwright.sync_api import sync_playwright  # type: ignore[reportMissingImports]
with sync_playwright() as p:
 browser = p.chromium.launch(
        executable_path="C:/Program Files/Google/Chrome/Application/chrome.exe",
        headless=False)
 page = browser.new_page()
 page.goto("https://www.cricbuzz.com/live-cricket-scores/151624/ind-vs-sl-2nd-odi-sri-lanka-tour-of-india-2026")
 page.wait_for_selector(".text-cbTxtSec") # the selector you found
 score = page.inner_text(".text-cbTxtSec") # get the text of the element
 print(score)
 page.screenshot(path="score.png")
 browser.close()