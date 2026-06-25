import jsonpath
import allure
from utils.send_request import send_jdbc_request

@allure.step('http响应断言')
def http_assert(case,res):
      if case['check']:
            result = jsonpath.jsonpath(res.json(),case['check'])
            if result:
                  # print(f'实际值: {result[0]}, 期望值: {case["expected"]}')
                  # print(f'完整响应: {res.json()}')
                  assert result[0]==case['expected']
            else:
                  assert False, f'jsonpath路径未匹配: {case["check"]}'
      else:
            assert case['expected'] in res.text

def jdbc_assert(case):
    if case['sql_check'] and case['sql_expected']:
     with allure.step('JDBC响应断言'):
       assert send_jdbc_request(case['sql_check'])==case['sql_expected']