from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")
time.sleep(2)

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(5)

driver.find_element(By.ID, "login-button").click()
time.sleep(2)

Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_visible_text("Name (Z to A)")
time.sleep(2)
print("By text:", Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).first_selected_option.text)

Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_index(2)
time.sleep(2)
print("By index:", Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).first_selected_option.text)

Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("hilo")
time.sleep(2)
print("By value:", Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).first_selected_option.text)

driver.quit()