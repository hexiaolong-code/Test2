# testcases/order_test.py
import unittest
from ddt import ddt, data
from project.utils.excel_reader import ExcelDataDriver
from project.utils.request_handler import APIRequest


@ddt
class OrderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.api = APIRequest("https://api.ecommerce.com/v1")
        cls.test_data = ExcelDataDriver("test_data/order_data.xlsx").get_testcases("create_order")

    @data(*cls.test_data)
    def test_create_order(self, case):
        """订单创建接口测试"""
        # 执行请求
        response = self.api.send_request("POST", "/orders", data=case[1])

        # 多维度断言[1]()
        # 基础断言：状态码
        self.assertEqual(response["status_code"], 200, "HTTP状态码异常")

        # 业务断言：订单号生成规则
        self.assertRegex(response["body"]["order_id"], r'^EC\d{12}$', "订单号格式错误")

        # 数据一致性断言：金额计算
        expected_total = sum(item["price"] * item["quantity"] for item in case[1]["items"])
        self.assertEqual(response["body"]["total_amount"], expected_total, "订单金额不一致111565006")