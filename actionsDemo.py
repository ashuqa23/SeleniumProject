import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print("The title page is :", driver.title)
action = ActionChains(driver)
action.move_to_element(driver.find_element(By.ID,"mousehover")).perform()
time.sleep(3)
wait = WebDriverWait(driver,4)
wait.until(expected_conditions.visibility_of_element_located((By.LINK_TEXT,"Reload"))).click()
#action.context_click(driver.find_element(By.LINK_TEXT,"Top")).perform()
#action.move_to_element(driver.find_element(By.LINK_TEXT,"Reload")).click().perform()
time.sleep(5)