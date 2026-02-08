import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
name= "Ashu Sharma"
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print("The title page is :", driver.title)
driver.find_element(By.ID,"name").send_keys(name)
time.sleep(3)
driver.find_element(By.ID,"alertbtn").click()
time.sleep(3)
message = driver.switch_to.alert
text = message.text
print(text)
time.sleep(3)
message.accept()
assert name in text
time.sleep(3)
