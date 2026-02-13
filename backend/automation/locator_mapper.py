from selenium.webdriver.common.by import By

def get_locator(step_text):
    
    step = step_text.lower()

    if "login" in step:
        return (By.ID, "login-button")

    if "username" in step:
        return (By.ID, "username")

    if "password" in step:
        return (By.ID, "password")

    if "search" in step:
        return (By.NAME, "search")

    return None