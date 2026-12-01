from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(3)

print("Initial state:", driver.find_element(By.ID, "hobbies-checkbox-1").is_selected())

driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']").click()
time.sleep(1)
print("After first click:", driver.find_element(By.ID, "hobbies-checkbox-1").is_selected())
time.sleep(6)

driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']").click()
time.sleep(1)
print("After second click:", driver.find_element(By.ID, "hobbies-checkbox-1").is_selected())

driver.quit()