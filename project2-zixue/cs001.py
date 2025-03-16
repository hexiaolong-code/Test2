from selenium import webdriver
from selenium.webdriver.common.by import By
import time


# 1. 启动浏览器（谷歌浏览器，需提前配置好 ChromeDriver 路径，若已配置环境变量可直接用 webdriver.Chrome() ）
driver = webdriver.Chrome()

try:
    # 2. 打开百度首页
    driver.get("https://www.baidu.com")

    # 3. 查找搜索文本框，输入搜索关键字“北京烤鸭”
    # 通过 ID 定位搜索框，百度搜索框的 ID 一般是 "kw"
    search_box = driver.find_element(By.ID, "kw")
    search_box.send_keys("北京烤鸭")

    # 4. 查找“百度一下”按钮，点击开始搜索
    # 通过 ID 定位“百度一下”按钮，其 ID 一般是 "su"
    search_button = driver.find_element(By.ID, "su")
    search_button.click()

    # 等待 3 秒，让搜索结果加载出来（可根据实际情况调整等待时间或使用更智能的等待方式，如显式等待）
    time.sleep(3)

finally:
    # 5. 关闭浏览器
    driver.quit()