import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/client")
time.sleep(5)
driver.find_element(By.LINK_TEXT,"Forgot password?").click()
time.sleep(5)
driver.find_element(By.XPATH,"//form/div[1]/input").send_keys("ashu@gmail.com")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"form div:nth-child(2) input").send_keys("7546")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#confirmPassword").send_keys("7546")
time.sleep(2)
driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()
time.sleep(5)

