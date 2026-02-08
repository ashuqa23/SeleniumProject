from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
#time.sleep(3)
driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,".blinkingText").click()
window = driver.window_handles
driver.switch_to.window(window[1])
time.sleep(7)
message = driver.find_element(By.XPATH,"//p[@class='im-para red']").text
driver.close()
var = message.split("at")[1].strip().split(" ")[0]
driver.switch_to.window(window[0])
print(message)
#driver.close()
driver.find_element(By.ID,"username").send_keys(var)
driver.find_element(By.ID,"password").send_keys(var)
driver.find_element(By.ID,"signInBtn").click()
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR,".alert-danger")))
alert = driver.find_element(By.CSS_SELECTOR,".alert-danger").text
print(alert)