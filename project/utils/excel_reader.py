# utils/excel_reader.py
import pandas as pd
from openpyxl import load_workbook


class ExcelDataDriver:
    def __init__(self, file_path):
        self.wb = load_workbook(file_path)

    def get_testcases(self, sheet_name):
        """读取参数化测试用例[1]()"""
        df = pd.read_excel(self.wb, sheet_name=sheet_name)
        return [tuple(row) for row in df.itertuples(index=False)]