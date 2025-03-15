# utils/report_generator.py
import HTMLTestRunner
import time


def generate_report(test_suite):
    report_path = f"reports/report_{time.strftime('%Y%m%d_%H%M%S')}.html"
    with open(report_path, "wb") as f:
        runner = HTMLTestRunner.HTMLTestRunner(
            stream=f,
            title='电商接口自动化测试报告',
            description='多维度测试结果展示'
        )
        runner.run(test_suite)