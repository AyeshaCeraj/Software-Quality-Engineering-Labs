from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.python.org")
time.sleep(2)

title_before = driver.title
print("Before refresh:", title_before)

driver.refresh()
time.sleep(2)

title_after = driver.title
print("After refresh:", title_after)

if title_before == title_after:
    print("Title remained the same")
else:
    print("Title changed")

driver.quit()