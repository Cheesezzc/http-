import jsonpath
from utils.send_request import send_jdbc_request

def json_extract(case,res,all):
       with all.step('json响应提取'):
        if case['jsonExData']:
            for key,value in eval(case['jsonExData']).items():
                value = jsonpath.jsonpath(res.json(),value)[0]
                all[key]=value

def sql_extract(case,all):
       with all.step('JDBC响应提取'):
        if case['sqlExData']:   
            for key,value in eval(case['sqlExData']).items():
                value=send_jdbc_request(value)
                all[key]=value
    