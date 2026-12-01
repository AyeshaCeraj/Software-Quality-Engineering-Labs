from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(3)

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
time.sleep(1)
print("Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Female selected:", driver.find_element(By.ID, "gender-radio-2").is_selected())

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()
time.sleep(1)
print("Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Female selected:", driver.find_element(By.ID, "gender-radio-2").is_selected())

driver.quit()