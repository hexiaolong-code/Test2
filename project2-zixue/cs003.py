from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 配置浏览器驱动
driver = webdriver.Chrome()

try:
    # 打开登录页面
    driver.get("https://hmshop-test.itheima.net/Home/User/login.html")

    # 等待页面加载完成
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )

    # 输入用户名
    username_field = driver.find_element(By.ID, "username")
    username_field.send_keys("15033857290")  # 替换为实际用户名

    # 输入密码
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("Qwe@800429")  # 替换为实际密码

    # 输入验证码（使用固定验证码）
    verify_code_field = driver.find_element(By.ID, "verify_code")
    verify_code_field.send_keys("8888")  # 使用固定验证码

    # 点击登录按钮
    login_button = driver.find_element(By.NAME, "sbtbutton")
    login_button.click()

    # 等待登录成功后的页面加载
    WebDriverWait(driver, 10).until(
        EC.title_contains("商城")  # 根据实际登录成功后的页面标题调整
    )

    print("登录成功！")

    # 验证登录状态
    if "商城" in driver.page_source:
        print("登录状态验证通过")
    else:
        print("登录状态验证失败")

except Exception as e:
    print(f"登录过程中错误: {str(e)}")
    # 截屏保存错误信息
    driver.save_screenshot("login8.png")

finally:
    # 关闭浏览器
    driver.quit()
