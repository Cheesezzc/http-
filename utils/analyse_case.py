import allure
from config import BASE_URL


#多数据和参数目前是字符串的形式，所有要把他变成字典的形式eval()函数可以把字符串变成字典
@allure.step('解析请求数据')
def analyse_case(case):
        methed=case["method"]
        url=BASE_URL+case["path"]
        headers=eval(case["headers"]) if isinstance(case["headers"],str) else None
        params=eval(case["params"]) if isinstance(case["params"],str) else None
        data=eval(case["data"]) if isinstance(case["data"],str) else None
        json=eval(case["json"]) if isinstance(case["json"],str) else None
        files=eval(case["files"]) if isinstance(case["files"],str) else None

        request_data={
            'method':methed,
            'url':url,
            'headers':headers,
            'params':params,
            'data':data,
            'json':json,
            'files':files
        }
        return request_data