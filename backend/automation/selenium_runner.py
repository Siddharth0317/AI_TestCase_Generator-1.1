from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import Exception
import time
import os

from .locator_mapper import get_locator
from .logger import setup_logger

logger = setup_logger()

def run_test_case(test_case):

    results = []
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://example.com")  # Replace with real site
        
        for step in test_case["steps"]:

            locator = get_locator(step)

            if locator:
                element = wait.until(EC.presence_of_element_located(locator))

                if "enter" in step.lower():
                    element.send_keys("testdata")

                elif "click" in step.lower():
                    element.click()

                else:
                    element.click()

                logger.info(f"Executed step: {step}")
                results.append({"step": step, "status": "PASS"})

            else:
                logger.warning(f"No locator found for step: {step}")
                results.append({"step": step, "status": "SKIPPED"})

        logger.info("Test Case Executed Successfully")

    except Exception as e:

        screenshot_path = f"screenshot_{int(time.time())}.png"
        driver.save_screenshot(screenshot_path)

        logger.error(f"Test failed: {str(e)}")
        results.append({"error": str(e), "screenshot": screenshot_path})

    finally:
        driver.quit()

    return results