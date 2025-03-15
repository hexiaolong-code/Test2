import pyautogui
import time
# 设置三个打卡按钮的坐标（需要根据你的屏幕分辨率调整）
# check_in_button_0_x = 30    # 第一个按钮的 X 坐标
# check_in_button_0_y = 200   # 第一个按钮的 Y 坐标
# 设置三个打卡按钮的坐标（需要根据你的屏幕分辨率调整）
check_in_button_1_x = 60    # 第一个按钮的 X 坐标
check_in_button_1_y = 500   # 第一个按钮的 Y 坐标

check_in_button_2_x = 450    # 第二个按钮的 X 坐标
check_in_button_2_y = 950   # 第二个按钮的 Y 坐标

check_in_button_3_x = 1500   # 第三个按钮的 X 坐标
check_in_button_3_y = 700    # 第三个按钮的 Y 坐标

# 设置等待时间（单位：秒）
wait_time = 3

def open_wechat():
    # 这里可以添加打开京密的代码，比如通过命令行启动京密
    # 例如在Windows上可以使用以下命令：
    # os.system("start wechat")
    print("打开京密...")
# def click_check_in_button_0():
#     # 移动鼠标到第一个打卡按钮位置
#     pyautogui.moveTo(check_in_button_0_x, check_in_button_0_y, duration=1)
#     # 点击第一个打卡按钮
#     pyautogui.click()
#     print("点击第0个打卡按钮...")
def click_check_in_button_1():
    # 移动鼠标到第一个打卡按钮位置
    pyautogui.moveTo(check_in_button_1_x, check_in_button_1_y, duration=1)
    # 点击第一个打卡按钮
    pyautogui.click()
    print("点击第一个打卡按钮...")

def click_check_in_button_2():
    # 移动鼠标到第二个打卡按钮位置
    pyautogui.moveTo(check_in_button_2_x, check_in_button_2_y, duration=1)
    # 点击第二个打卡按钮
    pyautogui.click()
    print("点击第二个打卡按钮...")

def click_check_in_button_3():
    # 移动鼠标到第三个打卡按钮位置
    pyautogui.moveTo(check_in_button_3_x, check_in_button_3_y, duration=1)
    # 点击第三个打卡按钮
    pyautogui.click()
    print("点击第三个打卡按钮...")

def main():
    # 打开京密
    open_wechat()

    # 等待京密加载
    time.sleep(wait_time)
    # 点击第0个打卡按钮
    # click_check_in_button_0()
    # time.sleep(wait_time)  # 等待第0次点击完成
    # 点击第一个打卡按钮
    click_check_in_button_1()
    time.sleep(wait_time)  # 等待第一次点击完成

    # 点击第二个打卡按钮
    click_check_in_button_2()
    time.sleep(wait_time)  # 等待第二次点击完成

    # 点击第三个打卡按钮
    click_check_in_button_3()
    time.sleep(wait_time)  # 等待第三次点击完成

    print("打卡完成！")

if __name__ == "__main__":
    main()