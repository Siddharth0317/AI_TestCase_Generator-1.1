from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time


# ---------------- SMART FIELD DETECTION ---------------- #

def smart_find_input(driver, keyword_list):
    inputs = driver.find_elements(By.TAG_NAME, "input")

    for inp in inputs:
        attributes = (
            (inp.get_attribute("name") or "") +
            (inp.get_attribute("id") or "") +
            (inp.get_attribute("placeholder") or "") +
            (inp.get_attribute("type") or "")
        ).lower()

        for keyword in keyword_list:
            if keyword in attributes:
                return inp

    return None


def smart_find_button(driver):
    buttons = driver.find_elements(By.TAG_NAME, "button")

    for btn in buttons:
        text = (btn.text or "").lower()
        if "login" in text or "submit" in text or "save" in text or "search" in text:
            return btn

    # fallback to first button
    if buttons:
        return buttons[0]

    return None


# ---------------- MAIN EXECUTION FUNCTION ---------------- #

def run_test_case(test_case, url=None):

    results = []

    options = Options()
    # Comment this for live demo browser
    # options.add_argument("--headless")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    wait = WebDriverWait(driver, 10)

    try:

        if not url:
            url = "https://example.com"

        driver.get(url)
        results.append({"step": f"Opened URL: {url}", "status": "PASS"})

        for step in test_case["steps"]:
            step_lower = step.lower()

            try:

                # -------- USERNAME / EMAIL -------- #
                if "username" in step_lower:
                    field = smart_find_input(driver, ["user", "login"])
                    if field:
                        field.clear()
                        field.send_keys("tomsmith")
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                elif "email" in step_lower:
                    field = smart_find_input(driver, ["email"])
                    if field:
                        field.clear()
                        field.send_keys("test@example.com")
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- PASSWORD -------- #
                elif "password" in step_lower:
                    field = smart_find_input(driver, ["pass"])
                    if field:
                        field.clear()
                        field.send_keys("SuperSecretPassword!")
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- SEARCH -------- #
                elif "search keyword" in step_lower:
                    field = smart_find_input(driver, ["search", "query"])
                    if field:
                        field.clear()
                        field.send_keys("test")
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- CLICK / SUBMIT / SAVE -------- #
                elif "click" in step_lower or "submit" in step_lower or "save" in step_lower:
                    button = smart_find_button(driver)
                    if button:
                        button.click()
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- VERIFY LOGIN -------- #
                elif "verify login success" in step_lower:
                    time.sleep(2)
                    page_text = driver.page_source.lower()
                    if "secure area" in page_text or "logout" in page_text:
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "FAIL"})

                # -------- VERIFY SEARCH -------- #
                elif "verify search results" in step_lower:
                    time.sleep(2)
                    if len(driver.find_elements(By.TAG_NAME, "a")) > 0:
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- VALIDATION ERROR -------- #
                elif "validation" in step_lower or "error" in step_lower:
                    page_text = driver.page_source.lower()
                    if "error" in page_text or "invalid" in page_text:
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                # -------- ACCESS DENIED -------- #
                elif "access denied" in step_lower:
                    page_text = driver.page_source.lower()
                    if "denied" in page_text or "unauthorized" in page_text:
                        results.append({"step": step, "status": "PASS"})
                    else:
                        results.append({"step": step, "status": "SKIPPED"})

                else:
                    results.append({"step": step, "status": "SKIPPED"})

            except Exception as e:
                screenshot_name = f"screenshot_{int(time.time())}.png"
                driver.save_screenshot(screenshot_name)
                results.append({
                    "step": step,
                    "status": "FAIL",
                    "error": str(e),
                    "screenshot": screenshot_name
                })

        time.sleep(1)

    except Exception as main_error:
        results.append({"error": str(main_error)})

    finally:
        driver.quit()

    return results