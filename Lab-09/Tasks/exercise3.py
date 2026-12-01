# Exercise 3 - Registration Form Basics
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(5)

driver.find_element(By.ID, "firstName").send_keys("Siraj")
driver.find_element(By.ID, "lastName").send_keys("Khan")
driver.find_element(By.ID, "userEmail").send_keys("Siraj@example.com")
driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
driver.find_element(By.ID, "userNumber").send_keys("0300123456")
time.sleep(2)

print("First name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))

driver.quit()
