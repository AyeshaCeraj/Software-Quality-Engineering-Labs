from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

# Back twice
driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("After Back twice:", driver.title)

# Forward once
driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

driver.quit()