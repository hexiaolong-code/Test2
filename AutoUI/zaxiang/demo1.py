# print(" Hello World")
from selenium import webdriver


driver = webdriver.Chrome()
driver.get("http://www.jd.com")
driver.quit()