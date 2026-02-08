import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print("The title page is :", driver.title)
checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
print("No of checkboxes",len(checkboxes))
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break
time.sleep(2)
checkboxes[0].click()
assert checkboxes[0].is_selected()
time.sleep(3)

radiobuttons=driver.find_elements(By.CSS_SELECTOR,".radioButton")
print("no of radio buttons",len(radiobuttons))
for radiobutton in radiobuttons:
    if radiobutton.get_attribute("value") == "radio3":
        radiobutton.click()
        assert radiobutton.is_selected()
        break
time.sleep(3)
radiobuttons[1].click()
assert radiobuttons[1].is_selected()
time.sleep(3)
driver.find_element(By.CSS_SELECTOR,"#displayed-text").is_displayed()
driver.find_element(By.CSS_SELECTOR,"#displayed-text").send_keys("Ashu sharma")
time.sleep(3)
driver.find_element(By.XPATH,"//input[@id='hide-textbox']").click()
time.sleep(3)
driver.find_element(By.XPATH,"//input[@id='show-textbox']").click()
time.sleep(3)
assert driver.find_element(By.ID,"displayed-text").is_displayed()
time.sleep(4)