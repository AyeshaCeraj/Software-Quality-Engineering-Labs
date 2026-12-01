from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.get("https://www.python.org")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(5)

driver.back()
time.sleep(5)
driver.back()
time.sleep(5)
print("After Back twice:", driver.title)

driver.forward()
time.sleep(5)
print("After Forward:", driver.title)

driver.quit()