import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/windows")
driver.find_element(By.LINK_TEXT,"Click Here").click()
windowsOpen = driver.window_handles
driver.switch_to.window(windowsOpen[1])
print(driver.find_element(By.TAG_NAME,"h3").text)
driver.close()
driver.switch_to.window(windowsOpen[0])
content = driver.find_element(By.TAG_NAME,"h3").text
print(content)
content == "Opening a new window"
time.sleep(4)