import time

from select import select
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/angularpractice/")

print("The title page is :", driver.title)
time.sleep(4)
driver.find_element(By.NAME,"name").send_keys("Ashu Sharma")
time.sleep(3)
driver.find_element(By.NAME,"email").send_keys("ashushrm77@gmail.com")
time.sleep(3)
driver.find_element(By.ID,"exampleInputPassword1").send_keys("@#$qwerty")
time.sleep(7)
driver.find_element(By.ID,"exampleCheck1").click()
time.sleep(5)

driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
time.sleep(3)

dropdown = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
time.sleep(2)
dropdown.select_by_index(1)
time.sleep(2)
dropdown.select_by_visible_text("Female")

driver.find_element(By.CLASS_NAME,"btn-success").click()
time.sleep(5)
message= driver.find_element(By.CLASS_NAME,"alert-success").text
print(message)
assert "success" in message