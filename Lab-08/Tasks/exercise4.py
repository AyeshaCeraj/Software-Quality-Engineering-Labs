
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

time.sleep(5)

username_id = driver.find_element(By.ID, "user-name")
print("Username field found using ID")

username_name = driver.find_element(By.NAME, "user-name")
print("Username field found using NAME")

username_css = driver.find_element(By.CSS_SELECTOR, "#user-name")
print("Username field found using CSS Selector")

driver.quit()
