from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# 创建一个新的Chrome浏览器实例
driver = webdriver.Chrome()

# 访问登录页面
driver.get("https://hmshop-test.itheima.net/Home/User/login.html")

# 等待页面加载
time.sleep(2)

# 找到用户名输入框并输入用户名
username_input = driver.find_element(By.NAME, "username")
username_input.send_keys("15033857290")  # 替换为您的用户名

# 找到密码输入框并输入密码
password_input = driver.find_element(By.NAME, "password")
password_input.send_keys("Qwe@800429")  # 替换为您的密码

# 找到验证码输入框并输入验证码
# 注意：验证码通常需要手动输入或使用OCR服务自动识别
captcha_input = driver.find_element(By.NAME, "verify_code")
captcha_input.send_keys("8888")  # 替换为验证码

# 提交登录表单
login_button = driver.find_element(By.NAME, "sbtbutton")
login_button.click()

# 等待登录完成
time.sleep(2)

# 关闭浏览器
driver.quit()
