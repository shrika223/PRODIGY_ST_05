from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Create screenshots folder if not exists
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# Launch Chrome browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open website
driver.get("https://shoplane-by-lassie.netlify.app/")

# Maximize browser window
driver.maximize_window()

# Wait for page to load
time.sleep(8)

print("Website opened successfully")

# Find all buttons
buttons = driver.find_elements(By.TAG_NAME, "button")

print("Total buttons found:", len(buttons))

# Click first available button
clicked = False

for button in buttons:
    try:
        button.click()
        print("Button clicked successfully")
        clicked = True
        break
    except:
        pass

if not clicked:
    print("No clickable button found")

# Wait
time.sleep(3)

# Open checkout page directly
driver.get("https://shoplane-by-lassie.netlify.app/checkout")

print("Checkout page opened")

# Wait
time.sleep(5)

# Save screenshot
driver.save_screenshot("screenshots/checkout_test.png")

print("Screenshot saved successfully")

# Close browser
driver.quit()

print("Test completed successfully")