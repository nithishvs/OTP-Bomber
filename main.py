import re
import os

from selenium import webdriver
from selenium.webdriver.safari.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import services


# Configuring Safari
options = Options()

# Enable Safari WebDriver
browser = webdriver.Safari(options=options)
wait = WebDriverWait(browser, 10)

print("Enter the number to be bombarded:")
phoneNumber = input()

services.amazon.run(browser, wait, phoneNumber)