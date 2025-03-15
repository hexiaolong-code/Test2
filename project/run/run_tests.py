# run_tests.py
import unittest
from project.utils.report_generator import generate_report

if __name__ == "__main__":
    # 加载测试套件
    loader = unittest.TestLoader()
    suite = loader.discover("testcases")

    # 生成报告
    generate_report(suite)