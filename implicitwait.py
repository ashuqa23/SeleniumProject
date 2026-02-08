import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/seleniumPractise/")
driver.implicitly_wait(6)
print("The title page is :", driver.title)
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
time.sleep(5)
products=driver.find_elements(By.XPATH,"//div[@class='products']/div")
count = len(products)
print("No of products :", count)
assert count > 2
for product in products:
  #  driver.find_element(By.XPATH,"//div[@class='products']/div/div/button").click()
    product.find_element(By.XPATH, "div/button[text()='ADD TO CART']").click()
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
time.sleep(5)
prices = driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)
print("Total amount :",sum)
totalamount = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
assert sum == totalamount
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
driver.find_element(By.XPATH,"//button[text()='Place Order']").click()
