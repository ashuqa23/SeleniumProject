import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

expectedList = ['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
actualList = []
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/seleniumPractise/")
driver.implicitly_wait(5)
print("The title page is :", driver.title)
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
time.sleep(3)
products=driver.find_elements(By.XPATH,"//div[@class='products']/div")
count = len(products)
print("No of products :", count)
time.sleep(3)
assert count > 2
for product in products:
    actualList.append(product.find_element(By.XPATH, "h4").text)
    product.find_element(By.XPATH,"div/button").click()
print("The list items are:",actualList)
assert expectedList==actualList
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

prices = driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)
print("Total amount :",sum)
totalamount = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
assert sum == totalamount

driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
discountedAmount=float(driver.find_element(By.CSS_SELECTOR,".discountAmt").text)
print("Amount after discount :", discountedAmount)
assert totalamount > discountedAmount
driver.find_element(By.XPATH,"//button[text()='Place Order']").click()
time.sleep(5)
print("test case is passed")