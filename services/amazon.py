import time
from selenium import webdriver
from selenium.webdriver.safari.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def run(browser, wait, phoneNumber):
    browser.get(
        "https://www.amazon.ca/ap/signin?openid.return_to=https%3A%2F%2Fwww.amazon.ca%2F%3Fref_%3Dnav_signin&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.assoc_handle=caflex&openid.mode=checkid_setup&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0"
    )

    # Waiting for the page to load
    time.sleep(2)

    # Selecting the input field
    username = wait.until(
            EC.presence_of_element_located((By.ID, "ap_email_login"))
        )
    username.send_keys(phoneNumber)

    element = browser.find_element(
        By.CSS_SELECTOR,
        "#continue input[type='submit']"
    )

    browser.execute_script("arguments[0].click();", element)

    # Wait for navigation
    WebDriverWait(browser, 20).until(
        EC.staleness_of(element)
    )

    print("Navigation completed!")
    print("Current URL:", browser.current_url)

    try:
        element = browser.find_element(By.ID, "auth-fpp-link-bottom")
        browser.execute_script("arguments[0].click();", element)
        print("Clicked Forgot Password")

        element = WebDriverWait(browser, 20).until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )

        browser.execute_script("arguments[0].click();", element)
        print("Clicked Continue")

    except:
        element = WebDriverWait(browser, 20).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                "input[aria-labelledby='intention-submit-button-announce']"
            ))
        )
        browser.execute_script("arguments[0].click();", element)
        print("Clicked alternative submit button")


        fullname = wait.until(
            EC.presence_of_element_located((By.ID, "ap_customer_name"))
        )
        fullname.send_keys("Kia")