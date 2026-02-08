import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
print("The title page is :", driver.title)
driver.find_element(By.ID,"autosuggest").send_keys("India")
time.sleep(3)
countries = driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
print("Dropdown have countries:",len(countries))
for country in countries:
    if country.text == "India":
        country.click()
        break
time.sleep(3)
#print(driver.find_element(By.ID,"autosuggest").text)
text=driver.find_element(By.ID,"autosuggest").get_attribute("value")
print(text)
assert text == "India"