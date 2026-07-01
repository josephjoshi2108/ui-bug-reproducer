from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time


BUG_REPORT_URL = "https://github.com/MirceaMacarie/Bug_Reports"
TARGET_URL = "https://www.demoblaze.com/this-page-does-not-exist"
SCREENSHOT_FILE = "bug_screenshot.png"


def main():
    """
    Selenium script to reproduce a publicly reported UI/UX bug.

    Bug summary:
    When an invalid/random URL is opened on the Demoblaze website,
    the application shows only a simple error page instead of a helpful
    custom 404 page with navigation or recovery options.

    Public bug report:
    https://github.com/MirceaMacarie/Bug_Reports
    """

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)

    try:
        print("Opening invalid Demoblaze URL...")
        driver.get(TARGET_URL)
        time.sleep(3)

        page_text = driver.find_element(By.TAG_NAME, "body").text
        print("Page text found:")
        print(page_text)

        driver.save_screenshot(SCREENSHOT_FILE)
        print(f"Screenshot saved as: {SCREENSHOT_FILE}")

        # Expected behavior:
        # A proper custom 404 page should show helpful navigation,
        # such as Home, search/help text, or a clear recovery option.
        #
        # Actual bug:
        # The page only shows a basic error state.
        assert "Home" in page_text or "404" in page_text or "not found" in page_text.lower(), (
            "BUG REPRODUCED: Invalid URL does not show a helpful custom 404 page "
            "with navigation or clear recovery text."
        )

    finally:
        driver.quit()


if __name__ == "__main__":
    main()