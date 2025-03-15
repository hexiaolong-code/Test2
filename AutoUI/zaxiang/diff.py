# 在Python中，可以使用unittest模块中的assertDictEqual方法来对比两个解析为字典的JSON数据。
import json
from unittest import TestCase

json_str1 = '{"name": "Alice", "age": 30}'
json_str2 = '{"name": "Alice", "age": 30}'

dict1 = json.loads(json_str1)
dict2 = json.loads(json_str2)

class TestJSONComparison(TestCase):
    def test_json_comparison(self):
        self.assertEqual(dict1, dict2)

# 如果需要更详细地查看差异，可以使用deepdiff库：
from deepdiff import DeepDiff
import json

json_str1 = '{"name": "Alice", "age": 30}'
json_str2 = '{"name": "Bob", "age": 30}'

dict1 = json.loads(json_str1)
dict2 = json.loads(json_str2)

diff = DeepDiff(dict1, dict2)
print(diff)


