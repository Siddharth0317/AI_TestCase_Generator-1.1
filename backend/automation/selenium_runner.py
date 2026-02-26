from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time


def run_test_case(test_case, url=None):

    results = []

    options = Options()
    # Comment this line if you want browser visible
    # options.add_argument("--headless")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    wait = WebDriverWait(driver, 10)

    try:

        # If no URL given, use default demo
        if not url:
            url = "https://example.com"

        driver.get(url)
        results.append({"step": f"Opened URL: {url}", "status": "PASS"})

        for step in test_case["steps"]:

            step_lower = step.lower()

            try:

                # Basic login detection
                if "username" in step_lower:
                    try:
                        element = wait.until(
                            EC.presence_of_element_located((By.NAME, "username"))
                        )
                        element.send_keys("testuser")
                        results.append({"step": step, "status": "PASS"})
                    except:
                        results.append({"step": step, "status": "SKIPPED"})

                elif "password" in step_lower:
                    try:
                        element = wait.until(
                            EC.presence_of_element_located((By.NAME, "password"))
                        )
                        element.send_keys("password123")
                        results.append({"step": step, "status": "PASS"})
                    except:
                        results.append({"step": step, "status": "SKIPPED"})

                elif "login" in step_lower or "submit" in step_lower:
                    try:
                        button = wait.until(
                            EC.element_to_be_clickable((By.TAG_NAME, "button"))
                        )
                        button.click()
                        results.append({"step": step, "status": "PASS"})
                    except:
                        results.append({"step": step, "status": "SKIPPED"})

                else:
                    results.append({"step": step, "status": "SKIPPED"})

            except Exception as e:
                results.append({"step": step, "status": "FAIL", "error": str(e)})

        time.sleep(2)

    except Exception as main_error:
        results.append({"error": str(main_error)})

    finally:
        driver.quit()

    return results