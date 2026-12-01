
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(2)

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Number of text inputs found:", len(inputs))

for box in inputs:
    print("Input id:", box.get_attribute("id"))

driver.quit()
