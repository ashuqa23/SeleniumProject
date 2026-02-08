import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/seleniumPractise/")
print("The title page is :", driver.title)
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
time.sleep(3)
products=driver.find_elements(By.XPATH,"//div[@class='products']/div")
count = len(products)
print("No of products :", count)
assert count > 2
for product in products:
    product.find_element(By.XPATH,"div/button").click()
time.sleep(3)
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
time.sleep(3)
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
time.sleep(6)
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
driver.find_element(By.XPATH,"//button[text()='Place Order']").click()

time.sleep(4)